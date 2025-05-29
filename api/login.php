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

// 验证用户登录
function authenticateUser($pdo, $email, $password) {
    try {
        // 查找用户
        $stmt = $pdo->prepare("
            SELECT user_id, first_name, last_name, email, user_type, 
                   password_hash, status, email_verified, preferred_language
            FROM qacmf_users 
            WHERE email = ?
        ");
        $stmt->execute([$email]);
        $user = $stmt->fetch();
        
        if (!$user) {
            return [
                'success' => false,
                'message' => 'Invalid email or password / 邮箱或密码错误'
            ];
        }
        
        // 验证密码
        if (!password_verify($password, $user['password_hash'])) {
            return [
                'success' => false,
                'message' => 'Invalid email or password / 邮箱或密码错误'
            ];
        }
        
        // 检查账户状态
        if ($user['status'] === 'suspended') {
            return [
                'success' => false,
                'message' => 'Account suspended / 账户已被暂停'
            ];
        }
        
        if ($user['status'] === 'pending' || !$user['email_verified']) {
            return [
                'success' => false,
                'message' => 'Please verify your email first / 请先验证您的邮箱',
                'requiresVerification' => true
            ];
        }
        
        // 更新最后登录时间
        $updateStmt = $pdo->prepare("UPDATE qacmf_users SET last_login = NOW() WHERE user_id = ?");
        $updateStmt->execute([$user['user_id']]);
        
        // 生成访问令牌
        $token = generateAccessToken($user['user_id']);
        
        // 移除敏感信息
        unset($user['password_hash']);
        
        return [
            'success' => true,
            'message' => 'Login successful / 登录成功',
            'token' => $token,
            'user' => [
                'id' => $user['user_id'],
                'firstName' => $user['first_name'],
                'lastName' => $user['last_name'],
                'email' => $user['email'],
                'userType' => $user['user_type'],
                'preferredLanguage' => $user['preferred_language']
            ]
        ];
        
    } catch (PDOException $e) {
        error_log("Login error: " . $e->getMessage());
        return [
            'success' => false,
            'message' => 'Database error / 数据库错误'
        ];
    }
}

// 生成访问令牌
function generateAccessToken($userId) {
    $header = json_encode(['typ' => 'JWT', 'alg' => 'HS256']);
    $payload = json_encode([
        'user_id' => $userId,
        'iat' => time(),
        'exp' => time() + (24 * 60 * 60) // 24小时过期
    ]);
    
    $headerEncoded = base64url_encode($header);
    $payloadEncoded = base64url_encode($payload);
    
    $signature = hash_hmac('sha256', $headerEncoded . "." . $payloadEncoded, 'qacmf_secret_key', true);
    $signatureEncoded = base64url_encode($signature);
    
    return $headerEncoded . "." . $payloadEncoded . "." . $signatureEncoded;
}

// Base64 URL编码
function base64url_encode($data) {
    return rtrim(strtr(base64_encode($data), '+/', '-_'), '=');
}

// 验证输入数据
function validateLoginData($data) {
    $errors = [];
    
    if (empty($data['email'])) {
        $errors[] = "Email is required";
    } elseif (!filter_var($data['email'], FILTER_VALIDATE_EMAIL)) {
        $errors[] = "Invalid email format";
    }
    
    if (empty($data['password'])) {
        $errors[] = "Password is required";
    }
    
    return $errors;
}

// 记录登录尝试
function logLoginAttempt($pdo, $email, $success, $ip) {
    try {
        $stmt = $pdo->prepare("
            INSERT INTO login_attempts (email, success, ip_address, attempt_time) 
            VALUES (?, ?, ?, NOW())
        ");
        $stmt->execute([$email, $success ? 1 : 0, $ip]);
    } catch (PDOException $e) {
        // 如果表不存在，创建它
        createLoginAttemptsTable($pdo);
    }
}

// 创建登录尝试表
function createLoginAttemptsTable($pdo) {
    $sql = "CREATE TABLE IF NOT EXISTS login_attempts (
        id INT AUTO_INCREMENT PRIMARY KEY,
        email VARCHAR(255) NOT NULL,
        success BOOLEAN NOT NULL,
        ip_address VARCHAR(45),
        attempt_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        INDEX idx_email_time (email, attempt_time)
    )";
    
    try {
        $pdo->exec($sql);
    } catch (PDOException $e) {
        error_log("Failed to create login_attempts table: " . $e->getMessage());
    }
}

// 检查登录频率限制
function checkRateLimit($pdo, $email, $ip) {
    try {
        // 检查过去15分钟内的失败尝试次数
        $stmt = $pdo->prepare("
            SELECT COUNT(*) as attempts 
            FROM login_attempts 
            WHERE (email = ? OR ip_address = ?) 
            AND success = 0 
            AND attempt_time > DATE_SUB(NOW(), INTERVAL 15 MINUTE)
        ");
        $stmt->execute([$email, $ip]);
        $result = $stmt->fetch();
        
        return $result['attempts'] < 5; // 最多5次失败尝试
    } catch (PDOException $e) {
        return true; // 如果查询失败，允许登录
    }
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
    $loginData = json_decode($input, true);
    
    if (!$loginData) {
        http_response_code(400);
        return ['error' => 'Invalid JSON data'];
    }
    
    // 验证数据
    $errors = validateLoginData($loginData);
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
    
    $email = $loginData['email'];
    $password = $loginData['password'];
    $ip = $_SERVER['REMOTE_ADDR'];
    
    // 检查频率限制
    if (!checkRateLimit($pdo, $email, $ip)) {
        http_response_code(429);
        return [
            'success' => false,
            'message' => 'Too many failed attempts. Please try again later / 尝试次数过多，请稍后再试'
        ];
    }
    
    // 验证用户
    $result = authenticateUser($pdo, $email, $password);
    
    // 记录登录尝试
    logLoginAttempt($pdo, $email, $result['success'], $ip);
    
    return $result;
}

// 主执行逻辑
try {
    $response = handleRequest();
    echo json_encode($response, JSON_UNESCAPED_UNICODE);
} catch (Exception $e) {
    error_log("Login API Error: " . $e->getMessage());
    http_response_code(500);
    echo json_encode([
        'success' => false,
        'message' => 'Internal server error / 服务器内部错误'
    ], JSON_UNESCAPED_UNICODE);
}
?> 