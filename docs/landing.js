const field = document.querySelector('textarea');
const statusLine = document.querySelector('[role=status]');
let timer;
async function copyPrompt() {
  clearTimeout(timer);
  try {
    await navigator.clipboard.writeText(field.value);
    statusLine.textContent = field.dataset.copied;
  } catch {
    document.querySelector('details').open = true;
    field.focus();
    field.select();
    statusLine.textContent = field.dataset.manual;
  }
  timer = setTimeout(() => { statusLine.textContent = ''; }, 4000);
}
for (const button of document.querySelectorAll('[data-copy]')) {
  button.addEventListener('click', copyPrompt);
}

const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');

function setupCarousel(viewport, controls, progress, interval) {
  const buttons = [...controls.querySelectorAll('[aria-controls]')];
  const slides = buttons.map(button => document.getElementById(button.getAttribute('aria-controls')));
  let index = buttons.findIndex(button => button.getAttribute('aria-pressed') === 'true');
  let inView = false;
  let timeout;
  let progressAnimation;
  let transition = [];

  function canAdvance() {
    return inView && document.visibilityState === 'visible';
  }

  function schedule() {
    clearTimeout(timeout);
    progressAnimation?.cancel();
    if (!canAdvance()) return;

    if (!reducedMotion.matches) {
      progressAnimation = progress.animate([
        { transform: 'scaleX(0)' },
        { transform: 'scaleX(1)' }
      ], { duration: interval, fill: 'forwards' });
    }
    timeout = setTimeout(() => {
      if (canAdvance()) select((index + 1) % slides.length, 1);
    }, interval);
  }

  function select(next, direction) {
    if (next !== index) {
      const previous = slides[index];
      transition.forEach(animation => animation.cancel());
      buttons[index].setAttribute('aria-pressed', 'false');
      buttons[next].setAttribute('aria-pressed', 'true');
      previous.setAttribute('aria-hidden', 'true');
      slides[next].removeAttribute('aria-hidden');
      index = next;

      if (reducedMotion.matches) {
        transition = [slides[next].animate([{ opacity: 0 }, { opacity: 1 }], 180)];
      } else {
        const timing = { duration: 460, easing: 'cubic-bezier(.22,.61,.36,1)' };
        transition = [
          previous.animate([
            { visibility: 'visible', transform: 'translateX(0)' },
            { visibility: 'visible', transform: `translateX(${-direction * 100}%)` }
          ], timing),
          slides[next].animate([
            { transform: `translateX(${direction * 100}%)` },
            { transform: 'translateX(0)' }
          ], timing)
        ];
      }
    }
    schedule();
  }

  slides.forEach((slide, i) => {
    if (i !== index) slide.setAttribute('aria-hidden', 'true');
    slide.removeAttribute('hidden');
    buttons[i].addEventListener('click', () => select(i, Math.sign(i - index)));
  });

  const threshold = 0.6;
  new IntersectionObserver(([entry]) => {
    inView = entry.intersectionRatio >= threshold;
    schedule();
  }, { threshold }).observe(viewport);

  document.addEventListener('visibilitychange', schedule);
  reducedMotion.addEventListener('change', () => {
    transition.forEach(animation => animation.cancel());
    schedule();
  });
}

setupCarousel(
  document.querySelector('.chat-scenes'),
  document.querySelector('.transport'),
  document.querySelector('.chat-progress i'),
  8000
);
setupCarousel(
  document.querySelector('.goal-advice'),
  document.querySelector('.goals'),
  document.querySelector('.goal-progress i'),
  7500
);
