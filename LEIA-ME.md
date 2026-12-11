# RC Car Multimarcas

Site estático em HTML, CSS e JavaScript. As páginas ficam em diretórios com um arquivo `index.html` por rota. O site usa caminhos relativos compatíveis com a raiz de um domínio ou com uma subpasta do GitHub Pages.

## Visualização local

Extraia os arquivos e rode o comando abaixo na pasta que contém o arquivo `index.html`.

```sh
python3 -m http.server 3000
```

Acesse http://localhost:3000.

## Publicação e conteúdo

Publique o conteúdo desta pasta na pasta pública de um serviço de hospedagem estática que resolva `index.html` em diretórios. As seis rotas principais são `/`, `/estoque`, `/a-empresa`, `/financiamento`, `/localizacao` e `/contato`. As fichas dos veículos ficam em `/veiculo/<id>/`.

A logo vetorizada está em `assets/logo.svg`. A abertura usa uma foto ilustrativa gerada para este projeto. As fotos do catálogo e da loja vieram do site oficial. O catálogo é uma cópia do estoque consultado em 11/12/2026. Ao atualizar o estoque, mantenha os dados em `assets/stock.js`, os cards HTML e as páginas de detalhes correspondentes sincronizados. A lista `featured` registra os veículos em destaque na consulta.

O cálculo de financiamento é ilustrativo, com taxa editável. A análise de crédito usa a ficha oficial no domínio da RC Car. A página de contato prepara uma mensagem para revisão no WhatsApp e também dá acesso ao formulário oficial. O mapa usa o Google Maps.

As capas do catálogo são recortes das fotografias dos veículos anunciados, sobre fundo branco, sem sombra adicionada. Veículos em preparação usam a imagem de espera da própria loja. As galerias incluem 492 fotos oficiais armazenadas no projeto, em sua ordem original. Os 41 players do YouTube requerem conexão e estão configurados para iniciar sem som. Sete anúncios sem vídeo têm tour fotográfico e seis ainda estão em preparação com uma única imagem. As imagens editoriais da abertura, do financiamento e do showroom são ilustrativas.

## Referências desta revisão

A Webmotors inspirou os atalhos por carroceria e por modelo. A Kavak serviu como referência para separar preço, ficha técnica e ações de compra, além dos atalhos por faixa de preço.

- https://www.webmotors.com.br/
- https://www.kavak.com/br/seminovos
- https://www.kavak.com/br/venda/jeep-renegade-18_std_auto-suv-2020

Os vídeos verticais ficam abaixo do bloco de compra. Para usar um vídeo nativo sem a interface do YouTube, publique o arquivo original em `assets/videos/<id-do-veiculo>.mp4` e atualize o bloco do iframe na ficha para usar um elemento `<video autoplay muted playsinline controls>` com esse arquivo. Enquanto a fonte for o YouTube, a plataforma pode exibir elementos próprios da reprodução.

## Vitrine de fim de ano

A home contém os dois banners «Tanque cheio. Transferência grátis.» e «2027 de carro novo.», além da apresentação do catálogo. A data final da condição promocional é controlada em `assets/campaigns.js` e corresponde à meia-noite do dia 01/01/2027 em Brasília. O preço e a disponibilidade seguem a ficha de cada veículo. As artes dos banners e dos perfis são ilustrativas. Os depoimentos nesta prévia são exemplos fictícios e estão identificados na própria página.

Os emblemas das marcas são usados como atalhos de navegação para o estoque. Fonte das imagens dos emblemas: https://www.carlogos.org/.

O carrossel troca a arte a cada cinco segundos e aceita arraste horizontal com mouse, deslize por toque e setas do teclado. Os indicadores são apenas visuais. A rotação automática respeita a preferência de movimento reduzido. Os seis retratos em `assets/depoimentos` foram gerados para os depoimentos ilustrativos e representam pessoas fictícias.

## Aplicativo

A seção do aplicativo usa uma captura da tela oficial dentro de um mockup criado para este projeto. A imagem final está em `assets/app/rc-car-app.webp`. Os botões levam à App Store e ao Google Play. A referência para a revelação ao rolar e a faixa de luz foi https://rccar-seminovos.davi-ayressouza.chatgpt.site/. A captura e os links das lojas vieram de https://app.rccar.com.br/.
