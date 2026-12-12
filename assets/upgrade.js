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

// Keep the original reviews accessible once and animate seamless copies.
;(() => {
  const header = document.querySelector('.header')
  const glass = () => header.classList.toggle('glass',scrollY > 8)
  glass()
  window.addEventListener('scroll',glass,{passive:true})
  const reduced = matchMedia('(prefers-reduced-motion: reduce)')
  document.querySelectorAll('.voice-track').forEach(track => {
    const group = track.firstElementChild
    const fill = () => {
      track.querySelectorAll('[aria-hidden]').forEach(node => node.remove())
      if (reduced.matches) return
      const copy = group.cloneNode(true)
      copy.setAttribute('aria-hidden','true')
      copy.querySelectorAll('a').forEach(a => a.tabIndex = -1)
      track.style.setProperty('--travel',-group.offsetWidth + 'px')
      for (let i=0; i<Math.ceil(track.parentElement.clientWidth/Math.max(1,group.offsetWidth)); i++)
        track.append(copy.cloneNode(true))
    }
    new ResizeObserver(fill).observe(group)
    window.addEventListener('resize',fill)
    reduced.addEventListener('change',fill)
    fill()
  })
  const frame = document.querySelector('.credit-sheet iframe')
  if (frame && location.hostname.replace(/^www\./,'') === 'rccar.com.br') {
    // Avoid recursively embedding this page following a domain cutover.
    frame.closest('section').innerHTML = '<h2>Ficha de financiamento</h2><a class="button primary" href="https://wa.me/551935973002?text=Quero%20a%20ficha%20de%20financiamento">Solicitar ficha ao consultor</a>'
  }
  const orbit = document.querySelector('.orbit')
  if (!orbit) return
  const device = orbit.firstElementChild
  for(let z=-8;z<=8;z++) {
    const edge = document.createElement('i')
    edge.style.transform = 'translateZ('+z+'px)'
    device.append(edge)
  }
  let display
  const loadPhone = new IntersectionObserver(([entry])=>{
    if(!entry.isIntersecting)return
    loadPhone.disconnect()
    import('./phone.mjs').then(m=>m.phone(orbit)).then(fn=>{display=fn;paint()})
      .catch(()=>{ /* The layered CSS version remains interactive without WebGL. */ })
  },{rootMargin:'480px'})
  loadPhone.observe(orbit)
  let angle=-24, active=false, last=0, drag, resume=0, raf
  function paint(){
    if(display) display(angle)
    else device.style.transform='rotateX(-5deg) rotateY('+angle+'deg)'
    orbit.setAttribute('aria-valuenow', ((Math.round(angle)%360)+360)%360)
  }
  function tick(now){
    if(!drag && now>resume) {
      const speed = 18 - 14*Math.cos(angle*Math.PI/180)
      angle += Math.min(50,now-last)*speed/1000
      paint()
    }
    last=now
    raf=requestAnimationFrame(tick)
  }
  function update(){
    cancelAnimationFrame(raf)
    if(active && !reduced.matches && !document.hidden) raf=requestAnimationFrame(tick)
  }
  paint()
  new IntersectionObserver(([e])=>{active=e.isIntersecting;update()}).observe(orbit)
  reduced.addEventListener('change',update)
  document.addEventListener('visibilitychange',update)
  orbit.onpointerdown = e => {
    if(!e.isPrimary || e.button!==0) return
    drag={x:e.clientX,angle,id:e.pointerId}
    orbit.setPointerCapture(e.pointerId)
  }
  orbit.onpointermove = e => {
    if(drag?.id!==e.pointerId)return
    angle=drag.angle+(e.clientX-drag.x)*.92
    paint()
  }
  orbit.onlostpointercapture=()=>{drag=null;resume=performance.now()+1500}
  orbit.onkeydown=e=>{
    if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return
    e.preventDefault()
    angle=e.key==='Home'?0:e.key==='End'?359:angle+(e.key==='ArrowRight'?15:-15)
    resume=performance.now()+2500
    paint()
  }
})()
