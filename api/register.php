<?php
header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: POST, GET, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Authorization');

// 处理预检请求
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

// 数据库配置
$db_config = [
    'host' => '8.219.57.204',
    'database' => 'gdm643972455_db',
    'username' => 'gdm643972455',
    'password' => '6012.QuPunkmysql,;[='
];

// 数据库连接函数
function connectDatabase($config) {
    try {
        $dsn = "mysql:host={$config['host']};dbname={$config['database']};charset=utf8mb4";
        $pdo = new PDO($dsn, $config['username'], $config['password'], [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
            PDO::ATTR_EMULATE_PREPARES => false
        ]);
        return $pdo;
    } catch (PDOException $e) {
        error_log("Database connection failed: " . $e->getMessage());
        return false;
    }
}

// 创建用户表（如果不存在）
function createUserTable($pdo) {
    $sql = "CREATE TABLE IF NOT EXISTS qacmf_users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id VARCHAR(100) UNIQUE NOT NULL,
        first_name VARCHAR(100) NOT NULL,
        last_name VARCHAR(100) NOT NULL,
        email VARCHAR(255) UNIQUE NOT NULL,
        company VARCHAR(255) NOT NULL,
        user_type ENUM('user', 'developer', 'admin', 'superadmin') NOT NULL DEFAULT 'user',
        country VARCHAR(10) NOT NULL,
        password_hash VARCHAR(255) NOT NULL,
        preferred_language VARCHAR(10) DEFAULT 'en',
        status ENUM('pending', 'active', 'suspended') DEFAULT 'pending',
        ip_address VARCHAR(45),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        last_login TIMESTAMP NULL,
        email_verified BOOLEAN DEFAULT FALSE,
        verification_token VARCHAR(255),
        reset_token VARCHAR(255),
        reset_token_expires TIMESTAMP NULL
    )";
    
    try {
        $pdo->exec($sql);
        return true;
    } catch (PDOException $e) {
        error_log("Failed to create user table: " . $e->getMessage());
        return false;
    }
}

// 验证输入数据
function validateUserData($data) {
    $errors = [];
    
    // 必填字段检查
    $required_fields = ['firstName', 'lastName', 'email', 'company', 'userType', 'country', 'password'];
    foreach ($required_fields as $field) {
        if (empty($data[$field])) {
            $errors[] = "Field {$field} is required";
        }
    }
    
    // 邮箱格式验证
    if (!empty($data['email']) && !filter_var($data['email'], FILTER_VALIDATE_EMAIL)) {
        $errors[] = "Invalid email format";
    }
    
    // 密码强度验证
    if (!empty($data['password']) && strlen($data['password']) < 8) {
        $errors[] = "Password must be at least 8 characters long";
    }
    
    // 用户类型验证
    $valid_user_types = ['user', 'developer', 'admin'];
    if (!empty($data['userType']) && !in_array($data['userType'], $valid_user_types)) {
        $errors[] = "Invalid user type";
    }
    
    return $errors;
}

// 检查邮箱是否已存在
function emailExists($pdo, $email) {
    $stmt = $pdo->prepare("SELECT id FROM qacmf_users WHERE email = ?");
    $stmt->execute([$email]);
    return $stmt->fetch() !== false;
}

// 生成唯一用户ID
function generateUserId() {
    return 'user_' . time() . '_' . bin2hex(random_bytes(8));
}

// 生成验证令牌
function generateVerificationToken() {
    return bin2hex(random_bytes(32));
}

// 注册用户
function registerUser($pdo, $userData) {
    try {
        // 检查邮箱是否已存在
        if (emailExists($pdo, $userData['email'])) {
            return [
                'success' => false,
                'message' => 'Email already registered / 该邮箱已被注册'
            ];
        }
        
        // 生成用户ID和验证令牌
        $userId = generateUserId();
        $verificationToken = generateVerificationToken();
        $passwordHash = password_hash($userData['password'], PASSWORD_DEFAULT);
        
        // 插入用户数据
        $sql = "INSERT INTO qacmf_users (
            user_id, first_name, last_name, email, company, user_type, 
            country, password_hash, preferred_language, ip_address, 
            verification_token
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)";
        
        $stmt = $pdo->prepare($sql);
        $result = $stmt->execute([
            $userId,
            $userData['firstName'],
            $userData['lastName'],
            $userData['email'],
            $userData['company'],
            $userData['userType'],
            $userData['country'],
            $passwordHash,
            $userData['preferredLanguage'] ?? 'en',
            $userData['ipAddress'] ?? $_SERVER['REMOTE_ADDR'],
            $verificationToken
        ]);
        
        if ($result) {
            // 发送验证邮件
            sendVerificationEmail($userData, $verificationToken);
            
            return [
                'success' => true,
                'message' => 'Registration successful / 注册成功',
                'userId' => $userId,
                'verificationRequired' => true
            ];
        } else {
            return [
                'success' => false,
                'message' => 'Registration failed / 注册失败'
            ];
        }
        
    } catch (PDOException $e) {
        error_log("Registration error: " . $e->getMessage());
        return [
            'success' => false,
            'message' => 'Database error / 数据库错误'
        ];
    }
}

// 发送验证邮件
function sendVerificationEmail($userData, $token) {
    $to = $userData['email'];
    $subject = 'QACMF Account Verification / QACMF账户验证';
    $verificationUrl = "https://wavefunction.top/verify?token=" . $token;
    
    $message = "
    <html>
    <head>
        <title>Welcome to QACMF</title>
        <style>
            body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
            .container { max-width: 600px; margin: 0 auto; padding: 20px; }
            .header { background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%); color: white; padding: 30px; text-align: center; }
            .content { padding: 30px; background: #f8fafc; }
            .button { display: inline-block; background: #06b6d4; color: white; padding: 15px 30px; text-decoration: none; border-radius: 5px; margin: 20px 0; }
            .footer { padding: 20px; text-align: center; color: #666; font-size: 14px; }
        </style>
    </head>
    <body>
        <div class='container'>
            <div class='header'>
                <h1>🛡️ Welcome to QACMF</h1>
                <p>Quantum-Safe Cryptographic Migration Framework</p>
            </div>
            <div class='content'>
                <h2>Hello {$userData['firstName']} {$userData['lastName']},</h2>
                <p>Thank you for registering with QACMF! To complete your registration, please verify your email address by clicking the button below:</p>
                
                <div style='text-align: center;'>
                    <a href='{$verificationUrl}' class='button'>Verify Email Address</a>
                </div>
                
                <p>If the button doesn't work, you can copy and paste this link into your browser:</p>
                <p><a href='{$verificationUrl}'>{$verificationUrl}</a></p>
                
                <hr style='margin: 30px 0;'>
                
                <h3>您好 {$userData['firstName']} {$userData['lastName']},</h3>
                <p>感谢您注册QACMF！为了完成注册，请点击下面的按钮验证您的邮箱地址：</p>
                
                <p>如果按钮无法使用，您可以复制以下链接到浏览器中打开：</p>
                <p><a href='{$verificationUrl}'>{$verificationUrl}</a></p>
                
                <p><strong>Account Details / 账户详情:</strong></p>
                <ul>
                    <li>Email / 邮箱: {$userData['email']}</li>
                    <li>Company / 公司: {$userData['company']}</li>
                    <li>User Type / 用户类型: {$userData['userType']}</li>
                    <li>Country / 国家: {$userData['country']}</li>
                </ul>
            </div>
            <div class='footer'>
                <p>© 2024 上海量粒波信息科技有限公司 | Shanghai WaveFunction Information Technology Co., Ltd.</p>
                <p>Email: wavefunction61@gmail.com | Website: wavefunction.top</p>
            </div>
        </div>
    </body>
    </html>
    ";
    
    $headers = [
        'MIME-Version: 1.0',
        'Content-type: text/html; charset=UTF-8',
        'From: QACMF <noreply@wavefunction.top>',
        'Reply-To: wavefunction61@gmail.com',
        'X-Mailer: PHP/' . phpversion()
    ];
    
    // 发送邮件
    $result = mail($to, $subject, $message, implode("\r\n", $headers));
    
    if (!$result) {
        error_log("Failed to send verification email to: " . $to);
    }
    
    return $result;
}

// 处理请求
function handleRequest() {
    global $db_config;
    
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
        http_response_code(405);
        return ['error' => 'Method not allowed'];
    }
    
    // 获取POST数据
    $input = file_get_contents('php://input');
    $userData = json_decode($input, true);
    
    if (!$userData) {
        http_response_code(400);
        return ['error' => 'Invalid JSON data'];
    }
    
    // 验证数据
    $errors = validateUserData($userData);
    if (!empty($errors)) {
        http_response_code(400);
        return [
            'success' => false,
            'message' => 'Validation failed / 验证失败',
            'errors' => $errors
        ];
    }
    
    // 连接数据库
    $pdo = connectDatabase($db_config);
    if (!$pdo) {
        http_response_code(500);
        return [
            'success' => false,
            'message' => 'Database connection failed / 数据库连接失败'
        ];
    }
    
    // 创建用户表
    if (!createUserTable($pdo)) {
        http_response_code(500);
        return [
            'success' => false,
            'message' => 'Database setup failed / 数据库设置失败'
        ];
    }
    
    // 注册用户
    return registerUser($pdo, $userData);
}

// 主执行逻辑
try {
    $response = handleRequest();
    echo json_encode($response, JSON_UNESCAPED_UNICODE);
} catch (Exception $e) {
    error_log("API Error: " . $e->getMessage());
    http_response_code(500);
    echo json_encode([
        'success' => false,
        'message' => 'Internal server error / 服务器内部错误'
    ], JSON_UNESCAPED_UNICODE);
}
?> 