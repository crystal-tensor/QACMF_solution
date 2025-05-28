"""
迁移用户门户路由模块
处理算法部署、迁移等业务用户相关功能
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from flask_babel import gettext
import json
from datetime import datetime
from ..models import AlgorithmSubmission, Deployment, FallbackAlgorithm, MigrationHistory, AuditLog
from ..app import db
from ...core import key_manager, policy_engine

bp = Blueprint('user', __name__, url_prefix='/user')

@bp.route('/dashboard')
@login_required
def dashboard():
    """用户仪表板"""
    if current_user.role != 'user':
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    # 获取部署统计
    total_deployments = current_user.deployments.count()
    active_deployments = current_user.deployments.filter_by(is_active=True).count()
    
    # 模拟API调用统计
    api_calls_today = 1250  # 这里应该从实际的API调用日志中获取
    
    # 获取可用算法数量
    available_algorithms = AlgorithmSubmission.query.filter_by(status='approved').count()
    
    # 获取最近的部署
    recent_deployments = current_user.deployments.order_by(
        Deployment.updated_at.desc()
    ).limit(5).all()
    
    # 获取待处理的警报
    alerts = []
    for deployment in current_user.deployments.filter_by(is_active=True):
        if deployment.health_status == 'error':
            alerts.append({
                'type': 'error',
                'message': gettext('部署 %(name)s 出现错误', name=deployment.name),
                'deployment_id': deployment.id
            })
        elif deployment.health_status == 'warning':
            alerts.append({
                'type': 'warning',
                'message': gettext('部署 %(name)s 需要关注', name=deployment.name),
                'deployment_id': deployment.id
            })
    
    return render_template('user/dashboard.html',
                         total_deployments=total_deployments,
                         active_deployments=active_deployments,
                         api_calls_today=api_calls_today,
                         available_algorithms=available_algorithms,
                         recent_deployments=recent_deployments,
                         alerts=alerts)

@bp.route('/deployments')
@login_required
def deployments():
    """部署管理页面"""
    if current_user.role != 'user':
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    page = request.args.get('page', 1, type=int)
    deployments = current_user.deployments.order_by(
        Deployment.updated_at.desc()
    ).paginate(page=page, per_page=10, error_out=False)
    
    return render_template('user/deployments.html', deployments=deployments)

@bp.route('/deployment/<int:deployment_id>')
@login_required
def deployment_detail(deployment_id):
    """部署详情"""
    deployment = Deployment.query.get_or_404(deployment_id)
    
    if deployment.user_id != current_user.id:
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    # 获取备选算法
    fallback_algorithms = deployment.fallback_algorithms.order_by(
        FallbackAlgorithm.priority
    ).all()
    
    # 获取迁移历史
    migration_history = MigrationHistory.query.filter_by(
        deployment_id=deployment_id
    ).order_by(MigrationHistory.started_at.desc()).limit(10).all()
    
    return render_template('user/deployment_detail.html',
                         deployment=deployment,
                         fallback_algorithms=fallback_algorithms,
                         migration_history=migration_history)

@bp.route('/algorithms')
@login_required
def algorithms():
    """可用算法库"""
    if current_user.role != 'user':
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    # 获取筛选参数
    algorithm_type = request.args.get('type')
    search_query = request.args.get('q')
    
    # 构建查询
    query = AlgorithmSubmission.query.filter_by(status='approved')
    
    if algorithm_type:
        query = query.filter_by(type=algorithm_type)
    
    if search_query:
        query = query.filter(
            db.or_(
                AlgorithmSubmission.name.contains(search_query),
                AlgorithmSubmission.description.contains(search_query)
            )
        )
    
    page = request.args.get('page', 1, type=int)
    algorithms = query.paginate(page=page, per_page=12)
    
    # 获取算法类型列表
    algorithm_types = [
        ('symmetric', gettext('对称加密')),
        ('asymmetric', gettext('非对称加密')),
        ('hash', gettext('哈希算法')),
        ('kex', gettext('密钥交换')),
        ('pqc', gettext('后量子密码'))
    ]
    
    return render_template('user/algorithms.html',
                         algorithms=algorithms,
                         algorithm_types=algorithm_types,
                         current_type=algorithm_type,
                         search_query=search_query)

@bp.route('/deploy', methods=['GET', 'POST'])
@login_required
def deploy():
    """部署新算法"""
    if current_user.role != 'user':
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        # 创建新部署
        deployment = Deployment(
            name=request.form.get('deployment_name'),
            description=request.form.get('description'),
            user_id=current_user.id,
            algorithm_id=request.form.get('algorithm_id')
        )
        
        # 设置配置
        config = {
            'environment': request.form.get('environment', 'production'),
            'max_connections': request.form.get('max_connections', 1000),
            'timeout_seconds': request.form.get('timeout_seconds', 30),
            'enable_logging': request.form.get('enable_logging') == 'on'
        }
        deployment.set_config(config)
        
        # 生成API密钥
        deployment.api_key = key_manager.generate_api_key()
        
        db.session.add(deployment)
        db.session.commit()
        
        # 添加备选算法
        fallback_ids = request.form.getlist('fallback_algorithms')
        for i, alg_id in enumerate(fallback_ids):
            if alg_id:
                fallback = FallbackAlgorithm(
                    deployment_id=deployment.id,
                    algorithm_id=int(alg_id),
                    priority=i
                )
                db.session.add(fallback)
        
        db.session.commit()
        
        # 记录审计日志
        AuditLog.log(
            user_id=current_user.id,
            action='deploy_algorithm',
            resource_type='deployment',
            resource_id=deployment.id,
            details={
                'name': deployment.name,
                'algorithm_id': deployment.algorithm_id
            },
            request=request
        )
        
        flash(gettext('算法部署成功'), 'success')
        return redirect(url_for('user.deployment_detail', deployment_id=deployment.id))
    
    # 获取可用算法
    algorithms = AlgorithmSubmission.query.filter_by(status='approved').all()
    
    return render_template('user/deploy.html', algorithms=algorithms)

@bp.route('/deployment/<int:deployment_id>/migrate', methods=['GET', 'POST'])
@login_required
def migrate(deployment_id):
    """迁移算法"""
    deployment = Deployment.query.get_or_404(deployment_id)
    
    if deployment.user_id != current_user.id:
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        target_algorithm_id = request.form.get('target_algorithm_id')
        
        # 创建迁移记录
        migration = MigrationHistory(
            deployment_id=deployment_id,
            from_algorithm_id=deployment.algorithm_id,
            to_algorithm_id=target_algorithm_id,
            executed_by=current_user.id,
            notes=request.form.get('notes')
        )
        
        db.session.add(migration)
        
        try:
            # 执行迁移策略
            success = policy_engine.execute_migration(
                deployment,
                target_algorithm_id,
                request.form.get('strategy', 'gradual')
            )
            
            if success:
                deployment.algorithm_id = target_algorithm_id
                migration.status = 'completed'
                migration.completed_at = datetime.utcnow()
                flash(gettext('算法迁移成功'), 'success')
            else:
                migration.status = 'failed'
                flash(gettext('算法迁移失败'), 'error')
        except Exception as e:
            migration.status = 'failed'
            migration.notes = str(e)
            flash(gettext('迁移过程中出现错误: %(error)s', error=str(e)), 'error')
        
        db.session.commit()
        
        # 记录审计日志
        AuditLog.log(
            user_id=current_user.id,
            action='migrate_algorithm',
            resource_type='deployment',
            resource_id=deployment_id,
            details={
                'from_algorithm': deployment.algorithm_id,
                'to_algorithm': target_algorithm_id,
                'status': migration.status
            },
            request=request
        )
        
        return redirect(url_for('user.deployment_detail', deployment_id=deployment_id))
    
    # 获取可迁移的算法
    available_algorithms = AlgorithmSubmission.query.filter(
        AlgorithmSubmission.status == 'approved',
        AlgorithmSubmission.id != deployment.algorithm_id,
        AlgorithmSubmission.type == deployment.algorithm.type
    ).all()
    
    return render_template('user/migrate.html',
                         deployment=deployment,
                         available_algorithms=available_algorithms)

@bp.route('/deployment/<int:deployment_id>/test', methods=['POST'])
@login_required
def test_deployment(deployment_id):
    """测试部署端点"""
    deployment = Deployment.query.get_or_404(deployment_id)
    
    if deployment.user_id != current_user.id:
        return jsonify({'error': gettext('权限不足')}), 403
    
    try:
        # 执行健康检查
        health_check_result = policy_engine.health_check(deployment)
        
        deployment.last_health_check = datetime.utcnow()
        deployment.health_status = health_check_result['status']
        db.session.commit()
        
        return jsonify({
            'success': True,
            'status': health_check_result['status'],
            'details': health_check_result.get('details', {})
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@bp.route('/deployment/<int:deployment_id>/logs')
@login_required
def deployment_logs(deployment_id):
    """查看部署日志"""
    deployment = Deployment.query.get_or_404(deployment_id)
    
    if deployment.user_id != current_user.id:
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    # 获取相关的审计日志
    logs = AuditLog.query.filter(
        AuditLog.resource_type == 'deployment',
        AuditLog.resource_id == deployment_id
    ).order_by(AuditLog.created_at.desc()).limit(100).all()
    
    return render_template('user/deployment_logs.html',
                         deployment=deployment,
                         logs=logs)

@bp.route('/api-keys')
@login_required
def api_keys():
    """API密钥管理"""
    if current_user.role != 'user':
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    deployments_with_keys = current_user.deployments.filter(
        Deployment.api_key.isnot(None)
    ).all()
    
    return render_template('user/api_keys.html', deployments=deployments_with_keys)

@bp.route('/deployment/<int:deployment_id>/regenerate-key', methods=['POST'])
@login_required
def regenerate_api_key(deployment_id):
    """重新生成API密钥"""
    deployment = Deployment.query.get_or_404(deployment_id)
    
    if deployment.user_id != current_user.id:
        return jsonify({'error': gettext('权限不足')}), 403
    
    # 生成新的API密钥
    deployment.api_key = key_manager.generate_api_key()
    db.session.commit()
    
    # 记录审计日志
    AuditLog.log(
        user_id=current_user.id,
        action='regenerate_api_key',
        resource_type='deployment',
        resource_id=deployment_id,
        request=request
    )
    
    return jsonify({
        'success': True,
        'api_key': deployment.api_key
    })

@bp.route('/migration')
@login_required
def migration():
    """算法迁移页面"""
    if current_user.role != 'user':
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    # 获取用户的部署
    deployments = current_user.deployments.filter_by(is_active=True).all()
    
    return render_template('user/migration.html', deployments=deployments)

@bp.route('/algorithm/<int:algorithm_id>')
@login_required
def algorithm_detail(algorithm_id):
    """算法详情页面"""
    if current_user.role != 'user':
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    algorithm = AlgorithmSubmission.query.get_or_404(algorithm_id)
    
    if algorithm.status != 'approved':
        flash(gettext('算法未批准'), 'error')
        return redirect(url_for('user.algorithms'))
    
    return render_template('user/algorithm_detail.html', algorithm=algorithm) 