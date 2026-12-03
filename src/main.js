import './styles/main.css';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { initScroll } from './modules/scroll.js';
import { initLoader } from './modules/loader.js';
import { initCursor } from './modules/cursor.js';
import { initWorks } from './modules/works.js';
import { initGlitch } from './modules/glitch.js';
import { initFAQ } from './modules/faq.js';
import { initNavigation } from './modules/navigation.js';
import { initInteractiveShowreel } from './modules/interactive_showreel.js';
import { initHeroEffects } from './modules/hero_effects.js';
import { initStudioAnimations } from './modules/studio.js';
import { initFooterAnimations } from './modules/footer.js';

gsap.registerPlugin(ScrollTrigger);

document.addEventListener('DOMContentLoaded', () => {
  // 1. Initialize Smooth Scroll
  initScroll();

  // 2. Initialize Navigation & Links
  initNavigation();

  // 3. Initialize Interactive Features
  initCursor();
  initWorks();
  initGlitch();
  initFAQ();
  initFooterAnimations();
  initInteractiveShowreel();
  initHeroEffects();

  // 4. Entrance Animation Trigger
  function playEntrance() {
    const nav = document.querySelector('.nav-boiler');
    const heroTexts = document.querySelectorAll('.section-fake-hero [line], .section-fake-hero [opacity]');

    const tl = gsap.timeline();

    if (nav) {
      tl.fromTo(nav, { y: -40, opacity: 0 }, { y: 0, opacity: 1, duration: 1, ease: 'power3.out' }, 0);
    }

    if (heroTexts.length) {
      tl.fromTo(heroTexts, 
        { y: 30, opacity: 0 }, 
        { y: 0, opacity: 1, stagger: 0.15, duration: 1.2, ease: 'power3.out' }, 
        0.2
      );
    }

    if (window.playHeroReveal) {
      window.playHeroReveal();
    }

    // Scroll reveal animations for [line] and headings across the page
    const revealHeadings = document.querySelectorAll('h2[line], .h1-home[line]');
    revealHeadings.forEach((el) => {
      gsap.fromTo(el,
        { y: 50, opacity: 0 },
        {
          y: 0,
          opacity: 1,
          duration: 1,
          ease: 'power3.out',
          scrollTrigger: {
            trigger: el,
            start: 'top 85%',
            toggleActions: 'play none none none'
          }
        }
      );
    });

    // Parallax on floating 3D objects in studio-video section
    const floatingImages = document.querySelectorAll('#studio-video img');
    floatingImages.forEach((img, i) => {
      const speed = (i % 2 === 0 ? 1 : -1) * (20 + i * 15);
      gsap.to(img, {
        y: speed,
        rotation: (i % 2 === 0 ? 1 : -1) * 15,
        ease: 'none',
        scrollTrigger: {
          trigger: '#studio-video',
          start: 'top bottom',
          end: 'bottom top',
          scrub: 1.5
        }
      });
    });
  }

  // 5. Run Preloader
  initLoader(() => {
    playEntrance();
    initStudioAnimations();
    ScrollTrigger.refresh();
  });

  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(() => ScrollTrigger.refresh());
  }
  window.addEventListener('resize', () => ScrollTrigger.refresh(), { passive: true });
});
