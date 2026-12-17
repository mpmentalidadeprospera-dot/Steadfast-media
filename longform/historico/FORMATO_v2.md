# Formato v2 dos vídeos longos (06 a 16/12/2026) · HISTÓRICO

> Substituído em 17/12/2026 pelo padrão definitivo: [../FORMATO.md](../FORMATO.md).

Decisão do Everson em 06/12/2026, depois da revisão crítica do #4 ("se você fosse o público, assistiria até o fim? se inscreveria?"). Ele pediu para aplicar os 6 pontos da revisão, exatamente como propostos. **Este arquivo substitui a regra "manter o formato do #1" (03/12) e reativa a regra de imersão do LIBRARY.md.** O piloto do formato é o #4 refeito (`videos/v04b`).

O que a revisão mediu no formato antigo (o #4 original, `videos/v04`): 89 de 89 frases da narração escritas na tela; em média só 5% da tela com desenho; voz a 166 palavras/min com o tom das frases quase igual do começo ao fim (variação de 0,8 semitom entre frases); 74 "pops" em 8:35; a primeira das 3 perguntas prometidas só em 3:45; clarão a cada 20–40 s na troca azul-noite → pergaminho.

## 1. Texto na tela: só o essencial

- Entra na tela: palavra-chave (1 a 3 palavras), número ou nome do capítulo ("QUESTION II"), citações (com a referência junto da primeira palavra) e o pedido de inscrição.
- Nunca a frase da narração inteira. Em `shots.json`, não use `"text"` com linhas da narração; use `label`, `slam` ou `chip` com a palavra-chave, e o tipo `quote` para as citações.

## 2. Imagem protagonista

- Toda cena ocupa a tela. Duas fontes, misturadas:
  - **Pinturas, gravuras e esculturas reais** de acervo aberto (CC0 ou domínio público: Art Institute of Chicago, Met, Wikimedia Commons), baixadas pelo workflow "Imagens" para a branch `assets` e copiadas para `longform/assets/<id>/` (fora do git). Entram em duotom do tema com Ken Burns lento: camada `"img"` (`src`, `from`/`kb` = x, y, escala, `alpha`, `mask`, `flip`, `tone`). Créditos de cada imagem na descrição.
  - **O mundo desenhado com profundidade**, com personagens que se mexem: camada `"fig"` com `walker` (homem andando de perfil: `from`, `dest`, `to`, `steps`) e `philosopher` (filósofo de manto: `gesture` levanta a mão, `nod` acena com a cabeça). As formas são preenchidas com a cor do fundo e contornadas, então o que está na frente esconde o que está atrás.
- Menos cenas e mais ricas: 10 a 20 s cada, sempre com algo se movendo (Ken Burns, figura andando, câmera). Nada de ícone pequeno num fundo vazio.
- Brilho: sem pergaminho branco em vídeo noturno. As cenas claras são o tema `lamp` (âmbar de lamparina, meio-tom). Imagem gerada por IA nunca entra.

## 3. Voz

> **Desde 17/12/2026 o narrador é o Jett (Gemini 3.8 Flash TTS)**, com a direção em [voices/NARRADOR.md](../voices/NARRADOR.md). As instruções de Chatterbox abaixo ficam só como histórico.

- Roteiro em parágrafos curtos: 1 linha = 1 parágrafo de até ~35 palavras, para a voz ter contexto (antes era uma frase por vez, e cada frase terminava caindo do mesmo jeito).
- Narração: Chatterbox com `exaggeration` 0,6 e `cfg` 0,3. Citações (`"voice": "quote"` na linha) num trecho próprio do pedido, com `exaggeration` 0,4 e `cfg` 0,25.
- Montagem com `tools/voice_v2.py`: 140 palavras/min na narração, 122 nas citações, 1,5 semitom mais grave, graves +2,5 dB e um pouco de sala nas citações. Pausa maior (1,0 a 1,3 s) antes da frase forte.

## 4. Roteiro

- **Os primeiros 5 s confirmam o clique (desde 07/12/2026).** A primeira frase falada repete a promessa do título com as mesmas palavras-chave (título "Seneca's Warning to Every Man Who Likes Being Alone" → a primeira frase já diz "Seneca had a warning for every man who likes being alone"), e a primeira cena usa a mesma imagem de acervo da thumbnail, com a palavra da thumbnail em `slam`. A história ou a cena fria vem logo depois, não antes. Por quê: no #1, 22% saíram nos primeiros 11 s e metade até 0:30, e quem clicou numa promessa precisa reconhecê-la de cara. Como a thumbnail é feita no fim, a imagem dela é escolhida no plano (`"thumbnail"`) e usada na cena 1.
- A promessa é paga até 1:30: a primeira parte prometida (pergunta, regra, sinal) começa até aí.
- O contexto (quem, quando, a carta, o livro) entra dentro dos blocos, onde é usado, nunca antes deles.
- Mantém: gancho no primeiro segundo, promessa com loop aberto, pedido de inscrição logo depois da promessa retomando a palavra dela, pedido de envio e chamada do próximo vídeo no fim, citações exatas de domínio público.

## 5. Som

- `"sfx": "cinema"` na lista de cenas: sem pop automático em ficha e balão, sem rabisco de caneta, transições mais baixas. Efeitos só onde a cena pede (impacto numa revelação, vento numa janela).
- `"bed": "score"`: uma trilha só para o vídeo inteiro (cordas em mi menor, i–VI–III–VII, com piano esparso), automatizada por cena com `"music"`: `["linha>", "drop", 1.2]` corta para o silêncio antes da frase principal; `["linha", "lift", 6]` sobe nas viradas.

## 6. Identidade e cadência

- **Abertura fixa** em todo longo, logo depois do gancho e da promessa: cena `"type": "signature"` (estrela de 4 pontas desenhada pela luz, THE STEADFAST e o nome da série) com o som `signature`, sempre o mesmo.
- **Despedida fixa:** a última fala é "Stay steadfast.", com o som `signature` de novo, mais baixo.
- **Séries:**
  - Segunda: **Steadfast Letters**, uma carta estoica (Sêneca, Gummere) lida para a vida de hoje. Abertura falada: "This is Steadfast Letters. One Stoic letter, read for the life you're living now." Despedida: "Until the next letter. Stay steadfast."
  - Quarta e sexta: os outros formatos do catálogo em `VARIEDADE.md`, com a mesma assinatura; a abertura falada diz o nome do formato e a despedida é "Stay steadfast."
- **Playlists (desde 07/12/2026):** todo longo entra na fila com `youtube.playlist`, e o motor põe o vídeo nelas na publicação (cria a playlist pública se ainda não existir). Segunda: `["Steadfast Letters", "Seneca | Stoic Philosophy"]`. Quarta e sexta: `"<Filósofo> | Stoic Philosophy"` (Marcus Aurelius, Seneca ou Epictetus). Playlist com nome de filósofo também aparece na busca e faz quem gostou de um vídeo assistir o próximo.
- **Cadência:** 3 longos por semana, segunda, quarta e sexta, às 10:00 de Brasília. A tarefa diária produz o longo na véspera; a rotina de sábado planeja só esses 3.

## Como medir

Revisão crítica antes de entregar, na folha de contato do vídeo final e nas medidas do som: tela com conteúdo (meta: pelo menos 30% da tela na mediana), nenhum trecho de 3 s parado, nenhuma frase da narração inteira na tela, ritmo entre 135 e 145 palavras/min, a primeira parte prometida antes de 1:30, a primeira frase com as palavras-chave do título e a cena 1 com a imagem da thumbnail. Depois de publicar, impressões e CTR da thumbnail (relatório de alcance do motor, a partir de 07/12), retenção aos 30 s, 1 min e no meio, de onde vêm as views (sugeridos, busca, Shorts, playlist) e inscritos por vídeo, comparados com o #1 ao #3.

Referência medida do #1 (04/12, 3 dias): 52% ainda assistindo aos 0:30, 41% em 1:00, média de 2:17 de 9:39 (24%), retenção relativa do YouTube ~0,25 (abaixo de ~75% dos vídeos de duração parecida), 93% das views vindas de sugeridos e nenhuma da busca.
