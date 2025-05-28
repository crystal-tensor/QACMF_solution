# src/qacmf/adapters/__init__.py
# This file makes src/qacmf/adapters a Python package

"""
QACMF协议适配器模块
提供TLS、SSH、区块链等协议的抗量子适配
"""

from .tls_adapter import TLSAdapter
from .ssh_adapter import SSHAdapter
from .blockchain_adapter import BlockchainAdapter

# 创建全局实例
tls_adapter = TLSAdapter()
ssh_adapter = SSHAdapter()
blockchain_adapter = BlockchainAdapter()

__all__ = [
    'TLSAdapter',
    'SSHAdapter',
    'BlockchainAdapter',
    'tls_adapter',
    'ssh_adapter',
    'blockchain_adapter'
]