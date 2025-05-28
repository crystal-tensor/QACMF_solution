#!/usr/bin/env python3
"""
测试管理员界面翻译功能
"""

import requests
import re
from time import sleep

def test_translations():
    base_url = "http://localhost:5001"
    
    print("🧪 测试管理员界面翻译功能")
    print("=" * 50)
    
    # 等待服务启动
    sleep(3)
    
    test_cases = [
        {
            'name': '登录页面 - 英语',
            'url': f'{base_url}/auth/login?lang=en',
            'expected': ['Login', 'Username', 'Password'],
            'not_expected': ['登录', '用户名', '密码']
        },
        {
            'name': '登录页面 - 日语',
            'url': f'{base_url}/auth/login?lang=ja',
            'expected': ['ログイン', 'ユーザー名', 'パスワード'],
            'not_expected': ['Login', 'Username', 'Password']
        },
        {
            'name': '登录页面 - 法语',
            'url': f'{base_url}/auth/login?lang=fr',
            'expected': ['Connexion', 'utilisateur', 'passe'],
            'not_expected': ['Login', 'Username', 'Password']
        }
    ]
    
    for test in test_cases:
        print(f"\n🔍 测试: {test['name']}")
        try:
            response = requests.get(test['url'], timeout=10)
            if response.status_code == 200:
                content = response.text
                
                # 检查期望的翻译
                found_expected = []
                for expected in test['expected']:
                    if expected in content:
                        found_expected.append(expected)
                
                # 检查不应该出现的内容
                found_unexpected = []
                for not_expected in test['not_expected']:
                    if not_expected in content:
                        found_unexpected.append(not_expected)
                
                if len(found_expected) > 0 and len(found_unexpected) == 0:
                    print(f"  ✅ 翻译正常: 找到 {found_expected}")
                elif len(found_expected) > 0:
                    print(f"  ⚠️ 部分翻译: 找到 {found_expected}, 但仍有 {found_unexpected}")
                else:
                    print(f"  ❌ 翻译失效: 未找到期望内容，仍显示 {found_unexpected}")
                    
            else:
                print(f"  ❌ 请求失败: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"  ❌ 测试失败: {e}")
    
    print(f"\n🌐 导航菜单翻译测试")
    print("-" * 30)
    
    # 测试导航菜单中的翻译（需要登录）
    nav_tests = [
        {
            'lang': 'en',
            'expected_nav': ['Dashboard', 'User Management', 'Algorithm Approval'],
            'lang_name': 'English'
        },
        {
            'lang': 'ja', 
            'expected_nav': ['ダッシュボード', 'ユーザー管理', 'アルゴリズム承認'],
            'lang_name': '日本語'
        },
        {
            'lang': 'fr',
            'expected_nav': ['Tableau de bord', 'utilisateurs', 'algorithme'],
            'lang_name': 'Français'
        }
    ]
    
    for nav_test in nav_tests:
        print(f"\n🔍 测试导航菜单 - {nav_test['lang_name']}")
        try:
            # 获取页面内容
            url = f"{base_url}/auth/login?lang={nav_test['lang']}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                content = response.text
                found_nav = []
                for nav_item in nav_test['expected_nav']:
                    if nav_item in content:
                        found_nav.append(nav_item)
                
                if found_nav:
                    print(f"  ✅ 导航翻译: {found_nav}")
                else:
                    print(f"  ❌ 导航未翻译: 未找到 {nav_test['expected_nav']}")
        except Exception as e:
            print(f"  ❌ 测试失败: {e}")

if __name__ == '__main__':
    test_translations() 