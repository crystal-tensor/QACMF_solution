"""
API路由模块
提供与QACMF核心功能的RESTful API接口
"""

from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from functools import wraps
import json
from ..models import AlgorithmSubmission, Deployment, User, AuditLog
from ..app import db
from ...core import key_manager, plugin_loader, policy_engine, path_chain, quantum_rng
from ...adapters import tls_adapter, ssh_adapter, blockchain_adapter

bp = Blueprint('api', __name__, url_prefix='/api/v1')

def api_key_required(f):
    """API密钥验证装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if not api_key:
            return jsonify({'error': 'API key required'}), 401
        
        # 验证API密钥
        deployment = Deployment.query.filter_by(api_key=api_key).first()
        if not deployment or not deployment.is_active:
            return jsonify({'error': 'Invalid API key'}), 401
        
        request.deployment = deployment
        return f(*args, **kwargs)
    
    return decorated_function

# ===== 算法管理API =====

@bp.route('/algorithms', methods=['GET'])
@login_required
def list_algorithms():
    """获取可用算法列表"""
    algorithm_type = request.args.get('type')
    status = request.args.get('status', 'approved')
    
    query = AlgorithmSubmission.query.filter_by(status=status)
    if algorithm_type:
        query = query.filter_by(type=algorithm_type)
    
    algorithms = query.all()
    
    return jsonify({
        'algorithms': [alg.to_dict() for alg in algorithms],
        'total': len(algorithms)
    })

@bp.route('/algorithms/<int:algorithm_id>', methods=['GET'])
@login_required
def get_algorithm(algorithm_id):
    """获取算法详情"""
    algorithm = AlgorithmSubmission.query.get_or_404(algorithm_id)
    
    return jsonify({
        'algorithm': algorithm.to_dict(),
        'config': algorithm.get_config(),
        'api_endpoints': json.loads(algorithm.api_endpoints) if algorithm.api_endpoints else [],
        'performance_metrics': json.loads(algorithm.performance_metrics) if algorithm.performance_metrics else {}
    })

@bp.route('/algorithms/<int:algorithm_id>/test', methods=['POST'])
@login_required
def test_algorithm(algorithm_id):
    """测试算法性能"""
    algorithm = AlgorithmSubmission.query.get_or_404(algorithm_id)
    
    if algorithm.status != 'approved' and current_user.id != algorithm.developer_id:
        return jsonify({'error': 'Algorithm not available for testing'}), 403
    
    test_data = request.json.get('test_data', 'Hello QACMF!')
    test_type = request.json.get('test_type', 'performance')
    
    try:
        # 加载算法插件
        plugin = plugin_loader.load_plugin(algorithm.name)
        
        if test_type == 'performance':
            result = plugin.test_performance(test_data)
        elif test_type == 'security':
            result = plugin.test_security()
        else:
            result = plugin.test(test_data)
        
        return jsonify({
            'success': True,
            'algorithm_id': algorithm_id,
            'test_type': test_type,
            'result': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ===== 密钥管理API =====

@bp.route('/keys/generate', methods=['POST'])
@api_key_required
def generate_keys():
    """生成密钥对"""
    algorithm_type = request.json.get('algorithm_type', 'kyber-1024')
    key_size = request.json.get('key_size')
    
    try:
        # 使用密钥管理器生成密钥
        key_pair = key_manager.generate_key_pair(algorithm_type, key_size)
        
        # 记录审计日志
        AuditLog.log(
            user_id=request.deployment.user_id,
            action='generate_keys',
            resource_type='deployment',
            resource_id=request.deployment.id,
            details={
                'algorithm_type': algorithm_type,
                'key_size': key_size
            }
        )
        
        return jsonify({
            'success': True,
            'key_id': key_pair['key_id'],
            'public_key': key_pair['public_key'],
            'algorithm': algorithm_type
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/keys/<key_id>/rotate', methods=['POST'])
@api_key_required
def rotate_key(key_id):
    """密钥轮换"""
    try:
        # 执行密钥轮换
        new_key = key_manager.rotate_key(key_id)
        
        # 记录审计日志
        AuditLog.log(
            user_id=request.deployment.user_id,
            action='rotate_key',
            resource_type='key',
            resource_id=key_id,
            details={'new_key_id': new_key['key_id']}
        )
        
        return jsonify({
            'success': True,
            'old_key_id': key_id,
            'new_key_id': new_key['key_id'],
            'rotated_at': new_key['created_at']
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/keys/<key_id>', methods=['DELETE'])
@api_key_required
def destroy_key(key_id):
    """销毁密钥"""
    try:
        # 执行密钥销毁
        key_manager.destroy_key(key_id)
        
        # 记录审计日志
        AuditLog.log(
            user_id=request.deployment.user_id,
            action='destroy_key',
            resource_type='key',
            resource_id=key_id
        )
        
        return jsonify({
            'success': True,
            'key_id': key_id,
            'destroyed': True
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ===== 加密/解密API =====

@bp.route('/encrypt', methods=['POST'])
@api_key_required
def encrypt_data():
    """加密数据"""
    data = request.json.get('data')
    algorithm_id = request.json.get('algorithm_id', request.deployment.algorithm_id)
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    try:
        # 获取算法
        algorithm = AlgorithmSubmission.query.get_or_404(algorithm_id)
        plugin = plugin_loader.load_plugin(algorithm.name)
        
        # 执行加密
        encrypted = plugin.encrypt(data)
        
        return jsonify({
            'success': True,
            'encrypted_data': encrypted,
            'algorithm': algorithm.name
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/decrypt', methods=['POST'])
@api_key_required
def decrypt_data():
    """解密数据"""
    encrypted_data = request.json.get('encrypted_data')
    algorithm_id = request.json.get('algorithm_id', request.deployment.algorithm_id)
    
    if not encrypted_data:
        return jsonify({'error': 'No encrypted data provided'}), 400
    
    try:
        # 获取算法
        algorithm = AlgorithmSubmission.query.get_or_404(algorithm_id)
        plugin = plugin_loader.load_plugin(algorithm.name)
        
        # 执行解密
        decrypted = plugin.decrypt(encrypted_data)
        
        return jsonify({
            'success': True,
            'data': decrypted,
            'algorithm': algorithm.name
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ===== 签名/验证API =====

@bp.route('/sign', methods=['POST'])
@api_key_required
def sign_data():
    """数字签名"""
    data = request.json.get('data')
    algorithm_id = request.json.get('algorithm_id', request.deployment.algorithm_id)
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    try:
        # 获取算法
        algorithm = AlgorithmSubmission.query.get_or_404(algorithm_id)
        plugin = plugin_loader.load_plugin(algorithm.name)
        
        # 执行签名
        signature = plugin.sign(data)
        
        return jsonify({
            'success': True,
            'signature': signature,
            'algorithm': algorithm.name
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/verify', methods=['POST'])
@api_key_required
def verify_signature():
    """验证签名"""
    data = request.json.get('data')
    signature = request.json.get('signature')
    algorithm_id = request.json.get('algorithm_id', request.deployment.algorithm_id)
    
    if not data or not signature:
        return jsonify({'error': 'Data and signature required'}), 400
    
    try:
        # 获取算法
        algorithm = AlgorithmSubmission.query.get_or_404(algorithm_id)
        plugin = plugin_loader.load_plugin(algorithm.name)
        
        # 执行验证
        valid = plugin.verify(data, signature)
        
        return jsonify({
            'success': True,
            'valid': valid,
            'algorithm': algorithm.name
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ===== 哈希链API =====

@bp.route('/path-chain/generate', methods=['POST'])
@api_key_required
def generate_path_chain():
    """生成抗量子哈希链"""
    data = request.json.get('data')
    chain_length = request.json.get('chain_length', 10)
    
    try:
        # 生成哈希链
        chain = path_chain.generate_chain(data, chain_length)
        
        return jsonify({
            'success': True,
            'chain': chain,
            'length': len(chain)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/path-chain/verify', methods=['POST'])
@api_key_required
def verify_path_chain():
    """验证哈希链"""
    chain = request.json.get('chain')
    
    if not chain:
        return jsonify({'error': 'No chain provided'}), 400
    
    try:
        # 验证哈希链
        valid = path_chain.verify_chain(chain)
        
        return jsonify({
            'success': True,
            'valid': valid
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ===== 量子随机数API =====

@bp.route('/qrng/generate', methods=['POST'])
@api_key_required
def generate_quantum_random():
    """生成量子随机数"""
    length = request.json.get('length', 32)
    format = request.json.get('format', 'hex')
    
    try:
        # 生成量子随机数
        random_data = quantum_rng.generate(length, format)
        
        return jsonify({
            'success': True,
            'random': random_data,
            'length': length,
            'format': format
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ===== 协议适配器API =====

@bp.route('/protocols/tls/handshake', methods=['POST'])
@api_key_required
def tls_handshake():
    """TLS混合握手测试"""
    server_name = request.json.get('server_name')
    cipher_suite = request.json.get('cipher_suite', 'TLS_KYBER_AES256_SHA384')
    
    try:
        # 执行TLS握手
        result = tls_adapter.test_handshake(server_name, cipher_suite)
        
        return jsonify({
            'success': True,
            'handshake_time': result['handshake_time'],
            'cipher_suite': result['cipher_suite'],
            'pq_algorithm': result['pq_algorithm']
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/protocols/ssh/key-exchange', methods=['POST'])
@api_key_required
def ssh_key_exchange():
    """SSH抗量子密钥交换"""
    host = request.json.get('host')
    algorithm = request.json.get('algorithm', 'kyber-1024')
    
    try:
        # 执行SSH密钥交换
        result = ssh_adapter.key_exchange(host, algorithm)
        
        return jsonify({
            'success': True,
            'session_key': result['session_key'],
            'algorithm': result['algorithm']
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/protocols/blockchain/dual-sign', methods=['POST'])
@api_key_required
def blockchain_dual_sign():
    """区块链双签名"""
    transaction = request.json.get('transaction')
    pq_algorithm = request.json.get('pq_algorithm', 'dilithium5')
    classic_algorithm = request.json.get('classic_algorithm', 'ecdsa')
    
    try:
        # 执行双签名
        result = blockchain_adapter.dual_sign(transaction, pq_algorithm, classic_algorithm)
        
        return jsonify({
            'success': True,
            'pq_signature': result['pq_signature'],
            'classic_signature': result['classic_signature'],
            'transaction_hash': result['transaction_hash']
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ===== 部署管理API =====

@bp.route('/deployments/<int:deployment_id>/health', methods=['GET'])
@api_key_required
def deployment_health(deployment_id):
    """获取部署健康状态"""
    deployment = Deployment.query.get_or_404(deployment_id)
    
    if deployment.id != request.deployment.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    try:
        # 执行健康检查
        health = policy_engine.health_check(deployment)
        
        return jsonify({
            'success': True,
            'deployment_id': deployment_id,
            'status': health['status'],
            'details': health.get('details', {}),
            'last_check': deployment.last_health_check.isoformat() if deployment.last_health_check else None
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/deployments/<int:deployment_id>/migrate', methods=['POST'])
@api_key_required
def migrate_deployment(deployment_id):
    """执行算法迁移"""
    deployment = Deployment.query.get_or_404(deployment_id)
    
    if deployment.id != request.deployment.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    target_algorithm_id = request.json.get('target_algorithm_id')
    strategy = request.json.get('strategy', 'gradual')
    
    try:
        # 执行迁移
        result = policy_engine.execute_migration(deployment, target_algorithm_id, strategy)
        
        return jsonify({
            'success': result,
            'deployment_id': deployment_id,
            'from_algorithm': deployment.algorithm_id,
            'to_algorithm': target_algorithm_id,
            'strategy': strategy
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ===== 系统状态API =====

@bp.route('/system/status', methods=['GET'])
@login_required
def system_status():
    """获取系统状态"""
    if current_user.role not in ['admin', 'superadmin']:
        return jsonify({'error': 'Unauthorized'}), 403
    
    try:
        from ...core import system_manager
        status = system_manager.get_system_status()
        
        return jsonify({
            'success': True,
            'status': status
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/system/version', methods=['GET'])
def system_version():
    """获取系统版本信息"""
    return jsonify({
        'version': '2.0.0',
        'api_version': 'v1',
        'supported_algorithms': [
            'kyber-512', 'kyber-768', 'kyber-1024',
            'dilithium2', 'dilithium3', 'dilithium5',
            'falcon-512', 'falcon-1024',
            'xmss', 'sphincs+'
        ]
    })

 