#!/usr/bin/env python3
"""
手动创建翻译文件的脚本
直接生成完整的.po文件，包含所有需要的翻译
"""

import os
from pathlib import Path

# 完整的翻译字典
TRANSLATIONS = {
    'en': {
        '登录': 'Login',
        '用户名': 'Username', 
        '密码': 'Password',
        '注销': 'Logout',
        '退出登录': 'Logout',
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
        '需修改': 'Needs Revision',
        '个人资料': 'Profile',
        '抗量子密码迁移框架': 'Quantum-Resistant Cryptographic Migration Framework',
        '健康': 'Healthy',
        '暂无部署记录': 'No deployment records',
        '暂无提交记录': 'No submission records',
        '总部署数': 'Total Deployments',
        '活跃部署': 'Active Deployments',
        '今日API调用': 'API Calls Today',
        '可用算法': 'Available Algorithms',
        '快捷操作': 'Quick Actions',
        '浏览算法库': 'Browse Algorithm Library',
        '管理部署': 'Manage Deployments',
        '最近部署': 'Recent Deployments',
        '部署名称': 'Deployment Name',
        '算法': 'Algorithm',
        '创建时间': 'Created Time',
        '操作': 'Actions',
        '立即部署': 'Deploy Now',
        '查看详情': 'View Details',
        '创建第一个部署': 'Create First Deployment',
        '新建部署': 'New Deployment',
        '所有状态': 'All Status',
        '所有类型': 'All Types',
        '对称加密': 'Symmetric Encryption',
        '非对称加密': 'Asymmetric Encryption',
        '哈希函数': 'Hash Function',
        '后量子密码': 'Post-Quantum Cryptography',
        '算法名称': 'Algorithm Name',
        '版本': 'Version',
        '类型': 'Type',
        '提交时间': 'Submission Time',
        '审核时间': 'Review Time',
        '算法提交成功，等待审核': 'Algorithm submitted successfully, awaiting review',
        '提交新算法': 'Submit New Algorithm',
        '搜索算法名称': 'Search Algorithm Name',
        '返回列表': 'Back to List',
        '测试算法': 'Test Algorithm',
        '提交第一个算法': 'Submit First Algorithm',
        '算法已批准': 'Algorithm approved',
        '算法已拒绝': 'Algorithm rejected',
        '已要求修改': 'Revision requested',
        '权限不足': 'Insufficient permissions',
        '没有找到待审核的算法': 'No algorithms pending review found',
        'API密钥': 'API Keys',
        '算法迁移页面': 'Algorithm Migration',
        '算法迁移说明': 'Algorithm Migration Guide',
        '选择需要迁移的部署，系统将帮助您安全地从当前算法迁移到新的抗量子算法。': 'Select deployments to migrate. The system will help you safely migrate from current algorithms to new quantum-resistant algorithms.',
        '当前算法': 'Current Algorithm',
        '开始迁移': 'Start Migration',
        '没有可迁移的部署': 'No deployments available for migration',
        '请先创建一些部署，然后再进行算法迁移。': 'Please create some deployments first, then proceed with algorithm migration.',
        '创建部署': 'Create Deployment',
        '需要关注': 'Needs Attention'
    },
    'ja': {
        '登录': 'ログイン',
        '用户名': 'ユーザー名',
        '密码': 'パスワード',
        '注销': 'ログアウト',
        '退出登录': 'ログアウト',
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
        '失败': '失敗',
        '个人资料': 'プロフィール',
        '抗量子密码迁移框架': '耐量子暗号移行フレームワーク'
    },
    'fr': {
        '登录': 'Connexion',
        '用户名': "Nom d'utilisateur",
        '密码': 'Mot de passe',
        '注销': 'Déconnexion',
        '退出登录': 'Déconnexion',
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
        '失败': 'Échec',
        '个人资料': 'Profil',
        '抗量子密码迁移框架': 'Framework de Migration Cryptographique Post-Quantique'
    }
}

def create_po_file(lang_code, translations):
    """创建完整的.po文件"""
    
    po_dir = Path(f'src/qacmf/web/translations/{lang_code}/LC_MESSAGES')
    po_dir.mkdir(parents=True, exist_ok=True)
    po_file = po_dir / 'messages.po'
    
    # 创建.po文件内容
    po_content = f'''# QACMF {lang_code.upper()} Translation
# Generated automatically
msgid ""
msgstr ""
"Content-Type: text/plain; charset=UTF-8\\n"
"Language: {lang_code}\\n"
"MIME-Version: 1.0\\n"
"Content-Transfer-Encoding: 8bit\\n"

'''
    
    # 添加翻译条目
    for chinese, translation in translations.items():
        po_content += f'''msgid "{chinese}"
msgstr "{translation}"

'''
    
    # 写入文件
    with open(po_file, 'w', encoding='utf-8') as f:
        f.write(po_content)
    
    print(f"✅ 创建 {lang_code} 翻译文件: {po_file}")

def main():
    """主函数"""
    print("🌐 创建手动翻译文件...")
    
    for lang_code, translations in TRANSLATIONS.items():
        create_po_file(lang_code, translations)
    
    # 编译所有翻译文件
    print("\n🔨 编译翻译文件...")
    os.system('pybabel compile -d src/qacmf/web/translations')
    
    print("\n✅ 所有翻译文件创建完成！")
    print("\n🎯 测试翻译功能:")
    os.system('python test_translations.py')

if __name__ == '__main__':
    main() 