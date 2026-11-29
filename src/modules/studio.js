// src/modules/studio.js
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

/**
 * Initialize attractive scroll‑based animations for the right side of the
 * "#studio" section (About / Technical Skills). The goal is to fill the empty
 * space with lively, lightweight effects using the existing GSAP stack.
 */
export function initStudioAnimations() {
  const container = document.querySelector("#studio .info-grid-right");
  if (!container) return;

  // Animate any images inside the right grid.
  const images = container.querySelectorAll("img");
  if (images.length) {
    gsap.from(images, {
      y: 30,
      opacity: 0,
      stagger: 0.15,
      duration: 0.8,
      ease: "power2.out",
      scrollTrigger: {
        trigger: container,
        start: "top 80%",
        toggleActions: "play none none reverse",
      },
    });
  }

  // Animate paragraph or any text block.
  const text = container.querySelector("p");
  if (text) {
    gsap.from(text, {
      y: 20,
      opacity: 0,
      duration: 0.8,
      ease: "power2.out",
      scrollTrigger: {
        trigger: text,
        start: "top 85%",
        toggleActions: "play none none reverse",
      },
    });
  }
}
