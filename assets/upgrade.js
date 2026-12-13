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
        image.loading = 'lazy'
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

  const orbit = document.querySelector('.orbit')
  if (!orbit) return
  const card = orbit.closest('.app-card')
  const device = orbit.querySelector('.device')
  for (let z = -8; z <= 8; z++) {
    const edge = document.createElement('i')
    edge.style.transform = 'translateZ(' + z + 'px)'
    device.append(edge)
  }

  // Both renderers use the same unit quaternion. Compose gestures in screen space
  // so a vertical drag still works when the handset is upside down.
  const mul = ([a,b,c,d],[x,y,z,w]) => [
    d*x+a*w+b*z-c*y, d*y+b*w+c*x, d*z+c*w+a*y-b*x, d*w-a*x-b*y-c*z
  ]
  function turn(x,y,z=0) {
    const angle = Math.hypot(x,y,z)
    const s = angle ? Math.sin(angle/2)/angle : 0
    return [x*s,y*s,z*s,Math.cos(angle/2)]
  }
  function blend(a,b,t) {
    const sign = a.reduce((n,x,i)=>n+x*b[i],0) < 0 ? -1 : 1
    const q = a.map((x,i)=>x*(1-t)+b[i]*t*sign)
    const length = Math.hypot(...q)
    return q.map(x=>x/length)
  }
  function pose(phase) {
    const yaw = phase - .68*Math.sin(phase)
    return mul(turn(-.075+.046*Math.sin(phase),0,-.105+.052*Math.sin(phase)),turn(0,yaw))
  }
  let phase = -1, q = pose(phase), time = 0
  let draw, drag, frame, active = false, frozen = false
  let last = 0, resume = 0, released, vx = 0, vy = 0

  function paint() {
    if (draw && card.classList.contains('webgl')) return draw(q,time)
    const [x,y,z,w] = q
    device.style.transform = 'rotate3d('+[-x,y,-z]+','+2*Math.acos(Math.max(-1,Math.min(1,w)))+'rad)'
  }
  function step(now) {
    const dt = Math.min(.1,(now-last)/1000)
    last = now
    if (!reduced.matches) {
      time += dt
      if (!drag && !frozen) {
        if (now < resume) {
          q = mul(turn(vx*dt,vy*dt),q)
          vx *= Math.exp(-7*dt)
          vy *= Math.exp(-7*dt)
          released = q
        } else {
          phase += dt*2*Math.PI/8
          const t = Math.min(1,(now-resume)/850)
          q = released && t < 1 ? blend(released,pose(phase),t*t*(3-2*t)) : pose(phase)
        }
      }
    }
    paint()
    if (!reduced.matches) frame = requestAnimationFrame(step)
  }
  function update() {
    cancelAnimationFrame(frame)
    const run = active && !document.hidden
    card.classList.toggle('in-view',run)
    last = performance.now()
    if (run) frame = requestAnimationFrame(step)
  }
  const preload = new IntersectionObserver(([entry])=>{
    if (!entry.isIntersecting) return
    preload.disconnect()
    if (navigator.connection?.saveData || !window.WebGLRenderingContext) return
    import('./phone.mjs?v='+orbit.dataset.model)
      .then(m=>m.phone(card)).then(render=>{draw=render;paint()})
      .catch(()=>{ /* The CSS handset stays interactive without WebGL. */ })
  },{rootMargin:'350px'})
  preload.observe(card)
  new IntersectionObserver(([entry])=>{active=entry.isIntersecting;update()}).observe(card)
  document.addEventListener('visibilitychange',update)
  reduced.addEventListener('change',update)
  paint()

  orbit.addEventListener('pointerdown',e=>{
    if (!e.isPrimary || e.button!==0) return
    drag = {x:e.clientX,y:e.clientY,id:e.pointerId,stamp:e.timeStamp}
    vx=vy=0
    orbit.setPointerCapture(e.pointerId)
  })
  orbit.addEventListener('pointermove',e=>{
    if (drag?.id!==e.pointerId) return
    const factor = Math.PI / Math.min(200,orbit.clientWidth*.72)
    const dx = (e.clientX-drag.x)*factor, dy = (e.clientY-drag.y)*factor
    const dt = Math.max(8,e.timeStamp-drag.stamp)/1000
    q = mul(turn(dy,dx),q)
    vx = Math.max(-4,Math.min(4,dy/dt))
    vy = Math.max(-4,Math.min(4,dx/dt))
    Object.assign(drag,{x:e.clientX,y:e.clientY,stamp:e.timeStamp})
    if (reduced.matches) paint()
  })
  function release(e) {
    if (drag?.id!==e.pointerId) return
    if (e.timeStamp-drag.stamp>70) vx=vy=0
    drag=null
    frozen=false
    resume=performance.now()+1950
    released=q
    phase=-.85
  }
  for (const event of ['pointerup','pointercancel','lostpointercapture']) orbit.addEventListener(event,release)
  orbit.addEventListener('keydown',e=>{
    const axes={ArrowUp:[-.32,0],ArrowDown:[.32,0],ArrowLeft:[0,-.32],ArrowRight:[0,.32]}
    if (!Object.hasOwn(axes,e.key) && e.key!=='Home') return
    e.preventDefault()
    frozen=true
    q=e.key==='Home' ? turn(0,0) : mul(turn(...axes[e.key]),q)
    paint()
  })
  orbit.addEventListener('blur',()=>{
    if (!frozen) return
    frozen=false
    vx=vy=0
    released=q
    phase=-.85
    resume=performance.now()+600
  })
})()
