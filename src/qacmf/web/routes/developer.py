"""
开发者门户路由模块
处理算法提交、管理等开发者相关功能
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from flask_babel import gettext
from werkzeug.utils import secure_filename
import os
import json
from ..models import AlgorithmSubmission, AuditLog
from ..app import db
from ...core import plugin_loader

bp = Blueprint('developer', __name__, url_prefix='/developer')

@bp.route('/dashboard')
@login_required
def dashboard():
    """开发者仪表板"""
    if current_user.role != 'developer':
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    # 获取统计数据
    total_submissions = current_user.submissions.count()
    pending_submissions = current_user.submissions.filter_by(status='pending').count()
    approved_submissions = current_user.submissions.filter_by(status='approved').count()
    rejected_submissions = current_user.submissions.filter_by(status='rejected').count()
    
    # 获取最近的提交
    recent_submissions = current_user.submissions.order_by(
        AlgorithmSubmission.submitted_at.desc()
    ).limit(5).all()
    
    return render_template('developer/dashboard.html',
                         total_submissions=total_submissions,
                         pending_submissions=pending_submissions,
                         approved_submissions=approved_submissions,
                         rejected_submissions=rejected_submissions,
                         recent_submissions=recent_submissions)

@bp.route('/submissions')
@login_required
def submissions():
    """我的提交列表"""
    if current_user.role != 'developer':
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    status_filter = request.args.get('status', '')
    type_filter = request.args.get('type', '')
    
    # 构建查询
    query = current_user.submissions
    
    if search:
        query = query.filter(AlgorithmSubmission.name.contains(search))
    
    if status_filter:
        query = query.filter(AlgorithmSubmission.status == status_filter)
    
    if type_filter:
        query = query.filter(AlgorithmSubmission.type == type_filter)
    
    submissions = query.order_by(
        AlgorithmSubmission.submitted_at.desc()
    ).paginate(page=page, per_page=10, error_out=False)
    
    return render_template('developer/submissions.html', 
                         submissions=submissions,
                         search=search,
                         status_filter=status_filter,
                         type_filter=type_filter)

@bp.route('/submit', methods=['GET', 'POST'])
@login_required
def submit():
    """提交新算法"""
    if current_user.role != 'developer':
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        # 获取表单数据
        submission = AlgorithmSubmission(
            name=request.form.get('algorithm_name'),
            version=request.form.get('algorithm_version'),
            type=request.form.get('algorithm_type'),
            description=request.form.get('description'),
            detailed_description=request.form.get('detailed_description'),
            source_repo=request.form.get('source_repo'),
            developer_id=current_user.id
        )
        
        # 处理配置文件
        config_data = {
            'language': request.form.get('language'),
            'libraries': request.form.get('libraries'),
            'build_instructions': request.form.get('build_instructions')
        }
        submission.set_config(config_data)
        
        # 处理API端点定义
        api_endpoints = []
        endpoint_count = int(request.form.get('endpoint_count', 0))
        for i in range(endpoint_count):
            endpoint = {
                'path': request.form.get(f'endpoint_path_{i}'),
                'method': request.form.get(f'endpoint_method_{i}'),
                'description': request.form.get(f'endpoint_description_{i}'),
                'request_schema': request.form.get(f'endpoint_request_{i}'),
                'response_schema': request.form.get(f'endpoint_response_{i}')
            }
            api_endpoints.append(endpoint)
        submission.api_endpoints = json.dumps(api_endpoints)
        
        # 处理性能指标
        performance_metrics = {
            'operations_per_second': request.form.get('ops'),
            'latency_ms': request.form.get('latency'),
            'memory_usage_mb': request.form.get('memory_usage')
        }
        submission.performance_metrics = json.dumps(performance_metrics)
        
        # 处理安全审计报告上传
        if 'security_audit' in request.files:
            file = request.files['security_audit']
            if file and file.filename:
                filename = secure_filename(file.filename)
                upload_dir = os.path.join('uploads', 'security_audits', str(current_user.id))
                os.makedirs(upload_dir, exist_ok=True)
                filepath = os.path.join(upload_dir, filename)
                file.save(filepath)
                submission.security_audit = filepath
        
        db.session.add(submission)
        db.session.commit()
        
        # 记录审计日志
        AuditLog.log(
            user_id=current_user.id,
            action='submit_algorithm',
            resource_type='algorithm',
            resource_id=submission.id,
            details={
                'name': submission.name,
                'version': submission.version,
                'type': submission.type
            },
            request=request
        )
        
        flash(gettext('算法提交成功，等待审核'), 'success')
        return redirect(url_for('developer.submissions'))
    
    # 获取算法类型选项
    algorithm_types = [
        ('symmetric', gettext('对称加密')),
        ('asymmetric', gettext('非对称加密')),
        ('hash', gettext('哈希算法')),
        ('kex', gettext('密钥交换')),
        ('pqc', gettext('后量子密码'))
    ]
    
    return render_template('developer/submit.html', algorithm_types=algorithm_types)

@bp.route('/submission/<int:submission_id>')
@login_required
def submission_detail(submission_id):
    """查看提交详情"""
    submission = AlgorithmSubmission.query.get_or_404(submission_id)
    
    if submission.developer_id != current_user.id and not current_user.can_approve_algorithms():
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    return render_template('developer/submission_detail.html', submission=submission)

@bp.route('/submission/<int:submission_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_submission(submission_id):
    """编辑提交"""
    submission = AlgorithmSubmission.query.get_or_404(submission_id)
    
    if submission.developer_id != current_user.id:
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    if submission.status not in ['pending', 'revision_needed']:
        flash(gettext('该提交无法编辑'), 'error')
        return redirect(url_for('developer.submission_detail', submission_id=submission_id))
    
    if request.method == 'POST':
        # 更新提交信息
        submission.name = request.form.get('algorithm_name')
        submission.version = request.form.get('algorithm_version')
        submission.description = request.form.get('description')
        submission.detailed_description = request.form.get('detailed_description')
        submission.source_repo = request.form.get('source_repo')
        
        # 如果是修改请求，重置状态为待审核
        if submission.status == 'revision_needed':
            submission.status = 'pending'
        
        db.session.commit()
        
        # 记录审计日志
        AuditLog.log(
            user_id=current_user.id,
            action='edit_algorithm',
            resource_type='algorithm',
            resource_id=submission.id,
            details={'status': submission.status},
            request=request
        )
        
        flash(gettext('提交已更新'), 'success')
        return redirect(url_for('developer.submission_detail', submission_id=submission_id))
    
    return render_template('developer/edit_submission.html', submission=submission)

@bp.route('/submission/<int:submission_id>/withdraw', methods=['POST'])
@login_required
def withdraw_submission(submission_id):
    """撤回提交"""
    submission = AlgorithmSubmission.query.get_or_404(submission_id)
    
    if submission.developer_id != current_user.id:
        return jsonify({'error': gettext('权限不足')}), 403
    
    if submission.status != 'pending':
        return jsonify({'error': gettext('只能撤回待审核的提交')}), 400
    
    db.session.delete(submission)
    db.session.commit()
    
    # 记录审计日志
    AuditLog.log(
        user_id=current_user.id,
        action='withdraw_algorithm',
        resource_type='algorithm',
        resource_id=submission_id,
        details={'name': submission.name},
        request=request
    )
    
    return jsonify({'success': True, 'message': gettext('提交已撤回')})

@bp.route('/api/test-algorithm', methods=['POST'])
@login_required
def test_algorithm_api():
    """测试算法性能API"""
    if current_user.role != 'developer':
        return jsonify({'error': gettext('权限不足')}), 403
    
    algorithm_id = request.json.get('algorithm_id')
    test_data = request.json.get('test_data', 'Hello QACMF!')
    
    submission = AlgorithmSubmission.query.get_or_404(algorithm_id)
    
    if submission.developer_id != current_user.id:
        return jsonify({'error': gettext('权限不足')}), 403
    
    try:
        # 调用插件加载器测试算法
        plugin = plugin_loader.load_plugin(submission.name)
        if plugin:
            result = plugin.test_performance(test_data)
            return jsonify({
                'success': True,
                'result': result
            })
        else:
            return jsonify({
                'success': False,
                'error': gettext('无法加载算法插件')
            })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@bp.route('/documentation')
@login_required
def documentation():
    """开发者文档"""
    if current_user.role != 'developer':
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    return render_template('developer/documentation.html')

@bp.route('/submission/<int:submission_id>/test')
@login_required
def test_algorithm(submission_id):
    """测试算法页面"""
    submission = AlgorithmSubmission.query.get_or_404(submission_id)
    
    if submission.developer_id != current_user.id:
        flash(gettext('权限不足'), 'error')
        return redirect(url_for('index'))
    
    if submission.status != 'approved':
        flash(gettext('只能测试已批准的算法'), 'error')
        return redirect(url_for('developer.submission_detail', submission_id=submission_id))
    
    return render_template('developer/test_algorithm.html', submission=submission) 