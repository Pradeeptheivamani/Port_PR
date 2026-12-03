import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

export function initInteractiveShowreel() {
  const container = document.getElementById('developer-showcase-container');
  const canvas = document.getElementById('showreel-canvas');
  const tabBtns = document.querySelectorAll('.dev-tab-btn');
  const panels = document.querySelectorAll('.dev-panel');
  const progressLine = document.getElementById('tab-progress-line');

  if (!container) return;

  // ================= 1. CANVAS PARTICLE & WAVE ANIMATION =================
  let resizeShowreelCanvas = () => {};
  if (canvas) {
    const ctx = canvas.getContext('2d');
    let width = (canvas.width = canvas.offsetWidth);
    let height = (canvas.height = canvas.offsetHeight);

    resizeShowreelCanvas = () => {
      const nextW = canvas.offsetWidth;
      const nextH = canvas.offsetHeight;
      if (nextW > 0 && nextH > 0) {
        width = canvas.width = nextW;
        height = canvas.height = nextH;
      }
    };

    let particles = [];
    const particleCount = Math.min(45, Math.floor(width / 25));

    for (let i = 0; i < particleCount; i++) {
      particles.push({
        x: Math.random() * width,
        y: Math.random() * height,
        vx: (Math.random() - 0.5) * 0.7,
        vy: (Math.random() - 0.5) * 0.7,
        size: Math.random() * 2 + 1,
        alpha: Math.random() * 0.4 + 0.2
      });
    }

    let mouse = { x: -1000, y: -1000 };
    container.addEventListener('mousemove', (e) => {
      const rect = container.getBoundingClientRect();
      mouse.x = e.clientX - rect.left;
      mouse.y = e.clientY - rect.top;
    });

    container.addEventListener('mouseleave', () => {
      mouse.x = -1000;
      mouse.y = -1000;
    });

    let waveTick = 0;

    function renderCanvas() {
      ctx.clearRect(0, 0, width, height);

      // 1. Grid lines
      ctx.strokeStyle = 'rgba(255, 255, 255, 0.03)';
      ctx.lineWidth = 1;
      const step = 40;
      for (let x = 0; x < width; x += step) {
        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x, height);
        ctx.stroke();
      }
      for (let y = 0; y < height; y += step) {
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(width, y);
        ctx.stroke();
      }

      // 2. Animated Signal Waveform at bottom
      waveTick += 0.03;
      ctx.beginPath();
      ctx.strokeStyle = 'rgba(0, 255, 136, 0.25)';
      ctx.lineWidth = 1.5;
      for (let x = 0; x < width; x += 6) {
        const y = height - 25 + Math.sin(x * 0.015 + waveTick) * 12 * Math.sin(x * 0.005);
        if (x === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();

      // 3. Connect Particles
      for (let i = 0; i < particles.length; i++) {
        const p1 = particles[i];

        // Move
        p1.x += p1.vx;
        p1.y += p1.vy;

        if (p1.x < 0) p1.x = width;
        if (p1.x > width) p1.x = 0;
        if (p1.y < 0) p1.y = height;
        if (p1.y > height) p1.y = 0;

        // Draw particle
        ctx.fillStyle = `rgba(255, 255, 255, ${p1.alpha})`;
        ctx.beginPath();
        ctx.arc(p1.x, p1.y, p1.size, 0, Math.PI * 2);
        ctx.fill();

        // Connect nearby
        for (let j = i + 1; j < particles.length; j++) {
          const p2 = particles[j];
          const dist = Math.hypot(p1.x - p2.x, p1.y - p2.y);
          if (dist < 110) {
            ctx.strokeStyle = `rgba(255, 255, 255, ${0.12 * (1 - dist / 110)})`;
            ctx.lineWidth = 0.75;
            ctx.beginPath();
            ctx.moveTo(p1.x, p1.y);
            ctx.lineTo(p2.x, p2.y);
            ctx.stroke();
          }
        }

        // Connect to mouse
        const mouseDist = Math.hypot(p1.x - mouse.x, p1.y - mouse.y);
        if (mouseDist < 140) {
          ctx.strokeStyle = `rgba(0, 255, 136, ${0.4 * (1 - mouseDist / 140)})`;
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.moveTo(p1.x, p1.y);
          ctx.lineTo(mouse.x, mouse.y);
          ctx.stroke();
        }
      }

      requestAnimationFrame(renderCanvas);
    }

    renderCanvas();

    window.addEventListener('resize', resizeShowreelCanvas);
    if (typeof ResizeObserver !== 'undefined') {
      const ro = new ResizeObserver(() => resizeShowreelCanvas());
      ro.observe(container);
    }
  }

  // ================= 2. TAB CONTROLS & AUTO-ROTATION =================
  let currentIdx = 0;
  const autoRotateDuration = 6000; // 6 seconds per panel
  let timerStart = Date.now();
  let isPaused = false;
  let timerRaf = null;

  function switchTab(newIdx) {
    if (newIdx === currentIdx && panels[newIdx].classList.contains('active')) return;

    tabBtns.forEach((btn, idx) => {
      btn.classList.toggle('active', idx === newIdx);
    });

    panels.forEach((panel, idx) => {
      if (idx === newIdx) {
        panel.classList.add('active');
        gsap.fromTo(
          panel,
          { opacity: 0, y: 15 },
          { opacity: 1, y: 0, duration: 0.45, ease: 'power2.out' }
        );
      } else {
        panel.classList.remove('active');
      }
    });

    currentIdx = newIdx;
    timerStart = Date.now();
    requestAnimationFrame(() => resizeShowreelCanvas());
  }

  tabBtns.forEach((btn, idx) => {
    btn.addEventListener('click', () => {
      switchTab(idx);
    });
  });

  // Pause on hover
  container.addEventListener('mouseenter', () => {
    isPaused = true;
  });
  container.addEventListener('mouseleave', () => {
    isPaused = false;
    timerStart = Date.now();
  });

  function updateTimer() {
    if (!isPaused && progressLine) {
      const elapsed = Date.now() - timerStart;
      const progress = Math.min(1, elapsed / autoRotateDuration);
      progressLine.style.width = `${progress * 100}%`;

      if (progress >= 1) {
        const nextIdx = (currentIdx + 1) % tabBtns.length;
        switchTab(nextIdx);
      }
    }
    timerRaf = requestAnimationFrame(updateTimer);
  }

  updateTimer();

  // ScrollTrigger entrance animation
  gsap.fromTo(
    container,
    { scale: 0.94, opacity: 0, y: 40 },
    {
      scale: 1,
      opacity: 1,
      y: 0,
      duration: 1.1,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: '#showreel',
        start: 'top 80%',
        toggleActions: 'play none none none'
      }
    }
  );
}
