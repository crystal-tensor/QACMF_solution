"""
QACMF Web Interface Module
提供统一的Web界面，支持多角色用户管理
"""

from .app import create_app

__all__ = ['create_app']

__version__ = "2.0.0" 