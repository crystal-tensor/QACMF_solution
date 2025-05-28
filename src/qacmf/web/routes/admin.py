"""
管理员门户路由模块
处理用户管理、算法审批、系统维护等管理功能
超级管理员(crystal-tenso)专属功能仅中文显示
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify, send_file
from flask_login import login_required, current_user
from flask_babel import gettext
from datetime import datetime, timedelta
import os
import subprocess
from ..models import User, AlgorithmSubmission, SystemConfig, AuditLog, Deployment
from ..app import db
from ...core import system_manager

bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    """管理员权限装饰器"""
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role not in ['admin', 'superadmin']:
            flash(gettext('权限不足'), 'error')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

def superadmin_required(f):
    """超级管理员权限装饰器"""
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_superadmin():
            flash('权限不足', 'error')  # 超级管理员功能仅中文
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    """管理员仪表板"""
    # 系统统计
    total_users = User.query.count()
    active_users = User.query.filter_by(is_active=True).count()
    total_algorithms = AlgorithmSubmission.query.count()
    pending_algorithms = AlgorithmSubmission.query.filter_by(status='pending').count()
    total_deployments = Deployment.query.count()
    
    # 最近7天的活动统计
    week_ago = datetime.utcnow() - timedelta(days=7)
    recent_logins = User.query.filter(User.last_login > week_ago).count()
    recent_submissions = AlgorithmSubmission.query.filter(
        AlgorithmSubmission.submitted_at > week_ago
    ).count()
    
    # 系统健康状态
    try:
        system_status = system_manager.get_system_status()
    except:
        system_status = {
            'cpu_usage': 0,
            'memory_usage': 0,
            'disk_usage': 0,
            'status': 'unknown'
        }
    
    # 待处理事项
    pending_items = []
    if pending_algorithms > 0:
        pending_items.append({
            'type': 'algorithm',
            'count': pending_algorithms,
            'message': gettext('%(count)d 个算法待审核', count=pending_algorithms),
            'url': url_for('admin.approvals')
        })
    
    # 最近的审计日志
    recent_logs = AuditLog.query.order_by(
        AuditLog.created_at.desc()
    ).limit(10).all()
    
    return render_template('admin/dashboard.html',
                         total_users=total_users,
                         active_users=active_users,
                         total_algorithms=total_algorithms,
                         pending_algorithms=pending_algorithms,
                         total_deployments=total_deployments,
                         recent_logins=recent_logins,
                         recent_submissions=recent_submissions,
                         system_status=system_status,
                         pending_items=pending_items,
                         recent_logs=recent_logs,
                         is_superadmin=current_user.is_superadmin())

@bp.route('/users')
@login_required
@admin_required
def users():
    """用户管理"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    role_filter = request.args.get('role', '')
    
    query = User.query
    
    if search:
        query = query.filter(
            db.or_(
                User.username.contains(search),
                User.email.contains(search)
            )
        )
    
    if role_filter:
        query = query.filter_by(role=role_filter)
    
    users = query.order_by(User.created_at.desc()).paginate(page=page, per_page=20)
    
    return render_template('admin/users.html', 
                         users=users,
                         search=search,
                         role_filter=role_filter)

@bp.route('/user/<int:user_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_user(user_id):
    """编辑用户"""
    user = User.query.get_or_404(user_id)
    
    # 防止非超级管理员编辑超级管理员
    if user.is_superadmin() and not current_user.is_superadmin():
        flash(gettext('无法编辑超级管理员账户'), 'error')
        return redirect(url_for('admin.users'))
    
    if request.method == 'POST':
        user.email = request.form.get('email')
        user.role = request.form.get('role')
        user.is_active = request.form.get('is_active') == 'on'
        
        # 防止修改crystal-tenso的角色
        if user.username == 'crystal-tenso':
            user.role = 'superadmin'
        
        if request.form.get('new_password'):
            user.set_password(request.form.get('new_password'))
        
        db.session.commit()
        
        # 记录审计日志
        AuditLog.log(
            user_id=current_user.id,
            action='edit_user',
            resource_type='user',
            resource_id=user_id,
            details={'changes': request.form.to_dict()},
            request=request
        )
        
        flash(gettext('用户信息已更新'), 'success')
        return redirect(url_for('admin.users'))
    
    return render_template('admin/edit_user.html', user=user)

@bp.route('/user/<int:user_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    """删除用户"""
    user = User.query.get_or_404(user_id)
    
    # 防止删除超级管理员
    if user.is_superadmin():
        return jsonify({'error': gettext('无法删除超级管理员账户')}), 403
    
    # 防止删除自己
    if user.id == current_user.id:
        return jsonify({'error': gettext('无法删除自己的账户')}), 403
    
    db.session.delete(user)
    db.session.commit()
    
    # 记录审计日志
    AuditLog.log(
        user_id=current_user.id,
        action='delete_user',
        resource_type='user',
        resource_id=user_id,
        details={'username': user.username},
        request=request
    )
    
    return jsonify({'success': True})

@bp.route('/approvals')
@login_required
@admin_required
def approvals():
    """算法审批队列"""
    page = request.args.get('page', 1, type=int)
    status_filter = request.args.get('status', 'pending')
    
    query = AlgorithmSubmission.query
    
    if status_filter:
        query = query.filter_by(status=status_filter)
    
    submissions = query.order_by(
        AlgorithmSubmission.submitted_at.desc()
    ).paginate(page=page, per_page=10)
    
    return render_template('admin/approvals.html',
                         submissions=submissions,
                         status_filter=status_filter)

@bp.route('/approval/<int:submission_id>/review', methods=['GET', 'POST'])
@login_required
@admin_required
def review_submission(submission_id):
    """审核算法提交"""
    submission = AlgorithmSubmission.query.get_or_404(submission_id)
    
    if request.method == 'POST':
        action = request.form.get('action')
        notes = request.form.get('notes')
        
        if action == 'approve':
            submission.status = 'approved'
            flash(gettext('算法已批准'), 'success')
        elif action == 'reject':
            submission.status = 'rejected'
            flash(gettext('算法已拒绝'), 'warning')
        elif action == 'revision':
            submission.status = 'revision_needed'
            flash(gettext('已要求修改'), 'info')
        
        submission.review_notes = notes
        submission.reviewed_by = current_user.id
        submission.reviewed_at = datetime.utcnow()
        
        db.session.commit()
        
        # 记录审计日志
        AuditLog.log(
            user_id=current_user.id,
            action=f'review_algorithm_{action}',
            resource_type='algorithm',
            resource_id=submission_id,
            details={'notes': notes},
            request=request
        )
        
        return redirect(url_for('admin.approvals'))
    
    return render_template('admin/review_submission.html', submission=submission)

@bp.route('/audit-logs')
@login_required
@admin_required
def audit_logs():
    """审计日志"""
    page = request.args.get('page', 1, type=int)
    user_filter = request.args.get('user')
    action_filter = request.args.get('action')
    date_from = request.args.get('date_from')
    date_to = request.args.get('date_to')
    
    query = AuditLog.query
    
    if user_filter:
        query = query.filter_by(user_id=user_filter)
    
    if action_filter:
        query = query.filter(AuditLog.action.contains(action_filter))
    
    if date_from:
        query = query.filter(AuditLog.created_at >= datetime.fromisoformat(date_from))
    
    if date_to:
        query = query.filter(AuditLog.created_at <= datetime.fromisoformat(date_to))
    
    logs = query.order_by(AuditLog.created_at.desc()).paginate(page=page, per_page=50)
    
    # 获取所有用户用于筛选
    all_users = User.query.all()
    
    return render_template('admin/audit_logs.html',
                         logs=logs,
                         all_users=all_users,
                         user_filter=user_filter,
                         action_filter=action_filter,
                         date_from=date_from,
                         date_to=date_to)

# ===== 超级管理员专属功能（仅中文） =====

@bp.route('/system')
@login_required
@superadmin_required
def system():
    """系统管理（超级管理员专属）"""
    # 获取系统信息
    system_info = system_manager.get_system_info()
    
    # 获取系统状态
    try:
        system_status = system_manager.get_system_status()
    except Exception as e:
        # 如果获取系统状态失败，提供默认值
        system_status = {
            'cpu_usage': 0,
            'memory_usage': 0,
            'disk_usage': 0,
            'uptime': '未知',
            'status': 'unknown'
        }
    
    # 获取系统配置
    configs = SystemConfig.query.all()
    
    # 获取维护模式状态
    maintenance_mode = SystemConfig.get('maintenance_mode', 'false') == 'true'
    
    return render_template('admin/system.html',
                         system_info=system_info,
                         system_status=system_status,
                         configs=configs,
                         maintenance_mode=maintenance_mode)

@bp.route('/system/upgrade', methods=['GET', 'POST'])
@login_required
@superadmin_required
def system_upgrade():
    """系统升级（超级管理员专属）"""
    if request.method == 'POST':
        if 'upgrade_file' in request.files:
            file = request.files['upgrade_file']
            if file and file.filename.endswith('.tar.gz'):
                # 保存升级包
                upgrade_path = os.path.join('upgrades', file.filename)
                os.makedirs('upgrades', exist_ok=True)
                file.save(upgrade_path)
                
                try:
                    # 执行升级
                    result = system_manager.perform_upgrade(upgrade_path)
                    
                    # 记录审计日志
                    AuditLog.log(
                        user_id=current_user.id,
                        action='system_upgrade',
                        details={
                            'filename': file.filename,
                            'result': result
                        },
                        request=request
                    )
                    
                    flash('系统升级成功', 'success')
                    return redirect(url_for('admin.system'))
                except Exception as e:
                    flash(f'升级失败: {str(e)}', 'error')
            else:
                flash('请上传有效的升级包文件(.tar.gz)', 'error')
    
    # 获取可用的升级版本
    available_upgrades = system_manager.check_available_upgrades()
    
    return render_template('admin/system_upgrade.html',
                         available_upgrades=available_upgrades)

@bp.route('/system/maintenance', methods=['POST'])
@login_required
@superadmin_required
def toggle_maintenance():
    """切换维护模式"""
    enabled = request.json.get('enabled', False)
    
    SystemConfig.set('maintenance_mode', 'true' if enabled else 'false',
                    '系统维护模式', current_user.id)
    
    # 记录审计日志
    AuditLog.log(
        user_id=current_user.id,
        action='toggle_maintenance_mode',
        details={'enabled': enabled},
        request=request
    )
    
    return jsonify({
        'success': True,
        'maintenance_mode': enabled,
        'message': f"维护模式已{'启用' if enabled else '禁用'}"
    })

@bp.route('/system/config', methods=['GET', 'POST'])
@login_required
@superadmin_required
def system_config():
    """系统配置"""
    if request.method == 'POST':
        # 更新配置
        for key in request.form:
            if key.startswith('config_'):
                config_key = key.replace('config_', '')
                SystemConfig.set(config_key, request.form[key], 
                               user_id=current_user.id)
        
        # 记录审计日志
        AuditLog.log(
            user_id=current_user.id,
            action='update_system_config',
            details=request.form.to_dict(),
            request=request
        )
        
        flash('系统配置已更新', 'success')
        return redirect(url_for('admin.system_config'))
    
    # 获取所有配置
    configs = {
        'email_server': SystemConfig.get('email_server', ''),
        'email_port': SystemConfig.get('email_port', '587'),
        'email_username': SystemConfig.get('email_username', ''),
        'api_rate_limit': SystemConfig.get('api_rate_limit', '100'),
        'session_timeout': SystemConfig.get('session_timeout', '3600'),
        'max_upload_size': SystemConfig.get('max_upload_size', '10485760'),
        'enable_2fa': SystemConfig.get('enable_2fa', 'false'),
        'backup_retention_days': SystemConfig.get('backup_retention_days', '30')
    }
    
    return render_template('admin/system_config.html', configs=configs)

@bp.route('/system/backup', methods=['POST'])
@login_required
@superadmin_required
def create_backup():
    """创建系统备份"""
    try:
        backup_file = system_manager.create_backup()
        
        # 记录审计日志
        AuditLog.log(
            user_id=current_user.id,
            action='create_backup',
            details={'backup_file': backup_file},
            request=request
        )
        
        return jsonify({
            'success': True,
            'backup_file': backup_file,
            'message': '备份创建成功'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@bp.route('/system/restore', methods=['POST'])
@login_required
@superadmin_required
def restore_backup():
    """恢复系统备份"""
    backup_file = request.json.get('backup_file')
    
    try:
        system_manager.restore_backup(backup_file)
        
        # 记录审计日志
        AuditLog.log(
            user_id=current_user.id,
            action='restore_backup',
            details={'backup_file': backup_file},
            request=request
        )
        
        return jsonify({
            'success': True,
            'message': '系统恢复成功'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@bp.route('/system/diagnostics')
@login_required
@superadmin_required
def system_diagnostics():
    """系统诊断"""
    try:
        # 获取系统状态
        system_status = system_manager.get_system_status()
        
        # 运行诊断检查
        diagnostics = system_manager.run_diagnostics()
        health_checks = diagnostics.get('checks', [])
        
        # 获取真实的系统日志
        system_logs = []
        try:
            # 尝试从应用日志中读取最近的条目
            app_logs = system_manager.get_system_logs('application', 20)
            for i, line in enumerate(app_logs[-10:]):  # 只显示最后10行
                # 解析日志行（简单的格式化）
                timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                if line.strip():
                    system_logs.append({
                        'timestamp': timestamp,
                        'level': 'INFO',
                        'message': line.strip()
                    })
        except Exception:
            # 如果无法读取真实日志，提供一些基本的系统信息
            system_logs = [
                {
                    'timestamp': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'level': 'INFO',
                    'message': f'QACMF Web服务运行在端口5001'
                },
                {
                    'timestamp': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'level': 'INFO',
                    'message': f'系统诊断检查完成，共检查{len(health_checks)}项'
                },
                {
                    'timestamp': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'level': 'INFO',
                    'message': f'CPU使用率: {system_status.get("cpu_usage", 0):.1f}%'
                },
                {
                    'timestamp': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'level': 'INFO',
                    'message': f'内存使用率: {system_status.get("memory_usage", 0):.1f}%'
                }
            ]
        
        return render_template('admin/system_diagnostics.html',
                             system_status=system_status,
                             health_checks=health_checks,
                             system_logs=system_logs)
    except Exception as e:
        flash(f'获取系统诊断信息失败: {str(e)}', 'error')
        return redirect(url_for('admin.system'))

@bp.route('/system/services')
@login_required
@superadmin_required
def system_services():
    """系统服务管理"""
    services = system_manager.get_services_status()
    
    return render_template('admin/system_services.html',
                         services=services)

@bp.route('/system/service/<service_name>/<action>', methods=['POST'])
@login_required
@superadmin_required
def manage_service(service_name, action):
    """管理系统服务"""
    if action not in ['start', 'stop', 'restart']:
        return jsonify({'error': '无效的操作'}), 400
    
    try:
        result = system_manager.manage_service(service_name, action)
        
        # 记录审计日志
        AuditLog.log(
            user_id=current_user.id,
            action=f'service_{action}',
            details={
                'service': service_name,
                'result': result
            },
            request=request
        )
        
        return jsonify({
            'success': True,
            'message': f'服务{service_name}已{action}'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@bp.route('/system/logs/<log_type>')
@login_required
@superadmin_required
def view_system_logs(log_type):
    """查看系统日志"""
    if log_type not in ['application', 'error', 'access', 'security']:
        return jsonify({'error': '无效的日志类型'}), 400
    
    lines = request.args.get('lines', 100, type=int)
    logs = system_manager.get_system_logs(log_type, lines)
    
    # 如果是AJAX请求，返回JSON
    if request.headers.get('Content-Type') == 'application/json' or request.args.get('format') == 'json':
        return jsonify({
            'logs': [line.strip() for line in logs],
            'log_type': log_type,
            'lines': len(logs)
        })
    
    return render_template('admin/system_logs.html',
                         log_type=log_type,
                         logs=logs,
                         lines=lines) 