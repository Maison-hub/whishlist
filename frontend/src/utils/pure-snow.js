// Minimal pure-snow utility module for Vue projects
// Exports: createSnow(), showSnow(visible), destroySnow()

const STYLE_ID = 'pure-snow-styles'
const CONTAINER_ID = 'pure-snow-container'

function createStyle() {
  if (document.getElementById(STYLE_ID)) return
  const style = document.createElement('style')
  style.id = STYLE_ID
  style.textContent = `
  #${CONTAINER_ID} { position: fixed; left: 0; top: 0; width: 100%; height: 100%; pointer-events: none; overflow: hidden; z-index: 9999 }
  .pure-snow-flake { position: absolute; color: white; opacity: 0.9; font-size: 8px; animation: pure-snow-fall linear infinite; }
  @keyframes pure-snow-fall {
    0% { transform: translateY(-10vh) translateX(0); }
    100% { transform: translateY(110vh) translateX(20vw); }
  }
  `
  document.head.appendChild(style)
}

function createContainer() {
  if (document.getElementById(CONTAINER_ID)) return document.getElementById(CONTAINER_ID)
  const c = document.createElement('div')
  c.id = CONTAINER_ID
  document.body.appendChild(c)
  return c
}

function random(min, max) { return Math.random() * (max - min) + min }

export function createSnow({count = 100} = {}) {
  if (typeof window === 'undefined') return
  createStyle()
  const container = createContainer()
  // avoid recreating flakes
  if (container.dataset.initialized) return
  for (let i = 0; i < count; i++) {
    const f = document.createElement('div')
    f.className = 'pure-snow-flake'
    f.textContent = '❆'
    const left = random(0, 100)
    const size = random(8, 22)
    f.style.left = left + 'vw'
    f.style.fontSize = size + 'px'
    f.style.opacity = String(random(0.4, 0.95))
    const duration = random(6, 18)
    f.style.animationDuration = duration + 's'
    f.style.top = random(-50, -10) + 'vh'
    container.appendChild(f)
  }
  container.dataset.initialized = '1'
}

export function showSnow(visible = true) {
  if (typeof window === 'undefined') return
  const c = document.getElementById(CONTAINER_ID)
  if (!c) return
  c.style.display = visible ? 'block' : 'none'
}

export function destroySnow() {
  if (typeof window === 'undefined') return
  const c = document.getElementById(CONTAINER_ID)
  if (c) c.remove()
  const s = document.getElementById(STYLE_ID)
  if (s) s.remove()
}

export default { createSnow, showSnow, destroySnow }
