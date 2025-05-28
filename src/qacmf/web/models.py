"""
QACMF Web数据模型
定义用户、算法提交、部署配置等核心数据结构
"""

from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from .app import db
import json


class User(UserMixin, db.Model):
    """用户模型"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255))
    role = db.Column(db.String(20), nullable=False, default='user')  # developer, user, admin, superadmin
    language = db.Column(db.String(10), default='zh')  # 兼容旧字段
    preferred_language = db.Column(db.String(10), default='zh')  # 新的语言偏好字段
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    
    # 关系
    submissions = db.relationship('AlgorithmSubmission', backref='developer', lazy='dynamic', foreign_keys='AlgorithmSubmission.developer_id')
    deployments = db.relationship('Deployment', backref='user', lazy='dynamic')
    
    def set_password(self, password):
        """设置密码"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """验证密码"""
        return check_password_hash(self.password_hash, password)
    
    def is_superadmin(self):
        """检查是否为超级管理员"""
        return self.username == 'crystal-tenso' and self.role == 'superadmin'
    
    def can_manage_users(self):
        """检查是否可以管理用户"""
        return self.role in ['admin', 'superadmin']
    
    def can_approve_algorithms(self):
        """检查是否可以审批算法"""
        return self.role in ['admin', 'superadmin']
    
    @property
    def effective_language(self):
        """获取有效的语言设置"""
        return self.preferred_language or self.language or 'zh'
    
    def __repr__(self):
        return f'<User {self.username}>'


class AlgorithmSubmission(db.Model):
    """算法提交模型"""
    __tablename__ = 'algorithm_submissions'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    version = db.Column(db.String(20), nullable=False)
    type = db.Column(db.String(50), nullable=False)  # symmetric, asymmetric, hash, kex, pqc
    description = db.Column(db.Text)
    detailed_description = db.Column(db.Text)
    config_file = db.Column(db.Text)  # JSON格式的配置
    source_repo = db.Column(db.String(255))
    api_endpoints = db.Column(db.Text)  # JSON格式的API定义
    performance_metrics = db.Column(db.Text)  # JSON格式的性能指标
    security_audit = db.Column(db.String(255))  # 审计报告文件路径
    
    developer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    status = db.Column(db.String(20), default='pending')  # pending, approved, rejected, revision_needed
    review_notes = db.Column(db.Text)
    reviewed_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    reviewed_at = db.Column(db.DateTime)
    
    # 关系 - 明确指定外键
    reviewer = db.relationship('User', foreign_keys=[reviewed_by], backref='reviewed_submissions')
    deployments = db.relationship('Deployment', backref='algorithm', lazy='dynamic')
    
    def to_dict(self):
        """转换为字典格式"""
        return {
            'id': self.id,
            'name': self.name,
            'version': self.version,
            'type': self.type,
            'description': self.description,
            'status': self.status,
            'submitted_at': self.submitted_at.isoformat() if self.submitted_at else None,
            'developer': self.developer.username if self.developer else None
        }
    
    def get_config(self):
        """获取配置对象"""
        if self.config_file:
            return json.loads(self.config_file)
        return {}
    
    def set_config(self, config_dict):
        """设置配置"""
        self.config_file = json.dumps(config_dict)


class Deployment(db.Model):
    """算法部署模型"""
    __tablename__ = 'deployments'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)  # 业务场景名称
    description = db.Column(db.Text)
    
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    algorithm_id = db.Column(db.Integer, db.ForeignKey('algorithm_submissions.id'), nullable=False)
    
    is_active = db.Column(db.Boolean, default=True)
    is_primary = db.Column(db.Boolean, default=True)  # 是否为主算法
    
    config = db.Column(db.Text)  # JSON格式的部署配置
    api_key = db.Column(db.String(255))  # API访问密钥
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_health_check = db.Column(db.DateTime)
    health_status = db.Column(db.String(20), default='unknown')  # healthy, warning, error, unknown
    
    # 备选算法
    fallback_algorithms = db.relationship('FallbackAlgorithm', backref='deployment', lazy='dynamic')
    
    def get_config(self):
        """获取配置对象"""
        if self.config:
            return json.loads(self.config)
        return {}
    
    def set_config(self, config_dict):
        """设置配置"""
        self.config = json.dumps(config_dict)


class FallbackAlgorithm(db.Model):
    """备选算法模型"""
    __tablename__ = 'fallback_algorithms'
    
    id = db.Column(db.Integer, primary_key=True)
    deployment_id = db.Column(db.Integer, db.ForeignKey('deployments.id'), nullable=False)
    algorithm_id = db.Column(db.Integer, db.ForeignKey('algorithm_submissions.id'), nullable=False)
    priority = db.Column(db.Integer, default=0)  # 优先级，数字越小优先级越高
    
    algorithm = db.relationship('AlgorithmSubmission')


class SystemConfig(db.Model):
    """系统配置模型"""
    __tablename__ = 'system_configs'
    
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(100), unique=True, nullable=False)
    value = db.Column(db.Text)
    description = db.Column(db.Text)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    updated_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    @classmethod
    def get(cls, key, default=None):
        """获取配置值"""
        config = cls.query.filter_by(key=key).first()
        if config:
            return config.value
        return default
    
    @classmethod
    def set(cls, key, value, description=None, user_id=None):
        """设置配置值"""
        config = cls.query.filter_by(key=key).first()
        if not config:
            config = cls(key=key)
        config.value = value
        if description:
            config.description = description
        if user_id:
            config.updated_by = user_id
        db.session.add(config)
        db.session.commit()


class AuditLog(db.Model):
    """审计日志模型"""
    __tablename__ = 'audit_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    action = db.Column(db.String(100), nullable=False)
    resource_type = db.Column(db.String(50))
    resource_id = db.Column(db.Integer)
    details = db.Column(db.Text)  # JSON格式的详细信息
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = db.relationship('User', backref='audit_logs')
    
    @classmethod
    def log(cls, user_id, action, resource_type=None, resource_id=None, details=None, request=None):
        """记录审计日志"""
        log = cls(
            user_id=user_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            details=json.dumps(details) if details else None
        )
        
        if request:
            log.ip_address = request.remote_addr
            log.user_agent = request.headers.get('User-Agent')
        
        db.session.add(log)
        db.session.commit()


class MigrationHistory(db.Model):
    """迁移历史模型"""
    __tablename__ = 'migration_histories'
    
    id = db.Column(db.Integer, primary_key=True)
    deployment_id = db.Column(db.Integer, db.ForeignKey('deployments.id'), nullable=False)
    from_algorithm_id = db.Column(db.Integer, db.ForeignKey('algorithm_submissions.id'))
    to_algorithm_id = db.Column(db.Integer, db.ForeignKey('algorithm_submissions.id'))
    status = db.Column(db.String(20), default='in_progress')  # in_progress, completed, failed, rolled_back
    started_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime)
    executed_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    notes = db.Column(db.Text)
    
    deployment = db.relationship('Deployment')
    from_algorithm = db.relationship('AlgorithmSubmission', foreign_keys=[from_algorithm_id])
    to_algorithm = db.relationship('AlgorithmSubmission', foreign_keys=[to_algorithm_id])
    executor = db.relationship('User') 