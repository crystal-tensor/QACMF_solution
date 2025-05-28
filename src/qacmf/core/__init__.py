# src/qacmf/core/__init__.py
# This file makes src/qacmf/core a Python package

"""
QACMF核心模块
提供密钥管理、插件加载、策略引擎等核心功能
"""

from .key_manager import KeyManager
from .plugin_loader import PluginLoader
from .policy_engine import PolicyEngine
from .path_chain import PathChain
from .quantum_rng import QuantumRNG
from .system_manager import system_manager

# 创建全局实例
key_manager = KeyManager()
plugin_loader = PluginLoader()
policy_engine = PolicyEngine()
path_chain = PathChain()
quantum_rng = QuantumRNG()

__all__ = [
    'KeyManager',
    'PluginLoader',
    'PolicyEngine',
    'PathChain',
    'QuantumRNG',
    'key_manager',
    'plugin_loader',
    'policy_engine',
    'path_chain',
    'quantum_rng',
    'system_manager'
]