import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

export function initWorks() {
  const letters = document.querySelectorAll('.works-word-block-state1 .works-word');
  
  if (letters.length > 0) {
    gsap.from(letters, {
      y: 60,
      opacity: 0,
      stagger: 0.08,
      duration: 1,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: '#works',
        start: 'top 80%',
        toggleActions: 'play none none none'
      }
    });

    // Subtle interactive hover on letters
    letters.forEach((letter) => {
      letter.style.cursor = 'pointer';
      letter.addEventListener('mouseenter', () => {
        gsap.to(letter, {
          y: -10,
          scale: 1.15,
          duration: 0.3,
          ease: 'back.out(2)'
        });
      });
      letter.addEventListener('mouseleave', () => {
        gsap.to(letter, {
          y: 0,
          scale: 1,
          duration: 0.4,
          ease: 'power2.out'
        });
      });
    });
  }

  // Work items image reveal on scroll
  const workItems = document.querySelectorAll('.work_item');
  workItems.forEach((item, idx) => {
    const img = item.querySelector('.img-work');
    if (img) {
      gsap.fromTo(img,
        { scale: 1.15, filter: 'grayscale(100%)' },
        {
          scale: 1,
          filter: 'grayscale(0%)',
          duration: 1.2,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: item,
            start: 'top 85%',
            toggleActions: 'play none none none'
          }
        }
      );
    }

    gsap.from(item, {
      y: 40,
      opacity: 0,
      duration: 0.8,
      delay: window.innerWidth <= 991 ? 0 : idx * 0.1,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: item,
        start: 'top 92%',
        toggleActions: 'play none none none'
      }
    });
  });
}
