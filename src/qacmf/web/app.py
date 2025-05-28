"""
QACMF Web Application
主应用程序文件，提供统一的Web界面
"""

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_babel import Babel, gettext, ngettext, lazy_gettext
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from flask_wtf.csrf import CSRFProtect
import os
from datetime import datetime
import logging

# 初始化扩展
db = SQLAlchemy()
babel = Babel()
login_manager = LoginManager()
migrate = Migrate()
csrf = CSRFProtect()

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_app(config_name='development'):
    """创建Flask应用实例"""
    app = Flask(__name__, 
                template_folder='templates',
                static_folder='static')
    
    # 配置
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'qacmf-secret-key-2024')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///qacmf.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # CSRF配置
    app.config['WTF_CSRF_ENABLED'] = True
    app.config['WTF_CSRF_TIME_LIMIT'] = None
    
    # Babel配置 - 支持多语言
    app.config['BABEL_DEFAULT_LOCALE'] = 'zh'
    app.config['BABEL_TRANSLATION_DIRECTORIES'] = 'translations'
    app.config['LANGUAGES'] = {
        'en': 'English',
        'zh': '中文',
        'ja': '日本語',
        'ko': '한국어',
        'fr': 'Français',
        'de': 'Deutsch',
        'es': 'Español',
        'ru': 'Русский',
        'ar': 'العربية',
        'pt': 'Português',
        'it': 'Italiano',
        'hi': 'हिन्दी'
    }
    
    # 初始化扩展
    db.init_app(app)
    babel.init_app(app, locale_selector=get_locale)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    
    # 登录配置
    login_manager.login_view = 'auth.login'
    login_manager.login_message = lazy_gettext('请先登录')
    
    # 注册蓝图
    from .routes import auth, developer, user, admin, api
    app.register_blueprint(auth.bp)
    app.register_blueprint(developer.bp)
    app.register_blueprint(user.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(api.bp)
    
    # 豁免API路由的CSRF保护
    csrf.exempt(api.bp)
    
    # 主页路由
    @app.route('/')
    def index():
        if current_user.is_authenticated:
            # 根据用户角色重定向到相应的仪表板
            if current_user.role in ['superadmin', 'admin']:
                return redirect(url_for('admin.dashboard'))
            elif current_user.role == 'developer':
                return redirect(url_for('developer.dashboard'))
            elif current_user.role == 'user':
                return redirect(url_for('user.dashboard'))
            else:
                return redirect(url_for('auth.login'))
        return redirect(url_for('auth.login'))
    
    # 语言切换路由
    @app.route('/set_language/<language>')
    def set_language(language=None):
        session['language'] = language
        if current_user.is_authenticated:
            current_user.language = language
            db.session.commit()
        return redirect(request.referrer or url_for('index'))
    
    # 错误处理
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('errors/500.html'), 500
    
    # 上下文处理器
    @app.context_processor
    def inject_conf_vars():
        return {
            'LANGUAGES': app.config['LANGUAGES'],
            'CURRENT_LANGUAGE': get_locale(),
            'VERSION': '2.0.0'
        }
    
    return app

def get_locale():
    """获取当前语言设置"""
    # 如果用户已登录，使用用户的语言偏好
    if current_user.is_authenticated and hasattr(current_user, 'language'):
        return current_user.language
    # 否则使用session中的语言或浏览器偏好
    return session.get('language', request.accept_languages.best_match(['zh', 'en', 'ja', 'ko', 'fr', 'de', 'es', 'ru', 'ar', 'pt', 'it', 'hi'])) 