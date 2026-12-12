const goals = document.querySelectorAll('.goals button');
for (const choice of goals) {
  choice.addEventListener('click', () => {
    for (const button of goals) {
      const active = button === choice;
      button.setAttribute('aria-pressed', String(active));
      document.getElementById(button.getAttribute('aria-controls')).hidden = !active;
    }
  });
}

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

const playback = document.getElementById('playback');
const stages = [...document.querySelectorAll('.transport [aria-controls]')];
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
let playing = !reducedMotion.matches;
let visible = false;
let index = 0;
let advance;

function updatePlayback() {
  clearTimeout(advance);
  playback.textContent = playing ? 'Ⅱ' : '▶';
  playback.setAttribute('aria-label', playing ? playback.dataset.pause : playback.dataset.play);
  if (playing && visible && !document.hidden) {
    advance = setTimeout(() => showStage((index + 1) % stages.length), 8000);
  }
}

function showStage(next) {
  index = next;
  stages.forEach((stage, i) => {
    stage.setAttribute('aria-pressed', String(i === index));
    document.getElementById(stage.getAttribute('aria-controls')).hidden = i !== index;
  });
  updatePlayback();
}

playback.addEventListener('click', () => {
  playing = !playing;
  updatePlayback();
});
stages.forEach((stage, i) => stage.addEventListener('click', () => {
  playing = false;
  showStage(i);
}));
document.addEventListener('visibilitychange', updatePlayback);
reducedMotion.addEventListener('change', () => {
  playing = !reducedMotion.matches;
  updatePlayback();
});
updatePlayback();
new IntersectionObserver(([entry]) => {
  visible = entry.isIntersecting;
  updatePlayback();
}).observe(document.querySelector('.screen'));
