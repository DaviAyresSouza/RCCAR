import re
from pathlib import Path
from html import escape
from urllib.parse import urlencode

categories = {
 'suv': ('SUVs', 'Creta, Compass, Kicks e mais', ['2008','Captur','Compass','Corolla Cross','Creta','Duster','Ecosport','HR-V','Kicks','Pulse','Renegade','T-Cross','WR-V']),
 'hatch': ('Hatches', 'Onix, Fit, Argo e mais', ['208','Argo','Fit','Fox','Gol','HB 20 Hatch','HB 20 Hatch X','Kwid','Mobi','Onix Hatch','Polo Hatch','Sandero','Yaris Hatch']),
 'seda': ('Sedãs', 'Corolla, Virtus, Sentra e mais', ['Corolla','Corsa Sedan','Cruze Sedan','HB 20 Sedan','Prisma','Sentra','Virtus']),
 'picape': ('Picapes', 'Veja as opções com caçamba', ['Saveiro']),
}

descriptions = {
 '2008':'O 2008 é o SUV compacto da Peugeot, com posição de dirigir elevada e dimensões pensadas para o uso urbano.',
 '208':'O 208 é um hatch compacto da Peugeot, com painel elevado e volante de diâmetro reduzido.',
 'Argo':'O Fiat Argo é um hatch compacto com carroceria de quatro portas, uma opção para deslocamentos urbanos e uso cotidiano.',
 'Captur':'O Captur é um SUV compacto da Renault que combina uma posição de dirigir elevada com espaço para o uso familiar.',
 'Compass':'O Compass é um SUV médio da Jeep voltado a quem procura espaço para passageiros e bagagem.',
 'Corolla':'O Corolla é o sedã médio da Toyota, voltado a quem prioriza espaço interno e conforto para rodar na cidade ou na estrada.',
 'Corolla Cross':'O Corolla Cross é o SUV da família Corolla, com carroceria mais alta e espaço para viagens em família.',
 'Corsa Sedan':'Esta carroceria sedã do Corsa combina as dimensões de um compacto com um porta-malas separado da cabine.',
 'Creta':'O Creta combina posição de dirigir elevada e carroceria de SUV compacto, com espaço para a rotina e viagens.',
 'Cruze Sedan':'O Cruze Sedan é um sedã médio da Chevrolet, com cabine voltada ao conforto e porta-malas separado.',
 'Duster':'O Duster é um SUV da Renault com carroceria de linhas robustas e espaço para passageiros e bagagem.',
 'Ecosport':'O EcoSport é um SUV compacto da Ford, com posição de condução elevada e dimensões adequadas à cidade.',
 'Fit':'O Honda Fit é um hatch com teto alto, que aproveita bem o espaço da cabine para passageiros e bagagem.',
 'Fox':'O Volkswagen Fox é um hatch compacto com teto mais alto, que favorece o acesso e o espaço da cabine.',
 'Gol':'O Gol é um hatch compacto da Volkswagen voltado para o uso diário, com dimensões práticas no trânsito urbano.',
 'HB 20 Hatch':'O Hyundai HB20 é um hatch compacto com dimensões práticas para circular e estacionar na cidade.',
 'HB 20 Hatch X':'O HB20X é a versão de visual aventureiro da família HB20, com detalhes externos próprios e carroceria hatch.',
 'HB 20 Sedan':'O HB20 Sedan combina a base compacta da família HB20 com um porta-malas separado.',
 'HR-V':'O HR-V é um SUV compacto da Honda, com posição elevada e cabine que aproveita bem o espaço interno.',
 'Kicks':'O Kicks é um SUV compacto da Nissan de proposta urbana, com carroceria elevada e acesso fácil à cabine.',
 'Kwid':'O Kwid é um compacto da Renault de dimensões reduzidas, voltado a manobras e deslocamentos na cidade.',
 'Mobi':'O Fiat Mobi é um hatch de dimensões reduzidas, pensado para manobras e vagas apertadas no dia a dia.',
 'Onix Hatch':'O Onix Hatch é o compacto da Chevrolet de carroceria curta, voltado ao trânsito e aos deslocamentos do dia a dia.',
 'Polo Hatch':'O Polo é um hatch compacto da Volkswagen para quem busca um carro de uso diário com cabine de quatro portas.',
 'Prisma':'O Prisma é um sedã compacto da Chevrolet, com porta-malas separado para acomodar bagagem.',
 'Pulse':'O Pulse é um SUV compacto da Fiat, com posição de condução elevada e dimensões voltadas ao uso urbano.',
 'Renegade':'O Renegade é um SUV compacto da Jeep, com carroceria de linhas retas e posição de dirigir elevada.',
 'Sandero':'O Sandero é um hatch da Renault com espaço interno para quem precisa levar passageiros com frequência.',
 'Saveiro':'A Saveiro é uma picape compacta da Volkswagen cuja caçamba serve para transportar volumes fora da cabine.',
 'Sentra':'O Sentra é um sedã médio da Nissan, com carroceria de três volumes e cabine voltada ao conforto.',
 'T-Cross':'O T-Cross é um SUV compacto da Volkswagen, com posição de condução elevada e carroceria prática para a cidade.',
 'Virtus':'O Virtus é um sedã compacto da Volkswagen, com entre-eixos voltado ao espaço traseiro e porta-malas separado.',
 'WR-V':'O WR-V é um crossover compacto da Honda, com carroceria elevada e cabine versátil para o dia a dia.',
 'Yaris Hatch':'O Yaris Hatch é um compacto da Toyota com carroceria curta, pensado para uso urbano e deslocamentos cotidianos.',
}

def sections(c, details, icon, title):
    photos = [escape(u) for u in details['photos']]
    count = len(photos)
    thumbs = ''.join(f'<button type="button" data-source="{url}" aria-label="Ver foto {i}" aria-pressed="{str(i==1).lower()}"><img src="{url}" alt="" width="92" height="63" loading="lazy"></button>' for i,url in enumerate(photos,1))
    gallery = f'''<section class="gallery" aria-label="Fotos oficiais de {title}" data-gallery>
    <div class="gallery-stage"><a data-full-photo href="{photos[0]}" target="_blank" rel="noopener noreferrer" aria-label="Abrir foto em tamanho maior"><img data-main-photo class="vehicle-photo" src="{photos[0]}" width="640" height="480" alt="{title}, foto 1"></a>
    <button type="button" data-prev aria-label="Foto anterior">{icon('back')}</button>
    <button type="button" data-next aria-label="Próxima foto">{icon('arrow')}</button>
    <span data-counter aria-live="polite">1 / {count}</span></div>
    <div class="thumbnails" aria-label="Miniaturas">{thumbs}</div>
    </section>'''
    video_id = details['video']
    local_video = f"/assets/videos/{c['id']}.mp4"
    if (Path(__file__).resolve().parents[1] / local_video.lstrip('/')).is_file():
        video = f'''<section class="media-section portrait"><h2>Vídeo do veículo</h2>
        <video class="vehicle-media" src="{local_video}" autoplay muted playsinline controls preload="metadata"></video></section>'''
    elif video_id:
        params = urlencode({'autoplay':1,'mute':1,'playsinline':1,'rel':0,'controls':0,'enablejsapi':1,'disablekb':1})
        video = f'''<section class="media-section portrait" data-video-player><h2>Vídeo do veículo</h2>
        <div class="portrait-screen"><iframe class="vehicle-media" title="Vídeo de {title}" src="https://www.youtube-nocookie.com/embed/{video_id}?{params.replace('&','&amp;')}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>
        <div class="video-controls" hidden><button type="button" data-video-play aria-label="Reproduzir vídeo">{icon('play')}</button><button type="button" data-video-sound aria-label="Ativar som">{icon('sound-off')}</button></div>
        </div><a class="media-link" data-video-fallback href="https://www.youtube.com/watch?v={video_id}" target="_blank" rel="noopener noreferrer" hidden>Abrir vídeo em outra aba {icon('external')}</a></section>'''
    elif count > 1:
        video = f'''<section class="media-section" data-photo-tour><h2>Tour em fotos</h2>
        <div class="tour-stage"><img class="vehicle-media" data-tour-photo src="{photos[0]}" alt="{title} no tour em fotos" width="640" height="480" loading="lazy">
        <button class="button outline" data-tour-toggle type="button">Reproduzir tour</button></div>
        <p class="fineprint">Apresentação das fotos do anúncio.</p></section>'''
    else:
        video = ''
    opts = details['options']
    opts_markup = ''
    if opts:
        opts_markup = '<details class="equipment"><summary>Equipamentos do anúncio <span>'+str(len(opts))+'</span></summary><ul>'+''.join(f'<li>{escape(item[:1].upper()+item[1:])}</li>' for item in opts)+'</ul></details>'
    fuel = next((s.split(':',1)[1] for s in details['spec'] if s.startswith('Combustível:')), '')
    version = c['version']
    option_map = {
      'gear': next((o.removeprefix('Câmbio ').capitalize() for o in opts if o.startswith('Câmbio ')), ''),
      'fuel': fuel,
    }
    if not option_map['gear']:
        matched = re.search(r'AUTOM[ÁA]TIC[OA](?: CVT)?|MANUAL|\bCVT\b',version,re.I)
        option_map['gear'] = matched[0].capitalize().replace('Cvt','CVT').replace('cvt','CVT') if matched else ''
    specs = [('calendar','Ano',str(c['year'])), ('gauge','Quilometragem',f"{c['km']:,}".replace(',','.')+' km')]
    for glyph,label in [('gear','Câmbio'),('fuel','Combustível')]:
        if option_map[glyph]:
            specs.append((glyph,label,option_map[glyph]))
    specs.append((None,'Cor',c['color']))
    specs_markup = ''.join(f'<div><dt>{icon(glyph) if glyph else ""}{label}</dt><dd>{escape(value)}</dd></div>' for glyph,label,value in specs)
    featured_options = [
        ('shield', 'Segurança', ('air bag', 'freios abs', 'controle de estabilidade')),
        ('car', 'Conforto', ('ar condicionado', 'bancos em couro', 'piloto automático')),
        ('gauge', 'Tecnologia', ('multimídia', 'bluetooth', 'câmera de ré', 'sensor de estacionamento')),
    ]
    feature_tiles = []
    for glyph, label, keywords in featured_options:
        options = next((item for item in opts if any(key in item.casefold() for key in keywords)), '')
        if options:
            feature_tiles.append(f'<div>{icon(glyph)}<strong>{escape(options[:1].upper()+options[1:])}</strong><span>{label}</span></div>')
    feature_markup = '<section class="feature-section"><h2>Equipamentos em destaque</h2><div class="feature-tiles">'+''.join(feature_tiles)+'</div></section>' if feature_tiles else ''
    about = f'<section class="model-intro"><h2>Sobre o modelo</h2><p>{escape(descriptions[c["model"]])}</p></section>{feature_markup}{opts_markup}'
    return gallery, video, specs_markup, about
