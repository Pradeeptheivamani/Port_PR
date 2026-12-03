import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { scrollTo } from './scroll.js';

gsap.registerPlugin(ScrollTrigger);

/**
 * Interactive perspective horizon grid, floating starfield, and cursor spotlight
 * for the last page (#footer). Active only while in viewport.
 */
function initFooterCanvas(footer) {
  const canvas = document.getElementById('footer-ambient-canvas');
  if (!canvas || !footer) return () => {};

  const ctx = canvas.getContext('2d');
  if (!ctx) return () => {};

  let width = 0;
  let height = 0;
  let dpr = Math.min(window.devicePixelRatio || 1, 2);
  let rafId = null;
  let isVisible = false;
  let gridOffset = 0;

  const pointer = { x: -9999, y: -9999, normX: 0, normY: 0, active: false };
  const stars = [];
  const ripples = [];

  function resize() {
    const rect = footer.getBoundingClientRect();
    width = rect.width;
    height = rect.height;
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.max(1, Math.floor(width * dpr));
    canvas.height = Math.max(1, Math.floor(height * dpr));
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    if (stars.length === 0 && width > 0 && height > 0) {
      const count = Math.min(48, Math.max(20, Math.floor(width / 32)));
      for (let i = 0; i < count; i++) {
        stars.push({
          x: Math.random() * width,
          y: Math.random() * height,
          r: Math.random() * 1.5 + 0.5,
          vx: (Math.random() - 0.5) * 0.25,
          vy: -Math.random() * 0.35 - 0.1,
          alpha: Math.random() * 0.45 + 0.15,
          twinkle: Math.random() * Math.PI * 2
        });
      }
    }
  }

  function spawnRipple(x, y, maxRadius = 240) {
    ripples.push({ x, y, radius: 10, maxRadius, alpha: 0.42 });
  }

  footer.addEventListener('mousemove', (e) => {
    const rect = footer.getBoundingClientRect();
    pointer.x = e.clientX - rect.left;
    pointer.y = e.clientY - rect.top;
    pointer.normX = (pointer.x / Math.max(1, width)) - 0.5;
    pointer.normY = (pointer.y / Math.max(1, height)) - 0.5;
    pointer.active = true;
  });

  footer.addEventListener('mouseleave', () => {
    pointer.active = false;
  });

  function drawHorizonGrid() {
    const horizonY = height * 0.56;
    const bottomY = height;
    const vanishX = width * 0.5 + pointer.normX * 70;

    ctx.save();
    ctx.beginPath();
    ctx.rect(0, horizonY, width, bottomY - horizonY);
    ctx.clip();

    // Vertical radiating lines
    const cols = 18;
    for (let i = -cols; i <= cols; i++) {
      const bottomX = vanishX + i * (width / 10);
      ctx.strokeStyle = i === 0 ? 'rgba(0, 255, 136, 0.16)' : 'rgba(255, 255, 255, 0.05)';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(vanishX, horizonY);
      ctx.lineTo(bottomX, bottomY);
      ctx.stroke();
    }

    // Scrolling horizontal perspective lines
    gridOffset = (gridOffset + 0.008) % 1;
    const rows = 10;
    for (let r = 0; r < rows; r++) {
      const t = (r + gridOffset) / rows;
      const eased = t * t;
      const y = horizonY + eased * (bottomY - horizonY);
      const alpha = eased * 0.14;
      ctx.strokeStyle = `rgba(0, 255, 136, ${alpha})`;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(width, y);
      ctx.stroke();
    }

    ctx.restore();

    // Subtle horizon glow line
    const horizonGlow = ctx.createLinearGradient(0, horizonY, width, horizonY);
    horizonGlow.addColorStop(0, 'rgba(0, 255, 136, 0)');
    horizonGlow.addColorStop(0.5, 'rgba(0, 255, 136, 0.22)');
    horizonGlow.addColorStop(1, 'rgba(0, 255, 136, 0)');
    ctx.strokeStyle = horizonGlow;
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(0, horizonY);
    ctx.lineTo(width, horizonY);
    ctx.stroke();
  }

  function render() {
    if (!isVisible) {
      rafId = null;
      return;
    }

    ctx.clearRect(0, 0, width, height);
    drawHorizonGrid();

    if (pointer.active) {
      const spot = ctx.createRadialGradient(pointer.x, pointer.y, 0, pointer.x, pointer.y, 300);
      spot.addColorStop(0, 'rgba(0, 255, 136, 0.09)');
      spot.addColorStop(0.5, 'rgba(0, 255, 136, 0.025)');
      spot.addColorStop(1, 'rgba(0, 0, 0, 0)');
      ctx.fillStyle = spot;
      ctx.fillRect(0, 0, width, height);
    }

    for (let i = 0; i < stars.length; i++) {
      const s = stars[i];
      s.x += s.vx;
      s.y += s.vy;
      s.twinkle += 0.03;

      if (s.y < 0) {
        s.y = height;
        s.x = Math.random() * width;
      }
      if (s.x < 0) s.x = width;
      if (s.x > width) s.x = 0;

      const a = s.alpha * (0.65 + 0.35 * Math.sin(s.twinkle));
      ctx.fillStyle = `rgba(255, 255, 255, ${a})`;
      ctx.beginPath();
      ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
      ctx.fill();
    }

    for (let i = ripples.length - 1; i >= 0; i--) {
      const rp = ripples[i];
      rp.radius += (rp.maxRadius - rp.radius) * 0.065 + 1.5;
      rp.alpha *= 0.945;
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

    rafId = requestAnimationFrame(render);
  }

  function start() {
    if (!isVisible) {
      isVisible = true;
      resize();
      if (!rafId) rafId = requestAnimationFrame(render);
    }
  }

  function stop() {
    isVisible = false;
    if (rafId) {
      cancelAnimationFrame(rafId);
      rafId = null;
    }
  }

  window.addEventListener('resize', resize);
  ScrollTrigger.create({
    trigger: footer,
    start: 'top bottom',
    end: 'bottom top',
    onEnter: start,
    onEnterBack: start,
    onLeave: stop,
    onLeaveBack: stop
  });

  return (el) => {
    if (!el) return;
    const fRect = footer.getBoundingClientRect();
    const eRect = el.getBoundingClientRect();
    spawnRipple(
      eRect.left - fRect.left + eRect.width * 0.5,
      eRect.top - fRect.top + eRect.height * 0.5
    );
  };
}

/**
 * Live IST (Asia/Kolkata) clock inside the footer top bar.
 */
function initFooterClock() {
  const clockEl = document.getElementById('footer-ist-time');
  if (!clockEl) return;

  const formatter = new Intl.DateTimeFormat('en-IN', {
    timeZone: 'Asia/Kolkata',
    hour12: false,
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit'
  });

  const update = () => {
    clockEl.textContent = `${formatter.format(new Date())} IST`;
  };

  update();
  setInterval(update, 1000);
}

/**
 * Adds subtle magnetic pull to buttons on non-touch devices.
 */
function attachMagneticPull(elements, strength = 0.22) {
  if (window.matchMedia('(pointer: coarse)').matches) return;

  elements.forEach((el) => {
    el.addEventListener('mousemove', (e) => {
      const rect = el.getBoundingClientRect();
      const dx = (e.clientX - (rect.left + rect.width / 2)) * strength;
      const dy = (e.clientY - (rect.top + rect.height / 2)) * strength;
      gsap.to(el, { x: dx, y: dy, duration: 0.3, ease: 'power2.out' });
    });

    el.addEventListener('mouseleave', () => {
      gsap.to(el, { x: 0, y: 0, duration: 0.55, ease: 'elastic.out(1, 0.4)' });
    });
  });
}

export function initFooterAnimations() {
  const footer = document.getElementById('footer');
  if (!footer) return;

  const triggerRipple = initFooterCanvas(footer);
  initFooterClock();

  // Back to Top smooth scroll
  const topBtn = document.getElementById('footer-back-to-top');
  if (topBtn) {
    topBtn.addEventListener('click', () => {
      triggerRipple(topBtn);
      scrollTo(0, { duration: 1.6 });
    });
  }

  // Top bar & CTA stagger entrance
  const topBar = footer.querySelector('.footer-top-bar');
  const ctaBtns = footer.querySelectorAll('.footer-cta-btn');
  const socialLinks = footer.querySelectorAll('.footer-social-link');
  const bottomBar = footer.querySelector('.footer-info-w');

  if (topBar) {
    gsap.from(topBar, {
      y: 25,
      opacity: 0,
      duration: 0.8,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: footer,
        start: 'top 82%',
        toggleActions: 'play none none none'
      }
    });
  }

  if (ctaBtns.length) {
    gsap.from(ctaBtns, {
      y: 30,
      opacity: 0,
      stagger: 0.1,
      duration: 0.8,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: '.footer-cta-grid',
        start: 'top 85%',
        toggleActions: 'play none none none'
      }
    });
    attachMagneticPull(ctaBtns, 0.18);
  }

  if (topBtn) {
    attachMagneticPull([topBtn], 0.22);
  }

  if (socialLinks.length) {
    gsap.from(socialLinks, {
      x: 24,
      opacity: 0,
      stagger: 0.08,
      duration: 0.75,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: '.footer-cta-grid',
        start: 'top 85%',
        toggleActions: 'play none none none'
      }
    });
  }

  // Giant PRADEEP SVG letter wave reveal + magnetic hover + scroll scrub
  const letters = [...footer.querySelectorAll('.footer-letter')];
  if (letters.length) {
    gsap.set(letters, { yPercent: 115, autoAlpha: 0 });

    gsap.to(letters, {
      yPercent: 0,
      autoAlpha: 1,
      duration: 1.15,
      stagger: 0.07,
      ease: 'power4.out',
      scrollTrigger: {
        trigger: '.footer-svg-w',
        start: 'top 95%',
        toggleActions: 'play none none none'
      }
    });

    letters.forEach((letter) => {
      letter.addEventListener('mouseenter', () => {
        triggerRipple(letter);
        gsap.to(letter, {
          y: -18,
          scale: 1.07,
          rotation: (Math.random() - 0.5) * 10,
          transformOrigin: 'center bottom',
          duration: 0.32,
          ease: 'back.out(2)'
        });
      });

      letter.addEventListener('mouseleave', () => {
        gsap.to(letter, {
          y: 0,
          scale: 1,
          rotation: 0,
          duration: 0.6,
          ease: 'elastic.out(1.2, 0.4)'
        });
      });
    });
  }

  if (bottomBar) {
    gsap.from(bottomBar, {
      y: 20,
      opacity: 0,
      duration: 0.8,
      ease: 'power2.out',
      scrollTrigger: {
        trigger: bottomBar,
        start: 'top 98%',
        toggleActions: 'play none none none'
      }
    });
  }
}
