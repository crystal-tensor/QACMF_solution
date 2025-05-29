// 主要JavaScript功能
class QACMFMain {
    constructor() {
        this.apiBaseUrl = 'https://wavefunction.top/api';
        this.dbConfig = {
            host: '8.219.57.204',
            database: 'gdm643972455_db',
            user: 'gdm643972455',
            password: '6012.QuPunkmysql,;[='
        };
        this.init();
    }

    init() {
        // 等待DOM加载完成
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', () => {
                this.setupEventListeners();
                this.initializeComponents();
            });
        } else {
            this.setupEventListeners();
            this.initializeComponents();
        }
    }

    setupEventListeners() {
        // 导航栏滚动效果
        this.setupNavbarScroll();
        
        // 平滑滚动
        this.setupSmoothScroll();
        
        // 注册表单处理
        this.setupRegistrationForm();
        
        // 产品链接处理
        this.setupProductLinks();
        
        // 联系表单处理
        this.setupContactForm();
    }

    initializeComponents() {
        // 初始化AOS动画
        if (typeof AOS !== 'undefined') {
            AOS.init({
                duration: 800,
                easing: 'ease-in-out',
                once: true,
                offset: 100
            });
        }

        // 初始化工具提示
        this.initTooltips();
        
        // 检查用户登录状态
        this.checkAuthStatus();
    }

    setupNavbarScroll() {
        const navbar = document.querySelector('.navbar');
        if (!navbar) return;

        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        });
    }

    setupSmoothScroll() {
        // 为所有内部链接添加平滑滚动
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', (e) => {
                e.preventDefault();
                const target = document.querySelector(anchor.getAttribute('href'));
                if (target) {
                    const offsetTop = target.offsetTop - 80; // 考虑固定导航栏高度
                    window.scrollTo({
                        top: offsetTop,
                        behavior: 'smooth'
                    });
                }
            });
        });
    }

    setupRegistrationForm() {
        const form = document.getElementById('registrationForm');
        if (!form) return;

        form.addEventListener('submit', async (e) => {
            e.preventDefault();
            await this.handleRegistration(form);
        });

        // 密码确认验证
        const password = document.getElementById('password');
        const confirmPassword = document.getElementById('confirmPassword');
        
        if (password && confirmPassword) {
            confirmPassword.addEventListener('input', () => {
                if (confirmPassword.value !== password.value) {
                    confirmPassword.setCustomValidity('密码不匹配 / Passwords do not match');
                } else {
                    confirmPassword.setCustomValidity('');
                }
            });
        }

        // 实时表单验证
        this.setupFormValidation(form);
    }

    setupFormValidation(form) {
        const inputs = form.querySelectorAll('input[required], select[required]');
        
        inputs.forEach(input => {
            input.addEventListener('blur', () => {
                this.validateField(input);
            });
            
            input.addEventListener('input', () => {
                if (input.classList.contains('is-invalid')) {
                    this.validateField(input);
                }
            });
        });
    }

    validateField(field) {
        const isValid = field.checkValidity();
        
        if (isValid) {
            field.classList.remove('is-invalid');
            field.classList.add('is-valid');
        } else {
            field.classList.remove('is-valid');
            field.classList.add('is-invalid');
        }
        
        return isValid;
    }

    async handleRegistration(form) {
        const submitBtn = form.querySelector('button[type="submit"]');
        const originalText = submitBtn.textContent;
        
        try {
            // 显示加载状态
            this.showLoading();
            submitBtn.disabled = true;
            submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Creating Account...';

            // 收集表单数据
            const formData = new FormData(form);
            const userData = {
                firstName: document.getElementById('firstName').value,
                lastName: document.getElementById('lastName').value,
                email: document.getElementById('email').value,
                company: document.getElementById('company').value,
                userType: document.getElementById('userType').value,
                country: document.getElementById('country').value,
                password: document.getElementById('password').value,
                preferredLanguage: window.i18n ? window.i18n.currentLanguage : 'en',
                registrationDate: new Date().toISOString(),
                ipAddress: await this.getUserIP()
            };

            // 验证数据
            if (!this.validateRegistrationData(userData)) {
                throw new Error('请填写所有必填字段 / Please fill in all required fields');
            }

            // 发送注册请求
            const response = await this.registerUser(userData);
            
            if (response.success) {
                // 注册成功
                this.showSuccessMessage('注册成功！请检查您的邮箱以激活账户。/ Registration successful! Please check your email to activate your account.');
                form.reset();
                
                // 重定向到登录页面
                setTimeout(() => {
                    window.location.href = '/login';
                }, 3000);
            } else {
                throw new Error(response.message || '注册失败，请重试 / Registration failed, please try again');
            }

        } catch (error) {
            console.error('Registration error:', error);
            this.showErrorMessage(error.message);
        } finally {
            this.hideLoading();
            submitBtn.disabled = false;
            submitBtn.textContent = originalText;
        }
    }

    validateRegistrationData(data) {
        const required = ['firstName', 'lastName', 'email', 'company', 'userType', 'country', 'password'];
        
        for (const field of required) {
            if (!data[field] || data[field].trim() === '') {
                return false;
            }
        }

        // 验证邮箱格式
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(data.email)) {
            return false;
        }

        // 验证密码强度
        if (data.password.length < 8) {
            return false;
        }

        return true;
    }

    async registerUser(userData) {
        try {
            // 这里我们模拟API调用，实际应该连接到您的数据库
            const response = await fetch(`${this.apiBaseUrl}/register`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Accept': 'application/json'
                },
                body: JSON.stringify(userData)
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            // 如果API不可用，我们可以使用本地存储作为备选方案
            console.warn('API unavailable, using local storage fallback');
            return this.registerUserLocal(userData);
        }
    }

    registerUserLocal(userData) {
        try {
            // 检查邮箱是否已存在
            const existingUsers = JSON.parse(localStorage.getItem('qacmf_users') || '[]');
            const emailExists = existingUsers.some(user => user.email === userData.email);
            
            if (emailExists) {
                return {
                    success: false,
                    message: '该邮箱已被注册 / Email already registered'
                };
            }

            // 生成用户ID
            userData.id = 'user_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
            userData.status = 'pending'; // 待激活
            userData.createdAt = new Date().toISOString();

            // 保存用户数据
            existingUsers.push(userData);
            localStorage.setItem('qacmf_users', JSON.stringify(existingUsers));

            // 发送欢迎邮件（模拟）
            this.sendWelcomeEmail(userData);

            return {
                success: true,
                message: '注册成功 / Registration successful',
                userId: userData.id
            };
        } catch (error) {
            return {
                success: false,
                message: '注册失败 / Registration failed: ' + error.message
            };
        }
    }

    async sendWelcomeEmail(userData) {
        // 这里应该集成真实的邮件服务
        console.log('发送欢迎邮件给:', userData.email);
        
        // 模拟邮件发送
        const emailData = {
            to: userData.email,
            subject: 'Welcome to QACMF - Account Activation Required',
            template: 'welcome',
            data: {
                name: `${userData.firstName} ${userData.lastName}`,
                activationLink: `https://wavefunction.top/activate?token=${userData.id}`,
                language: userData.preferredLanguage
            }
        };

        // 这里应该调用邮件服务API
        console.log('邮件数据:', emailData);
    }

    async getUserIP() {
        try {
            const response = await fetch('https://api.ipify.org?format=json');
            const data = await response.json();
            return data.ip;
        } catch (error) {
            return 'unknown';
        }
    }

    setupProductLinks() {
        // 处理产品访问链接
        document.querySelectorAll('a[href^="/user"], a[href^="/developer"], a[href^="/admin"]').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const href = link.getAttribute('href');
                
                // 检查用户是否已登录
                const isLoggedIn = this.checkAuthStatus();
                
                if (!isLoggedIn) {
                    // 未登录，显示登录提示
                    this.showLoginPrompt(href);
                } else {
                    // 已登录，直接跳转
                    window.location.href = href;
                }
            });
        });
    }

    checkAuthStatus() {
        // 检查用户登录状态
        const token = localStorage.getItem('qacmf_token');
        const user = JSON.parse(localStorage.getItem('qacmf_current_user') || 'null');
        
        if (token && user) {
            // 更新导航栏显示
            this.updateNavForLoggedInUser(user);
            return true;
        }
        
        return false;
    }

    updateNavForLoggedInUser(user) {
        const loginBtn = document.querySelector('a[href="/login"]');
        const getStartedBtn = document.querySelector('a[href="#register"]');
        
        if (loginBtn) {
            loginBtn.textContent = user.firstName;
            loginBtn.href = '/profile';
        }
        
        if (getStartedBtn) {
            getStartedBtn.textContent = 'Dashboard';
            getStartedBtn.href = `/${user.userType}`;
        }
    }

    showLoginPrompt(redirectUrl) {
        const message = window.i18n ? 
            window.i18n.translate('auth.login-required', 'Please login to access this feature') :
            'Please login to access this feature';
            
        if (confirm(message + '\n\n' + 'Redirect to login page? / 跳转到登录页面？')) {
            localStorage.setItem('qacmf_redirect_after_login', redirectUrl);
            window.location.href = '/login';
        }
    }

    setupContactForm() {
        // 如果有联系表单，设置处理逻辑
        const contactForm = document.getElementById('contactForm');
        if (contactForm) {
            contactForm.addEventListener('submit', async (e) => {
                e.preventDefault();
                await this.handleContactSubmission(contactForm);
            });
        }
    }

    async handleContactSubmission(form) {
        const formData = new FormData(form);
        const contactData = {
            name: formData.get('name'),
            email: formData.get('email'),
            subject: formData.get('subject'),
            message: formData.get('message'),
            timestamp: new Date().toISOString()
        };

        try {
            this.showLoading();
            
            // 发送联系信息
            const response = await fetch(`${this.apiBaseUrl}/contact`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(contactData)
            });

            if (response.ok) {
                this.showSuccessMessage('消息已发送，我们会尽快回复您！/ Message sent, we will reply soon!');
                form.reset();
            } else {
                throw new Error('发送失败 / Send failed');
            }
        } catch (error) {
            this.showErrorMessage('发送失败，请重试 / Send failed, please try again');
        } finally {
            this.hideLoading();
        }
    }

    initTooltips() {
        // 初始化Bootstrap工具提示
        if (typeof bootstrap !== 'undefined') {
            const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
            tooltipTriggerList.map(function (tooltipTriggerEl) {
                return new bootstrap.Tooltip(tooltipTriggerEl);
            });
        }
    }

    showLoading() {
        const loading = document.getElementById('loading');
        if (loading) {
            loading.style.display = 'flex';
        }
    }

    hideLoading() {
        const loading = document.getElementById('loading');
        if (loading) {
            loading.style.display = 'none';
        }
    }

    showSuccessMessage(message) {
        this.showNotification(message, 'success');
    }

    showErrorMessage(message) {
        this.showNotification(message, 'error');
    }

    showNotification(message, type = 'info') {
        // 创建通知元素
        const notification = document.createElement('div');
        notification.className = `alert alert-${type === 'error' ? 'danger' : type === 'success' ? 'success' : 'info'} alert-dismissible fade show position-fixed`;
        notification.style.cssText = `
            top: 20px;
            right: 20px;
            z-index: 10000;
            min-width: 300px;
            max-width: 500px;
        `;
        
        notification.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;

        document.body.appendChild(notification);

        // 自动移除通知
        setTimeout(() => {
            if (notification.parentNode) {
                notification.remove();
            }
        }, 5000);
    }

    // 工具方法
    debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    throttle(func, limit) {
        let inThrottle;
        return function() {
            const args = arguments;
            const context = this;
            if (!inThrottle) {
                func.apply(context, args);
                inThrottle = true;
                setTimeout(() => inThrottle = false, limit);
            }
        };
    }

    // 数据分析和统计
    trackEvent(eventName, eventData = {}) {
        // 这里可以集成Google Analytics或其他分析工具
        console.log('Track event:', eventName, eventData);
        
        // 发送到分析服务
        if (typeof gtag !== 'undefined') {
            gtag('event', eventName, eventData);
        }
    }

    // 性能监控
    measurePerformance() {
        if ('performance' in window) {
            window.addEventListener('load', () => {
                setTimeout(() => {
                    const perfData = performance.getEntriesByType('navigation')[0];
                    const loadTime = perfData.loadEventEnd - perfData.loadEventStart;
                    
                    this.trackEvent('page_load_time', {
                        load_time: loadTime,
                        page_url: window.location.href
                    });
                }, 0);
            });
        }
    }
}

// 初始化应用
window.qacmfMain = new QACMFMain();

// 页面加载完成后的额外初始化
document.addEventListener('DOMContentLoaded', () => {
    // 性能监控
    window.qacmfMain.measurePerformance();
    
    // 添加键盘导航支持
    document.addEventListener('keydown', (e) => {
        // ESC键关闭模态框和下拉菜单
        if (e.key === 'Escape') {
            document.querySelectorAll('.show').forEach(element => {
                element.classList.remove('show');
            });
        }
    });
    
    // 添加无障碍支持
    document.querySelectorAll('button, a, input, select, textarea').forEach(element => {
        if (!element.hasAttribute('tabindex') && element.style.display !== 'none') {
            element.setAttribute('tabindex', '0');
        }
    });
});

// 导出全局函数供HTML使用
window.QACMF = {
    setLanguage: (lang) => {
        if (window.i18n) {
            window.i18n.setLanguage(lang);
        }
    },
    
    showNotification: (message, type) => {
        if (window.qacmfMain) {
            window.qacmfMain.showNotification(message, type);
        }
    },
    
    trackEvent: (eventName, eventData) => {
        if (window.qacmfMain) {
            window.qacmfMain.trackEvent(eventName, eventData);
        }
    }
}; 