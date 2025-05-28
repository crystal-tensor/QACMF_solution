"""
工具函数模块
提供数据库初始化、语言支持等辅助功能
"""

import os
import json
from datetime import datetime

def get_supported_languages():
    """获取支持的语言列表"""
    return {
        'zh': '中文',
        'en': 'English', 
        'ja': '日本語',
        'ko': '한국어',
        'fr': 'Français',
        'de': 'Deutsch',
        'es': 'Español',
        'ru': 'Русский',
        'ar': 'العربية',
        'hi': 'हिन्दी'
    }

def init_database():
    """初始化数据库和示例数据"""
    # 创建数据目录
    os.makedirs('data', exist_ok=True)
    
    # 初始化示例算法提交数据
    submissions_file = 'data/submissions.json'
    if not os.path.exists(submissions_file):
        sample_submissions = [
            {
                'id': 1,
                'name': 'Crystal-Dilithium-QACMF',
                'version': '1.0.0',
                'type': 'pqc',
                'description': '基于Dilithium的后量子数字签名算法',
                'detailed_description': '这是一个基于格密码学的后量子数字签名算法，具有高安全性和良好的性能表现。',
                'developer_id': 2,
                'status': 'approved',
                'created_at': '2024-01-15T10:30:00',
                'updated_at': '2024-01-20T14:45:00',
                'config_file': 'dilithium_config.yaml',
                'source_repo': 'https://github.com/crystal-tensor/dilithium-qacmf',
                'api_endpoints': ['/sign', '/verify', '/generate_keys'],
                'performance_metrics': {
                    'key_generation_time': '2.5ms',
                    'signing_time': '1.8ms',
                    'verification_time': '1.2ms'
                },
                'security_audit': 'NIST PQC Round 3 Finalist'
            },
            {
                'id': 2,
                'name': 'Kyber-1024-Enhanced',
                'version': '2.1.0',
                'type': 'key_exchange',
                'description': '增强版Kyber密钥封装机制',
                'detailed_description': '基于模学习问题的密钥封装机制，提供量子安全的密钥交换功能。',
                'developer_id': 2,
                'status': 'pending',
                'created_at': '2024-02-01T09:15:00',
                'updated_at': '2024-02-01T09:15:00',
                'config_file': 'kyber_config.json',
                'source_repo': 'https://github.com/crystal-tensor/kyber-enhanced',
                'api_endpoints': ['/encapsulate', '/decapsulate', '/generate_keypair'],
                'performance_metrics': {
                    'encapsulation_time': '0.8ms',
                    'decapsulation_time': '1.1ms',
                    'key_size': '1568 bytes'
                },
                'security_audit': 'Under Review'
            }
        ]
        
        with open(submissions_file, 'w', encoding='utf-8') as f:
            json.dump(sample_submissions, f, ensure_ascii=False, indent=2)
    
    # 初始化系统配置
    config_file = 'data/system_config.json'
    if not os.path.exists(config_file):
        system_config = {
            'version': '2.0.0',
            'maintenance_mode': False,
            'email_config': {
                'smtp_server': 'smtp.qacmf.org',
                'smtp_port': 587,
                'use_tls': True
            },
            'security_policies': {
                'password_min_length': 8,
                'session_timeout': 3600,
                'max_login_attempts': 5
            },
            'api_rate_limits': {
                'requests_per_minute': 100,
                'burst_limit': 200
            },
            'database_config': {
                'type': 'sqlite',
                'path': 'data/qacmf.db'
            }
        }
        
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(system_config, f, ensure_ascii=False, indent=2)
    
    # 初始化部署实例数据
    deployments_file = 'data/deployments.json'
    if not os.path.exists(deployments_file):
        sample_deployments = [
            {
                'id': 1,
                'name': '客户数据库加密',
                'algorithm_id': 1,
                'business_scenario': 'database_encryption',
                'status': 'healthy',
                'current_algorithm': 'AES-256-GCM',
                'backup_algorithms': ['Crystal-Dilithium-QACMF'],
                'last_updated': '2024-02-15T16:30:00',
                'api_endpoints': ['/encrypt', '/decrypt'],
                'metrics': {
                    'throughput': '1000 ops/sec',
                    'latency': '2.5ms',
                    'uptime': '99.9%'
                }
            },
            {
                'id': 2,
                'name': '安全文档签名API',
                'algorithm_id': 1,
                'business_scenario': 'document_signing',
                'status': 'migrating',
                'current_algorithm': 'RSA-3072',
                'backup_algorithms': ['Crystal-Dilithium-QACMF'],
                'last_updated': '2024-02-20T10:15:00',
                'api_endpoints': ['/sign_document', '/verify_signature'],
                'metrics': {
                    'throughput': '500 ops/sec',
                    'latency': '5.2ms',
                    'uptime': '99.8%'
                }
            }
        ]
        
        with open(deployments_file, 'w', encoding='utf-8') as f:
            json.dump(sample_deployments, f, ensure_ascii=False, indent=2)

def format_datetime(dt):
    """格式化日期时间"""
    if isinstance(dt, str):
        dt = datetime.fromisoformat(dt)
    return dt.strftime('%Y-%m-%d %H:%M:%S')

def get_algorithm_type_display(type_code):
    """获取算法类型的显示名称"""
    type_mapping = {
        'symmetric': '对称加密',
        'asymmetric': '非对称加密',
        'hash': '哈希算法',
        'key_exchange': '密钥交换',
        'pqc': '后量子密码'
    }
    return type_mapping.get(type_code, type_code)

def get_status_display(status_code):
    """获取状态的显示名称"""
    status_mapping = {
        'pending': '待审核',
        'approved': '已批准',
        'rejected': '已拒绝',
        'needs_revision': '需修改',
        'healthy': '健康',
        'warning': '需关注',
        'migrating': '迁移中',
        'error': '错误'
    }
    return status_mapping.get(status_code, status_code)

def get_role_display(role_code):
    """获取角色的显示名称"""
    role_mapping = {
        'developer': '算法开发者',
        'user': '迁移用户',
        'admin': '管理员',
        'super_admin': '超级管理员'
    }
    return role_mapping.get(role_code, role_code) 