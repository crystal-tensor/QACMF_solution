// QACMF 通用国际化系统
class QACMFInternationalization {
    constructor() {
        this.currentLanguage = 'en';
        this.translations = {};
        this.countryLanguageMap = {
            'US': 'en', 'GB': 'en', 'AU': 'en', 'CA': 'en', 'NZ': 'en',
            'CN': 'zh', 'SG': 'zh', 'HK': 'zh', 'MO': 'zh',
            'TW': 'zh-tw',
            'JP': 'ja',
            'FR': 'fr', 'BE': 'fr', 'CH': 'fr', 'LU': 'fr',
            'DE': 'de', 'AT': 'de',
            'ES': 'es', 'MX': 'es', 'AR': 'es', 'CO': 'es', 'PE': 'es',
            'RU': 'ru', 'BY': 'ru', 'KZ': 'ru',
            'KR': 'ko',
            'SA': 'ar', 'AE': 'ar', 'EG': 'ar', 'JO': 'ar', 'LB': 'ar',
            'BR': 'pt', 'PT': 'pt',
            'IT': 'it', 'SM': 'it', 'VA': 'it'
        };
        this.flagMap = {
            'en': '🇺🇸', 'zh': '🇨🇳', 'zh-tw': '🇹🇼', 'ja': '🇯🇵',
            'fr': '🇫🇷', 'de': '🇩🇪', 'es': '🇪🇸', 'ru': '🇷🇺',
            'ko': '🇰🇷', 'ar': '🇸🇦', 'pt': '🇧🇷', 'it': '🇮🇹'
        };
        this.init();
    }

    async init() {
        // 加载翻译文件
        await this.loadTranslations();
        
        // 检测用户语言偏好
        this.detectLanguage();
        
        // 初始化界面
        this.updateUI();
        
        // 绑定事件
        this.bindEvents();
    }

    async loadTranslations() {
        // 通用翻译
        this.translations.en = {
            // 通用
            'common.loading': 'Loading...',
            'common.save': 'Save',
            'common.cancel': 'Cancel',
            'common.delete': 'Delete',
            'common.edit': 'Edit',
            'common.view': 'View',
            'common.search': 'Search',
            'common.filter': 'Filter',
            'common.export': 'Export',
            'common.import': 'Import',
            'common.refresh': 'Refresh',
            'common.submit': 'Submit',
            'common.reset': 'Reset',
            'common.confirm': 'Confirm',
            'common.yes': 'Yes',
            'common.no': 'No',
            'common.ok': 'OK',
            'common.close': 'Close',
            'common.back': 'Back',
            'common.next': 'Next',
            'common.previous': 'Previous',
            'common.home': 'Home',
            'common.dashboard': 'Dashboard',
            'common.settings': 'Settings',
            'common.profile': 'Profile',
            'common.logout': 'Logout',
            'common.login': 'Login',
            'common.register': 'Register',
            'common.status': 'Status',
            'common.active': 'Active',
            'common.inactive': 'Inactive',
            'common.pending': 'Pending',
            'common.approved': 'Approved',
            'common.rejected': 'Rejected',
            'common.success': 'Success',
            'common.error': 'Error',
            'common.warning': 'Warning',
            'common.info': 'Information',
            
            // 导航
            'nav.dashboard': 'Dashboard',
            'nav.algorithms': 'Algorithms',
            'nav.migration': 'Migration',
            'nav.deployments': 'Deployments',
            'nav.submissions': 'Submissions',
            'nav.documentation': 'Documentation',
            'nav.system': 'System Management',
            'nav.users': 'User Management',
            'nav.analytics': 'Analytics',
            'nav.logs': 'Logs',
            'nav.settings': 'Settings',
            
            // 语言选择
            'lang.current': 'English',
            'lang.en': 'English',
            'lang.zh': '中文',
            'lang.ja': '日本語',
            'lang.fr': 'Français',
            'lang.de': 'Deutsch',
            'lang.es': 'Español',
            'lang.ru': 'Русский',
            'lang.ko': '한국어',
            'lang.ar': 'العربية',
            'lang.pt': 'Português',
            'lang.it': 'Italiano',
            'lang.zh-tw': '繁體中文',
            
            // 用户页面
            'user.dashboard.title': 'User Dashboard',
            'user.dashboard.welcome': 'Welcome to QACMF User Portal',
            'user.dashboard.overview': 'System Overview',
            'user.dashboard.recent-activities': 'Recent Activities',
            'user.algorithms.title': 'Algorithm Library',
            'user.algorithms.available': 'Available Algorithms',
            'user.algorithms.search': 'Search Algorithms',
            'user.algorithms.category': 'Category',
            'user.algorithms.status': 'Status',
            'user.algorithms.actions': 'Actions',
            'user.migration.title': 'Migration Tools',
            'user.migration.start': 'Start Migration',
            'user.migration.progress': 'Migration Progress',
            'user.deployments.title': 'Deployments',
            'user.deployments.active': 'Active Deployments',
            'user.deployments.history': 'Deployment History',
            
            // 开发者页面
            'developer.dashboard.title': 'Developer Dashboard',
            'developer.dashboard.welcome': 'Welcome to QACMF Developer Platform',
            'developer.submissions.title': 'Algorithm Submissions',
            'developer.submissions.new': 'New Submission',
            'developer.submissions.pending': 'Pending Review',
            'developer.submissions.approved': 'Approved',
            'developer.submissions.rejected': 'Rejected',
            'developer.submit.title': 'Submit New Algorithm',
            'developer.submit.name': 'Algorithm Name',
            'developer.submit.description': 'Description',
            'developer.submit.category': 'Category',
            'developer.submit.file': 'Upload File',
            'developer.documentation.title': 'API Documentation',
            'developer.documentation.getting-started': 'Getting Started',
            'developer.documentation.api-reference': 'API Reference',
            
            // 超级管理员页面
            'admin.system.title': 'System Management',
            'admin.system.overview': 'System Overview',
            'admin.system.performance': 'Performance Metrics',
            'admin.system.security': 'Security Status',
            'admin.system.maintenance': 'Maintenance',
            'admin.users.title': 'User Management',
            'admin.users.total': 'Total Users',
            'admin.users.active': 'Active Users',
            'admin.users.pending': 'Pending Approval',
            'admin.analytics.title': 'Analytics Dashboard',
            'admin.analytics.usage': 'Usage Statistics',
            'admin.analytics.performance': 'Performance Analytics',
            'admin.logs.title': 'System Logs',
            'admin.logs.security': 'Security Logs',
            'admin.logs.audit': 'Audit Trail',
            'admin.settings.title': 'System Settings',
            'admin.settings.general': 'General Settings',
            'admin.settings.security': 'Security Settings',
            
            // 表单和输入
            'form.name': 'Name',
            'form.email': 'Email',
            'form.password': 'Password',
            'form.confirm-password': 'Confirm Password',
            'form.description': 'Description',
            'form.category': 'Category',
            'form.type': 'Type',
            'form.version': 'Version',
            'form.author': 'Author',
            'form.date': 'Date',
            'form.size': 'Size',
            'form.file': 'File',
            'form.upload': 'Upload',
            'form.download': 'Download',
            
            // 消息和通知
            'message.success.saved': 'Successfully saved',
            'message.success.deleted': 'Successfully deleted',
            'message.success.updated': 'Successfully updated',
            'message.error.failed': 'Operation failed',
            'message.error.not-found': 'Item not found',
            'message.error.permission': 'Permission denied',
            'message.confirm.delete': 'Are you sure you want to delete this item?',
            'message.confirm.logout': 'Are you sure you want to logout?',
            
            // 时间和日期
            'time.now': 'Now',
            'time.today': 'Today',
            'time.yesterday': 'Yesterday',
            'time.last-week': 'Last Week',
            'time.last-month': 'Last Month',
            'time.minutes-ago': 'minutes ago',
            'time.hours-ago': 'hours ago',
            'time.days-ago': 'days ago'
        };

        // 中文翻译
        this.translations.zh = {
            // 通用
            'common.loading': '加载中...',
            'common.save': '保存',
            'common.cancel': '取消',
            'common.delete': '删除',
            'common.edit': '编辑',
            'common.view': '查看',
            'common.search': '搜索',
            'common.filter': '筛选',
            'common.export': '导出',
            'common.import': '导入',
            'common.refresh': '刷新',
            'common.submit': '提交',
            'common.reset': '重置',
            'common.confirm': '确认',
            'common.yes': '是',
            'common.no': '否',
            'common.ok': '确定',
            'common.close': '关闭',
            'common.back': '返回',
            'common.next': '下一步',
            'common.previous': '上一步',
            'common.home': '首页',
            'common.dashboard': '仪表板',
            'common.settings': '设置',
            'common.profile': '个人资料',
            'common.logout': '退出登录',
            'common.login': '登录',
            'common.register': '注册',
            'common.status': '状态',
            'common.active': '活跃',
            'common.inactive': '非活跃',
            'common.pending': '待处理',
            'common.approved': '已批准',
            'common.rejected': '已拒绝',
            'common.success': '成功',
            'common.error': '错误',
            'common.warning': '警告',
            'common.info': '信息',
            
            // 导航
            'nav.dashboard': '仪表板',
            'nav.algorithms': '算法库',
            'nav.migration': '迁移工具',
            'nav.deployments': '部署管理',
            'nav.submissions': '算法提交',
            'nav.documentation': '文档',
            'nav.system': '系统管理',
            'nav.users': '用户管理',
            'nav.analytics': '数据分析',
            'nav.logs': '日志管理',
            'nav.settings': '系统设置',
            
            // 语言选择
            'lang.current': '中文',
            'lang.en': 'English',
            'lang.zh': '中文',
            'lang.ja': '日本語',
            'lang.fr': 'Français',
            'lang.de': 'Deutsch',
            'lang.es': 'Español',
            'lang.ru': 'Русский',
            'lang.ko': '한국어',
            'lang.ar': 'العربية',
            'lang.pt': 'Português',
            'lang.it': 'Italiano',
            'lang.zh-tw': '繁體中文',
            
            // 用户页面
            'user.dashboard.title': '用户仪表板',
            'user.dashboard.welcome': '欢迎使用QACMF用户门户',
            'user.dashboard.overview': '系统概览',
            'user.dashboard.recent-activities': '最近活动',
            'user.algorithms.title': '算法库',
            'user.algorithms.available': '可用算法',
            'user.algorithms.search': '搜索算法',
            'user.algorithms.category': '类别',
            'user.algorithms.status': '状态',
            'user.algorithms.actions': '操作',
            'user.migration.title': '迁移工具',
            'user.migration.start': '开始迁移',
            'user.migration.progress': '迁移进度',
            'user.deployments.title': '部署管理',
            'user.deployments.active': '活跃部署',
            'user.deployments.history': '部署历史',
            
            // 开发者页面
            'developer.dashboard.title': '开发者仪表板',
            'developer.dashboard.welcome': '欢迎使用QACMF开发者平台',
            'developer.submissions.title': '算法提交',
            'developer.submissions.new': '新提交',
            'developer.submissions.pending': '待审核',
            'developer.submissions.approved': '已批准',
            'developer.submissions.rejected': '已拒绝',
            'developer.submit.title': '提交新算法',
            'developer.submit.name': '算法名称',
            'developer.submit.description': '描述',
            'developer.submit.category': '类别',
            'developer.submit.file': '上传文件',
            'developer.documentation.title': 'API文档',
            'developer.documentation.getting-started': '快速开始',
            'developer.documentation.api-reference': 'API参考',
            
            // 超级管理员页面
            'admin.system.title': '系统管理',
            'admin.system.overview': '系统概览',
            'admin.system.performance': '性能指标',
            'admin.system.security': '安全状态',
            'admin.system.maintenance': '系统维护',
            'admin.users.title': '用户管理',
            'admin.users.total': '总用户数',
            'admin.users.active': '活跃用户',
            'admin.users.pending': '待批准',
            'admin.analytics.title': '数据分析仪表板',
            'admin.analytics.usage': '使用统计',
            'admin.analytics.performance': '性能分析',
            'admin.logs.title': '系统日志',
            'admin.logs.security': '安全日志',
            'admin.logs.audit': '审计跟踪',
            'admin.settings.title': '系统设置',
            'admin.settings.general': '常规设置',
            'admin.settings.security': '安全设置',
            
            // 表单和输入
            'form.name': '名称',
            'form.email': '邮箱',
            'form.password': '密码',
            'form.confirm-password': '确认密码',
            'form.description': '描述',
            'form.category': '类别',
            'form.type': '类型',
            'form.version': '版本',
            'form.author': '作者',
            'form.date': '日期',
            'form.size': '大小',
            'form.file': '文件',
            'form.upload': '上传',
            'form.download': '下载',
            
            // 消息和通知
            'message.success.saved': '保存成功',
            'message.success.deleted': '删除成功',
            'message.success.updated': '更新成功',
            'message.error.failed': '操作失败',
            'message.error.not-found': '未找到项目',
            'message.error.permission': '权限不足',
            'message.confirm.delete': '确定要删除此项目吗？',
            'message.confirm.logout': '确定要退出登录吗？',
            
            // 时间和日期
            'time.now': '现在',
            'time.today': '今天',
            'time.yesterday': '昨天',
            'time.last-week': '上周',
            'time.last-month': '上月',
            'time.minutes-ago': '分钟前',
            'time.hours-ago': '小时前',
            'time.days-ago': '天前'
        };

        // 日语翻译
        this.translations.ja = {
            'common.loading': '読み込み中...',
            'common.save': '保存',
            'common.cancel': 'キャンセル',
            'common.delete': '削除',
            'common.dashboard': 'ダッシュボード',
            'lang.current': '日本語',
            'user.dashboard.title': 'ユーザーダッシュボード',
            'user.dashboard.welcome': 'QACMFユーザーポータルへようこそ',
            'developer.dashboard.title': '開発者ダッシュボード',
            'developer.dashboard.welcome': 'QACMF開発者プラットフォームへようこそ',
            'admin.system.title': 'システム管理'
        };

        // 法语翻译
        this.translations.fr = {
            'common.loading': 'Chargement...',
            'common.save': 'Enregistrer',
            'common.cancel': 'Annuler',
            'common.delete': 'Supprimer',
            'common.dashboard': 'Tableau de bord',
            'lang.current': 'Français',
            'user.dashboard.title': 'Tableau de bord utilisateur',
            'user.dashboard.welcome': 'Bienvenue sur le portail utilisateur QACMF',
            'developer.dashboard.title': 'Tableau de bord développeur',
            'developer.dashboard.welcome': 'Bienvenue sur la plateforme développeur QACMF',
            'admin.system.title': 'Gestion du système'
        };

        // 德语翻译
        this.translations.de = {
            'common.loading': 'Laden...',
            'common.save': 'Speichern',
            'common.cancel': 'Abbrechen',
            'common.delete': 'Löschen',
            'common.dashboard': 'Dashboard',
            'lang.current': 'Deutsch',
            'user.dashboard.title': 'Benutzer-Dashboard',
            'user.dashboard.welcome': 'Willkommen im QACMF-Benutzerportal',
            'developer.dashboard.title': 'Entwickler-Dashboard',
            'developer.dashboard.welcome': 'Willkommen auf der QACMF-Entwicklerplattform',
            'admin.system.title': 'Systemverwaltung'
        };

        // 西班牙语翻译
        this.translations.es = {
            'common.loading': 'Cargando...',
            'common.save': 'Guardar',
            'common.cancel': 'Cancelar',
            'common.delete': 'Eliminar',
            'common.dashboard': 'Panel de control',
            'lang.current': 'Español',
            'user.dashboard.title': 'Panel de usuario',
            'user.dashboard.welcome': 'Bienvenido al portal de usuario QACMF',
            'developer.dashboard.title': 'Panel de desarrollador',
            'developer.dashboard.welcome': 'Bienvenido a la plataforma de desarrollador QACMF',
            'admin.system.title': 'Gestión del sistema'
        };

        // 俄语翻译
        this.translations.ru = {
            'common.loading': 'Загрузка...',
            'common.save': 'Сохранить',
            'common.cancel': 'Отмена',
            'common.delete': 'Удалить',
            'common.dashboard': 'Панель управления',
            'lang.current': 'Русский',
            'user.dashboard.title': 'Панель пользователя',
            'user.dashboard.welcome': 'Добро пожаловать в пользовательский портал QACMF',
            'developer.dashboard.title': 'Панель разработчика',
            'developer.dashboard.welcome': 'Добро пожаловать на платформу разработчика QACMF',
            'admin.system.title': 'Управление системой'
        };

        // 韩语翻译
        this.translations.ko = {
            'common.loading': '로딩 중...',
            'common.save': '저장',
            'common.cancel': '취소',
            'common.delete': '삭제',
            'common.dashboard': '대시보드',
            'lang.current': '한국어',
            'user.dashboard.title': '사용자 대시보드',
            'user.dashboard.welcome': 'QACMF 사용자 포털에 오신 것을 환영합니다',
            'developer.dashboard.title': '개발자 대시보드',
            'developer.dashboard.welcome': 'QACMF 개발자 플랫폼에 오신 것을 환영합니다',
            'admin.system.title': '시스템 관리'
        };

        // 阿拉伯语翻译
        this.translations.ar = {
            'common.loading': 'جاري التحميل...',
            'common.save': 'حفظ',
            'common.cancel': 'إلغاء',
            'common.delete': 'حذف',
            'common.dashboard': 'لوحة التحكم',
            'lang.current': 'العربية',
            'user.dashboard.title': 'لوحة تحكم المستخدم',
            'user.dashboard.welcome': 'مرحباً بك في بوابة المستخدم QACMF',
            'developer.dashboard.title': 'لوحة تحكم المطور',
            'developer.dashboard.welcome': 'مرحباً بك في منصة المطور QACMF',
            'admin.system.title': 'إدارة النظام'
        };

        // 葡萄牙语翻译
        this.translations.pt = {
            'common.loading': 'Carregando...',
            'common.save': 'Salvar',
            'common.cancel': 'Cancelar',
            'common.delete': 'Excluir',
            'common.dashboard': 'Painel',
            'lang.current': 'Português',
            'user.dashboard.title': 'Painel do usuário',
            'user.dashboard.welcome': 'Bem-vindo ao portal do usuário QACMF',
            'developer.dashboard.title': 'Painel do desenvolvedor',
            'developer.dashboard.welcome': 'Bem-vindo à plataforma do desenvolvedor QACMF',
            'admin.system.title': 'Gerenciamento do sistema'
        };

        // 意大利语翻译
        this.translations.it = {
            'common.loading': 'Caricamento...',
            'common.save': 'Salva',
            'common.cancel': 'Annulla',
            'common.delete': 'Elimina',
            'common.dashboard': 'Dashboard',
            'lang.current': 'Italiano',
            'user.dashboard.title': 'Dashboard utente',
            'user.dashboard.welcome': 'Benvenuto nel portale utente QACMF',
            'developer.dashboard.title': 'Dashboard sviluppatore',
            'developer.dashboard.welcome': 'Benvenuto nella piattaforma sviluppatore QACMF',
            'admin.system.title': 'Gestione sistema'
        };

        // 繁体中文翻译
        this.translations['zh-tw'] = {
            'common.loading': '載入中...',
            'common.save': '儲存',
            'common.cancel': '取消',
            'common.delete': '刪除',
            'common.dashboard': '儀表板',
            'lang.current': '繁體中文',
            'user.dashboard.title': '使用者儀表板',
            'user.dashboard.welcome': '歡迎使用QACMF使用者入口',
            'developer.dashboard.title': '開發者儀表板',
            'developer.dashboard.welcome': '歡迎使用QACMF開發者平台',
            'admin.system.title': '系統管理'
        };
    }

    detectLanguage() {
        // 1. 检查URL参数
        const urlParams = new URLSearchParams(window.location.search);
        const urlLang = urlParams.get('lang');
        if (urlLang && this.translations[urlLang]) {
            this.currentLanguage = urlLang;
            return;
        }

        // 2. 检查localStorage
        const savedLang = localStorage.getItem('qacmf_language');
        if (savedLang && this.translations[savedLang]) {
            this.currentLanguage = savedLang;
            return;
        }

        // 3. 检查浏览器语言
        const browserLang = navigator.language || navigator.userLanguage;
        const langCode = browserLang.split('-')[0];
        if (this.translations[langCode]) {
            this.currentLanguage = langCode;
            return;
        }

        // 4. 尝试IP地理位置检测
        this.detectLocationLanguage();
    }

    async detectLocationLanguage() {
        try {
            const response = await fetch('https://ipapi.co/json/');
            const data = await response.json();
            const countryCode = data.country_code;
            
            if (this.countryLanguageMap[countryCode]) {
                const detectedLang = this.countryLanguageMap[countryCode];
                if (this.translations[detectedLang]) {
                    this.currentLanguage = detectedLang;
                    this.updateUI();
                }
            }
        } catch (error) {
            console.log('IP地理位置检测失败，使用默认语言');
        }
    }

    setLanguage(lang) {
        if (this.translations[lang]) {
            this.currentLanguage = lang;
            localStorage.setItem('qacmf_language', lang);
            this.updateUI();
            
            // 更新URL参数
            const url = new URL(window.location);
            url.searchParams.set('lang', lang);
            window.history.replaceState({}, '', url);
        }
    }

    translate(key, fallback = key) {
        const translation = this.translations[this.currentLanguage];
        return translation && translation[key] ? translation[key] : fallback;
    }

    updateUI() {
        // 更新所有带有data-i18n属性的元素
        document.querySelectorAll('[data-i18n]').forEach(element => {
            const key = element.getAttribute('data-i18n');
            const translation = this.translate(key);
            
            if (element.tagName === 'INPUT' && element.type === 'submit') {
                element.value = translation;
            } else if (element.tagName === 'INPUT' && element.placeholder !== undefined) {
                element.placeholder = translation;
            } else {
                element.textContent = translation;
            }
        });

        // 更新页面标题
        const titleElement = document.querySelector('title[data-i18n]');
        if (titleElement) {
            const key = titleElement.getAttribute('data-i18n');
            document.title = this.translate(key);
        }

        // 更新语言选择器
        this.updateLanguageSelector();

        // 更新HTML lang属性
        document.documentElement.lang = this.currentLanguage;

        // 处理RTL语言
        if (this.currentLanguage === 'ar') {
            document.documentElement.dir = 'rtl';
            document.body.style.fontFamily = 'Arial, sans-serif';
        } else {
            document.documentElement.dir = 'ltr';
            document.body.style.fontFamily = "'Inter', sans-serif";
        }
    }

    updateLanguageSelector() {
        const currentFlag = document.getElementById('currentFlag');
        const currentLang = document.getElementById('currentLang');
        
        if (currentFlag && currentLang) {
            currentFlag.textContent = this.flagMap[this.currentLanguage] || '🌐';
            currentLang.textContent = this.translate('lang.current');
        }
    }

    bindEvents() {
        // 语言选择器事件
        const languageBtn = document.getElementById('languageBtn');
        const languageDropdown = document.getElementById('languageDropdown');
        
        if (languageBtn && languageDropdown) {
            languageBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                languageDropdown.classList.toggle('show');
            });

            // 点击语言选项
            languageDropdown.addEventListener('click', (e) => {
                const option = e.target.closest('.language-option');
                if (option) {
                    const lang = option.getAttribute('data-lang');
                    this.setLanguage(lang);
                    languageDropdown.classList.remove('show');
                }
            });

            // 点击外部关闭下拉菜单
            document.addEventListener('click', () => {
                languageDropdown.classList.remove('show');
            });
        }
    }

    // 创建语言选择器HTML
    createLanguageSelector() {
        return `
            <div class="language-selector">
                <button class="btn btn-outline-primary btn-sm" id="languageBtn">
                    <span class="flag-icon" id="currentFlag">🇺🇸</span>
                    <span id="currentLang" data-i18n="lang.current">English</span>
                    <i class="fas fa-chevron-down ms-1"></i>
                </button>
                <div class="language-dropdown" id="languageDropdown">
                    <div class="language-option" data-lang="en">
                        <span class="flag-icon">🇺🇸</span>
                        <span data-i18n="lang.en">English</span>
                    </div>
                    <div class="language-option" data-lang="zh">
                        <span class="flag-icon">🇨🇳</span>
                        <span data-i18n="lang.zh">中文</span>
                    </div>
                    <div class="language-option" data-lang="ja">
                        <span class="flag-icon">🇯🇵</span>
                        <span data-i18n="lang.ja">日本語</span>
                    </div>
                    <div class="language-option" data-lang="fr">
                        <span class="flag-icon">🇫🇷</span>
                        <span data-i18n="lang.fr">Français</span>
                    </div>
                    <div class="language-option" data-lang="de">
                        <span class="flag-icon">🇩🇪</span>
                        <span data-i18n="lang.de">Deutsch</span>
                    </div>
                    <div class="language-option" data-lang="es">
                        <span class="flag-icon">🇪🇸</span>
                        <span data-i18n="lang.es">Español</span>
                    </div>
                    <div class="language-option" data-lang="ru">
                        <span class="flag-icon">🇷🇺</span>
                        <span data-i18n="lang.ru">Русский</span>
                    </div>
                    <div class="language-option" data-lang="ko">
                        <span class="flag-icon">🇰🇷</span>
                        <span data-i18n="lang.ko">한국어</span>
                    </div>
                    <div class="language-option" data-lang="ar">
                        <span class="flag-icon">🇸🇦</span>
                        <span data-i18n="lang.ar">العربية</span>
                    </div>
                    <div class="language-option" data-lang="pt">
                        <span class="flag-icon">🇧🇷</span>
                        <span data-i18n="lang.pt">Português</span>
                    </div>
                    <div class="language-option" data-lang="it">
                        <span class="flag-icon">🇮🇹</span>
                        <span data-i18n="lang.it">Italiano</span>
                    </div>
                    <div class="language-option" data-lang="zh-tw">
                        <span class="flag-icon">🇹🇼</span>
                        <span data-i18n="lang.zh-tw">繁體中文</span>
                    </div>
                </div>
            </div>
        `;
    }
}

// 初始化国际化系统
window.qacmfI18n = new QACMFInternationalization();

// 导出全局函数
window.QACMF_I18N = {
    setLanguage: (lang) => {
        if (window.qacmfI18n) {
            window.qacmfI18n.setLanguage(lang);
        }
    },
    
    translate: (key, fallback) => {
        if (window.qacmfI18n) {
            return window.qacmfI18n.translate(key, fallback);
        }
        return fallback || key;
    },
    
    getCurrentLanguage: () => {
        return window.qacmfI18n ? window.qacmfI18n.currentLanguage : 'en';
    }
}; 