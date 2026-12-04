# Biblioteca dos vídeos longos

Catálogo de tudo que a máquina sabe fazer, e de onde cada peça já foi usada. Serve para que nenhum vídeo repita a combinação do anterior. A rotina de sábado amplia esta biblioteca toda semana (mínimo: 2 tipos de cena, 1 transição, 1 estilo de texto, 3 desenhos, 1 variação de cenário ou paleta) e registra aqui.

Códigos dos vídeos: **P** = piloto (abertura de 1 min), **01** = "The 3 Rules Marcus Aurelius Used to Get Out of Bed".

## Regras fixas de roteiro e tela (Everson, 03/12/2026)

- **Título e thumbnail (obrigatório, desde 04/12):** siga [TITULOS_E_THUMBS.md](TITULOS_E_THUMBS.md). Título impactante desde as primeiras palavras, com 10 candidatos e notas; thumbnail impossível de não clicar, com um rosto real, um elemento de tensão e 1 a 3 palavras que complementam o título. Faça 3 variações e teste no tamanho do celular com `tools/thumb_check.py`.
- **Variedade (obrigatório, desde 04/12):** antes de escrever cada roteiro, confira e cumpra [VARIEDADE.md](VARIEDADE.md), que tem as regras anti-repetição para os últimos 7 vídeos, o catálogo de formatos e o registro. Depois de agendar, acrescente a linha do vídeo no registro. Com vídeo todo dia, é isso que protege a monetização.
- **Formato:** manter o formato do vídeo #1 (roteiro, tema, desenhos de traço, ~10 min). Ele revisou o vídeo inteiro e aprovou. A biblioteca continua crescendo dentro desse formato para não repetir.
- **CTA de inscrição logo depois da promessa:** o pedido entra logo depois da introdução, quando ela promete as regras e diz que a última é a mais importante. A curiosidade está no auge e ninguém sai num pedido curto. No #1: "If you lose that war most mornings, subscribe. Every week, one Stoic practice to win it." (~7 s), com o loop aberto na tela (a carta III trancada) e um botão de inscrição desenhado no traço da marca, que "aperta" na palavra *subscribe*. No fim fica só o pedido de envio e a chamada para o próximo vídeo.
- **Citações:** a referência (autor, obra, tradução) aparece junto com a primeira palavra da citação e fica até a cena sair, para dar tempo de ler (`lib.quote_shot` já faz isso).

## Regra de imersão (EM PAUSA desde 03/12/2026: o Everson pediu para manter o formato do #1 por enquanto)

Num vídeo longo, narração com texto cansa e imagem retém. Quando ele reativar:

- Quase sempre uma imagem ou ilustração em cena, com um elemento visual novo a cada 4 a 6 segundos. O texto na tela fica só com a frase-chave.
- Pessoa citada → a estátua, o busto ou a moeda dela (Marco Aurélio, Sêneca, Epicteto). Roma → ruínas, relevos, legiões, mapas, colunas, pergaminhos. Virada de página para revelar esses elementos.
- Fotos reais de acervos abertos (Met Museum e Art Institute of Chicago, CC0; Wikimedia Commons livre), baixadas por workflow para `longform/assets/<id>/` com JSON de licença. Os créditos vão na descrição.
- Tratamento da marca: duotom dourado ou sépia, gravura em traços desenhada pela caneta, Ken Burns lento, paralaxe e máscaras. Imagem gerada por IA não entra como visual principal.

## Como um vídeo é feito

1. `videos/vNN/script.json`: o roteiro, uma linha por frase (`id`, `text`, `pause_after`, e `say` quando a fala difere da tela).
2. `requests/vNN.json` dispara a narração no GitHub (`narracao.yml`), em trechos paralelos. `tools/join_narr.py` junta os trechos.
3. `videos/vNN/scenes.py`: a lista de cenas, montada com `render/lib.py` (Shot e tipos prontos) e `render/art.py` (desenhos).
4. `render/render.py --video vNN --narr DIR --out --work DIR [--part i/n]`, depois `--concat`, `sound.py` e mux com loudnorm -14 LUFS.

## Temas e cenários

| Item | Onde fica | Usado em |
|---|---|---|
| Escuro quente (ganchos, citações, viradas) | `lf.THEMES["dark"]` | P, 01 |
| Pergaminho (explicações) | `lf.THEMES["light"]` | P, 01 |
| Raios de luz vindos de cima | `lib.rays` | P, 01 |
| Brilho pulsante de lâmpada ou chama | `Shot.glow_spot` | 01 |
| Ferro: noite cor de ardósia com dourado de forja | `lf.THEMES["iron"]` | 02 |

## Tipos de cena (render/lib.py)

| Tipo | O que faz | Usado em |
|---|---|---|
| `quote_shot` | citação datilografada no ritmo da fala, aspas grandes, raios, crédito | P, 01 (R2, R5, Q3, F2) |
| `rule_card` | carta dada virada, desvira no tempo da fala, título embaixo, cadeado opcional | 01 (R1, Q1, F1) |
| Pilha de texto cinético | `Shot.text` com saída suave, uma frase por vez | P, 01 |
| Fichas e balões | `Shot.chip` (com risco), `Shot.bubble` | P, 01 |
| Slam | palavra grande com tremor, flash e faíscas | P, 01 |
| Contagem de palavras | palavras acendendo com números 1–5 | 01 (I5) |
| Ordem x motivo | pílula que racha x cartão que brilha | 01 (R3) |
| Cartão escrito à mão | frase em Fell itálico preenchida por exemplos que se trocam | 01 (R7) |
| Mesa de negociação | fichas deslizando para o lado da voz | 01 (Q4) |
| Cadeira do juiz subindo | estrado que cresce com a câmera subindo | 01 (Q5) |
| Medidor com limite | barra que passa da linha | 01 (Q6) |
| Desculpa → pergunta | 3 cartas que viram mostrando a pergunta | 01 (Q7) |
| Frase desfocada | gancho: a linha aparece fora de foco e só fica nítida depois | 01 (Q9 → F4) |
| Jarras com limite | líquido que transborda x que para antes | 01 (F3) |
| Chama que se apaga | cresce e vira brasa | 01 (F6) |
| Torno girando | pontos de rotação e faíscas na ferramenta | 01 (F7) |
| Nascer do sol | sol subindo atrás do horizonte | 01 (F8) |
| Recapitulação em cartas | 3 cartas acendendo uma a uma | 01 (Z1) |
| Tela final | assinatura à esquerda, direita livre para os elementos do YouTube | 01 (Z4) |
| `chapter_card` | abertura de capítulo: rótulo espaçado, título em 'forja' e corrente forjada elo a elo (o último brilha) | 02 (A1, B1, C1) |
| Corrente que estica, treme e parte | `chain()` no scenes.py do 02 (elos caem com gravidade, os de cima somem) | 02 (H1, H3, P1, Z1) |
| Três correntes penduradas | promessa e recapitulação: rótulo em cada uma, partem juntas | 02 (P1, Z1) |
| CTA de corrente | pílula de inscrição desenhada; um elo ao lado se abre na palavra | 02 (P1) |
| Contador de rounds | número subindo de 1 a 30 durante a fala | 02 (B4) |
| Folha em duas colunas | o que é meu x o que nunca foi; a coluna da direita some | 02 (A9) |
| Viagem no mapa | navio seguindo a rota tracejada entre duas costas | 02 (C5) |
| Cadeado que encolhe | o medo diminuindo até não dirigir | 02 (C12) |

## Estilos de texto (lf.kinetic / lf.typewriter)

| Estilo | Usado em |
|---|---|
| pop (salto de escala) | P, 01 |
| rise (sobe de uma máscara) | P, 01 |
| blur (foco puxado) | P, 01 |
| typewriter (citações) | P, 01 |
| letra da voz (Fell reto, cor apagada, inclinada) | 01 (I4, Q6) |
| sublinhado à mão nas palavras douradas | P |
| forge (a palavra cai incandescente e esfria, com assentamento de martelo) | 02 |

## Transições (render/render.py → composite)

| Transição | Melhor uso | Usado em |
|---|---|---|
| flash_reveal | escuro → claro com estouro de luz | P, 01 |
| zoom_through | mesmo tema, avanço | P, 01 |
| iris (centrada num objeto) | troca de tema focando o próximo assunto | P, 01 |
| light_sweep | escuro → claro | P, 01 |
| split | abertura ao meio | P, 01 |
| blur_dissolve | mudança calma | P, 01 |
| ink_spread (da ponta da pena) | claro → escuro a partir de um ponto | P, 01 |
| iris_lock | fecha num ponto e abre no mesmo ponto | P |
| bars (grades de ferro descem, travam e sobem revelando a cena seguinte; só movimento vertical) | abertura de capítulo | 02 |

Regra fixa: nenhuma transição desliza para o lado.

## Desenhos (render/art.py)

| Desenho | Usado em |
|---|---|
| cama com homem, criado-mudo e despertador (partes que se movem) | P, 01 |
| coroa de louros na cabeça · coroa de louros grande | P, 01 |
| balança · coluna jônica · livro aberto · escrita à mão | P, 01 |
| travesseiro com rosto (sorriso ↔ máscara) | 01 |
| tenda romana com lamparina | 01 |
| mapa do Danúbio com limes e fortes | 01 |
| ponto de interrogação | 01 |
| planta · pássaro em voo · formiga · teia · aranha · favo · abelha | 01 |
| mesa com duas cadeiras · cadeira do juiz em estrado | 01 |
| jarra · torno com vaso · chama · árvore crescendo | 01 |
| nascer do sol · avião de papel · sino · lua e sol · ornamento de 4 pontas | 01 |
| elos de corrente (um Drawing por elo) · grilhão com argola | 02 |
| navio romano · ondas · mapa Itália–Épiro com rota | 02 |
| pergaminho enrolado · folha em duas colunas · celular · ampulheta | 02 |

## Efeitos sonoros (render/sound.py)

boom, whoosh, pop, thud, shimmer, ticks, alarm, paper, scribble, swell, lock, spark, flash, riser, page, ink, flip, chain (corrente chacoalhando, 02), clang (barra de ferro caindo, 02). Trilha: drone grave no escuro, pad aberto no pergaminho e, desde o 02, um leito frio em lá menor com batida dupla de coração no tema ferro; cruzam na troca de tema.

## Ideias para as próximas semanas

- Pipeline de imagens (prioridade do sábado 05/12): workflow de download com licenças, catálogo de assets, tratamentos duotom, gravura, Ken Burns e paralaxe, e a transição de virar página.
- Cenários com profundidade (camadas em paralaxe), mapas que se desenham com a câmera viajando, personagens com gesto depois de desenhados (pedido do Everson para o estilo de caneta de luz).
- Nova paleta para um capítulo especial (ex.: azul-noite e prata para cenas de madrugada).
- Transições novas: virar página, recorte em forma de objeto, rasgo de papel.
