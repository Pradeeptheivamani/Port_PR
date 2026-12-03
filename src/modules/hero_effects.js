import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

export function initHeroEffects() {
  const heroSection = document.querySelector('.section-w');
  const heroHome = document.querySelector('.section.hero-home');
  const heroSvg = document.querySelector('.nothin-hero-svg');
  if (!heroSection || !heroSvg) return;

  const letters = [...heroSvg.querySelectorAll('.hero-letter:not(.nothin-apos)')];
  const accent = heroSvg.querySelector('.nothin-apos');

  // Pre-set letters initial state (clipped / below)
  if (letters.length) {
    gsap.set(letters, { yPercent: 120, autoAlpha: 0 });
  }
  if (accent) {
    gsap.set(accent, { scale: 0, autoAlpha: 0, transformOrigin: 'center center' });
  }

  // ================= 1. ENTRANCE STAGGER REVEAL =================
  window.playHeroReveal = function() {
    if (letters.length) {
      // Randomize entrance order slightly like noth.in
      const shuffled = letters.slice().sort(() => Math.random() - 0.5);
      
      gsap.fromTo(shuffled,
        { autoAlpha: 1, yPercent: 120 },
        {
          yPercent: 0,
          duration: 1.8,
          ease: 'power4.inOut',
          stagger: 0.07,
          delay: 0.2
        }
      );
    }

    if (accent) {
      gsap.fromTo(accent,
        { autoAlpha: 1, scale: 0 },
        {
          scale: 1,
          duration: 0.8,
          ease: 'back.out(1.4)',
          delay: 1.2
        }
      );
    }
  };

  // ================= 2. MAGNETIC HOVER ON LETTERS =================
  const allLetters = [...heroSvg.querySelectorAll('.hero-letter')];
  allLetters.forEach((letter) => {
    letter.style.cursor = 'pointer';
    letter.style.transition = 'color 0.2s ease';

    letter.addEventListener('mouseenter', () => {
      const rot = (Math.random() - 0.5) * 12;
      gsap.to(letter, {
        y: -24,
        scale: 1.08,
        rotation: rot,
        fill: '#ffffff',
        transformOrigin: 'center bottom',
        duration: 0.35,
        ease: 'back.out(2)'
      });
    });

    letter.addEventListener('mouseleave', () => {
      gsap.to(letter, {
        y: 0,
        scale: 1,
        rotation: 0,
        fill: '#ffffff',
        duration: 0.6,
        ease: 'elastic.out(1.2, 0.4)'
      });
    });
  });

  // ================= 3. 3D PERSPECTIVE CYBERSPACE GRID & STARFIELD CANVAS =================
  const cyberCanvas = document.getElementById('hero-cyberspace-canvas');
  if (cyberCanvas && heroHome) {
    const ctx = cyberCanvas.getContext('2d');
    let cw = 0;
    let ch = 0;
    let dpr = Math.min(window.devicePixelRatio || 1, 2);

    let mouseNormX = 0;
    let mouseNormY = 0;
    let currTiltX = 0;
    let currTiltY = 0;

    function resizeCyber() {
      const rect = heroHome.getBoundingClientRect();
      cw = rect.width;
      ch = rect.height;
      cyberCanvas.width = cw * dpr;
      cyberCanvas.height = ch * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }

    resizeCyber();
    window.addEventListener('resize', resizeCyber);

    window.addEventListener('mousemove', (e) => {
      mouseNormX = (e.clientX / window.innerWidth) * 2 - 1;
      mouseNormY = (e.clientY / window.innerHeight) * 2 - 1;
    });

    // Ambient floating star-particles
    const particleCount = 65;
    const particles = [];
    for (let i = 0; i < particleCount; i++) {
      particles.push({
        x: Math.random() * (cw || 1200),
        y: Math.random() * (ch || 800),
        vx: (Math.random() - 0.5) * 0.4,
        vy: -Math.random() * 0.6 - 0.2,
        size: Math.random() * 2 + 0.8,
        alpha: Math.random() * 0.5 + 0.2,
        hue: Math.random() < 0.4 ? 150 : 200 // teal / cyan
      });
    }

    let startTime = Date.now();

    function renderCyberspace() {
      ctx.clearRect(0, 0, cw, ch);

      // Smooth lerp mouse parallax
      currTiltX += (mouseNormX * 70 - currTiltX) * 0.05;
      currTiltY += (mouseNormY * 35 - currTiltY) * 0.05;

      const horizonX = cw * 0.5 + currTiltX;
      const horizonY = ch * 0.46 + currTiltY;
      const groundH = ch - horizonY;

      // 1. Draw Perspective Grid Lines
      const rayCount = 20;
      ctx.lineWidth = 1;

      for (let r = 0; r <= rayCount; r++) {
        const spread = (r / rayCount) * (cw * 2.2) - (cw * 0.6);
        const rayGrad = ctx.createLinearGradient(horizonX, horizonY, spread, ch);
        rayGrad.addColorStop(0, 'rgba(0, 255, 136, 0)');
        rayGrad.addColorStop(0.3, 'rgba(56, 189, 248, 0.08)');
        rayGrad.addColorStop(1, 'rgba(0, 255, 136, 0.22)');

        ctx.strokeStyle = rayGrad;
        ctx.beginPath();
        ctx.moveTo(horizonX, horizonY);
        ctx.lineTo(spread, ch);
        ctx.stroke();
      }

      // Horizontal Moving Perspective Lines
      const lineCount = 18;
      const animSpeed = 0.00035;
      const offset = ((Date.now() - startTime) * animSpeed) % 1;

      for (let l = 1; l <= lineCount; l++) {
        const normZ = (l + offset) / lineCount;
        const ly = horizonY + groundH * Math.pow(normZ, 2.2);
        const alpha = Math.pow(normZ, 1.8) * 0.25;

        if (ly <= ch) {
          const horizGrad = ctx.createLinearGradient(0, ly, cw, ly);
          horizGrad.addColorStop(0, 'rgba(56, 189, 248, 0)');
          horizGrad.addColorStop(0.5, `rgba(0, 255, 136, ${alpha})`);
          horizGrad.addColorStop(1, 'rgba(56, 189, 248, 0)');

          ctx.strokeStyle = horizGrad;
          ctx.beginPath();
          ctx.moveTo(0, ly);
          ctx.lineTo(cw, ly);
          ctx.stroke();
        }
      }

      // 2. Horizon Glow Line
      const glowGrad = ctx.createLinearGradient(0, horizonY, cw, horizonY);
      glowGrad.addColorStop(0, 'rgba(0, 0, 0, 0)');
      glowGrad.addColorStop(0.2, 'rgba(56, 189, 248, 0.15)');
      glowGrad.addColorStop(0.5, 'rgba(0, 255, 136, 0.45)');
      glowGrad.addColorStop(0.8, 'rgba(56, 189, 248, 0.15)');
      glowGrad.addColorStop(1, 'rgba(0, 0, 0, 0)');

      ctx.strokeStyle = glowGrad;
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(0, horizonY);
      ctx.lineTo(cw, horizonY);
      ctx.stroke();

      // 3. Ambient Floating Particles
      for (let i = 0; i < particles.length; i++) {
        const p = particles[i];
        p.x += p.vx;
        p.y += p.vy;

        if (p.y < 0) {
          p.y = ch + 10;
          p.x = Math.random() * cw;
        }
        if (p.x < 0) p.x = cw;
        if (p.x > cw) p.x = 0;

        ctx.fillStyle = `hsla(${p.hue}, 90%, 65%, ${p.alpha})`;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
        ctx.fill();
      }

      requestAnimationFrame(renderCyberspace);
    }

    renderCyberspace();
  }

  // ================= 4. FLOATING 3D ELEMENTS INTERACTIVE MOUSE PARALLAX =================
  const floatItems = [...document.querySelectorAll('.hero-float-item')];
  if (floatItems.length) {
    let targetParallaxX = 0;
    let targetParallaxY = 0;
    let curParallaxX = 0;
    let curParallaxY = 0;

    window.addEventListener('mousemove', (e) => {
      targetParallaxX = (e.clientX / window.innerWidth) * 2 - 1;
      targetParallaxY = (e.clientY / window.innerHeight) * 2 - 1;
    });

    function updateParallax() {
      curParallaxX += (targetParallaxX - curParallaxX) * 0.08;
      curParallaxY += (targetParallaxY - curParallaxY) * 0.08;

      floatItems.forEach((item) => {
        const speed = parseFloat(item.dataset.speed || '0.05');
        const px = curParallaxX * speed * 450;
        const py = curParallaxY * speed * 300;
        item.style.translate = `${px}px ${py}px`;
      });

      requestAnimationFrame(updateParallax);
    }

    updateParallax();

    // Hover bounce on 3D elements
    floatItems.forEach((item) => {
      item.addEventListener('mouseenter', () => {
        gsap.to(item, {
          scale: 1.18,
          rotation: (Math.random() - 0.5) * 20,
          duration: 0.4,
          ease: 'back.out(2.5)'
        });
      });

      item.addEventListener('mouseleave', () => {
        gsap.to(item, {
          scale: 1,
          rotation: 0,
          duration: 0.6,
          ease: 'elastic.out(1.2, 0.4)'
        });
      });
    });
  }

  // ================= 5. FLUID / SMOKE MOUSE TRAIL CANVAS =================
  const canvas = document.createElement('canvas');
  canvas.className = 'mask-reveal-canvas';
  Object.assign(canvas.style, {
    position: 'absolute',
    inset: '0',
    width: '100%',
    height: '100%',
    display: 'block',
    pointerEvents: 'none',
    zIndex: '2'
  });

  heroSection.appendChild(canvas);

  const ctx = canvas.getContext('2d');
  let width = (canvas.width = heroSection.offsetWidth);
  let height = (canvas.height = heroSection.offsetHeight);

  window.addEventListener('resize', () => {
    width = canvas.width = heroSection.offsetWidth;
    height = canvas.height = heroSection.offsetHeight;
  });

  // Fluid splat particles
  const trail = [];
  const maxTrail = 40;

  heroSection.addEventListener('mousemove', (e) => {
    const rect = heroSection.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;

    // Add fluid splat
    for (let i = 0; i < 2; i++) {
      trail.push({
        x: x + (Math.random() - 0.5) * 20,
        y: y + (Math.random() - 0.5) * 20,
        vx: (Math.random() - 0.5) * 2,
        vy: (Math.random() - 0.5) * 2,
        radius: Math.random() * 40 + 20,
        alpha: 0.4,
        hue: Math.random() < 0.3 ? 150 : 210
      });
    }

    if (trail.length > maxTrail) {
      trail.splice(0, trail.length - maxTrail);
    }
  });

  function renderFluidCanvas() {
    ctx.clearRect(0, 0, width, height);

    for (let i = trail.length - 1; i >= 0; i--) {
      const p = trail[i];
      p.x += p.vx;
      p.y += p.vy;
      p.radius *= 0.96;
      p.alpha *= 0.94;

      if (p.alpha <= 0.01 || p.radius <= 1) {
        trail.splice(i, 1);
        continue;
      }

      const grad = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.radius);
      grad.addColorStop(0, `hsla(${p.hue}, 100%, 75%, ${p.alpha})`);
      grad.addColorStop(0.5, `hsla(${p.hue}, 80%, 50%, ${p.alpha * 0.4})`);
      grad.addColorStop(1, 'rgba(0, 0, 0, 0)');

      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
      ctx.fill();
    }

    requestAnimationFrame(renderFluidCanvas);
  }

  renderFluidCanvas();

  // ================= 6. SCROLL PARALLAX DISPERSION =================
  if (letters.length) {
    const isMobile = window.innerWidth <= 767;
    gsap.to(letters, {
      y: (i) => (isMobile ? -18 : -60) - (i % 2) * (isMobile ? 8 : 30),
      stagger: 0.02,
      ease: 'none',
      scrollTrigger: {
        trigger: heroSection,
        start: 'top top',
        end: 'bottom top',
        scrub: 1.2
      }
    });
  }
}
