const campaign = document.querySelector('[data-campaign]')
const prefersReducedMotion = matchMedia('(prefers-reduced-motion: reduce)')

if (campaign) {
  const slides = [...campaign.querySelectorAll('[data-slide]')]
  const markers = [...campaign.querySelectorAll('.campaign-marker')]
  const endOfOffer = Date.parse('2027-01-01T00:00:00-03:00')
  const playableSlides = Date.now() >= endOfOffer ? [1, 2] : [0, 1, 2]
  let active = playableSlides[0]
  let isInView = true
  let timer
  let gesture = null
  let suppressClick = false

  markers.forEach((marker, i) => { marker.hidden = !playableSlides.includes(i) })

  function restartRotation() {
    clearTimeout(timer)
    const activeLinkFocused = slides[active].contains(document.activeElement)
    if (prefersReducedMotion.matches || !isInView || document.hidden || gesture || activeLinkFocused || document.documentElement.classList.contains('intro-playing')) return
    timer = setTimeout(() => show(neighbor(1)), 5000)
  }

  function neighbor(direction) {
    const count = playableSlides.length
    return playableSlides[(playableSlides.indexOf(active) + direction + count) % count]
  }

  function show(index) {
    active = index
    slides.forEach((slide, i) => {
      const visible = i === active
      slide.classList.toggle('is-active', visible)
      slide.inert = !visible
      slide.setAttribute('aria-hidden', String(!visible))
      markers[i].classList.toggle('is-current', visible)
    })
    restartRotation()
  }

  function clearDrag() {
    campaign.classList.remove('is-dragging')
    for (const slide of slides) {
      slide.classList.remove('drag-preview')
      slide.style.removeProperty('--drag-offset')
    }
    gesture = null
  }

  campaign.addEventListener('pointerdown', event => {
    if (!event.isPrimary || event.button !== 0 || gesture) return
    suppressClick = false
    gesture = { id: event.pointerId, x: event.clientX, y: event.clientY, capture: false }
    restartRotation()
  })
  campaign.addEventListener('pointermove', event => {
    if (!gesture || gesture.id !== event.pointerId) return
    const dx = event.clientX - gesture.x
    const dy = event.clientY - gesture.y
    if (!gesture.capture && (Math.abs(dx) < 8 || Math.abs(dx) <= Math.abs(dy))) return
    if (!gesture.capture) {
      campaign.setPointerCapture(event.pointerId)
      gesture.capture = true
      campaign.classList.add('is-dragging')
    }
    const direction = dx < 0 ? 1 : -1
    const next = neighbor(direction)
    slides.forEach((slide, i) => slide.classList.toggle('drag-preview', i === next))
    slides[active].style.setProperty('--drag-offset', dx + 'px')
    slides[next].style.setProperty('--drag-offset', (dx + direction * campaign.clientWidth) + 'px')
  })
  window.addEventListener('pointerup', event => {
    if (!gesture || gesture.id !== event.pointerId) return
    const dx = event.clientX - gesture.x
    const moved = gesture.capture
    clearDrag()
    if (moved) {
      suppressClick = true
      setTimeout(() => { suppressClick = false }, 0)
    }
    if (moved && Math.abs(dx) >= 45) show(neighbor(dx < 0 ? 1 : -1))
    else restartRotation()
  })
  campaign.addEventListener('pointercancel', () => {
    clearDrag()
    restartRotation()
  })
  campaign.addEventListener('click', event => {
    if (!suppressClick) return
    event.preventDefault()
    event.stopImmediatePropagation()
  }, true)
  campaign.addEventListener('dragstart', event => event.preventDefault())
  campaign.addEventListener('keydown', event => {
    if (event.target !== campaign || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return
    event.preventDefault()
    show(neighbor(event.key === 'ArrowLeft' ? -1 : 1))
  })
  campaign.addEventListener('focusin', restartRotation)
  campaign.addEventListener('focusout', () => setTimeout(restartRotation, 0))
  document.addEventListener('visibilitychange', restartRotation)
  document.addEventListener('rccar:intro-finished', restartRotation)
  prefersReducedMotion.addEventListener('change', restartRotation)
  new IntersectionObserver(([entry]) => {
    isInView = entry.isIntersecting
    restartRotation()
  }).observe(campaign)
  show(active)
}

const voices = document.querySelector('[data-voices]')
if (voices) {
  const toggle = voices.querySelector('[data-voices-toggle]')
  toggle.addEventListener('click', () => {
    const paused = voices.classList.toggle('voices-paused')
    toggle.lastChild.textContent = paused ? ' Reproduzir animação' : ' Pausar animação'
    toggle.querySelector('path').setAttribute('d', paused ? 'm8 5 12 7-12 7z' : 'M9 5v14m6-14v14')
  })
}

const transitionFlag = 'rccar-nav-arrival'
const pageRoot = document.documentElement
try {
  if (sessionStorage.getItem(transitionFlag) === location.pathname && !prefersReducedMotion.matches) {
    pageRoot.classList.add('has-navigated')
    setTimeout(() => pageRoot.classList.remove('has-navigated'), 340)
  }
  sessionStorage.removeItem(transitionFlag)
} catch {
  // The browser may disable session storage.
}
window.addEventListener('pageshow', () => pageRoot.classList.remove('is-navigating'))
document.querySelector('#site-nav').addEventListener('click', event => {
  const link = event.target.closest('a')
  if (!link || event.defaultPrevented || event.button !== 0 || event.metaKey
      || event.ctrlKey || event.shiftKey || event.altKey || prefersReducedMotion.matches) return
  const next = new URL(link.href)
  if (next.origin !== location.origin || next.pathname === location.pathname) return
  event.preventDefault()
  if (pageRoot.classList.contains('is-navigating')) return
  try {
    sessionStorage.setItem(transitionFlag, next.pathname)
  } catch {
    // Navigation is available with storage disabled.
  }
  pageRoot.classList.add('is-navigating')
  setTimeout(() => { location.href = next.href }, 145)
})

if (!prefersReducedMotion.matches && 'IntersectionObserver' in window) {
  const effects = document.querySelectorAll('[data-site-reveal], [data-site-scan]')
  const effectObserver = new IntersectionObserver(entries => {
    for (const { target, isIntersecting } of entries) {
      if (!isIntersecting) continue
      if (target.hasAttribute('data-site-scan')) {
        target.classList.add('site-scan-active')
      } else {
        target.classList.add('site-reveal-ready')
        target.classList.remove('site-reveal-pending')
      }
      effectObserver.unobserve(target)
    }
  }, { threshold: 0.14 })
  effects.forEach(target => {
    if (target.hasAttribute('data-site-reveal') && target.getBoundingClientRect().top > innerHeight) {
      target.classList.add('site-reveal-pending')
      target.addEventListener('focusin', () => target.classList.remove('site-reveal-pending'), { once: true })
    }
    effectObserver.observe(target)
  })
}
