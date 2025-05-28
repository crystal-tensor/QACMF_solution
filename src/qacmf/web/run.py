#!/usr/bin/env python3
"""
QACMF Web应用启动脚本
"""

import os
import sys
from pathlib import Path

# 添加项目路径到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from qacmf.web.app import create_app, db
from qacmf.web.models import User
from flask_migrate import init, migrate, upgrade

def init_db(app):
    """初始化数据库"""
    with app.app_context():
        # 创建所有表
        db.create_all()
        
        # 创建默认超级管理员账户
        if not User.query.filter_by(username='crystal-tenso').first():
            superadmin = User(
                username='crystal-tenso',
                email='admin@qacmf.org',
                role='superadmin'
            )
            superadmin.set_password('admin123')  # 请在生产环境中修改密码
            db.session.add(superadmin)
            
            # 创建测试用户
            # 开发者账户
            dev_user = User(
                username='developer1',
                email='dev1@qacmf.org',
                role='developer'
            )
            dev_user.set_password('dev123')
            db.session.add(dev_user)
            
            # 普通用户账户
            normal_user = User(
                username='user1',
                email='user1@qacmf.org',
                role='user'
            )
            normal_user.set_password('user123')
            db.session.add(normal_user)
            
            # 管理员账户
            admin_user = User(
                username='admin1',
                email='admin1@qacmf.org',
                role='admin'
            )
            admin_user.set_password('admin123')
            db.session.add(admin_user)
            
            db.session.commit()
            print("默认用户已创建:")
            print("  超级管理员: crystal-tenso / admin123")
            print("  开发者: developer1 / dev123")
            print("  普通用户: user1 / user123")
            print("  管理员: admin1 / admin123")

def main():
    """主函数"""
    # 创建应用
    app = create_app('development')
    
    # 初始化数据库
    init_db(app)
    
    # 设置Flask-Login
    from flask_login import LoginManager
    from qacmf.web.models import User
    
    login_manager = LoginManager()
    login_manager.init_app(app)
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # 运行应用
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV', 'development') == 'development'
    
    print(f"\n{'='*50}")
    print(f"QACMF Web Interface v2.0.0")
    print(f"{'='*50}")
    print(f"访问地址: http://localhost:{port}")
    print(f"调试模式: {'开启' if debug else '关闭'}")
    print(f"{'='*50}\n")
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )

if __name__ == '__main__':
    main() 