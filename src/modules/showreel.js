import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

export function initShowreel() {
  const video = document.getElementById('developer-video');
  const toggleBtn = document.getElementById('video-toggle-btn');
  const chapterBtns = document.querySelectorAll('.showreel-chapter-btn');
  const container = document.getElementById('developer-video-container');

  if (!video) return;

  // 1. Play / Pause Toggle
  if (toggleBtn) {
    toggleBtn.addEventListener('click', () => {
      if (video.paused) {
        video.play();
        toggleBtn.textContent = 'PAUSE ❚❚';
      } else {
        video.pause();
        toggleBtn.textContent = 'PLAY ▶';
      }
    });
  }

  // 2. Interactive Chapter Scrubbing
  chapterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const time = parseFloat(btn.getAttribute('data-time') || '0');
      video.currentTime = time;
      if (video.paused) {
        video.play();
        if (toggleBtn) toggleBtn.textContent = 'PAUSE ❚❚';
      }

      chapterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
    });
  });

  // 3. Sync Active Chapter with Video Time
  video.addEventListener('timeupdate', () => {
    const curTime = video.currentTime;
    let activeIdx = 0;

    chapterBtns.forEach((btn, idx) => {
      const time = parseFloat(btn.getAttribute('data-time') || '0');
      if (curTime >= time - 0.2) {
        activeIdx = idx;
      }
    });

    chapterBtns.forEach((btn, idx) => {
      if (idx === activeIdx) {
        btn.classList.add('active');
      } else {
        btn.classList.remove('active');
      }
    });
  });

  // 4. GSAP ScrollTrigger Entrance Animation for Showreel
  if (container) {
    gsap.fromTo(container,
      { scale: 0.92, opacity: 0.8, y: 50 },
      {
        scale: 1,
        opacity: 1,
        y: 0,
        duration: 1.2,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: '#showreel',
          start: 'top 75%',
          toggleActions: 'play none none none'
        }
      }
    );
  }
}
