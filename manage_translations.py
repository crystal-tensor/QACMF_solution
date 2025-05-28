#!/usr/bin/env python3
"""
QACMF 多语言翻译管理脚本
用于提取、更新和编译翻译文件
"""

import os
import sys
from pathlib import Path

# 支持的语言列表
LANGUAGES = {
    'en': 'English',
    'zh': '中文 (简体)',
    'zh_TW': '中文 (繁體)',
    'ja': '日本語',
    'ko': '한국어',
    'fr': 'Français',
    'de': 'Deutsch',
    'es': 'Español',
    'ru': 'Русский',
    'ar': 'العربية',
    'pt': 'Português',
    'it': 'Italiano'
}

def extract_messages():
    """提取所有需要翻译的消息"""
    print("📤 提取翻译消息...")
    os.system('pybabel extract -F babel.cfg -k lazy_gettext -o src/qacmf/web/messages.pot src/qacmf/web/')
    print("✅ 消息提取完成")

def init_language(lang):
    """初始化特定语言的翻译文件"""
    if lang not in LANGUAGES:
        print(f"❌ 不支持的语言: {lang}")
        return
    
    print(f"🌐 初始化 {LANGUAGES[lang]} 翻译...")
    os.makedirs(f'src/qacmf/web/translations/{lang}/LC_MESSAGES', exist_ok=True)
    os.system(f'pybabel init -i src/qacmf/web/messages.pot -d src/qacmf/web/translations -l {lang}')
    print(f"✅ {LANGUAGES[lang]} 翻译文件初始化完成")

def update_translations():
    """更新所有翻译文件"""
    print("🔄 更新翻译文件...")
    os.system('pybabel update -i src/qacmf/web/messages.pot -d src/qacmf/web/translations')
    print("✅ 翻译文件更新完成")

def compile_translations():
    """编译所有翻译文件"""
    print("🔨 编译翻译文件...")
    os.system('pybabel compile -d src/qacmf/web/translations')
    print("✅ 翻译文件编译完成")

def create_translations():
    """创建预定义的翻译内容"""
    print("📝 创建预定义翻译内容...")
    
    # 先提取消息
    extract_messages()
    
    # 为每种语言创建翻译
    for lang_code in LANGUAGES.keys():
        if lang_code == 'zh':  # 跳过中文，使用原文
            continue
        
        print(f"🌍 创建 {LANGUAGES[lang_code]} 翻译...")
        
        # 初始化语言
        init_language(lang_code)
        
        # 创建预定义翻译
        create_predefined_translations(lang_code)
    
    # 编译所有翻译
    compile_translations()

def create_predefined_translations(lang_code):
    """创建预定义的翻译内容"""
    translations_path = f'src/qacmf/web/translations/{lang_code}/LC_MESSAGES/messages.po'
    
    # 预定义的翻译映射
    translation_maps = {
        'en': {
            '登录': 'Login',
            '用户名': 'Username',
            '密码': 'Password',
            '注销': 'Logout',
            '仪表板': 'Dashboard',
            '系统管理': 'System Management',
            '用户管理': 'User Management',
            '算法库': 'Algorithm Library',
            '我的提交': 'My Submissions',
            '部署管理': 'Deployment Management',
            '系统诊断': 'System Diagnostics',
            '服务管理': 'Service Management',
            '审计日志': 'Audit Logs',
            '算法审批': 'Algorithm Approval',
            '开发者门户': 'Developer Portal',
            '普通用户': 'Regular User',
            '开发者': 'Developer',
            '管理员': 'Administrator',
            '超级管理员': 'Super Administrator',
            '提交算法': 'Submit Algorithm',
            '创建部署': 'Create Deployment',
            '系统状态': 'System Status',
            'CPU使用率': 'CPU Usage',
            '内存使用率': 'Memory Usage',
            '磁盘使用率': 'Disk Usage',
            '系统运行时间': 'System Uptime',
            '算法迁移': 'Algorithm Migration',
            '备份恢复': 'Backup & Recovery',
            '维护模式': 'Maintenance Mode',
            '安全设置': 'Security Settings',
            '语言设置': 'Language Settings',
            '保存': 'Save',
            '取消': 'Cancel',
            '确认': 'Confirm',
            '删除': 'Delete',
            '编辑': 'Edit',
            '查看': 'View',
            '搜索': 'Search',
            '筛选': 'Filter',
            '导出': 'Export',
            '导入': 'Import',
            '上传': 'Upload',
            '下载': 'Download',
            '刷新': 'Refresh',
            '重置': 'Reset',
            '创建': 'Create',
            '更新': 'Update',
            '状态': 'Status',
            '正常': 'Normal',
            '警告': 'Warning',
            '错误': 'Error',
            '成功': 'Success',
            '失败': 'Failed',
            '处理中': 'Processing',
            '已完成': 'Completed',
            '待审核': 'Pending Review',
            '已批准': 'Approved',
            '已拒绝': 'Rejected',
            '需修改': 'Needs Revision'
        },
        'ja': {
            '登录': 'ログイン',
            '用户名': 'ユーザー名',
            '密码': 'パスワード',
            '注销': 'ログアウト',
            '仪表板': 'ダッシュボード',
            '系统管理': 'システム管理',
            '用户管理': 'ユーザー管理',
            '算法库': 'アルゴリズムライブラリ',
            '我的提交': '私の提出',
            '部署管理': 'デプロイメント管理',
            '系统诊断': 'システム診断',
            '服务管理': 'サービス管理',
            '审计日志': '監査ログ',
            '算法审批': 'アルゴリズム承認',
            '开发者门户': '開発者ポータル',
            '普通用户': '一般ユーザー',
            '开发者': '開発者',
            '管理员': '管理者',
            '超级管理员': 'スーパー管理者',
            '提交算法': 'アルゴリズム提出',
            '创建部署': 'デプロイメント作成',
            '系统状态': 'システム状態',
            'CPU使用率': 'CPU使用率',
            '内存使用率': 'メモリ使用率',
            '磁盘使用率': 'ディスク使用率',
            '系统运行时间': 'システム稼働時間',
            '算法迁移': 'アルゴリズム移行',
            '备份恢复': 'バックアップと復元',
            '维护模式': 'メンテナンスモード',
            '安全设置': 'セキュリティ設定',
            '语言设置': '言語設定',
            '保存': '保存',
            '取消': 'キャンセル',
            '确认': '確認',
            '删除': '削除',
            '编辑': '編集',
            '查看': '表示',
            '搜索': '検索',
            '筛选': 'フィルター',
            '状态': 'ステータス',
            '正常': '正常',
            '警告': '警告',
            '错误': 'エラー',
            '成功': '成功',
            '失败': '失敗'
        },
        'fr': {
            '登录': 'Connexion',
            '用户名': "Nom d'utilisateur",
            '密码': 'Mot de passe',
            '注销': 'Déconnexion',
            '仪表板': 'Tableau de bord',
            '系统管理': 'Gestion système',
            '用户管理': 'Gestion des utilisateurs',
            '算法库': 'Bibliothèque d\'algorithmes',
            '我的提交': 'Mes soumissions',
            '部署管理': 'Gestion du déploiement',
            '系统诊断': 'Diagnostic système',
            '服务管理': 'Gestion des services',
            '审计日志': 'Journaux d\'audit',
            '算法审批': 'Approbation d\'algorithme',
            '开发者门户': 'Portail développeur',
            '普通用户': 'Utilisateur régulier',
            '开发者': 'Développeur',
            '管理员': 'Administrateur',
            '超级管理员': 'Super administrateur',
            '提交算法': 'Soumettre un algorithme',
            '创建部署': 'Créer un déploiement',
            '系统状态': 'État du système',
            'CPU使用率': 'Utilisation CPU',
            '内存使用率': 'Utilisation mémoire',
            '磁盘使用率': 'Utilisation disque',
            '系统运行时间': 'Temps de fonctionnement',
            '算法迁移': 'Migration d\'algorithme',
            '备份恢复': 'Sauvegarde et restauration',
            '维护模式': 'Mode maintenance',
            '安全设置': 'Paramètres de sécurité',
            '语言设置': 'Paramètres de langue',
            '保存': 'Enregistrer',
            '取消': 'Annuler',
            '确认': 'Confirmer',
            '删除': 'Supprimer',
            '编辑': 'Modifier',
            '查看': 'Voir',
            '搜索': 'Rechercher',
            '筛选': 'Filtrer',
            '状态': 'Statut',
            '正常': 'Normal',
            '警告': 'Avertissement',
            '错误': 'Erreur',
            '成功': 'Succès',
            '失败': 'Échec'
        },
        # 可以继续添加其他语言的翻译...
    }
    
    if lang_code in translation_maps:
        try:
            # 读取现有的po文件
            with open(translations_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 为每个翻译添加msgstr
            for chinese, translation in translation_maps[lang_code].items():
                # 查找msgid并添加msgstr
                msgid_pattern = f'msgid "{chinese}"'
                if msgid_pattern in content and 'msgstr ""' in content:
                    content = content.replace(
                        f'msgid "{chinese}"\nmsgstr ""',
                        f'msgid "{chinese}"\nmsgstr "{translation}"'
                    )
            
            # 写回文件
            with open(translations_path, 'w', encoding='utf-8') as f:
                f.write(content)
                
            print(f"  ✅ {LANGUAGES[lang_code]} 翻译内容已添加")
            
        except Exception as e:
            print(f"  ⚠️ 处理 {LANGUAGES[lang_code]} 翻译时出错: {e}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("""
🌐 QACMF 翻译管理工具

使用方法:
  python manage_translations.py extract          # 提取消息
  python manage_translations.py init <lang>      # 初始化语言
  python manage_translations.py update           # 更新翻译
  python manage_translations.py compile          # 编译翻译
  python manage_translations.py create-all       # 创建所有翻译

支持的语言:
""")
        for code, name in LANGUAGES.items():
            print(f"  {code}: {name}")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == 'extract':
        extract_messages()
    elif command == 'init' and len(sys.argv) > 2:
        init_language(sys.argv[2])
    elif command == 'update':
        update_translations()
    elif command == 'compile':
        compile_translations()
    elif command == 'create-all':
        create_translations()
    else:
        print("❌ 无效的命令")
        sys.exit(1) 