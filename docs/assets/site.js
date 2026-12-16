const status = document.getElementById('copy-status');

async function copyText(text, button, successLabel) {
  try {
    await navigator.clipboard.writeText(text);
    const previous = button.textContent;
    button.textContent = successLabel;
    status.textContent = successLabel;
    window.setTimeout(() => { button.textContent = previous; }, 2200);
  } catch {
    status.textContent = 'Copy is unavailable. Select the prompt text above, or copy the page address from your browser.';
    const target = button.dataset.copy && document.getElementById(button.dataset.copy);
    if (target) {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(target);
      selection.removeAllRanges();
      selection.addRange(range);
    }
  }
}

document.querySelectorAll('[data-copy]').forEach(button => {
  button.addEventListener('click', () => {
    copyText(document.getElementById(button.dataset.copy).textContent, button, 'Copied!');
  });
});

const video = document.getElementById('demo-video');
const playButton = document.getElementById('play-demo');
playButton.addEventListener('click', async () => {
  try {
    if (video.paused) {
      await video.play();
    } else {
      video.pause();
    }
  } catch {
    status.textContent = 'Use the video player controls to start the demo.';
    video.focus();
  }
});
video.addEventListener('play', () => { playButton.textContent = 'Ⅱ Pause demo'; });
video.addEventListener('pause', () => { playButton.textContent = '▶ Play with sound'; });
video.addEventListener('ended', () => { playButton.textContent = '↻ Play again'; });

document.getElementById('share-page').addEventListener('click', event => {
  copyText('https://tntpsu.github.io/ai-music-to-lights/', event.currentTarget, 'Link copied!');
});
