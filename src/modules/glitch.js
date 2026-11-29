import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

export function initGlitch() {
  const glitchSection = document.querySelector('.section.glitch');
  const textBlocks = document.querySelectorAll('.text-block-6');
  const glitchImg = document.querySelector('.img-ascenseur');

  if (!glitchSection || !textBlocks.length) return;

  const originalTexts = Array.from(textBlocks).map(el => el.innerHTML);
  const chars = '01#%&*+=-_~^!?:;{}[]/\\|§@';

  function getRandomGlitch(str) {
    return str.split('').map(char => {
      if (char === ' ' || char === '<' || char === '>' || char === '/' || char === 'b' || char === 'r') {
        return char;
      }
      return Math.random() < 0.25 ? chars[Math.floor(Math.random() * chars.length)] : char;
    }).join('');
  }

  let glitchInterval = null;

  ScrollTrigger.create({
    trigger: glitchSection,
    start: 'top bottom',
    end: 'bottom top',
    onEnter: () => startGlitch(),
    onEnterBack: () => startGlitch(),
    onLeave: () => stopGlitch(),
    onLeaveBack: () => stopGlitch()
  });

  function startGlitch() {
    if (glitchInterval) return;
    glitchInterval = setInterval(() => {
      textBlocks.forEach((block, idx) => {
        if (Math.random() > 0.4) {
          block.innerHTML = getRandomGlitch(originalTexts[idx]);
          setTimeout(() => {
            block.innerHTML = originalTexts[idx];
          }, 120);
        }
      });
    }, 450);
  }

  function stopGlitch() {
    if (glitchInterval) {
      clearInterval(glitchInterval);
      glitchInterval = null;
    }
    textBlocks.forEach((block, idx) => {
      block.innerHTML = originalTexts[idx];
    });
  }

  // Parallax on the background image
  if (glitchImg) {
    gsap.fromTo(glitchImg,
      { y: -50, scale: 1.1 },
      {
        y: 50,
        scale: 1,
        ease: 'none',
        scrollTrigger: {
          trigger: glitchSection,
          start: 'top bottom',
          end: 'bottom top',
          scrub: 1.5
        }
      }
    );
  }
}
