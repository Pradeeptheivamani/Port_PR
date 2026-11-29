import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

/**
 * Interactive ambient constellation + cursor spotlight + pulse ripples
 * for the 7th section (#faqs). Runs RAF only while visible in viewport.
 */
function initFaqAmbientCanvas(section) {
  const canvas = document.getElementById('faq-ambient-canvas');
  if (!canvas || !section) return () => {};

  const ctx = canvas.getContext('2d');
  if (!ctx) return () => {};

  let width = 0;
  let height = 0;
  let dpr = Math.min(window.devicePixelRatio || 1, 2);
  let rafId = null;
  let isVisible = false;

  const pointer = { x: -9999, y: -9999, targetX: -9999, targetY: -9999, active: false };
  const ripples = [];
  const nodes = [];

  function resize() {
    const rect = section.getBoundingClientRect();
    width = rect.width;
    height = rect.height;
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.max(1, Math.floor(width * dpr));
    canvas.height = Math.max(1, Math.floor(height * dpr));
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    if (nodes.length === 0 && width > 0 && height > 0) {
      const count = Math.min(36, Math.max(16, Math.floor(width / 42)));
      for (let i = 0; i < count; i++) {
        nodes.push({
          x: Math.random() * width,
          y: Math.random() * height,
          vx: (Math.random() - 0.5) * 0.35,
          vy: (Math.random() - 0.5) * 0.35,
          r: Math.random() * 1.6 + 0.8,
          alpha: Math.random() * 0.35 + 0.12
        });
      }
    }
  }

  function spawnRipple(x, y, maxRadius = 220) {
    ripples.push({ x, y, radius: 8, maxRadius, alpha: 0.45 });
  }

  section.addEventListener('mousemove', (e) => {
    const rect = section.getBoundingClientRect();
    pointer.targetX = e.clientX - rect.left;
    pointer.targetY = e.clientY - rect.top;
    if (!pointer.active) {
      pointer.x = pointer.targetX;
      pointer.y = pointer.targetY;
      pointer.active = true;
    }
  });

  section.addEventListener('mouseleave', () => {
    pointer.active = false;
  });

  function draw() {
    if (!isVisible) {
      rafId = null;
      return;
    }

    ctx.clearRect(0, 0, width, height);

    if (pointer.active) {
      pointer.x += (pointer.targetX - pointer.x) * 0.12;
      pointer.y += (pointer.targetY - pointer.y) * 0.12;

      const glow = ctx.createRadialGradient(pointer.x, pointer.y, 0, pointer.x, pointer.y, 260);
      glow.addColorStop(0, 'rgba(0, 255, 136, 0.08)');
      glow.addColorStop(0.5, 'rgba(0, 255, 136, 0.025)');
      glow.addColorStop(1, 'rgba(0, 0, 0, 0)');
      ctx.fillStyle = glow;
      ctx.fillRect(0, 0, width, height);
    }

    for (let i = 0; i < nodes.length; i++) {
      const n = nodes[i];
      n.x += n.vx;
      n.y += n.vy;

      if (n.x < 0) n.x = width;
      if (n.x > width) n.x = 0;
      if (n.y < 0) n.y = height;
      if (n.y > height) n.y = 0;

      ctx.fillStyle = `rgba(255, 255, 255, ${n.alpha})`;
      ctx.beginPath();
      ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
      ctx.fill();

      for (let j = i + 1; j < nodes.length; j++) {
        const m = nodes[j];
        const dx = n.x - m.x;
        const dy = n.y - m.y;
        const dist = Math.hypot(dx, dy);
        if (dist < 130) {
          const lineAlpha = (1 - dist / 130) * 0.09;
          ctx.strokeStyle = `rgba(0, 255, 136, ${lineAlpha})`;
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.moveTo(n.x, n.y);
          ctx.lineTo(m.x, m.y);
          ctx.stroke();
        }
      }

      if (pointer.active) {
        const pdx = n.x - pointer.x;
        const pdy = n.y - pointer.y;
        const pdist = Math.hypot(pdx, pdy);
        if (pdist < 160) {
          ctx.strokeStyle = `rgba(0, 255, 136, ${(1 - pdist / 160) * 0.25})`;
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.moveTo(n.x, n.y);
          ctx.lineTo(pointer.x, pointer.y);
          ctx.stroke();
        }
      }
    }

    for (let i = ripples.length - 1; i >= 0; i--) {
      const rp = ripples[i];
      rp.radius += (rp.maxRadius - rp.radius) * 0.07 + 1.5;
      rp.alpha *= 0.94;
      if (rp.alpha <= 0.01 || rp.radius >= rp.maxRadius) {
        ripples.splice(i, 1);
        continue;
      }
      ctx.strokeStyle = `rgba(0, 255, 136, ${rp.alpha})`;
      ctx.lineWidth = 1.25;
      ctx.beginPath();
      ctx.arc(rp.x, rp.y, rp.radius, 0, Math.PI * 2);
      ctx.stroke();
    }

    rafId = requestAnimationFrame(draw);
  }

  function startLoop() {
    if (!isVisible) {
      isVisible = true;
      resize();
      if (!rafId) rafId = requestAnimationFrame(draw);
    }
  }

  function stopLoop() {
    isVisible = false;
    if (rafId) {
      cancelAnimationFrame(rafId);
      rafId = null;
    }
  }

  window.addEventListener('resize', resize);
  ScrollTrigger.create({
    trigger: section,
    start: 'top bottom',
    end: 'bottom top',
    onEnter: startLoop,
    onEnterBack: startLoop,
    onLeave: stopLoop,
    onLeaveBack: stopLoop
  });

  return (el) => {
    if (!el) return;
    const sRect = section.getBoundingClientRect();
    const eRect = el.getBoundingClientRect();
    spawnRipple(eRect.left - sRect.left + eRect.width * 0.25, eRect.top - sRect.top + 24);
  };
}

/**
 * Kinetic F-A-Q-S header entrance and magnetic hover bounce.
 */
function initFaqHeaderAnimations(section) {
  const letters = section.querySelectorAll('.faq-header-grid .faq-title-section');
  if (!letters.length) return;

  gsap.from(letters, {
    y: 65,
    opacity: 0,
    scale: 0.85,
    rotation: -8,
    stagger: 0.1,
    duration: 0.9,
    ease: 'back.out(1.6)',
    scrollTrigger: {
      trigger: section,
      start: 'top 80%',
      toggleActions: 'play none none none'
    }
  });

  letters.forEach((letter) => {
    letter.addEventListener('mouseenter', () => {
      gsap.to(letter, {
        y: -12,
        scale: 1.18,
        rotation: (Math.random() - 0.5) * 14,
        duration: 0.32,
        ease: 'back.out(2)'
      });
    });

    letter.addEventListener('mouseleave', () => {
      gsap.to(letter, {
        y: 0,
        scale: 1,
        rotation: 0,
        duration: 0.65,
        ease: 'elastic.out(1.2, 0.45)'
      });
    });
  });
}

/**
 * Scroll reveal for the left sidebar elements inside #faqs.
 */
function initFaqSidebarAnimations(section) {
  const sidebarItems = section.querySelectorAll(
    '.faq-status-pill, .faq3_content-left .margin-bottom, .faq-left-sub, .faq-left-actions'
  );
  if (!sidebarItems.length) return;

  gsap.from(sidebarItems, {
    y: 28,
    opacity: 0,
    stagger: 0.1,
    duration: 0.8,
    ease: 'power3.out',
    scrollTrigger: {
      trigger: '.faq3_component',
      start: 'top 82%',
      toggleActions: 'play none none none'
    }
  });
}

export function initFAQ() {
  const section = document.getElementById('faqs');
  const accordions = document.querySelectorAll('.faq3_accordion');
  if (!section || !accordions.length) return;

  const triggerRipple = initFaqAmbientCanvas(section);
  initFaqHeaderAnimations(section);
  initFaqSidebarAnimations(section);

  const openCountEl = document.getElementById('faq-open-count');
  const toggleAllBtn = document.getElementById('faq-toggle-all');
  const items = [];

  function syncCounters() {
    const openTotal = items.filter((item) => item.isOpen).length;
    if (openCountEl) {
      openCountEl.textContent = String(openTotal).padStart(2, '0');
    }
    if (toggleAllBtn) {
      const allOpen = openTotal === items.length;
      toggleAllBtn.textContent = allOpen ? 'Collapse All' : 'Expand All';
    }
  }

  function setItemOpen(item, nextOpen, animate = true) {
    if (item.isOpen === nextOpen) return;
    item.isOpen = nextOpen;

    item.acc.classList.toggle('is-open', nextOpen);
    item.question.setAttribute('aria-expanded', String(nextOpen));

    const dur = animate ? 0.45 : 0;

    if (nextOpen) {
      gsap.killTweensOf([item.answer, item.answerText]);
      gsap.set(item.answer, { display: 'block' });
      gsap.to(item.answer, {
        height: 'auto',
        opacity: 1,
        duration: dur,
        ease: 'power3.out'
      });

      if (item.answerText) {
        gsap.fromTo(
          item.answerText,
          { y: 12, opacity: 0 },
          { y: 0, opacity: 1, duration: animate ? 0.4 : 0, delay: animate ? 0.08 : 0, ease: 'power2.out' }
        );
      }

      if (item.crossVertical) {
        gsap.to(item.crossVertical, {
          rotation: 0,
          scaleY: 0,
          transformOrigin: 'center center',
          duration: dur * 0.8,
          ease: 'power2.out'
        });
      }

      if (item.iconWrap && animate) {
        gsap.fromTo(
          item.iconWrap,
          { rotation: 0 },
          { rotation: 180, duration: 0.45, ease: 'back.out(1.7)' }
        );
      }

      if (animate) {
        triggerRipple(item.acc);
      }
    } else {
      gsap.killTweensOf([item.answer, item.answerText]);
      gsap.to(item.answer, {
        height: 0,
        opacity: 0,
        duration: animate ? 0.35 : 0,
        ease: 'power3.inOut',
        onComplete: () => {
          if (!item.isOpen) gsap.set(item.answer, { display: 'none' });
        }
      });

      if (item.crossVertical) {
        gsap.to(item.crossVertical, {
          rotation: 90,
          scaleY: 1,
          transformOrigin: 'center center',
          duration: dur * 0.8,
          ease: 'power2.out'
        });
      }

      if (item.iconWrap && animate) {
        gsap.to(item.iconWrap, { rotation: 0, duration: 0.35, ease: 'power2.out' });
      }
    }

    syncCounters();
  }

  accordions.forEach((acc, index) => {
    const question = acc.querySelector('.faq3_question');
    const answer = acc.querySelector('.faq3_answer');
    const answerText = answer ? answer.querySelector('p') : null;
    const iconWrap = acc.querySelector('.faq3_icon-wrapper');
    const crossVertical = acc.querySelectorAll('.cross-faq rect')[1] || null;
    const separator = acc.querySelector('.faq-separator');

    if (!question || !answer) return;

    gsap.set(answer, { height: 0, opacity: 0, overflow: 'hidden', display: 'none' });
    question.style.cursor = 'pointer';

    const state = {
      acc,
      question,
      answer,
      answerText,
      iconWrap,
      crossVertical,
      isOpen: false
    };
    items.push(state);

    // Scroll-triggered staggered card + line-draw reveal
    gsap.from(acc, {
      y: 36,
      opacity: 0,
      duration: 0.75,
      delay: index * 0.08,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: '.faq3_list',
        start: 'top 84%',
        toggleActions: 'play none none none'
      }
    });

    if (separator) {
      gsap.from(separator, {
        scaleX: 0,
        duration: 0.85,
        delay: 0.12 + index * 0.08,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: '.faq3_list',
          start: 'top 84%',
          toggleActions: 'play none none none'
        }
      });
    }

    const toggle = () => setItemOpen(state, !state.isOpen, true);

    question.addEventListener('click', toggle);
    question.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        toggle();
      }
    });

    if (index === 0) {
      setItemOpen(state, true, false);
    }
  });

  if (toggleAllBtn) {
    toggleAllBtn.addEventListener('click', () => {
      const anyClosed = items.some((item) => !item.isOpen);
      items.forEach((item, idx) => {
        setTimeout(() => {
          setItemOpen(item, anyClosed, true);
        }, idx * 45);
      });
    });
  }

  syncCounters();
}
