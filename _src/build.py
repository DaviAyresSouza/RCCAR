from pathlib import Path
from html import escape
from urllib.parse import quote
import json
import re
from vehicle_content import categories, sections, drivetrain
from hashlib import sha256
from base64 import b64encode
from home_campaigns import campaign_hero, brand_section, lifestyle_section, styles

site = Path(__file__).resolve().parents[1]
stock_script = (site/'assets/stock.js').read_text()
stock = json.loads(stock_script.split(';\n')[0].removeprefix('const stock = '))
featured = json.loads(stock_script.split('const featured = ')[1].strip().rstrip(';'))
nav = [('', 'Início'), ('estoque','Estoque'), ('a-empresa','A empresa'), ('financiamento','Financiamento'), ('localizacao','Localização'), ('contato','Contato')]
vehicle_details = json.loads((site/'_src/details-local.json').read_text())
for car in stock:
 gear = drivetrain(car, vehicle_details[car['id']])['gear']
 car['gear'] = 'Automático' if 'CVT' in gear else gear
category_for = {model: kind for kind, (_, _, models) in categories.items() for model in models}
preparation = {'7726757','7771376','7760779','7760780','7762959','7763570'}
official = 'https://www.rccar.com.br'
address = 'Avenida Perimetral, 167'
district = 'Vila Elizabeth, Rio Claro – SP'
maps_query = quote(f'{address}, {district}, 13504-175')
maps = 'https://www.google.com/maps/dir/?api=1&destination='+maps_query+'&destination_place_id=ChIJtyMGp7Xbx5QRtzvwkwEdQG0'
store_front = '<img class="store-front" src="/assets/loja/fachada.webp" width="1672" height="941" alt="Fachada da loja RC Car Multimarcas em Rio Claro" loading="lazy">'
phone = '(19) 3597-3002'
wa = 'https://wa.me/551935973002'
tel = 'tel:+551935973002'
icons = {
 'arrow':'<path d="M4 12h15m-6-6 6 6-6 6"/>',
 'external':'<path d="M6 18 18 6M8 6h10v10"/>',
 'search':'<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 4 4"/>',
 'pin':'<path d="M20 10c0 5-8 10-8 10s-8-5-8-10a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>',
 'car':'<path d="m5 10 2-5h10l2 5M5 18v2m14-2v2M3 12l2-2h14l2 2v6H3Zm4 2h1m8 0h1"/>',
 'finance':'<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18m-14 4h3"/>',
 'shield':'<path d="M12 3 4 6v5c0 5 4 8 8 10 4-2 8-5 8-10V6Zm-3 9 2 2 4-4"/>',
 'chat':'<path d="M20 11.5a8 8 0 0 1-8 8c-1.1 0-2.3-.3-3.3-.7L4 20l1.2-4.4A8 8 0 1 1 20 11.5Z"/><path d="M9 12h.01m3 0h.01m3 0h.01"/>',
 'phone':'<path d="m7 3 3 4-2 3c1 2 3 4 5 5l3-2 4 3c1 3-2 5-5 4C9 19 5 15 3 9 2 6 4 3 7 3Z"/>',
 'gear':'<circle cx="12" cy="5" r="2"/><path d="M12 7v8m-6-5v5h12v-5M6 15v4m6-4v4m6-4v4"/>',
 'fuel':'<path d="M4 21V4h10v17M3 21h12M6 7h6v5H6zm8 7h2a2 2 0 0 1 2 2v2a1.5 1.5 0 0 0 3 0v-8l-3-3"/>',
 'calendar':'<rect x="4" y="6" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v5m8-5v5"/>',
 'gauge':'<path d="M4.5 18a8 8 0 1 1 15 0H4.5ZM12 14l4-5"/>',
 'play':'<path d="m8 5 12 7-12 7z"/>',
 'pause':'<path d="M9 5v14m6-14v14"/>',
 'sound-off':'<path d="M3 10h4l5-4v12l-5-4H3zm13 0 5 5m0-5-5 5"/>',
 'sound-on':'<path d="M3 10h4l5-4v12l-5-4H3zm13-2a6 6 0 0 1 0 8m3-11a10 10 0 0 1 0 14"/>',
 'heart':'<path d="M20.7 5.8a4.5 4.5 0 0 0-6.4 0L12 8l-2.3-2.2a4.5 4.5 0 0 0-6.4 6.4L12 21l8.7-8.8a4.5 4.5 0 0 0 0-6.4Z"/>',
 'compare':'<path d="M4 7h16m-4-4 4 4-4 4M20 17H4m4-4-4 4 4 4"/>',
 'menu':'<path d="M4 6h16M4 12h16M4 18h16"/>',
 'filter':'<path d="M4 7h16M4 17h16"/><circle cx="9" cy="7" r="2" fill="currentColor"/><circle cx="15" cy="17" r="2" fill="currentColor"/>',
 'back':'<path d="M20 12H5m6-6-6 6 6 6"/>',
 'close':'<path d="m6 6 12 12M6 18 18 6"/>',
}
icons.update({
 'instagram':'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.6" cy="6.6" r="1.2" stroke="none" fill="currentColor"/>',
 'facebook':'<path stroke="none" fill="currentColor" d="M22.5 12A10.5 10.5 0 1 0 10.35 22.37v-7.34H7.7V12h2.65V9.68c0-2.63 1.56-4.09 3.96-4.09 1.15 0 2.35.21 2.35.21v2.58h-1.32c-1.3 0-1.7.81-1.7 1.64V12h2.9l-.47 3.03h-2.43v7.34A10.5 10.5 0 0 0 22.5 12Z"/>',
 'chat':'<path d="M3 21.1l1.35-4.8a9.1 9.1 0 1 1 3.46 3.35Z"/><path fill="currentColor" stroke="none" d="M8.5 7c-.5 0-1.55 1.2-1.55 2.45 0 2.55 4.1 7.2 7.55 7.2 1.4 0 2.57-.92 2.57-2.12 0-.47-2.49-1.6-2.8-1.6-.32 0-.87 1.34-1.37 1.22-1.38-.41-2.96-2.02-3.3-2.94-.15-.38.98-1 .98-1.45 0-.24-.85-2.41-1.1-2.62C9.3 7 8.88 7 8.5 7"/>'
})
def icon(name):
 return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">{icons[name]}</svg>'
def button(text, path, style='primary', glyph='arrow', external=False):
 return f'<a class="button {style}" aria-label="{escape(text)}" href="{escape(path)}"'+(' target="_blank" rel="noopener noreferrer"' if external else '')+f'>{text}{icon(glyph)}</a>'
def trail(label):
 return f'<div class="trail"><a href="/">Início</a><span aria-hidden="true">/</span><span>{label}</span></div>'
def logo():
 return '<a href="/" class="logo" aria-label="RC Car, início"><img src="/assets/logo.svg" width="1984" height="793" alt="RC Car"></a>'
def links(active=None):
 return ''.join(f'<a href="/{route}"'+(' aria-current="page"' if route==active else '')+f'>{name}</a>' for route,name in nav)
intro_head = '''
<script>
(() => {
  if (navigator.connection?.saveData || location.hash || matchMedia('(prefers-reduced-motion: reduce)').matches) return
  try {
    if (sessionStorage.getItem('rccar-intro-seen')) return
    sessionStorage.setItem('rccar-intro-seen', '1')
  } catch {
    // The intro still works if session storage is unavailable.
  }
  document.documentElement.classList.add('intro-playing')
  setTimeout(() => {
    if (document.documentElement.classList.contains('intro-playing')) {
      document.documentElement.classList.remove('intro-playing')
      document.dispatchEvent(new Event('rccar:intro-finished'))
    }
  }, 1500)
})()
</script>
<link rel="stylesheet" href="/assets/intro.css">
<script defer src="/assets/intro.js"></script>
'''
brand_svg = (site/'assets/logo.svg').read_text()
intro_svg = re.sub(r'<svg[^>]*>', '<svg class="intro-logo" viewBox="0 0 1984 793" xmlns="http://www.w3.org/2000/svg">', brand_svg, count=1)
intro_svg = intro_svg.replace('<g id="car-symbol"', '''
  <defs>
    <linearGradient id="intro-trail"><stop stop-color="#1980ff" stop-opacity="0"/><stop offset="1" stop-color="#438fff"/></linearGradient>
    <radialGradient id="intro-flash"><stop stop-color="#5fbaff" stop-opacity=".75"/><stop offset="1" stop-color="#1b70ef" stop-opacity="0"/></radialGradient>
  </defs>
  <ellipse class="intro-pulse" cx="1000" cy="486" rx="960" ry="130" fill="url(#intro-flash)"/>
  <g class="intro-trails" fill="none" stroke="url(#intro-trail)" stroke-linecap="round">
    <path d="M-340 548H783 M-510 611H469 M-210 704H690" stroke-width="12"/>
    <path d="M-400 574H775 M-345 681H579" stroke-width="5"/>
  </g>
  <g class="intro-sparks" fill="none" stroke="#7bc5ff" stroke-width="7" stroke-linecap="round">
    <path d="M420 440l-73-34 M511 436l-45-53 M620 429l-25-35 M1338 426l32-39 M1442 437l50-54 M1541 442l72-37"/>
  </g>
  <g id="car-symbol"''', 1)
intro_body = f'\n <div class="brand-intro" aria-hidden="true">{intro_svg}</div>'

# Authorize only the exact early intro script and local application code.
intro_hash = b64encode(sha256(intro_head.split('<script>')[1].split('</script>')[0].encode()).digest()).decode()
security = f'''<meta http-equiv="Content-Security-Policy" content="default-src 'none'; base-uri 'none'; object-src 'none'; script-src 'self' 'sha256-{intro_hash}'; style-src 'self'; img-src 'self' data:; font-src 'self'; media-src 'self'; connect-src 'self'; frame-src https://www.youtube-nocookie.com https://www.google.com https://www.rccar.com.br; form-action 'self'">
<meta name="referrer" content="strict-origin-when-cross-origin">'''

# Refresh cached header styles and carousel behavior when their contents change.
asset_versions = {
 file: sha256((site/'assets'/file).read_bytes()).hexdigest()[:12]
 for file in ('style.css', 'upgrade.css', 'campaigns.js', 'upgrade.js', 'phone.mjs')
}

def page(route,title,content,description,active=None):
 path = site / route
 path.mkdir(parents=True, exist_ok=True)
 active = route if active is None else active
 doc=f'''<!doctype html>
<html lang="pt-BR">
<head>
 <meta charset="utf-8">{security}
 <meta name="viewport" content="width=device-width, initial-scale=1">
 <meta name="description" content="{escape(description)}"><meta name="theme-color" content="#181b20">
 <title>{title} | RC Car Rio Claro</title>{intro_head if not route else ''}
 <link rel="preload" href="/assets/manrope.woff2" as="font" type="font/woff2" crossorigin>
 <link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
 <link rel="stylesheet" href="/assets/style.css?v={asset_versions['style.css']}">
 <script defer src="/assets/stock.js"></script><script defer src="/assets/site.js"></script><script defer src="/assets/tools.js"></script><script defer src="/assets/campaigns.js?v={asset_versions['campaigns.js']}"></script><link rel="stylesheet" href="/assets/upgrade.css?v={asset_versions['upgrade.css']}"><script defer src="/assets/upgrade.js?v={asset_versions['upgrade.js']}"></script>
</head>
<body>{intro_body if not route else ''}
 <a class="skip" href="#conteudo">Pular para o conteúdo</a>
 <header class="header"><div class="wrap header-inner">
 {logo()}
 <button class="menu-toggle" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Abrir menu">{icon('menu')}</button>
 <nav id="site-nav" aria-label="Menu principal">{links(active)}<a class="menu-consult" href="{wa}" target="_blank" rel="noopener noreferrer">{icon('chat')} Fale com um consultor</a></nav>
 <div class="header-actions"><a class="icon-button header-profile" href="https://www.instagram.com/rccar.rioclaro/" aria-label="Instagram da RC Car" target="_blank" rel="noopener noreferrer">{icon('instagram')}</a><a class="icon-button header-profile" href="https://www.facebook.com/rccar.rioclaro" aria-label="Facebook da RC Car" target="_blank" rel="noopener noreferrer">{icon('facebook')}</a><button type="button" aria-label="Abrir favoritos" class="icon-button head-save" data-open-list="saved">{icon('heart')}<span data-saved-count hidden></span></button>{button('Fale com um consultor',wa,'header-button','chat',True)}</div>
 </div></header>
 <main id="conteudo">{content}</main>
 <aside class="compare-bar" aria-label="Seleção para comparação" hidden data-compare-bar><span data-compare-count></span><button class="button primary" type="button" data-open-list="compare">Comparar</button><button type="button" class="icon-button" aria-label="Limpar comparação" data-clear-compare>{icon('close')}</button></aside>
 <dialog class="selection-dialog" aria-labelledby="selection-title"><div class="selection-head"><h2 id="selection-title"></h2><form method="dialog"><button class="icon-button" aria-label="Fechar">{icon('close')}</button></form></div><div class="selection-content"></div></dialog>
 <p class="visually-hidden" id="selection-status" role="status"></p>
 <footer class="footer"><div class="wrap">
 <div class="footer-grid">
 <div>{logo()}<p>Multimarcas em Rio Claro, SP.</p>
 <div class="social-links"><a href="https://www.instagram.com/rccar.rioclaro/" target="_blank" rel="noopener noreferrer">Instagram</a><a href="https://www.facebook.com/rccar.rioclaro" target="_blank" rel="noopener noreferrer">Facebook</a></div></div>
 <div><strong>Explore</strong><nav aria-label="Links do rodapé">{links()}<a href="/#aplicativo">Aplicativo</a><a href="/#troca">Venda ou troque</a><a href="/privacidade/">Privacidade</a></nav></div>
 <div><strong>Visite a loja</strong><a href="/localizacao">{address}<br>{district}</a><a href="{tel}">{phone}</a></div>
 </div>
 <div class="footer-bottom"><span>RC Car Rio Claro Veículos Ltda.</span><span>CNPJ 47.843.659/0001-73</span></div>
 </div></footer>
</body></html>'''
 # Clean directory URLs avoid redirecting during document transitions.
 doc = re.sub(r'(href|action)="(/(?:estoque|a-empresa|financiamento|localizacao|contato|veiculo/\d+))(?=["?\#])', r'\1="\2/', doc)
 prefix = '../' * len(Path(route).parts) if route else './'
 doc = re.sub(r'((?:href|src|action|data-source)=")/(?!/)', lambda match: match[1]+prefix, doc)
 (path/'index.html').write_text('\n'.join(line.rstrip() for line in doc.splitlines()),encoding='utf-8')
def money(n):
 return 'R$ '+f'{n:,}'.replace(',','.')
def name(c):
 return escape(c['brand'].title()+' '+c['model'])
def card(c):
 cover = f"/assets/capas/{c['id']}.webp"
 photo_label = "\n<span class=\"prep-label\">Em preparação</span>" if c['id'] in preparation else ""
 return f'''<article class="car-card" data-category="{category_for[c['model']]}">
 <button class="icon-button card-save" type="button" data-save="{c['id']}" aria-label="Salvar {name(c)}" aria-pressed="false">{icon('heart')}</button>
 <a class="car-image" href="/veiculo/{c['id']}" aria-label="Ver {name(c)}"><template data-cover><img src="{cover}" alt="{name(c)}" width="840" height="560" decoding="async"></template><noscript><img src="{cover}" alt="{name(c)}" width="840" height="560" loading="lazy"></noscript>{photo_label}</a>
 <div class="car-content"><div class="specs"><span>{c['year']}</span><span>{c['km']:,} km</span></div><h3><a href="/veiculo/{c['id']}">{name(c)}</a></h3><p class="version">{escape(c['version'])}</p>
 <a class="car-bottom" href="/veiculo/{c['id']}" aria-label="Ver detalhes de {name(c)}"><strong>{money(c['price']) if c['price'] else 'Sob consulta'}</strong><span>{icon('external')}</span></a><button class="card-compare" type="button" data-compare="{c['id']}" aria-pressed="false">{icon('compare')} Comparar</button></div></article>'''.replace(f"{c['km']:,} km",f"{c['km']:,}".replace(',','.')+' km')
def select(label,key,options,default):
 return f'<label>{label}<select name="{key}"><option value="">{default}</option>'+''.join(f'<option value="{escape(str(v))}">{escape(str(t))}</option>' for v,t in options)+'</select></label>'
categories.pop('picape',None)
brands = sorted(set(c['brand'] for c in stock))
brand_options = [(b,b.title()) for b in brands]
year_options = [(v,v) for v in sorted(set(c['year'] for c in stock),reverse=True)]
prices = [(v,'Até '+money(v)) for v in (50000,65000,80000,100000,130000,160000,200000)]
promos = [('shield','Compare seminovos','Veja até três carros lado a lado.','/estoque'),
          ('finance','Financiamento','Simule parcelas e fale com nossa equipe.','/financiamento'),
          ('pin','Visite a RC Car','Encontre nossa loja em Rio Claro, SP.','/localizacao')]
category_models = {'suv':'7598847','hatch':'7606186','seda':'7751724','picape':'7757468'}
home_featured = [i for i in featured if i not in preparation]
quick_models = ['Onix Hatch','Argo','Yaris Hatch','Renegade','Creta','Kicks']
model_tiles = ''.join(f'<a href="/estoque?q={quote(model)}"><span>{escape(model)}</span><small>{sum(c["model"] == model for c in stock)} no estoque</small>{icon("external")}</a>' for model in quick_models)
category_tiles = ''.join(f'''<a href="/estoque?tipo={kind}" class="profile-card"><div><h3>{label}</h3><p>{hint}</p></div>
 <img src="/assets/capas/{category_models[kind]}.webp" width="840" height="560" alt="" loading="lazy">{icon("external")}</a>'''
 for kind,(label,hint,_) in categories.items())
def budget_links():
 return ''.join(f'<a href="/estoque?preco={value}">{label}{icon("external")}</a>' for value,label in [(65000,"Até R$ 65 mil"),(80000,"Até R$ 80 mil"),(100000,"Até R$ 100 mil"),(130000,"Até R$ 130 mil")])
page('', 'Seminovos e multimarcas'  ,f'''
 {campaign_hero(button,icon,wa)}
 <div class="wrap home-search"><form class="search-panel" action="/estoque" method="get">
 {select('Marca','marca',brand_options,'Todas')}
 <label class="query">Modelo ou característica<input name="q" type="search" maxlength="100" placeholder="Ex. SUV até 90 mil"></label>
 {select('Preço máximo','preco',prices,'Sem limite')}
 <button class="button primary" type="submit">{icon('search')} Buscar veículos</button>
 </form><div class="budget-row"><strong>Por orçamento</strong>{budget_links()}</div></div>

 <section class="wrap section" id="destaques">
 <div class="section-heading"><div><h2>Veículos em destaque</h2></div>{button('Ver estoque','/estoque','outline')}</div>
 <div class="car-grid home-cars">{''.join(card(next(c for c in stock if c['id']==i)) for i in home_featured)}</div>
 </section>
 <section class="wrap recent" hidden><div class="section-heading"><h2>Vistos recentemente</h2><button type="button" data-forget>Limpar histórico</button></div><div class="car-grid home-cars"></div></section>
 <div class="discover"><div class="wrap chooser" aria-label="Explorar o estoque"><button aria-pressed="true" data-view="marcas">Marcas</button><button aria-pressed="false" data-view="estilos">Estilo de vida</button><button aria-pressed="false" data-view="tipos">Carroceria</button></div>
 {brand_section(brands)}
 {lifestyle_section(icon)}
  <section class="profile-section" id="tipos" hidden><div class="wrap section"><div class="section-heading"><h2>Explore por carroceria</h2></div><div class="profiles">{category_tiles}</div><div class="model-index"><div><h3>Busque por modelo</h3><p>Veja as unidades disponíveis no catálogo.</p></div><div class="model-tiles">{model_tiles}</div></div></div></section>
</div>
 <section class="wrap section" id="troca"><div class="trade">
 <div><h2>Seu carro pode ser a entrada do próximo.</h2><p>Conte um pouco sobre seu veículo e peça uma avaliação à equipe da RC Car.</p>
 <img src="/assets/capas/7598847.webp" alt="" loading="lazy" width="840" height="560"></div>
 <form id="trade" class="form panel" method="dialog">
 <h3>Venda ou troque seu carro</h3>
 <div class="pair"><label>Marca<input required name="marca" maxlength="40" placeholder="Honda"></label><label>Modelo<input name="modelo" required maxlength="60" placeholder="Fit"></label></div>
 <div class="pair"><label>Ano<input type="number" name="ano" min="1900" max="2027" required inputmode="numeric" placeholder="2020"></label><label>Km rodados<input type="number" name="km" min="0" max="9999999" required inputmode="numeric" placeholder="50000"></label></div>
 <label>Seu nome<input name="nome" autocomplete="name" required maxlength="80"></label>
 <button class="button primary">{icon('chat')} Pedir avaliação</button>
 <small>Revise e envie pelo seu WhatsApp. Você pode anexar fotos na conversa. <a href="/privacidade/">Privacidade</a></small></form></div></section>
  <section class="service-band" data-site-scan><div class="wrap services">{''.join(f'<a href="{url}">{icon(glyph)}<div><h3>{title}</h3><p>{desc}</p></div>{icon("external")}</a>' for glyph,title,desc,url in promos)}</div></section>
 <section class="wrap section finance-editorial">
 <img src="/assets/negocie.webp" alt="Chave e console de um carro, em foto ilustrativa" width="1200" height="800" loading="lazy">
 <div><h2>Seu próximo carro cabe no orçamento?</h2><p>Escolha um valor de entrada, ajuste o prazo e veja uma estimativa de parcela antes de conversar com a loja.</p>{button('Simular parcelas','/financiamento')}</div></section>
<section class="voices" id="experiencias"><div class="wrap section"><div class="section-heading"><div><h2>A RC Car no Google</h2><p><strong>4,9 de 5</strong> · 69 avaliações em 12/12/2026</p></div><a class="button outline" href="https://share.google/KiMXdDwsyDjyQmvfm" target="_blank" rel="noopener noreferrer">Ver todas no Google</a></div>
<div class="voices-window" role="region" aria-label="Comentários do Google"><div class="voice-track"><div class="voice-group"><article class="voice-card"><div><b>BA</b><div class="voice-byline"><strong>Bruno Augusto Fernandes</strong><time datetime="2026-05-21">21/05/2026</time></div></div><span aria-label="5 de 5 estrelas">★★★★★</span><p>“Super atendimento desde o início, fomos muito bem recepcionados, vendedores nota 10 […]”</p><a href="https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT21OcloxQkJNMVJFTW5WR1oyVmlOREJvY0VWMFIwRRAB!2m1!1s0x0:0x6d401d0193f03bb7!3m1!1s2@1:CAIQACodChtycF9oOmNrZ1BBM1REMnVGZ2ViNDBocEV0R0E%7C%7C?hl=pt-BR" target="_blank" rel="noopener noreferrer">Ler no Google</a></article><article class="voice-card"><div><b>DM</b><div class="voice-byline"><strong>Débora Maria Silva</strong><time datetime="2026-01-06">06/01/2026</time></div></div><span aria-label="5 de 5 estrelas">★★★★★</span><p>“Excelente atendimento e muito atencioso, amei o carro que eu comprei, de ótima qualidade e procedência, estão de nota 10.”</p><a href="https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT2xOWlRVeExVa3B6VG5oaVZFVlRkWFJwT1dwT1ZFRRAB!2m1!1s0x0:0x6d401d0193f03bb7!3m1!1s2@1:CAIQACodChtycF9oOlNZTUxLUkpzTnhiVEVTdXRpOWpOVEE%7C%7C?hl=pt-BR" target="_blank" rel="noopener noreferrer">Ler no Google</a></article><article class="voice-card"><div><b>FS</b><div class="voice-byline"><strong>Fabiano Salvador</strong><time datetime="2026-09-01">01/09/2026</time></div></div><span aria-label="5 de 5 estrelas">★★★★★</span><p>“Excelente atendimento com transparência e ótimo carros! Vendedores atenciosos e muito profissionais!”</p><a href="https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT25GSVoyaFFOM2RUVm1WcVRUWmlSRVprWlRod1VGRRAB!2m1!1s0x0:0x6d401d0193f03bb7!3m1!1s2@1:CAIQACodChtycF9oOnFIZ2hQN3dTVmVqTTZiREZkZThwUFE%7C%7C?hl=pt-BR" target="_blank" rel="noopener noreferrer">Ler no Google</a></article></div></div><div class="voice-track"><div class="voice-group"><article class="voice-card"><div><b>EF</b><div class="voice-byline"><strong>Elton Fernandes</strong><time datetime="2026-05-23">23/05/2026</time></div></div><span aria-label="5 de 5 estrelas">★★★★★</span><p>“Ótimo atendimento, pessoas altamente dedicadas e atenciosas. […]”</p><a href="https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT2t0TlJUaEhUVkZ6Y210MlNUUjFka2RHVEZsd1ZrRRAB!2m1!1s0x0:0x6d401d0193f03bb7!3m1!1s2@1:CAIQACodChtycF9oOktNRThHTVFzcmt2STR1dkdGTFlwVkE%7C%7C?hl=pt-BR" target="_blank" rel="noopener noreferrer">Ler no Google</a></article><article class="voice-card"><div><b>FS</b><div class="voice-byline"><strong>Fabiana Silva</strong><time datetime="2026-01-28">28/01/2026</time></div></div><span aria-label="5 de 5 estrelas">★★★★★</span><p>“Fui atendida muito bem pelo vendedor Pedro. […]”</p><a href="https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT25GdWFESkhkR3BZWWxnNExVeFhlVmMyVFdVMGJFRRAB!2m1!1s0x0:0x6d401d0193f03bb7!3m1!1s2@1:CAIQACodChtycF9oOnFuaDJHdGpYYlg4LUxXeVc2TWU0bEE%7C%7C?hl=pt-BR" target="_blank" rel="noopener noreferrer">Ler no Google</a></article></div></div></div></div></section> <section class="app-section" id="aplicativo"><div class="wrap section">
 <div class="app-card" data-site-reveal>
 <div class="app-copy"><h2>A RC Car no seu bolso.</h2><p>Consulte o estoque, explore as fotos dos veículos e simule seu financiamento no app RC Car Multimarcas.</p>
 <div class="app-downloads">
 <a href="https://apps.apple.com/br/app/rc-car-multimarcas/id6760470386" target="_blank" rel="noopener noreferrer"><img loading="lazy" src="/assets/app/app-store.svg" alt="Baixar na App Store" width="250" height="83"></a>
 <a href="https://play.google.com/store/apps/details?id=com.rccarmultimarcas.android&amp;hl=pt_BR" target="_blank" rel="noopener noreferrer"><img loading="lazy" src="/assets/app/google-play.png" alt="Disponível no Google Play" width="250" height="83"></a></div></div>
 <div class="studio"><div class="orbit" tabindex="0" role="group" data-model="{asset_versions['phone.mjs']}" aria-label="iPhone 18 Pro Max com o aplicativo RC Car. Use as setas para girar e a tecla Home para voltar à frente." aria-keyshortcuts="ArrowUp ArrowDown ArrowRight ArrowLeft Home">
 <div class="device"><div class="face"><img loading="lazy" src="/assets/app/screen.webp" draggable="false" alt="Tela inicial do aplicativo RC Car Multimarcas"></div>
 <div class="back"><span class="camera"><i></i><i></i><i></i></span><span class="inlay"></span></div></div>
 </div></div>
 </div></div></section>

 <section class="home-questions"><div class="wrap section faq"><div><h2>Antes de sair de casa</h2><p>Prepare sua visita à RC Car em Rio Claro.</p></div>
 <div><details><summary>Como confirmo se um carro está disponível?</summary><p>Abra a ficha do veículo e use o botão de WhatsApp para consultar a loja.</p></details>
 <details><summary>Como solicito uma análise de crédito?</summary><p>Acesse a página de <a href="/financiamento">Financiamento</a> e preencha a ficha de crédito da loja.</p></details>
 <details><summary>Onde fica a loja?</summary><p>Na Avenida Perimetral, 167, Vila Elizabeth, Rio Claro, SP. Consulte o mapa na página de <a href="/localizacao">Localização</a>.</p></details></div>
 </div></section>
 <section class="wrap section store-visit" id="visite-a-loja"><div class="store-visit-card">
 {store_front}<div class="store-visit-copy"><h2>Venha conhecer a RC Car.</h2><p>Veja os seminovos de perto e converse com a nossa equipe sobre sua próxima compra.</p><p class="store-address">{address}<br>{district}</p>
 <div class="actions">{button('Planejar a visita','/localizacao','primary','pin')}{button('Traçar rota',maps,'outline','external',True)}</div></div>
 </div></section>
 ''','Consulte seminovos multimarcas, simule seu financiamento e visite a RC Car em Rio Claro.')
page('estoque','Estoque',f'''
 <section class="page-head inventory-heading"><div class="wrap">{trail('Estoque')}<h1>Estoque de seminovos</h1><p>Filtre, salve favoritos e compare até três veículos.</p></div></section>
 <div class="inventory-shortcuts"><div class="wrap"><a href="/estoque">Todos</a>{''.join(f'<a href="/estoque?tipo={kind}">{t[0]}</a>' for kind,t in categories.items())}<button type="button" data-open-list="saved">{icon('heart')} Favoritos</button></div></div>
 <section class="inventory-bg"><div class="wrap inventory">
 <button type="button" class="button outline filter-toggle" aria-controls="filters" aria-expanded="false">{icon('filter')} Filtros <span data-filter-count hidden></span></button>
 <form class="filters" id="filters" action="/estoque" method="get">
 <div class="filter-head"><h2>Filtros</h2><a href="/estoque" id="clear-filters">Limpar</a></div>
 <label class="query">Busca livre<input type="search" name="q" maxlength="100" placeholder="Ex. Argo ou SUV"></label>
 {select('Marca','marca',brand_options,'Todas')}
 {select('Carroceria','tipo',[(kind,t[0]) for kind,t in categories.items()],'Todas')}
 {select('Câmbio','cambio',[(g,g) for g in sorted({c['gear'] for c in stock if c['gear']})],'Todos')}
 {select('Cor','cor',[(v,v) for v in sorted({c['color'] for c in stock})],'Todas')}
 {select('Ano','ano',year_options,'Todos')}
 {select('Preço máximo','preco',prices,'Sem limite')}
 {select('Quilometragem máxima','km',[(k,f'{k:,} km'.replace(',','.')) for k in (30000,60000,90000,120000,150000)],'Sem limite')}
 {select('Perfil de uso','perfil',[(kind,t[0]) for kind,t in styles.items()],'Todos')}
 <button class="button primary" type="submit">{icon('search')} <span data-apply>Aplicar filtros</span></button>
 </form>
 <div class="results"><div class="results-head"><p id="result-count" role="status">{len(stock)} veículos</p>
 {select('Ordenar por','ordem',[('menor','Menor preço'),('maior','Maior preço'),('ano','Mais novos'),('km','Menor km')],'Padrão')}
 </div><div class="active-filters" id="active-filters" hidden></div><p class="profile-note" id="profile-note" hidden>Confira os requisitos de ano e modelo no aplicativo da sua cidade.</p><div class="car-grid stock-cars" id="results-grid">{''.join(card(c) for c in stock)}</div>
 <div id="empty" class="panel" hidden><h2>Nenhum veículo encontrado</h2><p>Peça à equipe para avisar pelo WhatsApp quando chegar um carro com esse perfil. Confirme o pedido na conversa.</p><a class="button primary" id="notify" href="{wa}">Quero ser avisado</a> {button('Limpar filtros','/estoque','outline')}</div>
 </div></div></section>
 ''','Estoque da RC Car. Filtre veículos por marca, modelo, ano, preço e quilometragem.')
for c in stock:
 gallery, media, specs, about = sections(c, vehicle_details[c['id']], icon, name(c))
 related = [other for other in stock if other['id'] != c['id'] and other['id'] not in preparation and category_for[other['model']] == category_for[c['model']]]
 related.sort(key=lambda other: (other['model'] != c['model'], abs(other['price'] - c['price'])))
 message = quote(f"Olá! Gostaria de saber mais sobre o {c['brand'].title()} {c['model']} {c['year']} código {c['id']}.")
 page('veiculo/'+c['id'],name(c),f'''
 <section class="product-heading"><div class="wrap"><div class="trail"><a href="/estoque">Estoque</a><span aria-hidden="true">/</span><span>{name(c)}</span></div><h1>{name(c)}</h1><p>{escape(c['version'])}</p></div></section>
 <section class="wrap section split vehicle product-layout"><div class="vehicle-main">{gallery}
 <div class="model-description"><section class="product-basics"><h2>Informações do veículo</h2><dl class="vehicle-spec">{specs}</dl></section>{about}</div>
 </div>
 <div class="vehicle-side"><article class="panel buy-panel"><div class="buy-price"><div><p>Preço anunciado</p><h2>{money(c['price']) if c['price'] else 'Preço sob consulta'}</h2></div><button class="icon-button" type="button" data-save="{c['id']}" aria-label="Salvar {name(c)}" aria-pressed="false">{icon('heart')}</button></div>
 <p class="buy-summary">{c['year']} <span aria-hidden="true">·</span> {f"{c['km']:,}".replace(',','.')} km{(' · ' + escape(c['gear'])) if c['gear'] else ''}</p>
 {button('Consultar disponibilidade',wa+'?text='+message,'primary','chat',True)}
 <div class="buy-finance"><h3>Planeje as parcelas</h3><p>Simule com o preço deste veículo e a entrada que cabe no seu orçamento.</p>
 {button('Simular financiamento',f"/financiamento?veiculo={c['id']}",'outline','finance')}</div>
 <a class="test-drive" href="{wa}?text={quote("Olá! Gostaria de combinar um test-drive do "+name(c)+" "+str(c["year"])+" (ref. "+c["id"]+"). Quais horários estão disponíveis?")}" target="_blank" rel="noopener noreferrer">Solicitar test-drive {icon('arrow')}</a>
 </article>{media}</div></section>
 <aside class="deal" hidden><strong>{money(c["price"]) if c["price"] else name(c)}</strong>{button("Falar no WhatsApp",wa+"?text="+message,"primary","chat",True)}</aside>
 <section class="profile-section"><div class="wrap section"><div class="section-heading"><h2>Veja também no estoque</h2>{button('Ver mais veículos','/estoque?tipo='+category_for[c['model']],'outline')}</div><div class="car-grid home-cars">{''.join(card(other) for other in related[:4])}</div></div></section>''',f"Confira o {c['brand'].title()} {c['model']} {c['year']} da RC Car.",active='estoque')
def simple(route,title,lead,content):
 page(route,title,f'<section class="page-head"><div class="wrap">{trail(title)}<h1>{title}</h1><p>{lead}</p></div></section>{content}',lead)
simple('a-empresa','A empresa','Conheça a RC Car Multimarcas, em Rio Claro.',f'''
 <section class="wrap section store-about">
 <div class="store-about-intro"><div><p class="store-since">Em Rio Claro desde 2022</p><h2>Um espaço para conversar com calma.</h2></div>
 <div><p>A RC Car Multimarcas recebe você em um ambiente acolhedor e aconchegante. Aqui dá para ver os seminovos de perto, comparar as opções e conversar com conforto sobre a negociação e o financiamento.</p>
 <div class="actions">{button('Como chegar','/localizacao','primary','pin')}{button('Ver estoque','/estoque','outline')}</div></div></div>
 <div class="store-gallery">
 <img src="/assets/loja/interior-1.webp" width="1254" height="1254" alt="Vista do salão da RC Car com os carros e a área de atendimento" loading="lazy">
 <img src="/assets/loja/interior-2.webp" width="1254" height="1254" alt="Sala de espera da RC Car com poltronas e espaço para café" loading="lazy">
 <img src="/assets/loja/interior-3.webp" width="1254" height="1254" alt="Showroom de seminovos da RC Car visto da entrada" loading="lazy">
 </div></section>
 <section class="journey"><div class="wrap section"><h2>Da busca à visita</h2><div class="journey-steps">
 <article><h3>Escolha o veículo</h3><p>Compare preço, quilometragem e os itens da ficha.</p><a href="/estoque">Explorar estoque</a></article>
 <article><h3>Planeje o pagamento</h3><p>Estime as parcelas e converse com a equipe sobre as condições.</p><a href="/financiamento">Calcular parcelas</a></article>
 <article><h3>Veja o carro de perto</h3><p>Confirme a disponibilidade e visite a loja em Rio Claro.</p><a href="/localizacao">Ver endereço</a></article>
 </div></div></section>
 ''')
simple('financiamento','Financiamento','Estime o valor das parcelas e converse com a RC Car.',f'''
 <section class="wrap section split">
 <div class="info finance-info"><h2>Planeje sua compra</h2><p>Ajuste a entrada e o prazo para comparar as parcelas antes de solicitar uma análise de crédito.</p>
 <div class="info-block"><h3>Ficha de financiamento</h3><p>Solicite a análise de crédito pelo formulário da RC Car.</p><a class="button outline" href="#ficha">Preencher ficha {icon('arrow')}</a></div><img class="finance-preview" src="/assets/negocie.webp" width="1200" height="800" alt="" loading="lazy"></div>
 <form class="panel form" id="finance-form" method="dialog"><h2>Simular parcelas</h2><p id="selected-car" hidden></p>
 <label>Valor do veículo (R$)<input type="number" name="valor" min="1" max="999999999" step="0.01" inputmode="decimal" required></label>
 <label>Entrada (R$)<input type="number" name="entrada" min="0" step="0.01" inputmode="decimal" value="0" required></label>
 <div class="preset-row" aria-label="Percentuais de entrada"><button type="button" data-down="0.20">20% de entrada</button><button type="button" data-down="0.30">30% de entrada</button><button type="button" data-down="0.50">50% de entrada</button></div>
 <div class="form-row"><label>Prazo<select name="prazo">{''.join(f'<option value="{n}"'+(' selected' if n==48 else '')+f'>{n} meses</option>' for n in (6,12,18,24,36,48,60))}</select></label><label>Taxa mensal (%)<input type="number" name="taxa" min="0" max="100" step="0.01" value="2.00" inputmode="decimal" required></label></div>
 <button type="submit" class="button primary">{icon('finance')} Calcular parcelas</button>
 <p class="fineprint">Simulação ilustrativa, sem tarifas ou impostos. A taxa de exemplo pode ser ajustada. Condições reais sujeitas à análise de crédito.</p>
 <div id="finance-result" class="finance-result" hidden><p><strong id="payment" aria-live="polite"></strong></p><p id="financed"></p><p id="finance-total"></p>{button('Conversar sobre a simulação',wa,'outline','chat',True)}</div>
 </form></section>
 <section class="wrap credit-sheet" id="ficha">
 <div class="section-heading"><div><h2>Ficha de financiamento</h2><p>A análise de crédito é feita no formulário oficial da RC Car. Confira o endereço www.rccar.com.br antes de informar seus dados.</p></div>
 {button('Abrir ficha oficial',official+'/financiamento#frm-financiamento','outline','external',True)}</div>
 <button class="button outline" type="button" data-embed data-credit>Carregar ficha nesta página</button>
 <template><iframe title="Ficha oficial de financiamento da RC Car" src="{official}/financiamento#frm-financiamento" referrerpolicy="no-referrer"></iframe></template>
 </section>''')
simple('localizacao','Localização','Visite a loja da RC Car em Rio Claro, SP.',f'''
 <div class="wrap location-front">{store_front}</div>
 <section class="wrap section split location">
 <div class="info"><h2>Como chegar</h2><p>{address}<br>{district}<br>CEP 13504-175</p><p>Confirme com a equipe se o veículo que você quer ver está disponível antes de ir à loja.</p>
 <div class="actions">{button('Traçar rota',maps,'primary','pin',True)}{button('Ligar para a loja',tel,'outline','phone')}<button type="button" class="button outline" data-copy-address="{address}, {district}, 13504-175">Copiar endereço</button></div>
 </div>
 <div class="map-slot"><div class="map-prompt">{icon('pin')}<h2>RC Car Multimarcas</h2><p>{address} · Rio Claro, SP</p>
 <button class="button outline" type="button" data-embed>Carregar Google Maps</button>
 <template><iframe title="Mapa da RC Car em Rio Claro" src="https://www.google.com/maps?q={maps_query}&amp;output=embed" width="680" height="495" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></template></div></div>
 </section>''')
simple('contato','Contato','Fale com a equipe da RC Car sobre veículos, visitas ou financiamento.',f'''
 <section class="wrap section split"><div class="info"><h2>Fale com a loja</h2>
 <div class="contact-links"><a href="{tel}">{icon('phone')} {phone}</a><a href="{wa}" target="_blank" rel="noopener noreferrer">{icon('chat')} Conversar pelo WhatsApp</a><a href="/localizacao">{icon('pin')} <span>{address}<br>{district}</span></a></div>
 {button('Pedir avaliação do usado','/#troca','outline')}
 </div><form class="panel form" id="contact-form" method="dialog">
 <h2>Escreva sua mensagem</h2><div><strong>Qual é o assunto?</strong><div class="contact-topics" aria-label="Assuntos">
 <button type="button" data-topic="Gostaria de saber se este veículo está disponível: " aria-pressed="false">Disponibilidade</button>
 <button type="button" data-topic="Gostaria de saber mais sobre as opções de financiamento." aria-pressed="false">Financiamento</button>
 <button type="button" data-topic="Gostaria de combinar uma visita à loja." aria-pressed="false">Visita à loja</button>
 </div></div><label>Nome<input name="nome" autocomplete="name" maxlength="100" required></label>
 <label>Mensagem<textarea name="mensagem" maxlength="800" rows="5" required></textarea></label>
 <button class="button primary" type="submit">{icon('chat')} Continuar no WhatsApp</button>
 <p class="fineprint">Ao continuar, seu nome e a mensagem serão abertos no WhatsApp. Evite incluir documentos ou dados bancários. <a href="/privacidade/">Privacidade</a></p></form></section>''')

simple('privacidade','Privacidade','Como seus dados são usados neste site.',f'''
<section class="wrap section policy"><h2>Dados no seu dispositivo</h2><p>Os favoritos e os últimos veículos consultados ficam neste navegador. Você pode remover os favoritos pelo coração, limpar o histórico na página inicial ou apagar os dados do site no navegador. A abertura usa o armazenamento da sessão.</p>
<h2>Contato e negociação</h2><p>Os formulários preparam uma mensagem e abrem o WhatsApp com os dados preenchidos. O WhatsApp recebe esses dados ao abrir o link. A loja recebe a mensagem quando você confirma o envio. Informe apenas o necessário para atendimento, avaliação ou aviso de disponibilidade. Não inclua senhas ou documentos bancários.</p>
<h2>Serviços externos</h2><p>A ficha de crédito só é carregada quando você solicita. Ela vem do site da RC Car e processada pela IntegraCarros. Esta página não lê os dados da ficha. Ao escolher carregar um mapa ou vídeo, o Google ou o YouTube podem receber dados de navegação, como seu IP, e usar cookies. A hospedagem também pode registrar acessos para segurança. Consulte as políticas desses serviços ao utilizá-los.</p>
<h2>Suas escolhas</h2><p>Para consultar, corrigir ou pedir exclusão de informações compartilhadas, ou cancelar um aviso de estoque, fale com a RC Car Rio Claro Veículos Ltda., CNPJ 47.843.659/0001-73.</p>{button('Falar com a loja',wa,'primary','chat',True)}</section>''')

# A canonical page per listing. Keep previous links working on static hosts.
import unicodedata, os
base=os.environ.get('RC_SITE_URL','https://daviayressouza.github.io/RCCAR/').rstrip('/')+'/'
def slug(text):
 return re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFKD',text).encode('ascii','ignore').decode().lower()).strip('-')
dealer={'@context':'https://schema.org','@type':'AutoDealer','name':'RC Car Multimarcas','telephone':'+551935973002','url':base,'image':base+'assets/loja/fachada.webp','address':{'@type':'PostalAddress','streetAddress':address,'addressLocality':'Rio Claro','addressRegion':'SP','postalCode':'13504-175','addressCountry':'BR'}}
routes={path+'/':None for path in ('estoque','a-empresa','localizacao','financiamento','contato','privacidade')}
routes['']=None
for c in stock:
 c['slug']=slug(f"{name(c)} {c['year']} {c['id']}")
 routes['veiculo/'+c['slug']+'/']=c
(site/'assets/stock.js').write_text('const stock = '+json.dumps(stock,ensure_ascii=False)+';\nconst featured = '+json.dumps(featured)+';\n')
for route,c in routes.items():
 target=site/route/'index.html'
 source=site/'veiculo'/c['id']/'index.html' if c else target
 html=source.read_text()
 url=base+route
 schema=dealer if route in ('','localizacao/','a-empresa/') else None
 photo='assets/loja/fachada.webp'
 if c:
  target.parent.mkdir(exist_ok=True)
  photo=c['photo'].lstrip('/')
  price=money(c['price']) if c['price'] else 'Sob consulta'
  title=f"{name(c)} {c['year']} {c['color']} · {c['km']:,} km".replace(',','.')+' | RC Car Rio Claro'
  description=f"{name(c)} {c['version']} em Rio Claro, SP. {price}. Consulte disponibilidade e simule seu financiamento."
  html=html.replace('<title>'+name(c)+' | RC Car Rio Claro</title>','<title>'+escape(title)+'</title>')
  html=re.sub('<meta name="description" content="[^"]*">',f'<meta name="description" content="{escape(description)}">',html)
  schema={'@context':'https://schema.org','@type':'Car','name':name(c)+' '+str(c['year']),'model':c['model'],'brand':c['brand'],'vehicleModelDate':str(c['year']),'color':c['color'],'sku':c['id'],'url':url,'mileageFromOdometer':{'@type':'QuantitativeValue','unitCode':'KMT','value':c['km']}}
  if c['id'] not in preparation:schema['image']=base+photo
  if c['price']:schema['offers']={'@type':'Offer','price':c['price'],'priceCurrency':'BRL','url':url}
  source.write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8">{security}<title>{name(c)}</title><link rel="canonical" href="{url}"><meta http-equiv="refresh" content="0;url=../{c["slug"]}/"><a href="../{c["slug"]}/">Ver {name(c)}</a></html>')
 for car in stock:html=html.replace('/veiculo/'+car['id']+'/', '/veiculo/'+car['slug']+'/')
 title=re.search('<title>(.*?)</title>',html)[1]
 desc=re.search('name="description" content="(.*?)"',html)[1]
 tags=f'''<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{base+photo}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">'''
 if schema:tags+='\n<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False).replace('<',r'\u003c')+'</script>'
 target.write_text(html.replace('</head>',tags+'\n</head>'))
(site/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{base+route}</loc></url>\n' for route in routes)+'</urlset>')
for ident,label in [('7757468','Volkswagen Saveiro'),('7751717','Renault Kwid')]:
 if any(c['id']==ident for c in stock):continue
 path='veiculo/'+ident
 page(path,label,f'<section class="wrap section"><h1>Anúncio indisponível</h1><p>Este {label} saiu do catálogo. Consulte outras opções na RC Car.</p><div class="actions">{button("Ver estoque","/estoque")}{button("Pedir aviso",wa+"?text="+quote("Olá! Gostaria de receber um aviso pelo WhatsApp quando chegar outro "+label+"."),"outline","chat",True)}</div></section>',label)
 file=site/path/'index.html'
 file.write_text(file.read_text().replace('</head>','<meta name="robots" content="noindex"></head>'))
