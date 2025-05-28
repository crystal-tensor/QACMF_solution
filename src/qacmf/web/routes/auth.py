"""
认证路由模块
处理用户登录、注册、登出等认证相关功能
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from flask_babel import gettext
from ..models import User, AuditLog
from ..app import db

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    """用户登录"""
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        remember = request.form.get('remember', False)
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            if not user.is_active:
                flash(gettext('账户已被禁用'), 'error')
                return render_template('auth/login.html')
            
            login_user(user, remember=remember)
            user.last_login = db.func.current_timestamp()
            db.session.commit()
            
            # 记录审计日志
            AuditLog.log(
                user_id=user.id,
                action='login',
                details={'username': username},
                request=request
            )
            
            next_page = request.args.get('next')
            if not next_page or not next_page.startswith('/'):
                next_page = url_for('index')
            
            return redirect(next_page)
        else:
            flash(gettext('用户名或密码错误'), 'error')
    
    return render_template('auth/login.html')

@bp.route('/logout')
@login_required
def logout():
    """用户登出"""
    # 记录审计日志
    AuditLog.log(
        user_id=current_user.id,
        action='logout',
        request=request
    )
    
    logout_user()
    flash(gettext('您已成功登出'), 'success')
    return redirect(url_for('auth.login'))

@bp.route('/register', methods=['GET', 'POST'])
def register():
    """用户注册（仅限管理员创建）"""
    if not current_user.is_authenticated or not current_user.can_manage_users():
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role', 'user')
        
        # 验证用户名是否已存在
        if User.query.filter_by(username=username).first():
            flash(gettext('用户名已存在'), 'error')
            return render_template('auth/register.html')
        
        # 验证邮箱是否已存在
        if User.query.filter_by(email=email).first():
            flash(gettext('邮箱已被使用'), 'error')
            return render_template('auth/register.html')
        
        # 创建新用户
        user = User(
            username=username,
            email=email,
            role=role
        )
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        # 记录审计日志
        AuditLog.log(
            user_id=current_user.id,
            action='create_user',
            resource_type='user',
            resource_id=user.id,
            details={
                'username': username,
                'email': email,
                'role': role
            },
            request=request
        )
        
        flash(gettext('用户创建成功'), 'success')
        return redirect(url_for('admin.users'))
    
    return render_template('auth/register.html')

@bp.route('/profile')
@login_required
def profile():
    """用户个人资料"""
    return render_template('auth/profile.html', user=current_user)

@bp.route('/change-password', methods=['POST'])
@login_required
def change_password():
    """修改密码"""
    old_password = request.form.get('old_password')
    new_password = request.form.get('new_password')
    
    if not current_user.check_password(old_password):
        flash(gettext('原密码错误'), 'error')
        return redirect(url_for('auth.profile'))
    
    current_user.set_password(new_password)
    db.session.commit()
    
    # 记录审计日志
    AuditLog.log(
        user_id=current_user.id,
        action='change_password',
        request=request
    )
    
    flash(gettext('密码修改成功'), 'success')
    return redirect(url_for('auth.profile')) 