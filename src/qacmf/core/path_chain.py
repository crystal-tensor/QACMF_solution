"""
路径链模块
提供抗量子哈希链的生成与验证
"""

import hashlib
import json
from datetime import datetime


class PathChain:
    """路径链类"""
    
    def __init__(self):
        self.chains = {}
    
    def generate_chain(self, data, chain_length=10):
        """生成哈希链"""
        chain = []
        current_hash = hashlib.sha3_256(data.encode()).hexdigest()
        
        for i in range(chain_length):
            block = {
                'index': i,
                'timestamp': datetime.now().isoformat(),
                'data': data if i == 0 else f"Block {i}",
                'previous_hash': current_hash if i > 0 else None,
                'hash': current_hash
            }
            
            # 计算下一个哈希
            block_string = json.dumps(block, sort_keys=True)
            current_hash = hashlib.sha3_256(block_string.encode()).hexdigest()
            block['hash'] = current_hash
            
            chain.append(block)
        
        return chain
    
    def verify_chain(self, chain):
        """验证哈希链"""
        if not chain or len(chain) == 0:
            return False
        
        for i in range(1, len(chain)):
            current_block = chain[i]
            previous_block = chain[i-1]
            
            # 验证前一个块的哈希
            if current_block.get('previous_hash') != previous_block.get('hash'):
                return False
            
            # 重新计算当前块的哈希
            block_copy = current_block.copy()
            stored_hash = block_copy.pop('hash', None)
            block_string = json.dumps(block_copy, sort_keys=True)
            calculated_hash = hashlib.sha3_256(block_string.encode()).hexdigest()
            
            if calculated_hash != stored_hash:
                return False
        
        return True
    
    def add_to_chain(self, chain_id, data):
        """向现有链添加新块"""
        if chain_id not in self.chains:
            self.chains[chain_id] = []
        
        chain = self.chains[chain_id]
        
        previous_hash = None
        if chain:
            previous_hash = chain[-1]['hash']
        
        new_block = {
            'index': len(chain),
            'timestamp': datetime.now().isoformat(),
            'data': data,
            'previous_hash': previous_hash
        }
        
        block_string = json.dumps(new_block, sort_keys=True)
        new_block['hash'] = hashlib.sha3_256(block_string.encode()).hexdigest()
        
        chain.append(new_block)
        return new_block