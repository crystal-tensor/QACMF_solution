// 国际化 (i18n) 系统
class I18n {
    constructor() {
        this.currentLanguage = 'en';
        this.translations = {};
        this.flagMap = {
        };
        this.init();
    }

    init() {
        // 加载翻译文件
        this.loadTranslations();

        // 检测用户语言偏好
        this.detectLanguage();

        // 初始化界面
        this.updateUI();

        // 绑定事件
        this.bindEvents();
    }

    loadTranslations() {
        // 英语翻译
        this.translations.en = {
            // 页面基础
            'page.title': 'QACMF - Quantum-Safe Cryptographic Migration Framework',
            'page.description': 'Professional quantum-safe cryptographic migration solutions for enterprises. Secure your digital infrastructure against quantum threats.',

            // 导航栏
            'nav.brand': 'QACMF',
            'nav.home': 'Home',
            'nav.features': 'Features',
            'nav.products': 'Products',
            'nav.contact': 'Contact',
            'nav.get-started': 'Get Started',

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

            // 英雄区域
            'hero.title': 'Quantum-Safe Cryptographic Migration Framework',
            'hero.subtitle': 'Protect your digital infrastructure against quantum threats with our advanced multi-level pluggable algorithm hot-loading system.',
            'hero.learn-more': 'Learn More',

            // 特性区域
            'features.title': 'Why Choose QACMF?',
            'features.subtitle': 'Advanced quantum-safe cryptographic solutions for modern enterprises',
            'features.pluggable.title': 'Multi-Level Pluggable',
            'features.pluggable.desc': 'Hot-swappable cryptographic algorithms with zero downtime deployment and seamless integration.',
            'features.quantum.title': 'Quantum-Resistant',
            'features.quantum.desc': 'NIST-approved post-quantum cryptographic algorithms to protect against future quantum attacks.',
            'features.performance.title': 'High Performance',
            'features.performance.desc': 'Optimized algorithms with minimal performance impact and enterprise-grade scalability.',
            'features.security.title': 'Enterprise Security',
            'features.security.desc': 'Military-grade security with comprehensive audit trails and compliance certifications.',
            'features.integration.title': 'Easy Integration',
            'features.integration.desc': 'RESTful APIs and SDKs for seamless integration with existing infrastructure and applications.',
            'features.support.title': '24/7 Support',
            'features.support.desc': 'Round-the-clock technical support with dedicated account management and training resources.',

            // 产品区域
            'products.title': 'Our Solutions',
            'products.subtitle': 'Comprehensive quantum-safe cryptographic solutions for every need',
            'products.user.title': 'User Portal',
            'products.user.subtitle': 'For End Users & Organizations',
            'products.user.feature1': 'Algorithm Migration Tools',
            'products.user.feature2': 'Deployment Management',
            'products.user.feature3': 'Security Monitoring',
            'products.user.feature4': 'Compliance Reports',
            'products.user.feature5': '24/7 Support',
            'products.developer.title': 'Developer Platform',
            'products.developer.subtitle': 'For Developers & Integrators',
            'products.developer.feature1': 'Algorithm Development Kit',
            'products.developer.feature2': 'Testing & Validation',
            'products.developer.feature3': 'API Documentation',
            'products.developer.feature4': 'Code Samples & SDKs',
            'products.developer.feature5': 'Community Support',
            'products.admin.title': 'Admin Console',
            'products.admin.subtitle': 'For System Administrators',
            'products.admin.feature1': 'System Management',
            'products.admin.feature2': 'User Administration',
            'products.admin.feature3': 'Security Analytics',
            'products.admin.feature4': 'Audit & Compliance',
            'products.admin.feature5': 'Advanced Configuration',

            // 页脚
            'footer.company': 'Shanghai WaveFunction Information Technology Co., Ltd.',
            'footer.description': 'Leading provider of quantum-safe cryptographic solutions for enterprise digital transformation.',
            'footer.api-docs': 'API Documentation',
            'footer.resources': 'Resources',
            'footer.documentation': 'Documentation',
            'footer.contact': 'Contact',
            'footer.location': 'Shanghai, China',
            'footer.copyright': '© 2024 Shanghai WaveFunction Information Technology Co., Ltd. All rights reserved.',
        };

        // 中文翻译
        this.translations.zh = {
            'page.title': 'QACMF - 抗量子密码迁移框架',
            'page.description': '为企业提供专业的抗量子密码迁移解决方案，保护您的数字基础设施免受量子威胁。',

            'nav.brand': 'QACMF',
            'nav.home': '首页',
            'nav.features': '特性',
            'nav.products': '产品',
            'nav.contact': '联系我们',
            'nav.get-started': '开始使用',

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

            'hero.title': '抗量子密码迁移框架',
            'hero.subtitle': '通过我们先进的多级联可插拔算法热加载系统，保护您的数字基础设施免受量子威胁。',
            'hero.learn-more': '了解更多',

            'features.title': '为什么选择QACMF？',
            'features.subtitle': '为现代企业提供先进的抗量子密码解决方案',
            'features.pluggable.title': '多级联可插拔',
            'features.pluggable.desc': '热插拔密码算法，零停机部署和无缝集成。',
            'features.quantum.title': '抗量子攻击',
            'features.quantum.desc': 'NIST认证的后量子密码算法，防护未来量子攻击。',
            'features.performance.title': '高性能',
            'features.performance.desc': '优化算法，最小性能影响和企业级可扩展性。',
            'features.security.title': '企业级安全',
            'features.security.desc': '军用级安全，全面审计跟踪和合规认证。',
            'features.integration.title': '易于集成',
            'features.integration.desc': 'RESTful API和SDK，与现有基础设施和应用程序无缝集成。',
            'features.support.title': '24/7支持',
            'features.support.desc': '全天候技术支持，专属客户管理和培训资源。',

            'products.title': '我们的解决方案',
            'products.subtitle': '满足各种需求的全面抗量子密码解决方案',
            'products.user.title': '用户门户',
            'products.user.subtitle': '面向最终用户和组织',
            'products.user.feature1': '算法迁移工具',
            'products.user.feature2': '部署管理',
            'products.user.feature3': '安全监控',
            'products.user.feature4': '合规报告',
            'products.user.feature5': '24/7支持',
            'products.developer.title': '开发者平台',
            'products.developer.subtitle': '面向开发者和集成商',
            'products.developer.feature1': '算法开发套件',
            'products.developer.feature2': '测试与验证',
            'products.developer.feature3': 'API文档',
            'products.developer.feature4': '代码示例和SDK',
            'products.developer.feature5': '社区支持',
            'products.admin.title': '管理控制台',
            'products.admin.subtitle': '面向系统管理员',
            'products.admin.feature1': '系统管理',
            'products.admin.feature2': '用户管理',
            'products.admin.feature3': '安全分析',
            'products.admin.feature4': '审计与合规',
            'products.admin.feature5': '高级配置',

            'footer.company': '上海量粒波信息科技有限公司',
            'footer.description': '企业数字化转型抗量子密码解决方案的领先提供商。',
            'footer.api-docs': 'API文档',
            'footer.resources': '资源',
            'footer.documentation': '文档',
            'footer.contact': '联系方式',
            'footer.location': '中国上海',
            'footer.copyright': '© 2024 上海量粒波信息科技有限公司。保留所有权利。',
        };

        // 日语翻译
        this.translations.ja = {
            'page.title': 'QACMF - 量子安全暗号移行フレームワーク',
            'nav.home': 'ホーム',
            'nav.features': '機能',
            'nav.products': '製品',
            'nav.contact': 'お問い合わせ',
            'nav.get-started': '始める',
            'lang.current': '日本語',
            'hero.title': '量子安全暗号移行フレームワーク',
            'hero.subtitle': '先進的なマルチレベルプラガブルアルゴリズムホットローディングシステムで、量子脅威からデジタルインフラを保護します。',
            'hero.learn-more': '詳細を見る',
            'features.title': 'なぜQACMFを選ぶのか？',
            'features.subtitle': '現代企業向けの先進的な量子安全暗号ソリューション',
            'footer.company': '上海量粒波信息科技有限公司',
            'footer.location': '中国上海'
        };

        // 法语翻译
        this.translations.fr = {
            'page.title': 'QACMF - Framework de Migration Cryptographique Quantique-Sûr',
            'nav.home': 'Accueil',
            'nav.features': 'Fonctionnalités',
            'nav.products': 'Produits',
            'nav.contact': 'Contact',
            'nav.get-started': 'Commencer',
            'lang.current': 'Français',
            'hero.title': 'Framework de Migration Cryptographique Quantique-Sûr',
            'hero.subtitle': 'Protégez votre infrastructure numérique contre les menaces quantiques avec notre système avancé de chargement à chaud d\'algorithmes enfichables multi-niveaux.',
            'hero.learn-more': 'En Savoir Plus',
            'features.title': 'Pourquoi Choisir QACMF?',
            'features.subtitle': 'Solutions cryptographiques quantique-sûres avancées pour les entreprises modernes',
            'footer.company': 'Shanghai WaveFunction Information Technology Co., Ltd.',
            'footer.location': 'Shanghai, Chine'
        };

        // 德语翻译
        this.translations.de = {
            'nav.home': 'Startseite',
            'nav.features': 'Funktionen',
            'nav.products': 'Produkte',
            'nav.contact': 'Kontakt',
            'nav.get-started': 'Loslegen',
            'lang.current': 'Deutsch',
            'hero.title': 'Quantensicheres Kryptographisches Migrations-Framework',
            'hero.learn-more': 'Mehr Erfahren',
            'features.title': 'Warum QACMF Wählen?',
            'footer.location': 'Shanghai, China'
        };

        // 西班牙语翻译
        this.translations.es = {
            'nav.home': 'Inicio',
            'nav.features': 'Características',
            'nav.products': 'Productos',
            'nav.contact': 'Contacto',
            'nav.get-started': 'Comenzar',
            'lang.current': 'Español',
            'hero.title': 'Marco de Migración Criptográfica Cuántico-Segura',
            'hero.learn-more': 'Saber Más',
            'features.title': '¿Por Qué Elegir QACMF?',
            'footer.location': 'Shanghai, China'
        };

        // 俄语翻译
        this.translations.ru = {
            'nav.home': 'Главная',
            'nav.features': 'Возможности',
            'nav.products': 'Продукты',
            'nav.contact': 'Контакты',
            'nav.get-started': 'Начать',
            'lang.current': 'Русский',
            'hero.title': 'Квантово-Безопасная Криптографическая Миграционная Платформа',
            'hero.learn-more': 'Узнать Больше',
            'features.title': 'Почему Выбрать QACMF?',
            'footer.location': 'Шанхай, Китай'
        };

        // 韩语翻译
        this.translations.ko = {
            'nav.home': '홈',
            'nav.features': '기능',
            'nav.products': '제품',
            'nav.contact': '연락처',
            'nav.get-started': '시작하기',
            'lang.current': '한국어',
            'hero.title': '양자 안전 암호화 마이그레이션 프레임워크',
            'hero.learn-more': '더 알아보기',
            'features.title': '왜 QACMF를 선택해야 할까요?',
            'footer.location': '중국 상하이'
        };

        // 阿拉伯语翻译
        this.translations.ar = {
            'nav.home': 'الرئيسية',
            'nav.features': 'الميزات',
            'nav.products': 'المنتجات',
            'nav.contact': 'اتصل بنا',
            'nav.get-started': 'ابدأ',
            'lang.current': 'العربية',
            'hero.title': 'إطار عمل الهجرة التشفيرية الآمنة كمياً',
            'hero.learn-more': 'اعرف المزيد',
            'features.title': 'لماذا تختار QACMF؟',
            'footer.location': 'شنغهاي، الصين'
        };

        // 葡萄牙语翻译
        this.translations.pt = {
            'nav.home': 'Início',
            'nav.features': 'Recursos',
            'nav.products': 'Produtos',
            'nav.contact': 'Contato',
            'nav.get-started': 'Começar',
            'lang.current': 'Português',
            'hero.title': 'Framework de Migração Criptográfica Quântico-Segura',
            'hero.learn-more': 'Saiba Mais',
            'features.title': 'Por Que Escolher QACMF?',
            'footer.location': 'Xangai, China'
        };

        // 意大利语翻译
        this.translations.it = {
            'nav.home': 'Home',
            'nav.features': 'Caratteristiche',
            'nav.products': 'Prodotti',
            'nav.contact': 'Contatti',
            'nav.get-started': 'Inizia',
            'lang.current': 'Italiano',
            'hero.title': 'Framework di Migrazione Crittografica Quantum-Safe',
            'hero.learn-more': 'Scopri di Più',
            'features.title': 'Perché Scegliere QACMF?',
            'footer.location': 'Shanghai, Cina'
        };

        // 繁体中文翻译
        this.translations['zh-tw'] = {
            'nav.home': '首頁',
            'nav.features': '特性',
            'nav.products': '產品',
            'nav.contact': '聯絡我們',
            'nav.get-started': '開始使用',
            'lang.current': '繁體中文',
            'hero.title': '抗量子密碼遷移框架',
            'hero.learn-more': '了解更多',
            'features.title': '為什麼選擇QACMF？',
            'footer.location': '中國上海'
        };

        const setupTranslations = {
            en: ['Run the Web Console', 'Run QACMF locally to register an account, sign in and use the management console.', 'Local Setup Guide'],
            zh: ['运行 Web 管理界面', '在本地启动 QACMF 后，即可注册、登录并使用管理控制台。', '本地启动指南'],
            ja: ['Web コンソールを起動', 'ローカルで QACMF を起動すると、アカウント登録、ログイン、管理コンソールの利用ができます。', 'ローカル起動ガイド'],
            fr: ['Lancer la console Web', 'Lancez QACMF localement pour créer un compte, vous connecter et utiliser la console de gestion.', 'Guide de démarrage local'],
            de: ['Webkonsole starten', 'Starten Sie QACMF lokal, um ein Konto zu erstellen, sich anzumelden und die Verwaltungskonsole zu öffnen.', 'Anleitung zum lokalen Start'],
            es: ['Iniciar la consola web', 'Ejecute QACMF en su equipo para crear una cuenta, iniciar sesión y usar la consola de gestión.', 'Guía de inicio local'],
            ru: ['Запуск веб-консоли', 'Запустите QACMF локально, чтобы создать учётную запись, войти и открыть консоль управления.', 'Руководство по локальному запуску'],
            ko: ['웹 콘솔 실행', 'QACMF를 로컬에서 실행하면 계정을 등록하고 로그인하여 관리 콘솔을 사용할 수 있습니다.', '로컬 실행 가이드'],
            ar: ['تشغيل وحدة تحكم الويب', 'شغّل QACMF محليًا لتسجيل حساب وتسجيل الدخول واستخدام وحدة الإدارة.', 'دليل التشغيل المحلي'],
            pt: ['Iniciar o console web', 'Execute o QACMF localmente para criar uma conta, fazer login e usar o console de gerenciamento.', 'Guia de execução local'],
            it: ['Avviare la console web', 'Avvia QACMF in locale per creare un account, accedere e usare la console di gestione.', 'Guida all’avvio locale']
        };

        for (const [lang, [title, description, guide]] of Object.entries(setupTranslations)) {
            Object.assign(this.translations[lang], {
                'local.title': title,
                'local.description': description,
                'local.guide': guide
            });
        }
    }

    detectLanguage() {
        const urlLanguage = new URLSearchParams(window.location.search).get('lang');
        const savedLanguage = localStorage.getItem('qacmf_language');
        const browserLanguages = navigator.languages || [navigator.language];

        for (const language of [urlLanguage, savedLanguage, ...browserLanguages]) {
            if (!language) continue;
            const locale = language.toLowerCase();
            const code = /^zh-(tw|hk|mo|hant)(-|$)/.test(locale) ? 'zh-tw' : locale.split('-')[0];
            if (Object.hasOwn(this.translations, locale)) {
                this.currentLanguage = locale;
                return;
            }
            if (Object.hasOwn(this.translations, code)) {
                this.currentLanguage = code;
                return;
            }
        }
    }

    setLanguage(lang) {
        if (!Object.hasOwn(this.translations, lang)) return;
        this.currentLanguage = lang;
        localStorage.setItem('qacmf_language', lang);
        this.updateUI();

        const url = new URL(window.location);
        url.searchParams.set('lang', lang);
        window.history.replaceState({}, '', url);
    }

    translate(key, fallback = key) {
        return this.translations[this.currentLanguage][key] ??
            this.translations.en[key] ??
            fallback;
    }

    updateUI() {
        document.querySelectorAll('[data-i18n]').forEach(element => {
            element.textContent = this.translate(element.dataset.i18n, element.textContent);
        });

        // 更新页面标题和描述
        document.title = this.translate('page.title');
        const metaDesc = document.querySelector('meta[name="description"]');
        if (metaDesc) {
            metaDesc.content = this.translate('page.description');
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
        const languageButton = document.getElementById('languageBtn');
        const languageDropdown = document.getElementById('languageDropdown');

        function setOpen(open) {
            languageDropdown.classList.toggle('show', open);
            languageButton.setAttribute('aria-expanded', String(open));
        }

        languageButton.addEventListener('click', event => {
            event.stopPropagation();
            setOpen(!languageDropdown.classList.contains('show'));
        });

        languageDropdown.addEventListener('click', event => {
            const option = event.target.closest('.language-option');
            if (!option) return;
            this.setLanguage(option.dataset.lang);
            setOpen(false);
            languageButton.focus();
        });

        document.addEventListener('click', () => setOpen(false));
        document.addEventListener('keydown', event => {
            if (event.key === 'Escape' && languageDropdown.classList.contains('show')) {
                setOpen(false);
                languageButton.focus();
            }
        });
    }
}

window.i18n = new I18n();
