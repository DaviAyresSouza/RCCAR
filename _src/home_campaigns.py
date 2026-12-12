from html import escape
from urllib.parse import quote

brand_order = (
    ('VOLKSWAGEN','Volkswagen'), ('HONDA','Honda'), ('CHEVROLET','Chevrolet'), ('TOYOTA','Toyota'),
    ('FIAT','Fiat'), ('HYUNDAI','Hyundai'), ('FORD','Ford'), ('JEEP','Jeep'),
    ('NISSAN','Nissan'), ('RENAULT','Renault'), ('PEUGEOT','Peugeot'),
)

styles = {
    'primeiro': ('Primeiro carro','Hatches até R$ 80 mil para começar.'),
    'familia': ('Carros para família','SUVs e sedãs para sua próxima viagem.'),
    'aplicativo': ('Para rodar por app','Hatches e sedãs a partir de 2018.'),
    'compactos': ('Compactos 1.0','Modelos práticos para a rotina na cidade.'),
}

def campaign_hero(button, icon, whatsapp):
    offer = whatsapp + '?text=' + quote('Olá! Quero saber quais carros participam da oferta de fim de ano com tanque cheio e transferência grátis.')
    slides = (
        ('condicoes', 'Só até 31/12/2026',
         '<span>Tanque cheio.</span><span>Transferência grátis.</span>', 'Consulte os veículos participantes.',
         button('Consultar oferta',offer,'primary','chat',True)),
        ('original', 'Seminovos multimarcas', 'Seu próximo<br>carro.',
         'Encontre o modelo certo para você.',
         button('Ver estoque','/estoque')+button('Simular parcelas','/financiamento','hero-secondary','finance')),
        ('ano-novo', 'Ofertas de Ano Novo', '<span>2027</span> de carro novo.',
         'Comece o ano na direção certa.', button('Ver ofertas','/estoque?ordem=menor')),
    )
    panels = []
    markers = []
    for i, (key, eyebrow, title, body, actions) in enumerate(slides):
        active = i == 0
        panels.append(f'''<div class="campaign-slide {key}{' is-active' if active else ''}" data-slide="{key}" aria-hidden="{str(not active).lower()}"{'' if active else ' inert'}>
        <div class="hero-photo"></div><div class="wrap hero-inner"><div class="hero-copy">
        <span class="campaign-label">{eyebrow}</span><h2>{title}</h2><p>{body}</p><div class="hero-actions">{actions}</div>
        </div></div></div>''')
        markers.append(f'<button type="button" class="campaign-marker" aria-label="Mostrar banner {i+1}, {eyebrow}" aria-pressed="{str(active).lower()}"></button>')
    return f'''<section class="hero campaign-hero" aria-label="Vitrine e ofertas" aria-describedby="campaign-instructions" tabindex="0" data-campaign>
      <h1 class="visually-hidden">RC Car Seminovos</h1><p class="visually-hidden" id="campaign-instructions">Arraste ou use as setas do teclado para trocar o banner.</p>
      {''.join(panels)}
      <div class="campaign-markers">{''.join(markers)}<button type="button" class="rotation" aria-label="Pausar banners"></button></div>
    </section>'''

def brand_section(available):
    items = ''.join(f'''<a href="/estoque?marca={key}"><span><img src="/assets/marcas/{key.lower()}.webp" width="100" height="74" alt="" loading="lazy"></span>{label}</a>''' for key,label in brand_order if key in available)
    return f'''<section class="wrap brands-section" id="marcas"><div class="section-heading"><h2>Encontre por marca</h2><a href="/estoque">Todas as marcas</a></div><div class="brands-rail">{items}</div></section>'''

def lifestyle_section(icon):
    items = ''.join(f'''<a class="lifestyle-card" data-site-reveal href="/estoque?perfil={key}">
    <img src="/assets/campanhas/{key}.webp" width="720" height="720" alt="" loading="lazy">
    <div><h3>{title}</h3><p>{description}</p></div>{icon('external')}</a>''' for key,(title,description) in styles.items())
    return f'''<section class="lifestyle-section" id="estilos" hidden><div class="wrap section">
    <div class="section-heading"><h2>Carros para o seu estilo</h2></div><div class="lifestyle-grid">{items}</div></div></section>'''
