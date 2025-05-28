# src/qacmf/adapters/blockchain_adapter.py

"""
区块链适配器模块
提供区块链双签名交易协议封装
"""

import hashlib
import json
import time


class BlockchainAdapter:
    """区块链适配器类"""
    
    def __init__(self):
        self.supported_pq_algorithms = [
            'dilithium2',
            'dilithium3',
            'dilithium5',
            'falcon-512',
            'falcon-1024'
        ]
        self.supported_classic_algorithms = [
            'ecdsa',
            'ed25519',
            'secp256k1'
        ]
    
    def dual_sign(self, transaction, pq_algorithm='dilithium5', classic_algorithm='ecdsa'):
        """执行双签名"""
        if pq_algorithm not in self.supported_pq_algorithms:
            raise ValueError(f"Unsupported PQ algorithm: {pq_algorithm}")
        if classic_algorithm not in self.supported_classic_algorithms:
            raise ValueError(f"Unsupported classic algorithm: {classic_algorithm}")
        
        # 计算交易哈希
        tx_string = json.dumps(transaction, sort_keys=True)
        tx_hash = hashlib.sha256(tx_string.encode()).hexdigest()
        
        # 模拟签名
        pq_signature = hashlib.sha3_256(f"{tx_hash}:{pq_algorithm}".encode()).hexdigest()
        classic_signature = hashlib.sha256(f"{tx_hash}:{classic_algorithm}".encode()).hexdigest()
        
        return {
            'transaction_hash': tx_hash,
            'pq_signature': pq_signature,
            'pq_algorithm': pq_algorithm,
            'classic_signature': classic_signature,
            'classic_algorithm': classic_algorithm,
            'timestamp': time.time()
        }
    
    def verify_dual_signature(self, transaction, signatures):
        """验证双签名"""
        # 模拟验证过程
        tx_string = json.dumps(transaction, sort_keys=True)
        tx_hash = hashlib.sha256(tx_string.encode()).hexdigest()
        
        return {
            'transaction_hash': tx_hash,
            'pq_valid': True,  # 模拟验证结果
            'classic_valid': True,
            'dual_valid': True
        }
    
    def create_pq_transaction(self, from_address, to_address, amount, data=None):
        """创建抗量子交易"""
        transaction = {
            'from': from_address,
            'to': to_address,
            'amount': amount,
            'data': data or '',
            'nonce': hashlib.sha256(str(time.time()).encode()).hexdigest()[:16],
            'timestamp': time.time()
        }
        
        # 自动双签名
        signatures = self.dual_sign(transaction)
        
        return {
            'transaction': transaction,
            'signatures': signatures,
            'tx_id': signatures['transaction_hash']
        }
    
    def get_pq_ready_status(self, blockchain='ethereum'):
        """获取区块链的抗量子准备状态"""
        # 模拟不同区块链的PQ准备状态
        status_map = {
            'ethereum': {
                'pq_ready': False,
                'planned_date': '2025-Q4',
                'supported_algorithms': []
            },
            'bitcoin': {
                'pq_ready': False,
                'planned_date': '2026-Q2',
                'supported_algorithms': []
            },
            'qacmf-chain': {
                'pq_ready': True,
                'supported_algorithms': self.supported_pq_algorithms
            }
        }
        
        return status_map.get(blockchain, {'pq_ready': False})