# 🌐 QACMF 主页面部署指南

## 📋 项目概述

这是为上海量粒波信息科技有限公司设计的QACMF（抗量子密码迁移框架）专业主页面，参考了Thales和NetRust的设计风格，具有现代化的UI和完整的多语言支持。

## ✨ 主要特性

### 🎨 设计特色
- **现代化UI设计**：参考Thales CPL和NetRust的专业风格
- **响应式布局**：完美适配桌面、平板和移动设备
- **渐变色彩方案**：专业的蓝色渐变主题
- **动画效果**：AOS滚动动画和交互效果

### 🌍 多语言支持
- **12种语言**：英语、中文、日语、法语、德语、西班牙语、俄语、韩语、阿拉伯语、葡萄牙语、意大利语、繁体中文
- **智能语言检测**：基于IP地理位置、浏览器语言、用户选择的多级检测
- **国家/地区映射**：选择国家自动匹配对应语言
- **实时切换**：无刷新页面语言切换

### 🔐 用户注册系统
- **完整注册流程**：表单验证、邮箱验证、密码加密
- **数据库集成**：连接到您的MySQL数据库
- **邮件通知**：自动发送欢迎和验证邮件
- **用户类型管理**：支持用户、开发者、管理员角色

### 🛡️ 产品展示
- **用户门户**：算法迁移工具、部署管理、安全监控
- **开发者平台**：算法开发套件、测试验证、API文档
- **管理控制台**：系统管理、用户管理、安全分析

## 📁 文件结构

```
QACMF_Homepage/
├── index.html              # 主页面（必须命名为index.html）
├── login.html              # 登录页面
├── js/
│   ├── i18n.js             # 国际化系统
│   └── main.js             # 主要JavaScript功能
├── api/
│   └── register.php        # 用户注册API
└── README_HOMEPAGE.md      # 本说明文档
```

## 🚀 部署步骤

### 1. 服务器要求
- **Web服务器**：Apache/Nginx
- **PHP版本**：7.4+
- **数据库**：MySQL 5.7+
- **域名**：wavefunction.top

### 2. 文件上传
将所有文件上传到您的服务器根目录：
```bash
# 确保index.html在根目录
/var/www/html/index.html
/var/www/html/login.html
/var/www/html/js/
/var/www/html/api/
```

### 3. 数据库配置
数据库连接已配置为您提供的信息：
```php
$db_config = [
    'host' => '8.219.57.204',
    'database' => 'gdm643972455_db',
    'username' => 'gdm643972455',
    'password' => '6012.QuPunkmysql,;[='
];
```

### 4. 权限设置
```bash
# 设置文件权限
chmod 644 *.html
chmod 644 js/*.js
chmod 755 api/
chmod 644 api/*.php
```

### 5. 邮件配置
确保服务器支持PHP mail()函数，或配置SMTP：
```php
// 在register.php中可以配置SMTP
// 使用PHPMailer或其他邮件库
```

## 🔧 配置说明

### 多语言配置
在`js/i18n.js`中可以：
- 添加新语言翻译
- 修改国家/语言映射
- 自定义语言检测逻辑

### API端点配置
在`js/main.js`中修改API基础URL：
```javascript
this.apiBaseUrl = 'https://wavefunction.top/api';
```

### 数据库表结构
系统会自动创建`qacmf_users`表：
```sql
CREATE TABLE qacmf_users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(100) UNIQUE NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    company VARCHAR(255) NOT NULL,
    user_type ENUM('user', 'developer', 'admin', 'superadmin'),
    country VARCHAR(10) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    preferred_language VARCHAR(10) DEFAULT 'en',
    status ENUM('pending', 'active', 'suspended'),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    -- 更多字段...
);
```

## 🌐 访问地址

部署完成后，可通过以下地址访问：
- **主页面**：https://wavefunction.top/
- **登录页面**：https://wavefunction.top/login.html
- **注册API**：https://wavefunction.top/api/register.php

## 🎯 功能测试

### 1. 多语言测试
- 点击右上角语言选择器
- 选择不同语言验证翻译
- 测试国家选择自动语言切换

### 2. 注册功能测试
- 填写注册表单
- 验证表单验证逻辑
- 检查数据库记录
- 确认邮件发送

### 3. 响应式测试
- 在不同设备上测试
- 验证移动端适配
- 检查触摸交互

## 🔗 集成现有系统

### 与QACMF Web界面集成
主页面的产品链接指向现有的Web界面：
```html
<a href="/user" class="btn btn-primary">Access Portal</a>
<a href="/developer" class="btn btn-primary">Access Platform</a>
<a href="/admin" class="btn btn-primary">Access Console</a>
```

### 用户数据同步
注册的用户数据可以与现有的QACMF用户系统同步：
```php
// 在register.php中添加同步逻辑
function syncWithQACMFSystem($userData) {
    // 同步到现有用户表
}
```

## 📧 邮件模板

系统包含专业的HTML邮件模板：
- **欢迎邮件**：双语（中英文）
- **账户验证**：包含验证链接
- **公司品牌**：上海量粒波信息科技有限公司

## 🛠️ 自定义选项

### 修改公司信息
在HTML文件中搜索并替换：
```html
<!-- 公司名称 -->
<h5 data-i18n="footer.company">上海量粒波信息科技有限公司</h5>

<!-- 联系邮箱 -->
<li><i class="fas fa-envelope me-2"></i>wavefunction61@gmail.com</li>

<!-- 网站域名 -->
<li><i class="fas fa-globe me-2"></i>wavefunction.top</li>
```

### 修改颜色主题
在CSS中修改CSS变量：
```css
:root {
    --primary-color: #1e40af;      /* 主色调 */
    --secondary-color: #3b82f6;    /* 次要色调 */
    --accent-color: #06b6d4;       /* 强调色 */
}
```

### 添加新功能
可以在`js/main.js`中添加新的功能模块：
```javascript
// 添加新的事件处理器
setupNewFeature() {
    // 新功能逻辑
}
```

## 📊 性能优化

### 已实现的优化
- **CDN资源**：Bootstrap、Font Awesome、Google Fonts
- **图片优化**：使用SVG图标和emoji
- **代码压缩**：生产环境可进一步压缩
- **缓存策略**：静态资源缓存

### 进一步优化建议
```html
<!-- 添加缓存头 -->
<meta http-equiv="Cache-Control" content="max-age=31536000">

<!-- 预加载关键资源 -->
<link rel="preload" href="js/i18n.js" as="script">
```

## 🔒 安全考虑

### 已实现的安全措施
- **密码加密**：使用PHP password_hash()
- **SQL注入防护**：PDO预处理语句
- **XSS防护**：输入验证和转义
- **CSRF防护**：可添加CSRF令牌

### 安全建议
```php
// 添加速率限制
function checkRateLimit($ip) {
    // 实现IP访问频率限制
}

// 添加验证码
function verifyCaptcha($token) {
    // 集成reCAPTCHA
}
```

## 📞 技术支持

如有问题，请联系：
- **邮箱**：wavefunction61@gmail.com
- **网站**：wavefunction.top

## 📝 更新日志

### v1.0.0 (2024-05-28)
- ✅ 完整的主页面设计
- ✅ 12种语言支持
- ✅ 用户注册系统
- ✅ 数据库集成
- ✅ 邮件通知功能
- ✅ 响应式设计
- ✅ 现代化UI/UX

---

**© 2024 上海量粒波信息科技有限公司 | Shanghai WaveFunction Information Technology Co., Ltd.** 