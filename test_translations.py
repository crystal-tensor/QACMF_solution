#!/usr/bin/env python3
"""
QACMF 翻译功能测试脚本
"""

import os
import sys
sys.path.insert(0, 'src')

from flask import Flask, session
from src.qacmf.web.app import create_app
from flask_babel import gettext

def test_translations():
    """测试翻译功能"""
    app = create_app()
    
    with app.app_context():
        # 测试一些基本翻译
        test_strings = ['登录', '用户名', '密码', '仪表板', '系统管理']
        
        print("🌐 翻译功能测试")
        print("=" * 50)
        
        languages = [
            ('zh', '中文'),
            ('en', 'English'), 
            ('ja', '日本語'),
            ('fr', 'Français')
        ]
        
        for lang_code, lang_name in languages:
            print(f"\n{lang_name} ({lang_code.upper()}) 翻译:")
            
            # 使用正确的方式设置语言
            with app.test_request_context(f'/?lang={lang_code}'):
                # 手动设置session语言
                with session:
                    session['language'] = lang_code
                    
                    for string in test_strings:
                        translated = gettext(string)
                        print(f"  {string} -> {translated}")

if __name__ == '__main__':
    test_translations() 