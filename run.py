#!/usr/bin/env python3
"""
QACMF Web服务启动脚本
用于快速启动Web管理界面和所有相关服务
"""

import os
import sys
import subprocess
import time
import webbrowser
from pathlib import Path

# 添加项目路径到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 设置环境变量
os.environ['FLASK_APP'] = 'src.qacmf.web.app'
os.environ['FLASK_ENV'] = 'development'
os.environ['PYTHONPATH'] = str(project_root)

def check_dependencies():
    """检查必要的依赖是否已安装"""
    print("🔍 检查依赖...")
    required_packages = [
        'flask',
        'flask-sqlalchemy',
        'flask-login',
        'flask-babel',
        'flask-migrate',
        'flask-cors'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ 缺少以下依赖包: {', '.join(missing_packages)}")
        print("📦 正在安装依赖...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
        print("✅ 依赖安装完成")
    else:
        print("✅ 所有依赖已安装")

def create_directories():
    """创建必要的目录结构"""
    directories = [
        'uploads/security_audits',
        'backups',
        'logs',
        'instance'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    
    print("✅ 目录结构已创建")

def init_database():
    """初始化数据库"""
    print("🗄️  初始化数据库...")
    
    # 导入必要的模块
    from src.qacmf.web.app import create_app, db
    from src.qacmf.web.models import User, SystemConfig
    
    app = create_app('development')
    
    with app.app_context():
        # 创建所有表
        db.create_all()
        
        # 检查是否已有超级管理员
        if not User.query.filter_by(username='crystal-tenso').first():
            print("👤 创建默认用户...")
            
            # 创建超级管理员
            superadmin = User(
                username='crystal-tenso',
                email='admin@qacmf.org',
                role='superadmin',
                language='zh'
            )
            superadmin.set_password('admin123')
            db.session.add(superadmin)
            
            # 创建开发者账户
            developer = User(
                username='developer1',
                email='dev1@qacmf.org',
                role='developer',
                language='zh'
            )
            developer.set_password('dev123')
            db.session.add(developer)
            
            # 创建普通用户
            user = User(
                username='user1',
                email='user1@qacmf.org',
                role='user',
                language='zh'
            )
            user.set_password('user123')
            db.session.add(user)
            
            # 创建管理员
            admin = User(
                username='admin1',
                email='admin1@qacmf.org',
                role='admin',
                language='zh'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            
            db.session.commit()
            
            print("✅ 默认用户已创建")
            print("\n📋 默认账户信息：")
            print("  🔐 超级管理员: crystal-tenso / admin123")
            print("  💻 开发者: developer1 / dev123")
            print("  👤 普通用户: user1 / user123")
            print("  👮 管理员: admin1 / admin123")
        
        # 设置默认系统配置
        if not SystemConfig.query.filter_by(key='system_name').first():
            SystemConfig.set('system_name', 'QACMF抗量子密码迁移框架', '系统名称')
            SystemConfig.set('maintenance_mode', 'false', '维护模式')
            SystemConfig.set('api_rate_limit', '100', 'API速率限制（每分钟）')
            SystemConfig.set('session_timeout', '3600', '会话超时时间（秒）')
            db.session.commit()
            print("✅ 系统配置已初始化")

def start_web_server():
    """启动Web服务器"""
    print("\n🚀 启动QACMF Web服务...")
    
    # 导入并运行Flask应用
    from src.qacmf.web.app import create_app
    from flask_login import LoginManager
    from src.qacmf.web.models import User
    
    app = create_app('development')
    
    # 配置Flask-Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = '请先登录'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # 获取端口 - 改为5001避免与macOS AirPlay冲突
    port = int(os.environ.get('PORT', 5001))
    
    print(f"\n{'='*60}")
    print(f"🌟 QACMF Web管理界面 v2.0.0")
    print(f"{'='*60}")
    print(f"🌐 访问地址: http://localhost:{port}")
    print(f"🔧 调试模式: 开启")
    print(f"📚 API文档: http://localhost:{port}/api/v1/docs")
    print(f"{'='*60}")
    print(f"\n💡 提示：")
    print(f"  - 按 Ctrl+C 停止服务器")
    print(f"  - 支持12种语言切换")
    print(f"  - 超级管理员功能仅中文显示")
    print(f"{'='*60}\n")
    
    # 延迟打开浏览器
    def open_browser():
        time.sleep(2)
        webbrowser.open(f'http://localhost:{port}')
    
    # 在新线程中打开浏览器
    import threading
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # 启动Flask应用
    try:
        app.run(
            host='0.0.0.0',
            port=port,
            debug=True,
            use_reloader=True
        )
    except KeyboardInterrupt:
        print("\n\n👋 服务器已停止")
        sys.exit(0)

def main():
    """主函数"""
    print("🎯 QACMF Web服务启动器")
    print("="*60)
    
    try:
        # 1. 检查依赖
        check_dependencies()
        
        # 2. 创建目录
        create_directories()
        
        # 3. 初始化数据库
        init_database()
        
        # 4. 启动Web服务器
        start_web_server()
        
    except Exception as e:
        print(f"\n❌ 启动失败: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main() 