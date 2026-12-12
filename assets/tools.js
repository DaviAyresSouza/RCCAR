const siteRoot = new URL('../', document.currentScript.src)
const listDialog = document.querySelector('.selection-dialog')
const selectionStatus = document.querySelector('#selection-status')
const vehicleById = new Map(stock.map(car => [car.id, car]))
const savedStorageKey = 'rccar-favorites'
const priceFormat = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL', maximumFractionDigits: 0 })
const kmFormat = new Intl.NumberFormat('pt-BR')
let savedCars = new Set()
const comparedCars = new Set()
let openList = null

try {
  const stored = JSON.parse(localStorage.getItem(savedStorageKey) || '[]')
  if (Array.isArray(stored)) savedCars = new Set(stored.filter(id => vehicleById.has(id)))
} catch {
  // Favorites remain available during this visit if browser storage is unavailable.
}

function createElement(tag, label, className) {
  const node = document.createElement(tag)
  if (label) node.textContent = label
  if (className) node.className = className
  return node
}

function vehicleLink(car) {
  const link = createElement('a', car.brand + ' ' + car.model)
  link.href = new URL('veiculo/' + car.slug + '/', siteRoot).href
  return link
}

function showSelection() {
  const isSaved = openList === 'saved'
  const selection = isSaved ? savedCars : comparedCars
  const body = listDialog.querySelector('.selection-content')
  listDialog.querySelector('h2').textContent = isSaved ? 'Seus favoritos' : 'Compare os veículos'
  body.replaceChildren()
  if (!selection.size) {
    body.append(createElement('p', isSaved ? 'Toque no coração de um veículo para salvá-lo aqui.' : 'Escolha até três veículos no estoque para comparar.'))
    return
  }

  if (isSaved) {
    const list = createElement('ul', null, 'saved-list')
    for (const id of selection) {
      const car = vehicleById.get(id)
      const row = createElement('li')
      const image = createElement('img')
      image.src = new URL('assets/capas/' + id + '.webp', siteRoot).href
      image.alt = ''
      const info = createElement('div')
      info.append(vehicleLink(car), createElement('p', car.price ? priceFormat.format(car.price) : 'Sob consulta'))
      const remove = createElement('button', 'Remover', 'remove-selection')
      remove.type = 'button'
      remove.dataset.save = id
      remove.dataset.remove = ''
      remove.setAttribute('aria-label', 'Remover ' + car.model + ' dos favoritos')
      row.append(image, info, remove)
      list.append(row)
    }
    body.append(list)
    return
  }

  const cars = [...selection].map(id => vehicleById.get(id))
  const table = createElement('table', null, 'compare-table')
  const header = table.createTHead().insertRow()
  header.append(createElement('th', 'Veículo'))
  for (const car of cars) {
    const col = createElement('th')
    col.scope = 'col'
    const photo = createElement('img')
    photo.src = new URL('assets/capas/' + car.id + '.webp', siteRoot)
    photo.alt = ''
    col.append(photo, vehicleLink(car))
    header.append(col)
  }
  const rows = [
    ['Preço', car => car.price ? priceFormat.format(car.price) : 'Sob consulta'],
    ['Ano', car => String(car.year)],
    ['Km', car => kmFormat.format(car.km) + ' km'],
    ['Câmbio', car => car.gear || 'Consulte a loja'],
    ['Cor', car => car.color],
    ['Versão', car => car.version],
  ]
  for (const [label, format] of rows) {
    const row = table.createTBody().insertRow()
    const rowHeader = createElement('th', label)
    rowHeader.scope = 'row'
    row.append(rowHeader)
    for (const car of cars) row.insertCell().textContent = format(car)
  }
  const scroll = createElement('div', null, 'compare-scroll')
  scroll.tabIndex = 0
  scroll.setAttribute('role', 'region')
  scroll.setAttribute('aria-label', 'Tabela de comparação')
  scroll.append(table)
  body.append(scroll)
}

function refreshSelection() {
  for (const node of document.querySelectorAll('[data-save]:not([data-remove])')) {
    node.setAttribute('aria-pressed', String(savedCars.has(node.dataset.save)))
  }
  for (const node of document.querySelectorAll('[data-compare]')) {
    node.setAttribute('aria-pressed', String(comparedCars.has(node.dataset.compare)))
  }
  const count = document.querySelector('[data-saved-count]')
  count.hidden = !savedCars.size
  count.textContent = savedCars.size
  const compareBar = document.querySelector('[data-compare-bar]')
  compareBar.hidden = !comparedCars.size
  compareBar.querySelector('[data-compare-count]').textContent = comparedCars.size + ' de 3 selecionados'
  compareBar.querySelector('[data-open-list]').disabled = comparedCars.size < 2
  if (listDialog.open) showSelection()
}

document.addEventListener('click', event => {
  const clicked = event.target.closest('button')
  if (!clicked) return
  const { save, compare, openList: requestedList } = clicked.dataset
  if (save) {
    const removing = savedCars.delete(save)
    if (!removing) savedCars.add(save)
    try {
      localStorage.setItem(savedStorageKey, JSON.stringify([...savedCars]))
    } catch {
      // Storage can be disabled by the visitor.
    }
    selectionStatus.textContent = removing ? 'Veículo removido dos favoritos.' : 'Veículo salvo nos favoritos.'
    refreshSelection()
    if (clicked.hasAttribute('data-remove')) listDialog.querySelector('button').focus()
  }
  if (compare) {
    if (!comparedCars.delete(compare)) {
      if (comparedCars.size === 3) {
        selectionStatus.textContent = 'Remova um veículo da lista para adicionar outro.'
        return
      }
      comparedCars.add(compare)
    }
    refreshSelection()
  }
  if (clicked.hasAttribute('data-clear-compare')) {
    comparedCars.clear()
    refreshSelection()
  }
  if (requestedList) {
    openList = requestedList
    showSelection()
    listDialog.showModal()
  }
})
refreshSelection()

// Inert templates make no third-party requests before activation.
for (const button of document.querySelectorAll('[data-embed]')) {
  if (button.hasAttribute('data-credit') && location.hostname.replace(/^www\./, '') === 'rccar.com.br') {
    button.hidden = true
    continue
  }
  button.addEventListener('click', () => {
    const template = button.nextElementSibling
    const frame = template.content.querySelector('iframe')
    const target = button.closest('.map-prompt') || button
    target.replaceWith(frame)
    frame.focus({ preventScroll: true })
  }, { once: true })
}

document.querySelectorAll('[data-down]').forEach(button => {
  button.addEventListener('click', () => {
    const form = button.closest('form')
    const price = form.elements.valor
    if (!price.reportValidity()) {
      price.focus()
      return
    }
    const down = form.elements.entrada
    down.value = (price.valueAsNumber * Number(button.dataset.down)).toFixed(2)
    down.dispatchEvent(new Event('input', { bubbles: true }))
  })
})

const addressButton = document.querySelector('[data-copy-address]')
if (addressButton) {
  addressButton.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(addressButton.dataset.copyAddress)
      addressButton.textContent = 'Endereço copiado'
      selectionStatus.textContent = 'Endereço copiado.'
    } catch {
      selectionStatus.textContent = 'Use o endereço exibido acima do botão.'
    }
  })
}

const contactTopics = [...document.querySelectorAll('[data-topic]')]
for (const button of contactTopics) {
  button.addEventListener('click', () => {
    const message = button.closest('form').elements.mensagem
    const previous = contactTopics.find(topic => topic.getAttribute('aria-pressed') === 'true')
    if (!message.value.trim() || message.value === previous?.dataset.topic) {
      message.value = button.dataset.topic
    } else if (!message.value.startsWith(button.dataset.topic)) {
      message.value = (button.dataset.topic + '\n' + message.value).slice(0, message.maxLength)
    }
    contactTopics.forEach(topic => topic.setAttribute('aria-pressed', String(topic === button)))
    message.dispatchEvent(new Event('input'))
    message.focus()
    message.setSelectionRange(message.value.length, message.value.length)
  })
}
