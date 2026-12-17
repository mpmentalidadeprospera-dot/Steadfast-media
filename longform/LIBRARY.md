# Biblioteca dos vídeos longos

> **Histórico (até 16/12/2026).** Os filmes novos usam `vox/kit.py` e `vox/film.py` ([FORMATO.md](FORMATO.md), [vox/README.md](vox/README.md)).

Catálogo de tudo que a máquina sabe fazer, e de onde cada peça já foi usada. Serve para que nenhum vídeo repita a combinação do anterior. A rotina de sábado amplia esta biblioteca toda semana (mínimo: 2 tipos de cena, 1 transição, 1 estilo de texto, 3 desenhos, 1 variação de cenário ou paleta) e registra aqui.

Códigos dos vídeos: **lab** = teste da biblioteca em `videos/lab_1212` (12/12, ainda sem uso em vídeo). **06** = "The Best Revenge Marcus Aurelius Ever Wrote Down" (11/12). **05** = "The Stoic Myth That Turns Men Cold" (09/12). **P** = piloto (abertura de 1 min), **01** = "The 3 Rules Marcus Aurelius Used to Get Out of Bed", **02** = "Epictetus Was a Slave. He Was Freer Than You.", **03** = "You're Not Kind. You're Afraid." (06/12), **04** = "Seneca's Warning to Every Man Who Likes Being Alone" (07/12; itens marcados *04* entraram em 06/12).

## Regras fixas de roteiro e tela (Everson, 03/12/2026; formato v2 desde 06/12/2026)

> **Desde 06/12/2026 valeu o formato v2: [historico/FORMATO_v2.md](historico/FORMATO_v2.md).** Ele substitui a regra "Formato: manter o formato do #1" abaixo e reativa a regra de imersão. As outras regras desta seção continuam valendo.

- **Título e thumbnail (obrigatório, desde 04/12):** siga [TITULOS_E_THUMBS.md](TITULOS_E_THUMBS.md). Título impactante desde as primeiras palavras, com 10 candidatos e notas; thumbnail impossível de não clicar, com um rosto real, um elemento de tensão e 1 a 3 palavras que complementam o título. Faça 3 variações e teste no tamanho do celular com `tools/thumb_check.py`.
- **Variedade (obrigatório, desde 04/12):** antes de escrever cada roteiro, confira e cumpra [VARIEDADE.md](VARIEDADE.md), que tem as regras anti-repetição para os últimos 7 vídeos, o catálogo de formatos e o registro. Depois de agendar, acrescente a linha do vídeo no registro. Com vídeo todo dia, é isso que protege a monetização.
- ~~**Formato:** manter o formato do vídeo #1 (roteiro, tema, desenhos de traço, ~10 min).~~ Substituída em 06/12/2026 pelo formato v2 ([FORMATO.md](FORMATO.md)): imagem protagonista, texto só palavra-chave e citação, voz mais lenta e grave, promessa paga até 1:30, som de cinema, abertura e despedida fixas, 3 longos por semana.
- **CTA de inscrição logo depois da promessa:** o pedido entra logo depois da introdução, quando ela promete as regras e diz que a última é a mais importante. A curiosidade está no auge e ninguém sai num pedido curto. No #1: "If you lose that war most mornings, subscribe. Every week, one Stoic practice to win it." (~7 s), com o loop aberto na tela (a carta III trancada) e um botão de inscrição desenhado no traço da marca, que "aperta" na palavra *subscribe*. No fim fica só o pedido de envio e a chamada para o próximo vídeo.
- **Citações:** a referência (autor, obra, tradução) aparece junto com a primeira palavra da citação e fica até a cena sair, para dar tempo de ler (`lib.quote_shot` já faz isso).

## Regra de imersão (REATIVADA em 06/12/2026, parte do formato v2: [historico/FORMATO_v2.md](historico/FORMATO_v2.md))

Num vídeo longo, narração com texto cansa e imagem retém:

- Quase sempre uma imagem ou ilustração em cena, com um elemento visual novo a cada 4 a 6 segundos. O texto na tela fica só com a frase-chave.
- Pessoa citada → a estátua, o busto ou a moeda dela (Marco Aurélio, Sêneca, Epicteto). Roma → ruínas, relevos, legiões, mapas, colunas, pergaminhos. Virada de página para revelar esses elementos.
- Fotos reais de acervos abertos (Met Museum e Art Institute of Chicago, CC0; Wikimedia Commons livre), baixadas por workflow para `longform/assets/<id>/` com JSON de licença. Os créditos vão na descrição.
- Tratamento da marca: duotom dourado ou sépia, gravura em traços desenhada pela caneta, Ken Burns lento, paralaxe e máscaras. Imagem gerada por IA não entra como visual principal.

## Como um vídeo é feito

0. **Retenção (desde 05/12/2026):** siga a adaptação para longos no fim de [../shorts/REGRAS_RETENCAO.md](../shorts/REGRAS_RETENCAO.md): a primeira frase já é o gancho, algo muda na tela nos primeiros 0,2 s, algo novo a cada 4–6 s, laços abertos e um final que puxa o próximo vídeo.

1. `videos/vNN/script.json`: o roteiro, uma linha por frase (`id`, `text`, `pause_after`, e `say` quando a fala difere da tela).
2. `requests/vNN.json` dispara a narração no GitHub (`narracao.yml`), em trechos paralelos. `tools/join_narr.py` junta os trechos.
3. `videos/vNN/shots.json`: a **lista de cenas** (seção abaixo), convertida em cenas por `render/lib.py` (`build_shotlist`). Desde o #3 é o padrão: nada de `scenes.py` escrito à mão (o #1 e o #2 ficaram assim). Código que nenhum tipo cobre vai num `videos/vNN/extra.py` curto, chamado por `"py"`.
4. `render/render.py --video vNN --narr DIR --check` mostra os avisos de retenção da lista (tela parada, cena longa, leitura, transição repetida, tema escuro demais). Corrija antes de renderizar.
4b. `tools/overlap_check.py --video vNN --narr DIR [--art]` (desde 05/12/2026) percorre o vídeo inteiro a cada 0,25 s em ~1 min e lista **texto sobre texto** (linha que cobre outra, chip em cima de frase, troca de texto no mesmo lugar sem esperar a anterior sumir) e, com `--art`, texto sobre desenho. Toda colisão de texto é bug: corrija antes de renderizar. No #3 ela achou 7 que os stills não mostraram. Lembrete: quando a próxima frase entra no mesmo lugar, a anterior precisa de `out=` uns 0,6 s antes (a primeira palavra pode chegar antes do início da linha).
5. `render/render.py --video vNN --narr DIR --out --work DIR [--part i/n]`, depois `--concat`, `sound.py` e mux com loudnorm -14 LUFS.

## Lista de cenas (`videos/vNN/shots.json`) — desde 05/12/2026

Um arquivo curto por vídeo: cada cena diz o tema, a câmera, o tipo, as linhas do roteiro, os desenhos, os cues e a transição para a próxima. `lib.build_shotlist` transforma isso nas cenas que o `render.py` desenha. O #3 inteiro (39 cenas, ~9 min) tem 345 linhas; o `scenes.py` do #1 tinha 933. Teste de fidelidade: as cenas I1–I3 do #1 reescritas como lista (`videos/v01/shots_I1-I3.json`) dão os mesmos quadros, pixel a pixel (diferença 0,000 em 7 stills).

Formate sempre com `python3 longform/tools/shots_fmt.py videos/vNN/shots.json` (uma cena por bloco, um item por linha).

```json
{"id": "I1", "theme": "light", "cam": "drift:-18", "from": "c1_01", "to": "iris 0.8 620,600",
 "art": [{"draw": "pillow_face", "args": [620, 600, 1.15], "part": "body", "at": "+0.1", "dur": 1.4, "move": "breathe", "anchor": [620, 600]}],
 "text": ["c1_01 y=175 mid blur out=c1_04-0.2", "c1_03 x=1420 y=640 big rise gold=reasonable. out=c1_04-0.2"],
 "bubble": [{"s": "never.", "at": "c1_04:never.", "x": 1080, "y": 330, "strike": "c1_04:never.+0.45"}],
 "cues": [["c1_03:reasonable.", "pop", 0.8]]}
```

- **Início e fim:** `from` = a linha em que a cena começa (a cena abre 0,35 s antes dela); o fim é o início da cena seguinte. A primeira cena usa `"start": 0`; a última vai até o fim da narração + `end_pad` (12 s de tela final).
- **Tempo** em qualquer campo: `"c1_04"` (início da linha), `"c1_04>"` (fim da linha), `"c1_04:never."` (palavra), `"c1_04:the#2"` (2ª ocorrência), `"+0.4"` (depois do início da cena), `"end-0.5"`, sempre com `+x`/`-x` opcional. Palavra que não existe na linha dá erro na hora, não um quadro errado.
- **`to`** (obrigatório, menos na última): `"tipo duração x,y"`. O som da transição entra sozinho.
- **`cam`**: `push:0.05`, `pull:0.04`, `drift:-18`, `rise:40`.
- **`type`** + `args` usa um tipo pronto: `quote` (`lines`, `cite`, `gold`, `intro`, `y`, `size`), `rule_card`, `chapter`, `mask`, `strings`, `tally`, `subscribe`, `endcard`. Sem `type`, a cena é só camadas.
- **Novidades de 12/12:** camada `flap` (texto de abas) e tipos `clock` e `ledger`; transição `calendar`. Exemplo de uso de tudo em `videos/lab_1212/shots.json` (teste, não é vídeo; stills conferidos).
- **Camadas:** `text` (atalho `"LINHA y=175 mid blur out=… gold=a|b only=0:8 x=… max_w=…"`), `typed`, `label`, `slam`, `chip`, `bubble`, `art` (`draw` = função do `art.py`, `args`, `kw`, `part`/`parts`, `at`, `dur` ou `to`, `stagger`, `each` para listas, `width`, `pen`, `glow`, `color`, `move` = breathe | float | sway | pulse | drift, `anchor`), `glow`, `fx`, `cues`, `punch`, `py`.
- **Sons automáticos:** slam = boom + tranco de câmera; chip e balão = pop; desenho com caneta ≥ 0,8 s = scribble; `"quiet": true` desliga.
- **Avisos (`--check`):** mais de 6 s sem nada novo na tela, cena com mais de 24 s (`"long_ok": true` quando a cena se move o tempo todo), texto que sai antes do tempo de leitura (0,5 s + 0,27 s por palavra), a mesma transição duas vezes seguidas, 6 cenas seguidas no mesmo tema, 90 s sem cena clara.

## Temas e cenários

| Item | Onde fica | Usado em |
|---|---|---|
| Escuro quente (ganchos, citações, viradas) | `lf.THEMES["dark"]` | P, 01 |
| Pergaminho (explicações) | `lf.THEMES["light"]` | P, 01 |
| Raios de luz vindos de cima | `lib.rays` | P, 01 |
| Brilho pulsante de lâmpada ou chama | `Shot.glow_spot` | 01 |
| Ferro: noite cor de ardósia com dourado de forja | `lf.THEMES["iron"]` | 02 |
| Palco: veludo cor de vinho, luz de ribalta subindo do chão e um cone de holofote que balança devagar | `lf.THEMES["stage"]` + `Backdrop._stage_light` | 03 |
| Lamparina: âmbar de meio-tom com uma poça de luz quente que respira como chama (as cenas "claras" de um vídeo escuro, sem o clarão do pergaminho) | `lf.THEMES["lamp"]` + `Backdrop._lamp_light` | 04b |
| Noite azul e prata: céu azul-marinho, halo frio de lua no alto à direita, estrelas que piscam e névoa baixa que corre devagar; desenhos em prata, palavra da virada em dourado de lamparina | `lf.THEMES["night"]` + `Backdrop._night_sky` | 04 |
| Mármore frio: pedra cinza-azulada com luz fria de claraboia, veios que derivam devagar e pó de pedra caindo; as imagens viram mármore branco (é o fundo "claro" do vídeo) | `lf.THEMES["marble"]` + `Backdrop._marble` | 05 |
| Lareira: brasa rosada que respira embaixo e fagulhas subindo; as imagens ficam em rosa quente (lágrimas, amigos, pais) | `lf.THEMES["hearth"]` + `Backdrop._hearth` | 05 |
| Colagem de papel (a referência do Everson, 07/12): papel creme envelhecido com aquarela, sol mostarda que respira, morros de papel rasgado que derivam; recortes de esculturas (rembg) e impressões rasgadas de gravuras e pinturas entram com mola e balançam como bonecos de papel; carimbos coral de 1 a 3 palavras, tiras datilografadas com fita, colchetes coral com etiqueta mono (que se redigita), círculo de marcador, folhas caindo, legenda em blocos de até 3 palavras | `lf.THEMES["paper"]` + `render/collage.py` (camadas `collage`, `cut`, `stamp`, `strip`, `anno`, `marker`, `leaves`; `"captions": true`). Recortes: `tools/cutouts.py cut ID` (escultura) ou `torn ID` (pintura e gravura) | 05 (refeito, v05b) |
| Cartões escuros da marca no meio da colagem: citações, assinatura e tela final em `charcoal`; pedido de inscrição em `lamp`. Quebram a sequência de papel a cada 5 ou 6 cenas e deixam a citação legível em dourado | `lf.THEMES["charcoal"]`, `lf.THEMES["lamp"]` | 05 (v05b) |
| Arena (colagem, 10/12): três paletas novas de papel para o roteiro de cor de um duelo: `sand` (a luta de dia: papel de areia, manchas de siena e ocre, sol branco, arquibancadas de barro), `rust` (o rancor: noite cor de sangue seco, sol vermelho apagado) e `verdigris` (a resposta: bronze esverdeado pelo tempo); estátuas em `bronze` (bronze fundido no sol duro) e `patina` (verde de pátina com borda quente) | `collage.MOODS["sand" / "rust" / "verdigris"]`, `collage.DRAMA["bronze" / "patina"]`, cores de carimbo `bronze` e `sand` | 06 |
| Meia-noite (colagem, 12/12): papel índigo iluminado por um abajur âmbar (o "sol" vira a poça de luz da lâmpada), manchas violeta e uma de âmbar, dobras escuras de cobertor no lugar dos morros; para a mente das 2 da manhã (overthinking). É paleta escura: texto e desenho em claro | `collage.MOODS["midnight"]` | lab |
| Maré (colagem, 12/12): papel verde-acinzentado de mar, manchas cor de sal, sol pálido e baixo, ondas cor de ardósia; para o exílio de Sêneca na Córsega e qualquer cena de mar e distância | `collage.MOODS["tide"]` | lab |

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
| `mask_reveal` (`"type": "mask"`) | máscara de teatro sorridente, sólida, sobre um rosto; na palavra ela cai girando e o rosto verdadeiro aparece | 03 (M4, Z2) |
| `strings_shot` (`"type": "strings"`) | homem pendurado em cordas de marionete, balançando com a cruzeta; cada corda estala na sua palavra (faíscas) e, sem a última, ele fica de pé sozinho e acende | 03 (A4) |
| `tally_shot` (`"type": "tally"`) | contagem que se vê: risquinhos em grupos de 5 batidos no ritmo, com o número subindo em cima | 03 (H1, B2) |
| `subscribe_shot` (`"type": "subscribe"`) | o pedido de inscrição logo depois da promessa: loop trancado no alto, sino desenhado e botão que aperta na palavra *subscribe* | 03 (K1) |
| `signature_shot` (`"type": "signature"`) | **abertura fixa de todo longo (v2):** estrela de 4 pontas desenhada pela luz, THE STEADFAST, nome da série, som `signature` | 04b |
| Camada `img` | pintura, gravura ou escultura real (CC0/domínio público) em duotom do tema, Ken Burns (`from` → `kb`: x, y, escala), `mask` radial, `flip`, `tone`; fica por baixo de tudo da cena | 04b |
| Camada `fig` | figura que se mexe: `walker` (homem andando de perfil, `from` → `dest` entre `at` e `to`, `steps` por segundo; `stride: 0` = parado) e `philosopher` (manto e cajado; `gesture` = [início, duração, fim] levanta a mão, `nod` acena); silhueta preenchida com o fundo e contorno único | 04b |
| `endcard_shot` (`"type": "endcard"`) | última frase grande, depois a assinatura à esquerda e a direita livre para a tela final do YouTube | 03 (Z5) |
| Camada `carve` | palavra cortada na pedra: letra por letra sob a ponta do cinzel, sombra funda, aresta clara, faísca e lascas caindo; som `chisel` a cada 2 letras | 05 |
| Camada `crack` | rachaduras que se ramificam a partir de um ponto sobre a imagem, com luz dourada vazando (`gold: false` = fissura fria); som `crack` | 05 |
| Camada `tear` | uma lágrima dourada se forma e escorre deixando um rastro de luz (motivo da thumbnail do #5) | 05 |
| `img` com `"invert": true` | gravura ou desenho em papel branco: o traço escuro vira traço claro no fundo do tema (sem o retângulo de papel claro). Não use em retrato com sombreado (vira negativo) | 05 |
| `clock_shot` (`"type": "clock"`, 12/12) | relógio de abas (split-flap) de cabeceira que corre a noite: `args` = `from` "1:12", `to` "2:40", `run` [início, fim] (tempos do roteiro), `count` + `count_label` ("REPLAYS 40" sobe junto), `label`, `ampm`, `size`, `x`, `y`; os dois pontos piscam, cada minuto vira a aba; texto claro sozinho em paleta escura; som `ticks` | lab |
| `ledger_shot` (`"type": "ledger"`, 12/12) | ficha pautada com duas colunas (`heads`, padrão "WHAT I KNOW" / "WHAT I ADDED"); cada item `{"s", "col", "at"}` é escrito à mão em Fell itálico com um visto; `strike` `{"col", "at"}` risca a coluna inteira com marcador coral. Separar o que se sabe do que se imaginou, meu × não meu, necessário × supérfluo; sons `ink` e `scribble` | lab |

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
| spot (cada palavra é acesa por um pequeno holofote: abre uma poça de luz sobre ela, que se apaga e deixa a palavra) | 03 |
| frost (cada palavra se condensa do ar frio: chega larga, pálida e desfocada, aperta, esquenta até a cor e deixa um brilho de estrela) | 04 |
| flap (camada `"flap"`, 12/12): letreiro de estação, uma aba escura por letra que embaralha 6 letras e para na certa, da esquerda para a direita (`s`, `at`, `out`, `x`, `y`, `size`, `color`, `per` = intervalo entre letras, `spins`); para contagens, horas e veredictos de 1 a 3 palavras ("2:40 AM", "NOT YET", "19 DAYS"); som `ticks` a cada 2 letras | lab |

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
| bars (grades de ferro descem, travam e sobem revelando a cena seguinte; só movimento vertical) | abertura de capítulo; no 06, o portão da arena antes de cada round | 02, 06 |
| curtain (cortina de veludo cai do alto com franja dourada, quica no chão e sobe na cena seguinte; só vertical) | abertura de capítulo no mundo palco | 03 |
| window (a cena escurece, uma janela acesa abre em `pos` com a cena seguinte nos vidros e a câmera entra pelo vidro de cima à direita até ele encher a tela; zoom, nunca deslize) | entrar num lugar ou num capítulo (quarto, pergunta nova) | 04 |
| meteor (uma chuva de riscos de luz prateada cai pela tela e, atrás da frente dela, a cena seguinte já está lá; só vertical) | troca de tema no mundo noite | 04 |
| crack (o quadro racha como pedra golpeada a partir de `pos`, a luz quente vaza pelas fissuras e os cacos caem para baixo com gravidade, revelando a cena seguinte; só vertical) | abertura de capítulo no mundo mármore, virada forte | 05 |
| sandfall (areia cai pela tela como numa ampulheta que esvazia; acima da frente irregular a cena seguinte já está lá, com faixa de poeira e grãos riscando; só vertical) | troca de parte no mundo arena | 06 |
| calendar (12/12): a cena que sai é a folha de um calendário de parede: levanta presa na espiral do alto e vira para cima, em direção à câmera (perspectiva: a borda de baixo alarga ao chegar perto), escurecendo e projetando sombra na cena seguinte; só vertical; som `flip` | tempo passando: uma noite, um ano acabando, os dias de um exílio | lab |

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
| homem de pé (`man_standing`, 7,5 cabeças, contorno limpo, com pontos de mão, cabeça e joelho para cordas e gestos) | 03 |
| máscara de teatro clássica (`theatre_mask`, sorri ou chora, com fitas; contorno para preencher) | 03 |
| rosto de frente (`face_profile_front`, cansado ou firme) · cruzeta de marionete (`marionette_control`) | 03 |
| proscênio (`stage_frame`: arco, sanefa com borlas, cortinas com dobras, chão e ribalta) · risquinhos de contagem (`tally`) | 03 |
| videira com treliça, folhas recortadas, gavinhas e cacho (`vine`, um desenho por uva) | 03 |
| lua crescente com crateras (`crescent_moon`) · cidade murada com portão em arco, torres, templo e estrada em perspectiva (`city_gate`) | 04 |
| filósofo velho de manto, barba e cajado (`cloaked_philosopher`) · janela com cruz e peitoril (`lit_window`) | 04 |
| prédio com janelas, as duas do meio acendem sozinhas (`apartment_block`) · porta com mesa e chaves (`door_and_keys`) | 04 |
| ondas de som dos dois lados de um ponto (`sound_waves`, a solidão como amplificador) · folha com canto dobrado e 3 blocos numerados (`paper_sheet`) | 04 |
| mesa de escrever romana à noite (`writing_desk`): mesa de pernas torneadas, lamparina com chama (parte separada, para brilhar), tinteiro com cálamo, carta pela metade, tabuinha de cera e banco; os objetos da mesa em 1,7x para ler de relance; âncora `flame_c` para o `glow`. O motivo da série Steadfast Letters | lab |
| ilha rochosa com torre de vigia (`island_watchtower`): falésia com estratos e fendas, trilha talhada, torre com seteira e ameias, gaivotas e ondulação longa; partes `rock`, `path`, `tower`, `sea`, `gulls`, âncora `window` (o exílio de Sêneca) | lab |
| calendário de parede (`wall_calendar`): espiral, cordão no prego, cabeçalho, grade de 7 colunas, `crossed` dias riscados com X (lista: um desenho por dia, use `each`) e `circle` = o dia circulado à mão; âncoras `cells` e `heading` para números e o mês | lab |

## Efeitos sonoros (render/sound.py)

boom, whoosh, pop, thud, shimmer, ticks, alarm, paper, scribble, swell, lock, spark, flash, riser, page, ink, flip, chain (corrente chacoalhando, 02), clang (barra de ferro caindo, 02), curtain (veludo caindo e baque, 03), snap (corda cortada, 03), wind (rajada de ar noturno com rangido de madeira, 04, som da transição window), starfall (tons de vidro caindo, 04, som da transição meteor), crack (estalo seco de pedra, baque grave e cascalho caindo, 05, som da transição crack e da camada crack), chisel (golpe de cinzel: tique metálico com batida de pedra, 05, camada carve), ringbell (sino de ringue, duas batidas, no começo de cada round, 06), sand (areia caindo, som da transição sandfall, 06). **Trilha `"score": "arena"` (06):** percussão seca de tambor de moldura a 72 bpm (doum no 1 e no 3, tek entre eles, entrando aos poucos no primeiro minuto), cordas graves em ré frígio (Dm, Eb, Dm, C, 2 compassos cada) e uma lira respondendo a cada 4 compassos. **Trilha `"score": "thaw"` (05):** ré menor, i–iv–VI–V, em duas camadas que a mixagem cruza: fria (cordas agudas e finas com trêmulo, cenas de mármore) e quente (cordas graves cheias e piano, cenas de lareira e, aos poucos, o fim inteiro). **Formato v2 (04b):** `"sfx": "cinema"` (sem pop automático nem rabisco; transições a 0,35), `"bed": "score"` (uma trilha só, cordas em mi menor i–VI–III–VII com piano esparso, automatizada por `"music"`: `drop` = silêncio antes da frase principal, `lift` = +5 dB nas viradas) e o som `signature` (sopro que sobe, impacto grave, dois sinos em quinta, mi e si, a abertura de todo longo). Voz: `tools/voice_v2.py` (140 palavras/min, citações a 122, -1,5 semitom, graves +2,5 dB, sala nas citações). Trilha (formato antigo): drone grave no escuro, pad aberto no pergaminho, um leito frio em lá menor com batida dupla de coração no tema ferro (02) e, desde o 03, uma valsa lenta de cordas pinçadas em ré menor (i–VI–iv–V) sobre ré e lá graves no tema palco; desde o 04, um noturno no tema noite (`night_bed`: mi e si graves que respiram, sinos esparsos da pentatônica de mi menor em tempo livre, sem compasso, e vento fino); cruzam na troca de tema.

## Ideias para as próximas semanas

- Pipeline de imagens: em pausa desde 03/12 (o Everson pediu para manter o formato do #1). Retomar só quando ele pedir.
- Mundos que a semana de 06/12 pede e ainda não existem (a tarefa diária cria, com stills): ~~noite azul e prata (Sêneca, carta 10)~~ (feito no 04), ~~mármore frio (Epicteto, a estátua)~~ (feito no 05, com a lareira), ~~arena de areia e bronze (duelo)~~ (feito no 06), ~~costa rochosa de ilha (exílio de Sêneca)~~ (paleta `tide` e `island_watchtower`, 12/12), banquete à luz de velas (Epicteto, Manual 15), céu de crepúsculo (memento mori).
- Cenários com profundidade (camadas em paralaxe), mapas que se desenham com a câmera viajando, personagens com gesto depois de desenhados (pedido do Everson para o estilo de caneta de luz).
- Nova paleta para um capítulo especial (ex.: azul-noite e prata para cenas de madrugada).
- Transições novas: ~~virar página~~ (`calendar`, 12/12), recorte em forma de objeto, ~~rasgo de papel~~ (`tear`, 08/12).

## Desempenho do render (07/12/2026)

- Gradiente de tela cheia custa ~30 ms por quadro no rasterizador da CPU. Os fixos (brilho do tema, vinheta, lua, ribalta, máscara radial das imagens) são desenhados uma vez e reaproveitados (~1 ms); os que respiram (lamparina, lareira) usam a mesma imagem com alfa variável. Fundo do mármore: 173 → 7 ms; lareira 76 → 3 ms.
- Partícula com desfoque por círculo é cara: use o sprite `Backdrop._dot` (um círculo macio desenhado uma vez).
- Imagens do Art Institute vêm com 843 px; para rosto em tela cheia ou thumbnail, peça `aichd:ID` no workflow "Imagens" (1686 px).
- Nudez de estátua: enquadre para não fechar em nu frontal (no #5 trocamos o Meleagro e um torso por figuras vestidas e cabeças).
- **Mux do som (corrigido em 07/12):** `-af "loudnorm=I=-13.3:TP=-1.5:LRA=11,alimiter=limit=0.84:level=disabled"` dá -14,1 LUFS e pico de -1,3 dBTP. Sem `level=disabled` o alimiter reajusta o nível sozinho e o #5 saiu a -13,2 LUFS com pico de +0,1 dBFS (risco de distorção no AAC). Meça sempre com `ffmpeg -i final.mp4 -af ebur128=peak=true -f null -`.

