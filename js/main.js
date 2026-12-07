const navbar = document.querySelector('.navbar');
function updateNavbar() {
    navbar.classList.toggle('scrolled', window.scrollY > 50);
}
window.addEventListener('scroll', updateNavbar, { passive: true });
updateNavbar();

if (typeof AOS !== 'undefined' && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    AOS.init({ duration: 800, easing: 'ease-in-out', once: true, offset: 100 });
} else {
    document.querySelectorAll('[data-aos]').forEach(element => {
        element.removeAttribute('data-aos');
    });
}
