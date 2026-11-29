import gsap from 'gsap';

export function initLoader(onComplete) {
  const loader = document.querySelector('.loader');
  const counter = document.getElementById('loader-counter');
  const loaderImages = document.querySelectorAll('.loader-img');
  const nLoad = document.querySelector('.n-load');
  
  if (!loader) {
    if (onComplete) onComplete();
    return;
  }

  // Pre-set loader display
  gsap.set(loader, { display: 'block', height: '100vh' });

  // Animate floating items initial jitter
  loaderImages.forEach((img, idx) => {
    gsap.fromTo(img, 
      { scale: 0, rotation: -20 + idx * 10, y: 30 },
      { scale: 1, rotation: 0, y: 0, duration: 0.8, delay: 0.1 * idx, ease: 'back.out(1.7)' }
    );
  });

  // Counter object
  const countObj = { val: 100 };
  const duration = 2.4;

  gsap.to(countObj, {
    val: 0,
    duration: duration,
    ease: 'power2.inOut',
    onUpdate: () => {
      if (counter) {
        counter.textContent = Math.round(countObj.val).toString().padStart(3, '0');
      }
    },
    onComplete: () => {
      if (counter) counter.textContent = '000';
      
      // Scale out floating items
      gsap.to(loaderImages, {
        scale: 0,
        opacity: 0,
        duration: 0.5,
        stagger: 0.05,
        ease: 'power4.in'
      });

      if (nLoad) {
        gsap.to(nLoad, {
          scale: 0.8,
          opacity: 0,
          duration: 0.5,
          ease: 'power4.in'
        });
      }

      // Slide loader up (height to 0)
      gsap.to(loader, {
        height: 0,
        duration: 1.4,
        ease: 'power4.inOut',
        delay: 0.2,
        onComplete: () => {
          gsap.set(loader, { display: 'none' });
          if (onComplete) onComplete();
        }
      });
    }
  });
}
