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
