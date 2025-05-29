// 国际化 (i18n) 系统
class I18n {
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
            'nav.register': 'Register',
            'nav.contact': 'Contact',
            'nav.login': 'Login',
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
            'hero.get-started': 'Get Started Free',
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
            'products.user.access': 'Access Portal',
            'products.developer.title': 'Developer Platform',
            'products.developer.subtitle': 'For Developers & Integrators',
            'products.developer.feature1': 'Algorithm Development Kit',
            'products.developer.feature2': 'Testing & Validation',
            'products.developer.feature3': 'API Documentation',
            'products.developer.feature4': 'Code Samples & SDKs',
            'products.developer.feature5': 'Community Support',
            'products.developer.access': 'Access Platform',
            'products.admin.title': 'Admin Console',
            'products.admin.subtitle': 'For System Administrators',
            'products.admin.feature1': 'System Management',
            'products.admin.feature2': 'User Administration',
            'products.admin.feature3': 'Security Analytics',
            'products.admin.feature4': 'Audit & Compliance',
            'products.admin.feature5': 'Advanced Configuration',
            'products.admin.access': 'Access Console',
            
            // 注册区域
            'register.title': 'Start Your Quantum-Safe Journey',
            'register.subtitle': 'Join thousands of organizations already protecting their digital assets',
            'register.first-name': 'First Name',
            'register.last-name': 'Last Name',
            'register.email': 'Email Address',
            'register.company': 'Company/Organization',
            'register.user-type': 'User Type',
            'register.select-type': 'Select User Type',
            'register.type-user': 'End User',
            'register.type-developer': 'Developer',
            'register.type-admin': 'Administrator',
            'register.country': 'Country/Region',
            'register.select-country': 'Select Country',
            'register.password': 'Password',
            'register.confirm-password': 'Confirm Password',
            'register.agree-terms': 'I agree to the Terms of Service and Privacy Policy',
            'register.submit': 'Create Account',
            'register.have-account': 'Already have an account?',
            'register.sign-in': 'Sign In',
            
            // 页脚
            'footer.company': 'Shanghai WaveFunction Information Technology Co., Ltd.',
            'footer.description': 'Leading provider of quantum-safe cryptographic solutions for enterprise digital transformation.',
            'footer.products': 'Products',
            'footer.user-portal': 'User Portal',
            'footer.developer-platform': 'Developer Platform',
            'footer.admin-console': 'Admin Console',
            'footer.api-docs': 'API Documentation',
            'footer.resources': 'Resources',
            'footer.documentation': 'Documentation',
            'footer.tutorials': 'Tutorials',
            'footer.blog': 'Blog',
            'footer.support': 'Support',
            'footer.company-nav': 'Company',
            'footer.about': 'About Us',
            'footer.careers': 'Careers',
            'footer.news': 'News',
            'footer.contact-us': 'Contact Us',
            'footer.contact': 'Contact',
            'footer.location': 'Shanghai, China',
            'footer.copyright': '© 2024 Shanghai WaveFunction Information Technology Co., Ltd. All rights reserved.',
            'footer.privacy': 'Privacy Policy',
            'footer.terms': 'Terms of Service',
            'footer.cookies': 'Cookie Policy'
        };

        // 中文翻译
        this.translations.zh = {
            'page.title': 'QACMF - 抗量子密码迁移框架',
            'page.description': '为企业提供专业的抗量子密码迁移解决方案，保护您的数字基础设施免受量子威胁。',
            
            'nav.brand': 'QACMF',
            'nav.home': '首页',
            'nav.features': '特性',
            'nav.products': '产品',
            'nav.register': '注册',
            'nav.contact': '联系我们',
            'nav.login': '登录',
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
            'hero.get-started': '免费开始',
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
            'products.user.access': '访问门户',
            'products.developer.title': '开发者平台',
            'products.developer.subtitle': '面向开发者和集成商',
            'products.developer.feature1': '算法开发套件',
            'products.developer.feature2': '测试与验证',
            'products.developer.feature3': 'API文档',
            'products.developer.feature4': '代码示例和SDK',
            'products.developer.feature5': '社区支持',
            'products.developer.access': '访问平台',
            'products.admin.title': '管理控制台',
            'products.admin.subtitle': '面向系统管理员',
            'products.admin.feature1': '系统管理',
            'products.admin.feature2': '用户管理',
            'products.admin.feature3': '安全分析',
            'products.admin.feature4': '审计与合规',
            'products.admin.feature5': '高级配置',
            'products.admin.access': '访问控制台',
            
            'register.title': '开始您的抗量子安全之旅',
            'register.subtitle': '加入已经在保护数字资产的数千家组织',
            'register.first-name': '名',
            'register.last-name': '姓',
            'register.email': '电子邮箱',
            'register.company': '公司/组织',
            'register.user-type': '用户类型',
            'register.select-type': '选择用户类型',
            'register.type-user': '最终用户',
            'register.type-developer': '开发者',
            'register.type-admin': '管理员',
            'register.country': '国家/地区',
            'register.select-country': '选择国家',
            'register.password': '密码',
            'register.confirm-password': '确认密码',
            'register.agree-terms': '我同意服务条款和隐私政策',
            'register.submit': '创建账户',
            'register.have-account': '已有账户？',
            'register.sign-in': '登录',
            
            'footer.company': '上海量粒波信息科技有限公司',
            'footer.description': '企业数字化转型抗量子密码解决方案的领先提供商。',
            'footer.products': '产品',
            'footer.user-portal': '用户门户',
            'footer.developer-platform': '开发者平台',
            'footer.admin-console': '管理控制台',
            'footer.api-docs': 'API文档',
            'footer.resources': '资源',
            'footer.documentation': '文档',
            'footer.tutorials': '教程',
            'footer.blog': '博客',
            'footer.support': '支持',
            'footer.company-nav': '公司',
            'footer.about': '关于我们',
            'footer.careers': '招聘',
            'footer.news': '新闻',
            'footer.contact-us': '联系我们',
            'footer.contact': '联系方式',
            'footer.location': '中国上海',
            'footer.copyright': '© 2024 上海量粒波信息科技有限公司。保留所有权利。',
            'footer.privacy': '隐私政策',
            'footer.terms': '服务条款',
            'footer.cookies': 'Cookie政策'
        };

        // 日语翻译
        this.translations.ja = {
            'page.title': 'QACMF - 量子安全暗号移行フレームワーク',
            'nav.home': 'ホーム',
            'nav.features': '機能',
            'nav.products': '製品',
            'nav.register': '登録',
            'nav.contact': 'お問い合わせ',
            'nav.login': 'ログイン',
            'nav.get-started': '始める',
            'lang.current': '日本語',
            'hero.title': '量子安全暗号移行フレームワーク',
            'hero.subtitle': '先進的なマルチレベルプラガブルアルゴリズムホットローディングシステムで、量子脅威からデジタルインフラを保護します。',
            'hero.get-started': '無料で始める',
            'hero.learn-more': '詳細を見る',
            'features.title': 'なぜQACMFを選ぶのか？',
            'features.subtitle': '現代企業向けの先進的な量子安全暗号ソリューション',
            'register.title': '量子安全の旅を始めましょう',
            'register.subtitle': 'すでにデジタル資産を保護している数千の組織に参加してください',
            'footer.company': '上海量粒波信息科技有限公司',
            'footer.location': '中国上海'
        };

        // 法语翻译
        this.translations.fr = {
            'page.title': 'QACMF - Framework de Migration Cryptographique Quantique-Sûr',
            'nav.home': 'Accueil',
            'nav.features': 'Fonctionnalités',
            'nav.products': 'Produits',
            'nav.register': "S'inscrire",
            'nav.contact': 'Contact',
            'nav.login': 'Connexion',
            'nav.get-started': 'Commencer',
            'lang.current': 'Français',
            'hero.title': 'Framework de Migration Cryptographique Quantique-Sûr',
            'hero.subtitle': 'Protégez votre infrastructure numérique contre les menaces quantiques avec notre système avancé de chargement à chaud d\'algorithmes enfichables multi-niveaux.',
            'hero.get-started': 'Commencer Gratuitement',
            'hero.learn-more': 'En Savoir Plus',
            'features.title': 'Pourquoi Choisir QACMF?',
            'features.subtitle': 'Solutions cryptographiques quantique-sûres avancées pour les entreprises modernes',
            'register.title': 'Commencez Votre Voyage Quantique-Sûr',
            'register.subtitle': 'Rejoignez des milliers d\'organisations qui protègent déjà leurs actifs numériques',
            'footer.company': 'Shanghai WaveFunction Information Technology Co., Ltd.',
            'footer.location': 'Shanghai, Chine'
        };

        // 德语翻译
        this.translations.de = {
            'nav.home': 'Startseite',
            'nav.features': 'Funktionen',
            'nav.products': 'Produkte',
            'nav.register': 'Registrieren',
            'nav.contact': 'Kontakt',
            'nav.login': 'Anmelden',
            'nav.get-started': 'Loslegen',
            'lang.current': 'Deutsch',
            'hero.title': 'Quantensicheres Kryptographisches Migrations-Framework',
            'hero.get-started': 'Kostenlos Starten',
            'hero.learn-more': 'Mehr Erfahren',
            'features.title': 'Warum QACMF Wählen?',
            'register.title': 'Beginnen Sie Ihre Quantensichere Reise',
            'footer.location': 'Shanghai, China'
        };

        // 西班牙语翻译
        this.translations.es = {
            'nav.home': 'Inicio',
            'nav.features': 'Características',
            'nav.products': 'Productos',
            'nav.register': 'Registrarse',
            'nav.contact': 'Contacto',
            'nav.login': 'Iniciar Sesión',
            'nav.get-started': 'Comenzar',
            'lang.current': 'Español',
            'hero.title': 'Marco de Migración Criptográfica Cuántico-Segura',
            'hero.get-started': 'Comenzar Gratis',
            'hero.learn-more': 'Saber Más',
            'features.title': '¿Por Qué Elegir QACMF?',
            'register.title': 'Comience Su Viaje Cuántico-Seguro',
            'footer.location': 'Shanghai, China'
        };

        // 俄语翻译
        this.translations.ru = {
            'nav.home': 'Главная',
            'nav.features': 'Возможности',
            'nav.products': 'Продукты',
            'nav.register': 'Регистрация',
            'nav.contact': 'Контакты',
            'nav.login': 'Войти',
            'nav.get-started': 'Начать',
            'lang.current': 'Русский',
            'hero.title': 'Квантово-Безопасная Криптографическая Миграционная Платформа',
            'hero.get-started': 'Начать Бесплатно',
            'hero.learn-more': 'Узнать Больше',
            'features.title': 'Почему Выбрать QACMF?',
            'register.title': 'Начните Ваше Квантово-Безопасное Путешествие',
            'footer.location': 'Шанхай, Китай'
        };

        // 韩语翻译
        this.translations.ko = {
            'nav.home': '홈',
            'nav.features': '기능',
            'nav.products': '제품',
            'nav.register': '등록',
            'nav.contact': '연락처',
            'nav.login': '로그인',
            'nav.get-started': '시작하기',
            'lang.current': '한국어',
            'hero.title': '양자 안전 암호화 마이그레이션 프레임워크',
            'hero.get-started': '무료로 시작',
            'hero.learn-more': '더 알아보기',
            'features.title': '왜 QACMF를 선택해야 할까요?',
            'register.title': '양자 안전 여정을 시작하세요',
            'footer.location': '중국 상하이'
        };

        // 阿拉伯语翻译
        this.translations.ar = {
            'nav.home': 'الرئيسية',
            'nav.features': 'الميزات',
            'nav.products': 'المنتجات',
            'nav.register': 'التسجيل',
            'nav.contact': 'اتصل بنا',
            'nav.login': 'تسجيل الدخول',
            'nav.get-started': 'ابدأ',
            'lang.current': 'العربية',
            'hero.title': 'إطار عمل الهجرة التشفيرية الآمنة كمياً',
            'hero.get-started': 'ابدأ مجاناً',
            'hero.learn-more': 'اعرف المزيد',
            'features.title': 'لماذا تختار QACMF؟',
            'register.title': 'ابدأ رحلتك الآمنة كمياً',
            'footer.location': 'شنغهاي، الصين'
        };

        // 葡萄牙语翻译
        this.translations.pt = {
            'nav.home': 'Início',
            'nav.features': 'Recursos',
            'nav.products': 'Produtos',
            'nav.register': 'Registrar',
            'nav.contact': 'Contato',
            'nav.login': 'Entrar',
            'nav.get-started': 'Começar',
            'lang.current': 'Português',
            'hero.title': 'Framework de Migração Criptográfica Quântico-Segura',
            'hero.get-started': 'Começar Grátis',
            'hero.learn-more': 'Saiba Mais',
            'features.title': 'Por Que Escolher QACMF?',
            'register.title': 'Comece Sua Jornada Quântico-Segura',
            'footer.location': 'Xangai, China'
        };

        // 意大利语翻译
        this.translations.it = {
            'nav.home': 'Home',
            'nav.features': 'Caratteristiche',
            'nav.products': 'Prodotti',
            'nav.register': 'Registrati',
            'nav.contact': 'Contatti',
            'nav.login': 'Accedi',
            'nav.get-started': 'Inizia',
            'lang.current': 'Italiano',
            'hero.title': 'Framework di Migrazione Crittografica Quantum-Safe',
            'hero.get-started': 'Inizia Gratis',
            'hero.learn-more': 'Scopri di Più',
            'features.title': 'Perché Scegliere QACMF?',
            'register.title': 'Inizia il Tuo Viaggio Quantum-Safe',
            'footer.location': 'Shanghai, Cina'
        };

        // 繁体中文翻译
        this.translations['zh-tw'] = {
            'nav.home': '首頁',
            'nav.features': '特性',
            'nav.products': '產品',
            'nav.register': '註冊',
            'nav.contact': '聯絡我們',
            'nav.login': '登入',
            'nav.get-started': '開始使用',
            'lang.current': '繁體中文',
            'hero.title': '抗量子密碼遷移框架',
            'hero.get-started': '免費開始',
            'hero.learn-more': '了解更多',
            'features.title': '為什麼選擇QACMF？',
            'register.title': '開始您的抗量子安全之旅',
            'footer.location': '中國上海'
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
            // 使用免费的IP地理位置API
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

        // 国家选择自动设置语言
        const countrySelect = document.getElementById('country');
        if (countrySelect) {
            countrySelect.addEventListener('change', (e) => {
                const countryCode = e.target.value;
                if (this.countryLanguageMap[countryCode]) {
                    const suggestedLang = this.countryLanguageMap[countryCode];
                    if (this.translations[suggestedLang] && suggestedLang !== this.currentLanguage) {
                        // 询问用户是否要切换语言
                        const langName = this.translations[suggestedLang]['lang.current'] || suggestedLang;
                        if (confirm(`Switch to ${langName}? / 切换到${langName}？`)) {
                            this.setLanguage(suggestedLang);
                        }
                    }
                }
            });
        }
    }
}

// 初始化国际化系统
window.i18n = new I18n(); 