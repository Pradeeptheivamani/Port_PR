import gsap from 'gsap';

export function initCursor() {
  const cursor = document.getElementById('work-cursor');
  if (!cursor) return;

  // Only run custom cursor on non-touch devices
  if (window.matchMedia('(pointer: coarse)').matches) {
    cursor.style.display = 'none';
    return;
  }

  let tx = 0;
  let ty = 0;
  let cx = 0;
  let cy = 0;
  let isMoving = false;
  let isHovering = false;
  let rafId = null;
  const lerpFactor = 0.12;

  gsap.set(cursor, {
    position: 'fixed',
    left: 0,
    top: 0,
    xPercent: -50,
    yPercent: -50,
    scale: 0,
    autoAlpha: 0,
    pointerEvents: 'none',
    zIndex: 999
  });

  function update() {
    cx += (tx - cx) * lerpFactor;
    cy += (ty - cy) * lerpFactor;

    gsap.set(cursor, { x: cx, y: cy });

    if (isMoving || Math.abs(tx - cx) > 0.1 || Math.abs(ty - cy) > 0.1) {
      rafId = requestAnimationFrame(update);
    } else {
      rafId = null;
      isMoving = false;
    }
  }

  window.addEventListener('mousemove', (e) => {
    tx = e.clientX;
    ty = e.clientY;

    if (!isMoving) {
      isMoving = true;
      if (!rafId) {
        rafId = requestAnimationFrame(update);
      }
    }
  });

  const workItems = document.querySelectorAll('.work_item, .work-link');
  workItems.forEach((item) => {
    item.addEventListener('mouseenter', () => {
      isHovering = true;
      gsap.to(cursor, {
        scale: 1,
        autoAlpha: 1,
        duration: 0.4,
        ease: 'power3.out'
      });
    });

    item.addEventListener('mouseleave', () => {
      isHovering = false;
      gsap.to(cursor, {
        scale: 0,
        autoAlpha: 0,
        duration: 0.3,
        ease: 'power3.in'
      });
    });
  });
}
