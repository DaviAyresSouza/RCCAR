const intro = document.querySelector('.brand-intro')
const introRoot = document.documentElement

if (intro && introRoot.classList.contains('intro-playing')) {
  function finishIntro() {
    if (!introRoot.classList.contains('intro-playing')) return
    introRoot.classList.remove('intro-playing')
    document.dispatchEvent(new Event('rccar:intro-finished'))
  }

  intro.addEventListener('pointerdown', finishIntro, { once: true })
  document.addEventListener('focusin', finishIntro, { once: true })
  intro.addEventListener('animationend', event => {
    if (event.target === intro && event.animationName === 'intro-fade') finishIntro()
  })
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') finishIntro()
  })
  matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change', event => {
    if (event.matches) finishIntro()
  })
}
