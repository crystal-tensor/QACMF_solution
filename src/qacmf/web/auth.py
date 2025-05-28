"""
用户认证模块
处理用户登录、权限管理和会话管理
"""

from flask_login import UserMixin
import hashlib
import json
import os
from datetime import datetime

class User(UserMixin):
    def __init__(self, id, username, email, role, language='zh', active=True):
        self.id = id
        self.username = username
        self.email = email
        self.role = role  # developer, user, admin, super_admin
        self.language = language
        self.active = active
        self.last_login = None

    def is_active(self):
        return self.active

    def get_id(self):
        return str(self.id)

    def set_language(self, language):
        self.language = language
        # 这里应该保存到数据库
        self._save_user_data()

    def _save_user_data(self):
        """保存用户数据到文件（实际应用中应使用数据库）"""
        users_file = 'data/users.json'
        os.makedirs(os.path.dirname(users_file), exist_ok=True)
        
        try:
            with open(users_file, 'r', encoding='utf-8') as f:
                users_data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            users_data = {}
        
        users_data[str(self.id)] = {
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'language': self.language,
            'active': self.active,
            'last_login': self.last_login.isoformat() if self.last_login else None
        }
        
        with open(users_file, 'w', encoding='utf-8') as f:
            json.dump(users_data, f, ensure_ascii=False, indent=2)

    @staticmethod
    def authenticate(username, password):
        """用户认证"""
        # 默认用户数据（实际应用中应从数据库读取）
        default_users = {
            'crystal-tenso': {
                'id': 1,
                'password': 'admin123',  # 实际应用中应使用哈希密码
                'email': 'crystal@qacmf.org',
                'role': 'super_admin',
                'language': 'zh'
            },
            'developer1': {
                'id': 2,
                'password': 'dev123',
                'email': 'dev1@qacmf.org',
                'role': 'developer',
                'language': 'en'
            },
            'user1': {
                'id': 3,
                'password': 'user123',
                'email': 'user1@qacmf.org',
                'role': 'user',
                'language': 'zh'
            },
            'admin1': {
                'id': 4,
                'password': 'admin123',
                'email': 'admin1@qacmf.org',
                'role': 'admin',
                'language': 'en'
            }
        }
        
        if username in default_users and default_users[username]['password'] == password:
            user_data = default_users[username]
            user = User(
                id=user_data['id'],
                username=username,
                email=user_data['email'],
                role=user_data['role'],
                language=user_data['language']
            )
            user.last_login = datetime.now()
            user._save_user_data()
            return user
        return None

    @staticmethod
    def get_all():
        """获取所有用户"""
        users = []
        default_users = {
            'crystal-tenso': {
                'id': 1,
                'email': 'crystal@qacmf.org',
                'role': 'super_admin',
                'language': 'zh',
                'active': True
            },
            'developer1': {
                'id': 2,
                'email': 'dev1@qacmf.org',
                'role': 'developer',
                'language': 'en',
                'active': True
            },
            'user1': {
                'id': 3,
                'email': 'user1@qacmf.org',
                'role': 'user',
                'language': 'zh',
                'active': True
            },
            'admin1': {
                'id': 4,
                'email': 'admin1@qacmf.org',
                'role': 'admin',
                'language': 'en',
                'active': True
            }
        }
        
        for username, data in default_users.items():
            user = User(
                id=data['id'],
                username=username,
                email=data['email'],
                role=data['role'],
                language=data['language'],
                active=data['active']
            )
            users.append(user)
        
        return users

def load_user(user_id):
    """Flask-Login用户加载器"""
    users = User.get_all()
    for user in users:
        if str(user.id) == str(user_id):
            return user
    return None 