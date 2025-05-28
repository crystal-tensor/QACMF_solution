#!/usr/bin/env python3
"""
创建完整的QACMF翻译文件
包含所有超级管理员和管理员界面的翻译
"""

import os
from pathlib import Path

# 完整的翻译字典 - 包含所有界面元素
TRANSLATIONS = {
    'en': {
        # 基础操作
        '登录': 'Login',
        '用户名': 'Username', 
        '密码': 'Password',
        '注销': 'Logout',
        '退出登录': 'Logout',
        '个人资料': 'Profile',
        '抗量子密码迁移框架': 'Quantum-Resistant Cryptographic Migration Framework',
        
        # 导航菜单
        '仪表板': 'Dashboard',
        '系统管理': 'System Management',
        '用户管理': 'User Management',
        '算法库': 'Algorithm Library',
        '我的提交': 'My Submissions',
        '部署管理': 'Deployment Management',
        '算法审批': 'Algorithm Approval',
        '审计日志': 'Audit Logs',
        
        # 管理员仪表板专用
        '管理员仪表板': 'Administrator Dashboard',
        '超级管理员控制中心': 'Super Administrator Control Center',
        '总用户数': 'Total Users',
        '活跃用户': 'Active Users',
        '待审核算法': 'Pending Algorithms',
        '总部署数': 'Total Deployments',
        '系统状态': 'System Status',
        '系统运行正常': 'System Running Normally',
        '系统需要关注': 'System Needs Attention',
        '内存': 'Memory',
        '磁盘': 'Disk',
        '最近活动': 'Recent Activity',
        '用户本周登录': 'User Logins This Week',
        '算法本周提交': 'Algorithm Submissions This Week',
        '快捷操作': 'Quick Actions',
        '创建用户': 'Create User',
        '待处理事项': 'Pending Items',
        '处理': 'Handle',
        '最近活动日志': 'Recent Activity Logs',
        '时间': 'Time',
        '用户': 'User',
        '操作': 'Action',
        '资源': 'Resource',
        '系统': 'System',
        '查看全部日志': 'View All Logs',
        '暂无日志记录': 'No log records',
        
        # 系统管理页面
        '系统诊断': 'System Diagnostics',
        '服务管理': 'Service Management',
        'CPU使用率': 'CPU Usage',
        '内存使用率': 'Memory Usage',
        '磁盘使用率': 'Disk Usage',
        '系统运行时间': 'System Uptime',
        '算法迁移': 'Algorithm Migration',
        '备份恢复': 'Backup & Recovery',
        '维护模式': 'Maintenance Mode',
        '安全设置': 'Security Settings',
        '语言设置': 'Language Settings',
        '创建备份': 'Create Backup',
        
        # 基础操作词汇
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
        
        # 状态词汇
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
        '健康': 'Healthy',
        '需要关注': 'Needs Attention',
        
        # 开发者功能
        '开发者': 'Developer',
        '提交算法': 'Submit Algorithm',
        '测试算法': 'Test Algorithm',
        '开发者门户': 'Developer Portal',
        
        # 用户功能
        '普通用户': 'Regular User',
        '创建部署': 'Create Deployment',
        '管理员': 'Administrator',
        '超级管理员': 'Super Administrator',
        
        # 数据显示
        '暂无部署记录': 'No deployment records',
        '暂无提交记录': 'No submission records',
        '可用算法': 'Available Algorithms',
        '浏览算法库': 'Browse Algorithm Library',
        '管理部署': 'Manage Deployments',
        '最近部署': 'Recent Deployments',
        '部署名称': 'Deployment Name',
        '算法': 'Algorithm',
        '创建时间': 'Created Time',
        '立即部署': 'Deploy Now',
        '查看详情': 'View Details',
        '创建第一个部署': 'Create First Deployment',
        '新建部署': 'New Deployment',
        
        # 筛选选项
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
        
        # 消息提示
        '算法提交成功，等待审核': 'Algorithm submitted successfully, awaiting review',
        '提交新算法': 'Submit New Algorithm',
        '搜索算法名称': 'Search Algorithm Name',
        '返回列表': 'Back to List',
        '提交第一个算法': 'Submit First Algorithm',
        '算法已批准': 'Algorithm approved',
        '算法已拒绝': 'Algorithm rejected',
        '已要求修改': 'Revision requested',
        '权限不足': 'Insufficient permissions',
        '没有找到待审核的算法': 'No algorithms pending review found',
        
        # API和技术
        'API密钥': 'API Keys',
        '今日API调用': 'API Calls Today',
        '算法迁移页面': 'Algorithm Migration',
        '算法迁移说明': 'Algorithm Migration Guide',
        '选择需要迁移的部署，系统将帮助您安全地从当前算法迁移到新的抗量子算法。': 'Select deployments to migrate. The system will help you safely migrate from current algorithms to new quantum-resistant algorithms.',
        '当前算法': 'Current Algorithm',
        '开始迁移': 'Start Migration',
        '没有可迁移的部署': 'No deployments available for migration',
        '请先创建一些部署，然后再进行算法迁移。': 'Please create some deployments first, then proceed with algorithm migration.',
    },
    
    'ja': {
        # 基础操作
        '登录': 'ログイン',
        '用户名': 'ユーザー名',
        '密码': 'パスワード',
        '注销': 'ログアウト',
        '退出登录': 'ログアウト',
        '个人资料': 'プロフィール',
        '抗量子密码迁移框架': '耐量子暗号移行フレームワーク',
        
        # 导航菜单
        '仪表板': 'ダッシュボード',
        '系统管理': 'システム管理',
        '用户管理': 'ユーザー管理',
        '算法库': 'アルゴリズムライブラリ',
        '我的提交': '私の提出',
        '部署管理': 'デプロイメント管理',
        '算法审批': 'アルゴリズム承認',
        '审计日志': '監査ログ',
        
        # 管理员仪表板专用
        '管理员仪表板': '管理者ダッシュボード',
        '超级管理员控制中心': 'スーパー管理者コントロールセンター',
        '总用户数': '総ユーザー数',
        '活跃用户': 'アクティブユーザー',
        '待审核算法': '審査待ちアルゴリズム',
        '总部署数': '総デプロイメント数',
        '系统状态': 'システム状態',
        '系统运行正常': 'システム正常稼働中',
        '系统需要关注': 'システム要注意',
        '内存': 'メモリ',
        '磁盘': 'ディスク',
        '最近活动': '最近の活動',
        '用户本周登录': '今週のユーザーログイン',
        '算法本周提交': '今週のアルゴリズム提出',
        '快捷操作': 'クイックアクション',
        '创建用户': 'ユーザー作成',
        '待处理事项': '処理待ち項目',
        '处理': '処理',
        '最近活动日志': '最近の活動ログ',
        '时间': '時間',
        '用户': 'ユーザー',
        '操作': '操作',
        '资源': 'リソース',
        '系统': 'システム',
        '查看全部日志': 'すべてのログを表示',
        '暂无日志记录': 'ログ記録なし',
        
        # 系统管理
        '系统诊断': 'システム診断',
        '服务管理': 'サービス管理',
        'CPU使用率': 'CPU使用率',
        '内存使用率': 'メモリ使用率',
        '磁盘使用率': 'ディスク使用率',
        '系统运行时间': 'システム稼働時間',
        '创建备份': 'バックアップ作成',
        
        # 基础操作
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
        '开发者': '開発者',
        '管理员': '管理者',
        '超级管理员': 'スーパー管理者'
    },
    
    'fr': {
        # 基础操作
        '登录': 'Connexion',
        '用户名': "Nom d'utilisateur",
        '密码': 'Mot de passe',
        '注销': 'Déconnexion',
        '退出登录': 'Déconnexion',
        '个人资料': 'Profil',
        '抗量子密码迁移框架': 'Framework de Migration Cryptographique Post-Quantique',
        
        # 导航菜单
        '仪表板': 'Tableau de bord',
        '系统管理': 'Gestion système',
        '用户管理': 'Gestion des utilisateurs',
        '算法库': 'Bibliothèque d\'algorithmes',
        '我的提交': 'Mes soumissions',
        '部署管理': 'Gestion du déploiement',
        '算法审批': 'Approbation d\'algorithme',
        '审计日志': 'Journaux d\'audit',
        
        # 管理员仪表板专用
        '管理员仪表板': 'Tableau de bord administrateur',
        '超级管理员控制中心': 'Centre de contrôle super administrateur',
        '总用户数': 'Nombre total d\'utilisateurs',
        '活跃用户': 'Utilisateurs actifs',
        '待审核算法': 'Algorithmes en attente',
        '总部署数': 'Nombre total de déploiements',
        '系统状态': 'État du système',
        '系统运行正常': 'Système fonctionne normalement',
        '系统需要关注': 'Système nécessite attention',
        '内存': 'Mémoire',
        '磁盘': 'Disque',
        '最近活动': 'Activité récente',
        '快捷操作': 'Actions rapides',
        '创建用户': 'Créer un utilisateur',
        '待处理事项': 'Éléments en attente',
        '处理': 'Traiter',
        '最近活动日志': 'Journaux d\'activité récents',
        '时间': 'Temps',
        '用户': 'Utilisateur',
        '操作': 'Action',
        '资源': 'Ressource',
        '系统': 'Système',
        '查看全部日志': 'Voir tous les journaux',
        '暂无日志记录': 'Aucun enregistrement de journal',
        
        # 系统管理
        '系统诊断': 'Diagnostic système',
        '服务管理': 'Gestion des services',
        'CPU使用率': 'Utilisation CPU',
        '内存使用率': 'Utilisation mémoire',
        '磁盘使用率': 'Utilisation disque',
        '系统运行时间': 'Temps de fonctionnement',
        '创建备份': 'Créer une sauvegarde',
        
        # 基础操作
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
        '开发者': 'Développeur',
        '管理员': 'Administrateur',
        '超级管理员': 'Super administrateur'
    }
}

def create_po_file(lang_code, translations):
    """创建完整的.po文件"""
    
    po_dir = Path(f'src/qacmf/web/translations/{lang_code}/LC_MESSAGES')
    po_dir.mkdir(parents=True, exist_ok=True)
    po_file = po_dir / 'messages.po'
    
    # 创建.po文件内容
    po_content = f'''# QACMF {lang_code.upper()} Translation
# Generated automatically - Complete version
msgid ""
msgstr ""
"Content-Type: text/plain; charset=UTF-8\\n"
"Language: {lang_code}\\n"
"MIME-Version: 1.0\\n"
"Content-Transfer-Encoding: 8bit\\n"

'''
    
    # 添加翻译条目
    for chinese, translation in translations.items():
        # 转义特殊字符
        chinese_escaped = chinese.replace('"', '\\"')
        translation_escaped = translation.replace('"', '\\"')
        
        po_content += f'''msgid "{chinese_escaped}"
msgstr "{translation_escaped}"

'''
    
    # 写入文件
    with open(po_file, 'w', encoding='utf-8') as f:
        f.write(po_content)
    
    print(f"✅ 创建 {lang_code} 翻译文件: {po_file} ({len(translations)} 条翻译)")

def main():
    """主函数"""
    print("🌐 创建完整的QACMF翻译文件...")
    print("包含所有管理员和超级管理员界面翻译")
    
    for lang_code, translations in TRANSLATIONS.items():
        create_po_file(lang_code, translations)
    
    # 编译所有翻译文件
    print("\n🔨 编译翻译文件...")
    os.system('pybabel compile -d src/qacmf/web/translations')
    
    print("\n✅ 所有翻译文件创建完成！")
    print("🎯 现在支持:")
    for lang_code, translations in TRANSLATIONS.items():
        lang_name = {'en': 'English', 'ja': '日本語', 'fr': 'Français'}[lang_code]
        print(f"  - {lang_name}: {len(translations)} 条翻译")

if __name__ == '__main__':
    main() 