# RC Car Multimarcas

Site estático em HTML, CSS e JavaScript. As páginas ficam em diretórios com um arquivo `index.html` por rota. O site usa caminhos relativos compatíveis com a raiz de um domínio ou com uma subpasta do GitHub Pages.

## Visualização local

Extraia os arquivos e rode o comando abaixo na pasta que contém o arquivo `index.html`.

```sh
python3 -m http.server 3000
```

Acesse http://localhost:3000.

## Publicação e conteúdo

Publique o conteúdo desta pasta na pasta pública de um serviço de hospedagem estática que resolva `index.html` em diretórios. As seis rotas principais são `/`, `/estoque`, `/a-empresa`, `/financiamento`, `/localizacao` e `/contato`. As fichas usam /veiculo/marca-modelo-ano-id/ e preservam os links numéricos anteriores.

A logo vetorizada está em `assets/logo.svg`. A abertura usa uma foto ilustrativa gerada para este projeto. As fotos do catálogo e da loja vieram do site oficial. O catálogo é uma cópia do estoque consultado em 12/12/2026. Ao atualizar o estoque, mantenha os dados em `assets/stock.js`, os cards HTML e as páginas de detalhes correspondentes sincronizados. A lista `featured` registra os veículos em destaque na consulta.

O cálculo de financiamento é ilustrativo, com taxa editável. A solicitação de ficha, o contato, os pedidos de avaliação, aviso e test-drive abrem o WhatsApp. A loja deve confirmar o atendimento. O mapa usa o Google Maps.

As capas do catálogo são recortes das fotografias dos veículos anunciados, sobre fundo branco, sem sombra adicionada. Veículos em preparação usam a imagem de espera da própria loja. As galerias incluem fotos oficiais armazenadas no projeto, em sua ordem original. Os vídeos do YouTube só são carregados ao tocar em Assistir pelo YouTube. O player mantém seus controles nativos. Anúncios sem vídeo e com mais de uma foto têm tour fotográfico e seis ainda estão em preparação com uma única imagem. As imagens editoriais da abertura, do financiamento e do showroom são ilustrativas.

## Referências desta revisão

A Webmotors inspirou os atalhos por carroceria e por modelo. A Kavak serviu como referência para separar preço, ficha técnica e ações de compra, além dos atalhos por faixa de preço.

- https://www.webmotors.com.br/
- https://www.kavak.com/br/seminovos
- https://www.kavak.com/br/venda/jeep-renegade-18_std_auto-suv-2020

Os vídeos verticais ficam abaixo do bloco de compra. Para usar um vídeo nativo sem a interface do YouTube, publique o arquivo original em `assets/videos/<id-do-veiculo>.mp4` e rode o gerador de páginas. Enquanto a fonte for o YouTube, a plataforma pode exibir elementos próprios da reprodução.

## Vitrine de fim de ano

A home contém os dois banners «Tanque cheio. Transferência grátis.» e «2027 de carro novo.», além da apresentação do catálogo. A data final da condição promocional é controlada em `assets/campaigns.js` e corresponde à meia-noite do dia 01/01/2027 em Brasília. O preço e a disponibilidade seguem a ficha de cada veículo. As artes dos banners e dos perfis são ilustrativas. Os comentários são trechos de cinco avaliações do perfil https://share.google/KiMXdDwsyDjyQmvfm consultado em 12/12/2026. A média e o total são uma fotografia dessa data.

Os emblemas das marcas são usados como atalhos de navegação para o estoque. Fonte das imagens dos emblemas: https://www.carlogos.org/.

O carrossel troca a arte a cada cinco segundos e aceita arraste horizontal com mouse, deslize por toque e setas do teclado. Os indicadores permitem escolher um banner e reiniciam a contagem de cinco segundos. A rotação automática respeita a preferência de movimento reduzido.


## Manutenção do site

Rode `python3 _src/build.py` a partir do repositório para gerar páginas e sitemap. O endereço padrão é o GitHub Pages. Para migrar, configure RC_SITE_URL com a URL pública completa antes de gerar e confira sitemap.xml e as rotas antigas no servidor. Envie o sitemap ao Search Console da propriedade verificada. O gerador não consulta o painel da loja.

Ajuste os dados em assets/stock.js, as mídias e _src/details-local.json juntos. Atualize categorias, modelos, preparação e destaques em _src antes de regenerar. Ao retirar um veículo, trate também sua URL amigável anterior. Só identifique uma venda após confirmação da loja.

A fila local window.dataLayer prepara rc_interacao sem nomes ou campos do formulário. Não há envio para plataformas de publicidade ou analytics. Antes de ativar, configure o consentimento, defina os IDs de destino e revise a política de privacidade. O código atual usa embeds de YouTube e Google Maps.

## Aplicativo, avaliações e ficha de crédito

A tela real do aplicativo em assets/app/screen.webp é a face do aparelho 3D. A rotação responde ao toque, ao mouse e às setas. O aparelho e as duas faixas de comentários respeitam a configuração de movimento reduzido.

Ao clicar em Carregar ficha nesta página, o visitante abre o formulário incorporado do domínio www.rccar.com.br. Antes de migrar para esse domínio, solicite uma URL independente para a ficha à IntegraCarros e atualize o formulário e os links. O site não recebe nem armazena os dados dessa ficha.

A fonte Barlow Condensed é distribuída sob a licença em assets/barlow-license.txt.

## Campanhas e celular WebGL

Os banners usam assets/hero.webp e as imagens condicoes.webp e ano-novo.webp de assets/campanhas/.

O celular usa Three.js r160 (licença em assets/three-license.txt), carregado quando a seção se aproxima da tela. A captura do aplicativo é uma textura local. O modelo do iPhone 18 Pro Max, as luzes e o gradiente líquido estão em `assets/phone.mjs`. O giro automático leva oito segundos por volta. Para testar, arraste o celular em várias direções, use as setas e pressione Home para voltar à frente. Com a preferência de movimento reduzido, o giro é manual. Se WebGL estiver indisponível, a versão CSS permite girar o aparelho.

No desktop, mantenha o cursor sobre cada selo de download para conferir o brilho em loop. Depois de alterar os estilos ou o modelo, execute `python _src/build.py` para atualizar as versões dos arquivos no HTML.

## Revisão de dezembro de 2026

A busca inclui câmbio e cor. O gerador consulta os equipamentos do anúncio e, se necessário, a versão para identificar o câmbio. Não deduza câmbio manual pela ausência de informação. Verifique os filtros após cada atualização do estoque.

A página carrega capas e miniaturas à medida que elas se aproximam da tela. Ao testar o estoque, aplique um filtro, abra um anúncio e volte à lista para conferir a ordem e os filtros. Verifique também o acesso pelo teclado, os três banners e o comparador em telas estreitas.

A política de segurança em `_src/build.py` restringe os recursos da página. O hash da abertura é gerado junto com o HTML. Ao trocar o provedor de mapa, vídeo ou crédito, revise a lista de origens permitidas e a política de privacidade. Teste a abertura por clique e mantenha um link externo de alternativa.

Para uma hospedagem que aceite cabeçalhos personalizados, complemente a política via HTTP com `frame-ancestors 'none'` se o site não precisar ser incorporado em outro domínio. Avalie também `X-Content-Type-Options: nosniff` e as permissões dos serviços externos antes de migrar.
