document.documentElement.classList.add('js')

function togglePanel(button, panel, isOpen) {
  panel.classList.toggle('open', isOpen)
  button.setAttribute('aria-expanded', String(isOpen))
}

const menuButton = document.querySelector('.menu-toggle')
const menu = document.querySelector('#site-nav')

function setMenu(isOpen) {
  togglePanel(menuButton, menu, isOpen)
  menuButton.setAttribute('aria-label', isOpen ? 'Fechar menu' : 'Abrir menu')
}

menuButton.addEventListener('click', () => setMenu(!menu.classList.contains('open')))
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.classList.contains('open')) {
    setMenu(false)
    menuButton.focus()
  }
})

function dismissMenu(event) {
  if (menu.classList.contains('open') && !menu.contains(event.target) && !menuButton.contains(event.target)) setMenu(false)
}
document.addEventListener('pointerdown', dismissMenu)
document.addEventListener('focusin', dismissMenu)
matchMedia('(min-width: 851px)').addEventListener('change', () => setMenu(false))

const initialQuery = new URLSearchParams(location.search)
const currency = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' })
const filterForm = document.querySelector('#filters')

if (filterForm) {
  const filterButton = document.querySelector('.filter-toggle')
  const grid = document.querySelector('#results-grid')
  const order = document.querySelector('select[name="ordem"]')
  const resultCount = document.querySelector('#result-count')
  const empty = document.querySelector('#empty')
  const filterChips = document.querySelector('#active-filters')
  const quickLinks = [...document.querySelectorAll('.inventory-shortcuts a')]
  const carElements = [...grid.querySelectorAll('.car-card')]
  const nodesById = new Map(carElements.map(node => [node.querySelector('[data-save]').dataset.save, node]))
  const entries = stock.map(car => ({ car, node: nodesById.get(car.id) })).filter(entry => entry.node)
  const filterNames = ['q', 'marca', 'ano', 'preco', 'km', 'tipo', 'perfil', 'cambio', 'cor']
  const compare = {
    menor: (a, b) => (a.car.price || Infinity) - (b.car.price || Infinity),
    maior: (a, b) => b.car.price - a.car.price,
    ano: (a, b) => b.car.year - a.car.year,
    km: (a, b) => a.car.km - b.car.km,
  }

  function normalize(value) {
    return value.normalize('NFD').replace(/\p{Diacritic}/gu, '').toLocaleLowerCase('pt-BR')
  }

  for (const entry of entries) {
    const { brand, model, version, year, color, gear } = entry.car
    entry.search = normalize([brand, model, version, year, color, gear, entry.node.dataset.category].join(' ')).replace(/hb 20/g, 'hb20')
  }

  function readQuery(query) {
    filterForm.reset()
    for (const name of filterNames) {
      const control = filterForm.elements[name]
      control.value = (query.get(name) ?? '').slice(0, 100)
      if (control.selectedIndex === -1) control.selectedIndex = 0
    }
    order.value = query.get('ordem') ?? ''
    if (order.selectedIndex === -1) order.selectedIndex = 0
  }

  function updateInventory(updateUrl = false) {
    const params = new URLSearchParams()
    for (const [name, value] of new FormData(filterForm)) {
      if (value.trim()) params.set(name, value.trim())
    }
    if (order.value) params.set('ordem', order.value)
    let text = normalize(params.get('q') || '').replace(/hb 20/g,'hb20').replace(/r\$\s*/g,'').replace(/(\d)\.(?=\d{3}\b)/g,'$1')
    let priceLimit, kmLimit, strictKm, strictPrice
    text = text.replace(/\b(ate|menos de|abaixo de|por menos de)\s*(\d+)\s*(mil|k(?!m))?\s*(km|quilometros)?\b/g,
      (_,op,n,unit,km) => {
        const value = Number(n) * (unit ? 1000 : 1)
        if (km) { kmLimit = value; strictKm = op !== 'ate' }
        else { priceLimit = value; strictPrice = op !== 'ate' }
        return ' '
      })
    const family = /\bfamilia\b/.test(text)
    const work = /\b(trabalhar|uber|99|aplicativo)\b/.test(text)
    const economy = /\beconomic[oa]s?\b/.test(text)
    const words = text.replace(/\b(carro[s]?|veiculos?|para|com|de|a|o|familia|trabalhar|uber|99|aplicativo|economic[oa]s?)\b/g,' ')
      .replace(/\bautomatic[oa]s?\b/g,'automatic').replace(/\bsedans?\b/g,'seda')
      .replace(/\bsuvs\b/g,'suv').replace(/\bhatches\b/g,'hatch').split(/\s+/).filter(Boolean)
    const notice = document.querySelector('#notify')
    const summary = filterNames.filter(k => params.has(k)).map(k => {
      const field = filterForm.elements[k]
      return field.selectedOptions?.[0]?.textContent || field.value
    }).join(', ')
    notice.href = 'https://wa.me/551935973002?text=' + encodeURIComponent('Olá! Quero receber um aviso neste WhatsApp quando chegar um veículo com este perfil: ' + summary + '.')
    const hint = document.querySelector('#smart-hint') || document.createElement('p')
    hint.id = 'smart-hint'
    hint.textContent = [family && 'Para família: SUVs e sedãs.',work && 'Para trabalhar: hatches e sedãs a partir de 2018. Confira as regras do aplicativo.',economy && 'Econômicos: seleção de motores 1.0. O consumo varia com o uso.'].filter(Boolean).join(' ')
    hint.hidden = !hint.textContent
    grid.before(hint)
    const brand = params.get('marca')
    const category = params.get('tipo')
    const profile = params.get('perfil')
    const matchesProfile = {
      primeiro: (car, kind) => kind === 'hatch' && car.price > 0 && car.price <= 80000,
      familia: (car, kind) => kind === 'suv' || kind === 'seda',
      aplicativo: (car, kind) => car.year >= 2018 && (kind === 'hatch' || kind === 'seda'),
      compactos: (car, kind) => kind === 'hatch' && /^1[.,]0\b/.test(car.version),
    }[profile]
    const profileNote = document.querySelector('#profile-note')
    profileNote.hidden = profile !== 'aplicativo'
    const year = Number(params.get('ano'))
    const maxPrice = Number(params.get('preco'))
    const maxKm = Number(params.get('km'))
    const gear = params.get('cambio')
    const color = params.get('cor')
    const sorted = order.value ? [...entries].sort(compare[order.value]) : entries
    const collection = document.createDocumentFragment()
    let count = 0
    const reorder = sorted.some(({ node }, i) => grid.children[i] !== node)
    for (const { car, node, search } of sorted) {
      const matches = words.every(word => search.includes(word))
        && (!gear || gear === car.gear)
        && (!color || color === car.color)
        && (!family || ['suv','seda'].includes(node.dataset.category))
        && (!work || (car.year >= 2018 && ['hatch','seda'].includes(node.dataset.category)))
        && (!economy || /^1[.,]0\b/.test(car.version))
        && (priceLimit === undefined || (car.price > 0 && car.price <= priceLimit - Number(strictPrice)))
        && (kmLimit === undefined || car.km <= kmLimit - Number(strictKm))
        && (!brand || car.brand === brand)
        && (!category || node.dataset.category === category)
        && (!matchesProfile || matchesProfile(car, node.dataset.category))
        && (!year || car.year === year)
        && (!maxPrice || (car.price > 0 && car.price <= maxPrice))
        && (!maxKm || car.km <= maxKm)
      node.hidden = !matches
      if (matches) count++
      if (reorder) collection.append(node)
    }
    if (reorder) grid.append(collection)
    resultCount.textContent = count === 1 ? '1 veículo' : count + ' veículos'
    empty.hidden = count !== 0
    filterForm.querySelector('[data-apply]').textContent = count ? 'Ver ' + resultCount.textContent : 'Ver resultados'
    const badge = filterButton.querySelector('[data-filter-count]')
    badge.textContent = filterNames.filter(name => params.has(name)).length
    badge.hidden = badge.textContent === '0'
    filterChips.replaceChildren()
    for (const name of filterNames) {
      const control = filterForm.elements[name]
      if (!params.has(name)) continue
      const chip = document.createElement('button')
      chip.type = 'button'
      const label = control.selectedOptions ? control.selectedOptions[0].textContent : params.get(name)
      chip.textContent = label + ' ×'
      chip.setAttribute('aria-label', 'Remover filtro ' + label)
      chip.addEventListener('click', () => {
        control.value = ''
        updateInventory(true)
        const nextChip = filterChips.querySelector('button')
        if (nextChip) nextChip.focus()
        else order.focus()
      })
      filterChips.append(chip)
    }
    filterChips.hidden = !filterChips.childElementCount
    quickLinks.forEach(link => {
      if (!link.dataset.path) link.dataset.path = link.href
      const url = new URL(link.dataset.path)
      const kind = url.searchParams.get('tipo')
      // Changing the body style keeps the buyer's other choices.
      for (const [key, value] of params) if (key !== 'tipo') url.searchParams.set(key, value)
      link.href = url.href
      if (kind === category) link.setAttribute('aria-current', 'true')
      else link.removeAttribute('aria-current')
    })
    if (updateUrl && params.toString() !== location.search.slice(1)) {
      const method = updateUrl === 'edit' && editing ? 'replaceState' : 'pushState'
      history[method](null, '', params.size ? '?' + params : location.pathname)
      editing = updateUrl === 'edit'
    }
  }

  // Keep a shareable URL and group consecutive edits into a single history entry.
  let pending, editing = false
  filterForm.addEventListener('input', event => {
    clearTimeout(pending)
    pending = setTimeout(() => updateInventory('edit'), event.target.type === 'search' ? 160 : 0)
  })
  filterButton.addEventListener('click', () => {
    const opening = !filterForm.classList.contains('open')
    togglePanel(filterButton, filterForm, opening)
    if (!opening) updateInventory(true)
  })
  filterForm.addEventListener('submit', event => {
    event.preventDefault()
    clearTimeout(pending)
    editing = false
    updateInventory(true)
    if (getComputedStyle(filterButton).display !== 'none') {
      togglePanel(filterButton, filterForm, false)
      filterButton.focus({ preventScroll: true })
    }
    document.querySelector('.inventory').scrollIntoView({ block: 'start' })
  })
  order.addEventListener('change', () => updateInventory(true))
  window.addEventListener('popstate', () => {
    clearTimeout(pending)
    editing = false
    readQuery(new URLSearchParams(location.search))
    updateInventory()
  })
  readQuery(initialQuery)
  updateInventory()
}

// Native lazy loading may still fetch an entire horizontal gallery at once.
function loadNearViewport(selector, margin, load) {
  const targets = document.querySelectorAll(selector)
  if (!targets.length) return
  if (!('IntersectionObserver' in window)) {
    targets.forEach(load)
    return
  }
  const observer = new IntersectionObserver(entries => {
    for (const { target, isIntersecting } of entries) {
      if (!isIntersecting) continue
      observer.unobserve(target)
      load(target)
    }
  }, { rootMargin: margin })
  targets.forEach(target => observer.observe(target))
}

loadNearViewport('.car-image', '360px 100px', link => {
  const template = link.querySelector('template[data-cover]')
  if (template) template.replaceWith(template.content)
})

const financeForm = document.querySelector('#finance-form')
const whatsapp = 'https://wa.me/551935973002'

if (financeForm) {
  const result = document.querySelector('#finance-result')
  const car = stock.find(item => item.id === initialQuery.get('veiculo'))
  const priceField = financeForm.elements.valor
  const downField = financeForm.elements.entrada

  if (car) {
    const selection = document.querySelector('#selected-car')
    selection.textContent = car.brand + ' ' + car.model + ' ' + car.year
    selection.hidden = false
    if (car.price > 0) priceField.value = car.price
  }

  financeForm.addEventListener('input', () => {
    downField.setCustomValidity('')
    result.hidden = true
  })
  financeForm.addEventListener('submit', event => {
    event.preventDefault()
    const principal = priceField.valueAsNumber - downField.valueAsNumber
    if (principal <= 0) {
      downField.setCustomValidity('A entrada precisa ser menor que o valor do veículo.')
      downField.reportValidity()
      return
    }

    const term = Number(financeForm.elements.prazo.value)
    const rate = financeForm.elements.taxa.valueAsNumber / 100
    const payment = rate === 0
      ? principal / term
      : principal * rate / -Math.expm1(-term * Math.log1p(rate))
    const estimate = term + ' parcelas de ' + currency.format(payment)
    const principalText = 'Valor financiado: ' + currency.format(principal)
    result.querySelector('#payment').textContent = estimate
    result.querySelector('#financed').textContent = principalText
    result.querySelector('#finance-total').textContent = 'Total estimado das parcelas: ' + currency.format(payment * term)
    const vehicle = car ? ' para o ' + car.brand + ' ' + car.model + ' ' + car.year : ''
    const message = 'Olá! Gostaria de conversar sobre uma simulação de financiamento' + vehicle
      + '. ' + estimate + ' (estimativa). ' + principalText + '.'
    result.querySelector('a').href = whatsapp + '?text=' + encodeURIComponent(message)
    result.hidden = false
    result.scrollIntoView({ block: 'nearest' })
  })
}

for (const control of document.querySelectorAll('input[required]:not([type=number]), textarea[required]')) {
  const validate = () => control.setCustomValidity(control.value && !control.value.trim() ? 'Preencha este campo.' : '')
  control.addEventListener('input', validate)
  control.addEventListener('change', validate)
}

const contactForm = document.querySelector('#contact-form')
if (contactForm) {
  contactForm.addEventListener('submit', event => {
    event.preventDefault()
    const data = new FormData(contactForm)
    const lines = ['Olá! Meu nome é ' + data.get('nome').trim() + '.', data.get('mensagem').trim()]
    window.location.assign(whatsapp + '?text=' + encodeURIComponent(lines.join('\n')))
  })
}

const gallery = document.querySelector('[data-gallery]')
if (gallery) {
  const image = gallery.querySelector('[data-main-photo]')
  const fullPhoto = gallery.querySelector('[data-full-photo]')
  const counter = gallery.querySelector('[data-counter]')
  const thumbs = [...gallery.querySelectorAll('[data-source]')]
  const strip = gallery.querySelector('.thumbnails')
  const stage = gallery.querySelector('.gallery-stage')
  loadNearViewport('.thumbnails [data-source]', '100px', thumb => {
    thumb.querySelector('img').src = thumb.dataset.source
  })
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)')
  const vehicleName = document.querySelector('h1').textContent
  let current = 0

  function showPhoto(index) {
    thumbs[current].setAttribute('aria-pressed', 'false')
    current = (index + thumbs.length) % thumbs.length
    const thumb = thumbs[current]
    image.src = thumb.dataset.source
    image.alt = vehicleName + ', foto ' + (current + 1)
    fullPhoto.href = image.src
    counter.textContent = (current + 1) + ' / ' + thumbs.length
    thumb.setAttribute('aria-pressed', 'true')
    strip.scrollTo({ left: thumb.offsetLeft - strip.clientWidth / 2 + thumb.offsetWidth / 2, behavior: reducedMotion.matches ? 'instant' : 'smooth' })
  }

  thumbs.forEach((thumb, i) => thumb.addEventListener('click', () => showPhoto(i)))
  const previous = gallery.querySelector('[data-prev]')
  const next = gallery.querySelector('[data-next]')
  previous.hidden = next.hidden = thumbs.length <= 1
  previous.addEventListener('click', () => showPhoto(current - 1))
  next.addEventListener('click', () => showPhoto(current + 1))
  gallery.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return
    event.preventDefault()
    showPhoto(current + (event.key === 'ArrowLeft' ? -1 : 1))
  })
  let startX = null
  stage.addEventListener('pointerdown', event => {
    if (event.pointerType === 'touch') startX = event.clientX
  })
  stage.addEventListener('pointerup', event => {
    if (startX === null) return
    const distance = event.clientX - startX
    startX = null
    if (Math.abs(distance) > 45) showPhoto(current + (distance < 0 ? 1 : -1))
  })
  stage.addEventListener('pointercancel', () => { startX = null })

  const tour = document.querySelector('[data-photo-tour]')
  if (tour) {
    const photo = tour.querySelector('[data-tour-photo]')
    const playButton = tour.querySelector('[data-tour-toggle]')
    let tourIndex = 0
    let wantsPlay = !reducedMotion.matches
    let visible = false
    let timer
    function syncTour() {
      clearInterval(timer)
      playButton.textContent = wantsPlay ? 'Pausar tour' : 'Reproduzir tour'
      if (!wantsPlay || !visible || document.hidden) return
      timer = setInterval(() => {
        tourIndex = (tourIndex + 1) % thumbs.length
        photo.src = thumbs[tourIndex].dataset.source
      }, 2400)
    }
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting
      syncTour()
    }, { threshold: 0.25 }).observe(tour.querySelector('.tour-stage'))
    playButton.addEventListener('click', () => {
      wantsPlay = !wantsPlay
      syncTour()
    })
    document.addEventListener('visibilitychange', syncTour)
  }
}
