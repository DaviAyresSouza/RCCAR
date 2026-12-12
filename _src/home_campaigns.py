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
    feature = ('original','Seminovos multimarcas','Seu próximo<br><em>carro.</em>','Encontre o modelo certo para você.',button('Ver estoque','/estoque'))
    if car:
        price=f"{car['price']:,}".replace(',','.')
        feature=('original','Seu próximo carro',f'Honda <em>HR-V</em>','EX 1.5 CVT · 2024 · 67.369 km',button('Ver veículo','/veiculo/'+car['id'])+button('Simular parcelas','/financiamento?veiculo='+car['id'],'hero-secondary','finance'))
    slides = (
        ('condicoes', 'Só até 31/12/2026',
         '<span>Tanque cheio</span><span><i>+</i> Transferência</span><em>grátis</em>', 'Consulte os veículos participantes.',
         button('Consultar oferta',offer,'primary','chat',True)),
        feature,
        ('ano-novo', 'Ofertas de Ano Novo', '<span>2027</span> de carro novo.',
         '', button('Ver ofertas','/estoque?ordem=menor')),
    )
    panels = []
    markers = []
    for i, (key, eyebrow, title, body, actions) in enumerate(slides):
        active = i == 0
        art=''
        if key=='original' and car:
            art=f'<div class="special"><img src="/assets/capas/{car["id"]}.webp" alt="" draggable="false"><strong><small>R$</small> {price}</strong></div>'
        panels.append(f'''<div class="campaign-slide {key}{' is-active' if active else ''}" data-slide="{key}" aria-hidden="{str(not active).lower()}"{'' if active else ' inert'}>
        <div class="hero-photo"></div><div class="wrap hero-inner">{art}<div class="hero-copy">
        <span class="campaign-label">{eyebrow}</span><h2>{title}</h2><p>{body}</p><div class="hero-actions">{actions}</div>
        </div></div></div>''')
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
