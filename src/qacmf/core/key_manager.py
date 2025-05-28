"""
密钥管理器模块
提供密钥生成、存储、轮换等功能
"""

import secrets
import hashlib
import json
from datetime import datetime, timedelta
from pathlib import Path


class KeyManager:
    """密钥管理器类"""
    
    def __init__(self):
        self.keys_dir = Path("keys")
        self.keys_dir.mkdir(exist_ok=True)
        self.keys = {}
    
    def generate_key_pair(self, algorithm_type='kyber-1024', key_size=None):
        """生成密钥对"""
        key_id = secrets.token_hex(16)
        
        # 模拟密钥生成
        if algorithm_type == 'kyber-1024':
            public_key = secrets.token_hex(800)  # 模拟1568字节的公钥
            private_key = secrets.token_hex(1600)  # 模拟3168字节的私钥
        else:
            public_key = secrets.token_hex(256)
            private_key = secrets.token_hex(512)
        
        key_pair = {
            'key_id': key_id,
            'algorithm': algorithm_type,
            'public_key': public_key,
            'private_key': private_key,
            'created_at': datetime.now().isoformat(),
            'status': 'active'
        }
        
        # 保存密钥
        self.keys[key_id] = key_pair
        self._save_key(key_id, key_pair)
        
        return {
            'key_id': key_id,
            'public_key': public_key,
            'algorithm': algorithm_type
        }
    
    def rotate_key(self, key_id):
        """密钥轮换"""
        old_key = self.keys.get(key_id)
        if not old_key:
            raise ValueError(f"Key {key_id} not found")
        
        # 生成新密钥
        new_key = self.generate_key_pair(old_key['algorithm'])
        
        # 标记旧密钥为已轮换
        old_key['status'] = 'rotated'
        old_key['rotated_at'] = datetime.now().isoformat()
        old_key['new_key_id'] = new_key['key_id']
        
        self._save_key(key_id, old_key)
        
        return new_key
    
    def destroy_key(self, key_id):
        """销毁密钥"""
        if key_id in self.keys:
            self.keys[key_id]['status'] = 'destroyed'
            self.keys[key_id]['destroyed_at'] = datetime.now().isoformat()
            self._save_key(key_id, self.keys[key_id])
            
            # 从内存中删除私钥
            if 'private_key' in self.keys[key_id]:
                del self.keys[key_id]['private_key']
    
    def generate_api_key(self):
        """生成API密钥"""
        return f"qacmf_{secrets.token_urlsafe(32)}"
    
    def _save_key(self, key_id, key_data):
        """保存密钥到文件"""
        key_file = self.keys_dir / f"{key_id}.json"
        # 不保存私钥到文件（实际应用中应使用HSM或安全存储）
        safe_data = {k: v for k, v in key_data.items() if k != 'private_key'}
        with open(key_file, 'w') as f:
            json.dump(safe_data, f, indent=2)
    
    def _load_key(self, key_id):
        """从文件加载密钥"""
        key_file = self.keys_dir / f"{key_id}.json"
        if key_file.exists():
            with open(key_file, 'r') as f:
                return json.load(f)