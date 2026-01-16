
// Minimal, dependency-free snow effect utilities
// Exports: createSnow(), showSnow(bool), destroySnow()

const _snowState = {
  styleEl: null,
  container: null,
  createdContainer: false,
  flakes: [],
};

function isClient() {
  return typeof window !== 'undefined' && typeof document !== 'undefined';
}

export function createSnow(opts = {}) {
  if (!isClient()) return;

  // Avoid recreating
  if (_snowState.styleEl) return;

  const numFlakes = opts.numFlakes || 36;

  // Inject styles
  const style = document.createElement('style');
  style.id = 'pure-snow-styles';
  style.textContent = `
  #snow { position: absolute; top:0; left:0; width:100%; height:100%; pointer-events:none; overflow:hidden; z-index:9999; }
  .flake { position: absolute; top:-10%; user-select:none; color: white; opacity:0.9; will-change: transform, opacity; }
  @keyframes fall {
    0% { transform: translateY(-10vh) rotate(0deg); opacity: 0.9 }
    100% { transform: translateY(110vh) rotate(360deg); opacity: 0.6 }
  }
  `;
  document.head.appendChild(style);
  _snowState.styleEl = style;

  // Container: use existing #snow if present, otherwise create
  let container = document.getElementById('snow');
  if (!container) {
    container = document.createElement('div');
    container.id = 'snow';
    container.style.position = 'fixed';
    container.style.top = '0';
    container.style.left = '0';
    container.style.width = '100%';
    container.style.height = '100%';
    container.style.pointerEvents = 'none';
    document.body.appendChild(container);
    _snowState.createdContainer = true;
  } else {
    _snowState.createdContainer = false;
    // ensure container has necessary styles
    container.style.pointerEvents = 'none';
    container.style.overflow = 'hidden';
  }

  _snowState.container = container;

  // Create flakes
  for (let i = 0; i < numFlakes; i++) {
    const flake = document.createElement('span');
    flake.className = 'flake';
    flake.innerText = opts.flakeChar || '❄';

    const size = Math.round(8 + Math.random() * 18); // px
    const left = Math.random() * 100; // %
    const duration = (6 + Math.random() * 8).toFixed(2) + 's';
    const delay = (Math.random() * -12).toFixed(2) + 's';

    flake.style.fontSize = size + 'px';
    flake.style.left = left + '%';
    flake.style.opacity = (0.6 + Math.random() * 0.4).toFixed(2);
    flake.style.animation = `fall ${duration} linear ${delay} infinite`;

    // Slight horizontal drift using transform translateX animation via inline animation
    // Add a small horizontal oscillation with CSS variable
    flake.style.setProperty('--drift', (Math.random() * 40 - 20) + 'px');

    container.appendChild(flake);
    _snowState.flakes.push(flake);
  }
}

export function showSnow(shouldShow = true) {
  if (!isClient()) return;
  const c = _snowState.container || document.getElementById('snow');
  if (!c) return;

  if (shouldShow) {
    c.style.display = 'block';
    // resume animations
    _snowState.flakes.forEach(f => {
      f.style.animationPlayState = 'running';
    });
  } else {
    // pause animations and hide container
    _snowState.flakes.forEach(f => {
      f.style.animationPlayState = 'paused';
    });
    c.style.display = 'none';
  }
}

export function destroySnow() {
  if (!isClient()) return;

  // remove flakes
  if (_snowState.container) {
    _snowState.flakes.forEach(f => {
      if (f.parentNode) f.parentNode.removeChild(f);
    });
    _snowState.flakes = [];

    if (_snowState.createdContainer && _snowState.container.parentNode) {
      _snowState.container.parentNode.removeChild(_snowState.container);
    } else if (_snowState.container) {
      // keep container (likely provided by Vue template) but clear children
      _snowState.container.innerHTML = '';
    }
    _snowState.container = null;
    _snowState.createdContainer = false;
  }

  // remove injected style
  if (_snowState.styleEl && _snowState.styleEl.parentNode) {
    _snowState.styleEl.parentNode.removeChild(_snowState.styleEl);
  }
  _snowState.styleEl = null;
}
