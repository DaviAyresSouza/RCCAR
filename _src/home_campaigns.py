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

def campaign_hero(button, icon, whatsapp, stock):
    offer = whatsapp + '?text=' + quote('Olá! Quero saber quais carros participam da oferta de fim de ano com tanque cheio e transferência grátis.')
    car=next((c for c in stock if c['id']=='7687728'),None)
    slides = [
        ('condicoes','Tanque cheio + transferência grátis','Até 31/12/2026','Consulte os veículos participantes.',button('Consultar oferta',offer,'primary','chat',True)),
        ('ano-novo','2027 de carro novo','Ofertas de Ano Novo','Comece o ano de carro novo.',button('Ver ofertas','/estoque?ordem=menor')),
    ]
    # The price is printed on the creative. Remove the ad if the listing changes.
    if car and (car['price'],car['year'],car['km'])==(136990,2024,67369):
        slides.insert(1,('original','Honda HR-V EX CVT 2024 por R$ 136.990','Seu próximo carro','67.369 km · Imagem ilustrativa',button('Ver veículo','/veiculo/'+car['id'])+button('Simular parcelas','/financiamento?veiculo='+car['id'],'hero-secondary','finance')))
    panels = []
    markers = []
    for i, (key, title, label, body, actions) in enumerate(slides):
        active = i == 0
        panels.append(f'''<div class="campaign-slide artwork {key}{' is-active' if active else ''}" data-slide="{key}" aria-hidden="{str(not active).lower()}"{'' if active else ' inert'}>
        <picture><source media="(max-width:680px)" srcset="./assets/campanhas/v4-{key}-m.webp">
        <img src="/assets/campanhas/v4-{key}.webp" fetchpriority="{'high' if active else 'low'}" alt="{title}" draggable="false"></picture>
        <div class="wrap ad-details"><div><strong>{label}</strong><span>{body}</span></div><div class="hero-actions">{actions}</div></div></div>''')
        markers.append(f'<span class="campaign-marker{" is-current" if active else ""}"></span>')
    return f'''<section class="hero campaign-hero" aria-label="Vitrine e ofertas" aria-describedby="campaign-instructions" tabindex="0" data-campaign>
      <h1 class="visually-hidden">RC Car Seminovos</h1><p class="visually-hidden" id="campaign-instructions">Arraste ou use as setas do teclado para trocar o banner.</p>
      {''.join(panels)}
      <div class="campaign-markers" aria-hidden="true">{''.join(markers)}</div>
    </section>'''

def brand_section(available):
    items = ''.join(f'''<a href="/estoque?marca={key}"><span><img src="/assets/marcas/{key.lower()}.webp" width="100" height="74" alt="" loading="lazy"></span>{label}</a>''' for key,label in brand_order if key in available)
    return f'''<section class="wrap brands-section" id="marcas"><div class="section-heading"><h2>Encontre por marca</h2><a href="/estoque">Todas as marcas</a></div><div class="brands-rail">{items}</div></section>'''

def lifestyle_section(icon):
    items = ''.join(f'''<a class="lifestyle-card" data-site-reveal href="/estoque?perfil={key}">
    <img src="/assets/campanhas/{key}.webp" width="720" height="720" alt="" loading="lazy">
    <div><h3>{title}</h3><p>{description}</p></div>{icon('external')}</a>''' for key,(title,description) in styles.items())
    return f'''<section class="lifestyle-section" id="estilos"><div class="wrap section">
    <div class="section-heading"><h2>Carros para o seu estilo</h2></div><div class="lifestyle-grid">{items}</div></div></section>'''
