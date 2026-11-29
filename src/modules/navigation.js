import gsap from 'gsap';
import { scrollTo } from './scroll.js';

export function initNavigation() {
  const menuToggle = document.getElementById('menu-toggle');
  const menuOverlay = document.getElementById('menu-overlay');
  const menuBtnText = menuToggle ? menuToggle.querySelector('.menu-btn-text') : null;
  const menuLinks = document.querySelectorAll('.menu-link-item');
  const allAnchorLinks = document.querySelectorAll('a[href^="#"]');

  let isMenuOpen = false;

  if (menuToggle && menuOverlay) {
    menuToggle.addEventListener('click', () => {
      isMenuOpen = !isMenuOpen;

      if (isMenuOpen) {
        if (menuBtnText) menuBtnText.textContent = 'close';
        gsap.set(menuOverlay, { display: 'flex' });
        gsap.to(menuOverlay, {
          opacity: 1,
          duration: 0.5,
          ease: 'power3.out'
        });

        gsap.fromTo(menuLinks,
          { y: 50, opacity: 0 },
          {
            y: 0,
            opacity: 1,
            stagger: 0.08,
            duration: 0.6,
            ease: 'power3.out',
            delay: 0.1
          }
        );
      } else {
        if (menuBtnText) menuBtnText.textContent = 'menu';
        gsap.to(menuOverlay, {
          opacity: 0,
          duration: 0.4,
          ease: 'power3.in',
          onComplete: () => {
            gsap.set(menuOverlay, { display: 'none' });
          }
        });
      }
    });
  }

  // Smooth scroll for all hash links
  allAnchorLinks.forEach((link) => {
    link.addEventListener('click', (e) => {
      const href = link.getAttribute('href');
      if (!href || href === '#') return;

      const target = document.querySelector(href);
      if (target) {
        e.preventDefault();

        // Close menu if open
        if (isMenuOpen && menuToggle) {
          menuToggle.click();
        }

        scrollTo(target, { offset: -60 });
      }
    });
  });

  // Smart Nav hide/show on scroll
  const nav = document.querySelector('.nav-boiler');
  if (nav) {
    let lastScrollY = window.scrollY;

    window.addEventListener('scroll', () => {
      const currentScrollY = window.scrollY;

      if (currentScrollY > 150 && currentScrollY > lastScrollY && !isMenuOpen) {
        // Scrolling down -> hide nav
        gsap.to(nav, { y: -100, duration: 0.4, ease: 'power2.out' });
      } else {
        // Scrolling up -> show nav
        gsap.to(nav, { y: 0, duration: 0.4, ease: 'power2.out' });
      }

      lastScrollY = currentScrollY;
    }, { passive: true });
  }
}
