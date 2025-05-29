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

// 验证邮箱令牌
function verifyEmailToken($pdo, $token) {
    try {
        // 查找用户
        $stmt = $pdo->prepare("
            SELECT user_id, email, first_name, last_name, status, email_verified
            FROM qacmf_users 
            WHERE verification_token = ? AND status = 'pending'
        ");
        $stmt->execute([$token]);
        $user = $stmt->fetch();
        
        if (!$user) {
            return [
                'success' => false,
                'message' => 'Invalid or expired verification token / 验证令牌无效或已过期'
            ];
        }
        
        // 更新用户状态
        $updateStmt = $pdo->prepare("
            UPDATE qacmf_users 
            SET status = 'active', 
                email_verified = 1, 
                verification_token = NULL,
                updated_at = NOW()
            WHERE user_id = ?
        ");
        
        $result = $updateStmt->execute([$user['user_id']]);
        
        if ($result) {
            // 发送欢迎邮件
            sendWelcomeEmail($user);
            
            return [
                'success' => true,
                'message' => 'Email verified successfully / 邮箱验证成功',
                'user' => [
                    'id' => $user['user_id'],
                    'email' => $user['email'],
                    'firstName' => $user['first_name'],
                    'lastName' => $user['last_name']
                ]
            ];
        } else {
            return [
                'success' => false,
                'message' => 'Failed to update user status / 更新用户状态失败'
            ];
        }
        
    } catch (PDOException $e) {
        error_log("Email verification error: " . $e->getMessage());
        return [
            'success' => false,
            'message' => 'Database error / 数据库错误'
        ];
    }
}

// 发送欢迎邮件
function sendWelcomeEmail($user) {
    $to = $user['email'];
    $subject = 'Welcome to QACMF - Account Activated / 欢迎使用QACMF - 账户已激活';
    
    $message = "
    <html>
    <head>
        <title>Welcome to QACMF</title>
        <style>
            body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
            .container { max-width: 600px; margin: 0 auto; padding: 20px; }
            .header { background: linear-gradient(135deg, #10b981 0%, #059669 100%); color: white; padding: 30px; text-align: center; }
            .content { padding: 30px; background: #f8fafc; }
            .button { display: inline-block; background: #1e40af; color: white; padding: 15px 30px; text-decoration: none; border-radius: 5px; margin: 20px 0; }
            .footer { padding: 20px; text-align: center; color: #666; font-size: 14px; }
            .feature-list { background: white; padding: 20px; border-radius: 8px; margin: 20px 0; }
            .feature-item { padding: 10px 0; border-bottom: 1px solid #e5e7eb; }
            .feature-item:last-child { border-bottom: none; }
        </style>
    </head>
    <body>
        <div class='container'>
            <div class='header'>
                <h1>🎉 Welcome to QACMF!</h1>
                <p>Your account has been successfully activated</p>
            </div>
            <div class='content'>
                <h2>Hello {$user['first_name']} {$user['last_name']},</h2>
                <p>Congratulations! Your QACMF account has been successfully verified and activated. You can now access all the features of our quantum-safe cryptographic migration platform.</p>
                
                <div style='text-align: center;'>
                    <a href='https://wavefunction.top/login.html' class='button'>Login to Your Account</a>
                </div>
                
                <div class='feature-list'>
                    <h3>🛡️ What you can do now:</h3>
                    <div class='feature-item'>
                        <strong>🔐 Access Quantum-Safe Algorithms</strong><br>
                        Explore our comprehensive library of NIST-approved post-quantum cryptographic algorithms
                    </div>
                    <div class='feature-item'>
                        <strong>🚀 Deploy Migration Tools</strong><br>
                        Use our advanced migration tools to seamlessly transition your systems
                    </div>
                    <div class='feature-item'>
                        <strong>📊 Monitor Security Status</strong><br>
                        Real-time monitoring and analytics for your cryptographic infrastructure
                    </div>
                    <div class='feature-item'>
                        <strong>🔧 Developer Resources</strong><br>
                        Access APIs, SDKs, and comprehensive documentation
                    </div>
                    <div class='feature-item'>
                        <strong>📞 24/7 Support</strong><br>
                        Get help from our expert team whenever you need it
                    </div>
                </div>
                
                <hr style='margin: 30px 0;'>
                
                <h3>您好 {$user['first_name']} {$user['last_name']},</h3>
                <p>恭喜！您的QACMF账户已成功验证并激活。现在您可以访问我们抗量子密码迁移平台的所有功能。</p>
                
                <div class='feature-list'>
                    <h3>🛡️ 您现在可以：</h3>
                    <div class='feature-item'>
                        <strong>🔐 访问抗量子算法</strong><br>
                        探索我们全面的NIST认证后量子密码算法库
                    </div>
                    <div class='feature-item'>
                        <strong>🚀 部署迁移工具</strong><br>
                        使用我们先进的迁移工具无缝转换您的系统
                    </div>
                    <div class='feature-item'>
                        <strong>📊 监控安全状态</strong><br>
                        实时监控和分析您的密码基础设施
                    </div>
                    <div class='feature-item'>
                        <strong>🔧 开发者资源</strong><br>
                        访问API、SDK和全面的文档
                    </div>
                    <div class='feature-item'>
                        <strong>📞 24/7支持</strong><br>
                        随时从我们的专家团队获得帮助
                    </div>
                </div>
                
                <p><strong>Next Steps / 下一步:</strong></p>
                <ol>
                    <li>Login to your account / 登录您的账户</li>
                    <li>Complete your profile setup / 完善您的个人资料</li>
                    <li>Explore our platform features / 探索我们的平台功能</li>
                    <li>Start your quantum-safe journey / 开始您的抗量子安全之旅</li>
                </ol>
            </div>
            <div class='footer'>
                <p>© 2024 上海量粒波信息科技有限公司 | Shanghai WaveFunction Information Technology Co., Ltd.</p>
                <p>Email: wavefunction61@gmail.com | Website: wavefunction.top</p>
                <p>If you have any questions, please don't hesitate to contact us.</p>
                <p>如有任何问题，请随时联系我们。</p>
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
        error_log("Failed to send welcome email to: " . $to);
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
    $data = json_decode($input, true);
    
    if (!$data || empty($data['token'])) {
        http_response_code(400);
        return [
            'success' => false,
            'message' => 'Verification token is required / 需要验证令牌'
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
    
    // 验证令牌
    return verifyEmailToken($pdo, $data['token']);
}

// 主执行逻辑
try {
    $response = handleRequest();
    echo json_encode($response, JSON_UNESCAPED_UNICODE);
} catch (Exception $e) {
    error_log("Verification API Error: " . $e->getMessage());
    http_response_code(500);
    echo json_encode([
        'success' => false,
        'message' => 'Internal server error / 服务器内部错误'
    ], JSON_UNESCAPED_UNICODE);
}
?> 