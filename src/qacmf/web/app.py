"""
QACMF Web应用主模块
提供多角色用户界面和API服务
"""

import os
from flask import Flask, redirect, url_for, request, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, current_user
from flask_babel import Babel, get_locale
from flask_migrate import Migrate
from flask_cors import CORS
from flask_wtf.csrf import CSRFProtect

# 初始化扩展
db = SQLAlchemy()
login_manager = LoginManager()
babel = Babel()
migrate = Migrate()
csrf = CSRFProtect()

def create_app(config_name='development'):
    """应用工厂函数"""
    app = Flask(__name__)
    
    # 配置
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or 'qacmf-dev-secret-key-2024'
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL') or 'sqlite:///qacmf.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Babel配置 
    app.config['LANGUAGES'] = {
        'en': 'English',
        'zh': '中文 (简体)', 
        'zh_TW': '中文 (繁體)',
        'ja': '日本語',
        'ko': '한국어',
        'fr': 'Français',
        'de': 'Deutsch',
        'es': 'Español',
        'ru': 'Русский',
        'ar': 'العربية',
        'pt': 'Português',
        'it': 'Italiano'
    }
    app.config['BABEL_DEFAULT_LOCALE'] = 'zh'
    app.config['BABEL_DEFAULT_TIMEZONE'] = 'UTC'
    
    # 初始化扩展
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    
    # 初始化Babel并设置locale selector
    babel.init_app(app)
    
    # CORS配置
    CORS(app, resources={
        r"/api/*": {"origins": "*"},
        r"/admin/system/*": {"origins": "*"}
    })
    
    # 登录管理配置
    login_manager.login_view = 'auth.login'
    login_manager.login_message = '请先登录以访问该页面'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        from .models import User
        return User.query.get(int(user_id))
    
    # Babel语言选择函数 - 使用正确的方式注册
    def get_locale():
        # 1. 检查URL参数
        requested_language = request.args.get('lang')
        if requested_language in app.config['LANGUAGES']:
            session['language'] = requested_language
            return requested_language
        
        # 2. 检查session中的语言设置
        if 'language' in session:
            language = session['language']
            if language in app.config['LANGUAGES']:
                return language
        
        # 3. 检查用户偏好设置
        if current_user.is_authenticated and hasattr(current_user, 'preferred_language'):
            if current_user.preferred_language in app.config['LANGUAGES']:
                return current_user.preferred_language
        
        # 4. 检查浏览器语言偏好
        browser_language = request.accept_languages.best_match(app.config['LANGUAGES'].keys())
        if browser_language:
            return browser_language
        
        # 5. 返回默认语言
        return app.config['BABEL_DEFAULT_LOCALE']
    
    # 注册locale selector
    babel.init_app(app, locale_selector=get_locale)
    
    # 注册蓝图
    from .routes import auth, user, developer, admin, api
    
    app.register_blueprint(auth.bp)
    app.register_blueprint(user.bp)
    app.register_blueprint(developer.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(api.bp)
    
    # 主页路由
    @app.route('/')
    def index():
        if current_user.is_authenticated:
            # 根据用户角色重定向到相应的仪表板
            if current_user.is_superadmin():
                return redirect(url_for('admin.system'))
            elif current_user.role == 'admin':
                return redirect(url_for('admin.dashboard'))
            elif current_user.role == 'developer':
                return redirect(url_for('developer.dashboard'))
            elif current_user.role == 'user':
                return redirect(url_for('user.dashboard'))
        
        return redirect(url_for('auth.login'))
    
    # 语言切换路由
    @app.route('/set-language/<language>')
    def set_language(language=None):
        if language in app.config['LANGUAGES']:
            session['language'] = language
            # 如果用户已登录，更新用户偏好
            if current_user.is_authenticated:
                current_user.preferred_language = language
                db.session.commit()
        
        # 重定向回原页面
        return redirect(request.referrer or url_for('index'))
    
    # 错误处理
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('errors/500.html'), 500
    
    # 全局模板变量
    @app.context_processor
    def inject_conf_vars():
        return {
            'LANGUAGES': app.config['LANGUAGES'],
            'CURRENT_LANGUAGE': get_locale()
        }
    
    return app 