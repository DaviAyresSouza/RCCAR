(() => {
  const $ = selector => document.querySelector(selector)
  const buttons = [...document.querySelectorAll('[data-view]')]
  function choose(id) {
    for (const button of buttons) {
      const active = button.dataset.view === id
      button.setAttribute('aria-pressed', active)
      document.getElementById(button.dataset.view).hidden = !active
    }
  }
  if (buttons.length) {
    const selectHash = () => choose(buttons.find(b => '#' + b.dataset.view === location.hash)?.dataset.view || 'marcas')
    selectHash()
    window.addEventListener('hashchange', selectHash)
    buttons.forEach(b => b.onclick = () => {
      choose(b.dataset.view)
      history.replaceState(null, '', '#' + b.dataset.view)
    })
  }
  const trade = $('#trade')
  if (trade) trade.onsubmit = event => {
    event.preventDefault()
    const v = Object.fromEntries(new FormData(trade))
    location.assign(whatsapp + '?text=' + encodeURIComponent(
      'Olá! Meu nome é ' + v.nome + '. Quero avaliar meu ' + v.marca + ' ' + v.modelo + ' ' + v.ano + ' com ' + v.km + ' km para venda ou troca. Posso enviar fotos?'))
  }
  const rail = $('.reviews')
  if (rail) {
    const controls = document.querySelectorAll('.r-controls button')
    const refresh = () => {
      controls[0].disabled = rail.scrollLeft < 2
      controls[1].disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 2
    }
    controls.forEach((btn,i) => btn.onclick = () => rail.scrollBy({left:(i ? 1 : -1)*(rail.firstElementChild.offsetWidth+16)}))
    const rotate = createElement('button','Pausar animação')
    rotate.dataset.rotate = ''
    controls[0].before(rotate)
    let paused = false
    const reduced = matchMedia('(prefers-reduced-motion: reduce)')
    rotate.onclick = () => {
      paused = !paused
      rotate.textContent = paused ? 'Retomar animação' : 'Pausar animação'
    }
    setInterval(() => {
      const bounds = rail.getBoundingClientRect()
      if (paused || reduced.matches || document.hidden || bounds.bottom < 0 || bounds.top > innerHeight ||
          rail.matches(':hover,:focus-within') || document.activeElement === controls[0] || document.activeElement === controls[1]) return
      if (controls[1].disabled) rail.scrollTo({left:0})
      else rail.scrollBy({left:rail.firstElementChild.offsetWidth+16})
    }, 6500)
    rail.addEventListener('scroll',refresh)
    window.addEventListener('resize',refresh)
    refresh()
  }
  const current = $('.buy-panel [data-save]')?.dataset.save
  const deal = $('.deal')
  if (deal) {
    const observe = new IntersectionObserver(([entry]) => {
      deal.hidden = entry.isIntersecting || entry.boundingClientRect.top > 0
    })
    observe.observe($('.buy-panel a.primary'))
  }
  const key = 'rc-recent'
  try {
    let ids = JSON.parse(localStorage.getItem(key) || '[]').filter(id => vehicleById.has(id))
    if (current) {
      ids = [current,...ids.filter(id => id !== current)].slice(0,4)
      localStorage.setItem(key,JSON.stringify(ids))
    }
    const recent = $('.recent')
    if (recent && ids.length) {
      for (const id of ids) {
        const car = vehicleById.get(id)
        const link = vehicleLink(car)
        link.className = 'recent-link'
        const image = new Image()
        image.src = new URL('assets/capas/' + id + '.webp',siteRoot)
        image.alt = ''
        link.prepend(image)
        link.append(createElement('strong', car.year + ' · ' + priceFormat.format(car.price)))
        recent.querySelector('.car-grid').append(link)
      }
      recent.hidden = false
      $('[data-forget]').onclick = () => {
        localStorage.removeItem(key)
        recent.hidden = true
      }
    }
  } catch { /* O histórico é opcional. */ }
  window.addEventListener('pageshow', event => {
    if (event.persisted && $('.recent')) {
      try {
        if ((JSON.parse(localStorage.getItem(key)||'[]')[0] || '') !== ($('.recent-link')?.pathname.split('/').at(-2)?.split('-').at(-1)||'')) location.reload()
      } catch {}
    }
  })
  // Somente eventos sem campos pessoais para uma futura integração consentida.
  const track = action => {
    window.dataLayer ||= []
    window.dataLayer.push({event:'rc_interacao',action,vehicle_id:current})
  }
  document.addEventListener('click', e => {
    const link = e.target.closest('a[href^="https://wa.me"]')
    if (link) track(link.classList.contains('test-drive') ? 'test_drive' : link.id === 'notify' ? 'aviso' : 'whatsapp')
  })
  document.addEventListener('submit', e => track(e.target.id || 'busca'))
  if (current) track('ver_veiculo')
})()
