# Variedade: nenhum vídeo longo pode parecer feito em série

Regra do Everson (04/12/2026): com um vídeo longo por dia, o Claude é responsável por não deixar o conteúdo se repetir nem virar problema de monetização. O YouTube barra a monetização de conteúdo inautêntico: produzido em massa, repetitivo, feito de molde, com variações mínimas. A defesa é variação sincera e real. Trocar palavras não basta.

**Antes de escrever cada roteiro**, confira o registro no fim deste arquivo e cumpra as regras abaixo. **Depois de agendar**, acrescente uma linha. Se uma regra não puder ser cumprida, troque o ângulo do vídeo. Não publique "quase igual".

## Regras, olhando os últimos 7 vídeos longos

1. **Formato do roteiro:** nenhum formato mais de 2 vezes, e nunca o mesmo formato em dois dias seguidos (catálogo abaixo).
2. **Filósofo:** o mesmo pensador no máximo 3 vezes. Em dias seguidos, só se o formato e o tema forem bem diferentes.
3. **Tema:** cada vídeo traz uma ideia própria que um espectador do vídeo anterior ainda não ouviu. Não refaça o mesmo conselho com outro título.
4. **Título:** a mesma estrutura (por exemplo, "The N Rules X Used to Y") no máximo 1 vez a cada 4 vídeos.
5. **Gancho:** o tipo de gancho não se repete em dias seguidos.
6. **CTA de inscrição:** a posição é fixa (logo depois da promessa), mas a frase muda em todo vídeo e retoma a palavra da promessa daquele vídeo. A frase do envio e a do encerramento também mudam.
7. **Visual:** a identidade é fixa (creme, tinta e dourado; Newsreader e IM Fell). O que muda dos 3 filmes anteriores é todo o resto (Regra Zero): símbolo que atravessa o filme, objetos, ordem e tipos de transição, efeito de fonte, tom e instrumento da trilha. Cada filme acrescenta ao `vox/kit.py` pelo menos 3 objetos e 1 transição novos.
8. **Valor verdadeiro:** toda citação é exata, de tradução em domínio público, e o roteiro explica e aplica, sem frase de efeito vazia. Cada vídeo tem pelo menos um elemento que só ele tem: uma história, um experimento mental, um caso concreto ou uma prática nova.
9. **Auditoria de sábado:** veja os 7 vídeos da semana lado a lado (títulos, thumbnails, primeiros 30 s, estrutura). Se parecerem feitos em série, diga ao Everson o que repetiu e o que muda.

## Catálogo de formatos (todos no padrão Vox, [FORMATO.md](FORMATO.md))

| Formato | Como é |
|---|---|
| Regras ou práticas numeradas | 3 a 5 regras com loop na última (o #1) |
| História real | Um episódio da vida do filósofo contado como narrativa: Marco Aurélio na peste e na guerra, Sêneca no exílio na Córsega, Epicteto escravo |
| Carta comentada | Uma carta de Sêneca (Gummere) lida e aplicada trecho a trecho |
| Um conceito a fundo | Dicotomia do controle, amor fati, premeditatio malorum, a visão de cima: o conceito, um experimento mental e a prática |
| Mito × verdade | O que o estoicismo não é (frieza, passividade, "não sentir nada") |
| Um dia aplicado | 24 horas de um homem comum aplicando uma ideia, hora a hora |
| Duelo de ideias | Dois estoicos, ou um estoico e o senso comum, sobre o mesmo problema |
| Diagnóstico | "Sinais de que…", com explicação e saída estoica para cada sinal |

Tipos de gancho: afirmação contraintuitiva, cena com contagem, pergunta direta, história no meio da ação, citação que choca, número que incomoda.

## Registro

| Vídeo | Data | Formato | Filósofo | Tema | Estrutura do título | Gancho | Visual (temas, transições principais, trilha) | Frase do CTA |
|---|---|---|---|---|---|---|---|---|
| v01 | 04/12 | Regras numeradas (3) | Marco Aurélio (Meditações V.1) | Disciplina, levantar da cama | "The 3 Rules [Pessoa] Used to [Ação]" | Afirmação contraintuitiva ("You don't lack discipline") | Escuro + pergaminho; iris, zoom_through, light_sweep, blur_dissolve, split; trilha padrão escuro/claro do sound.py | "If you lose that war most mornings, subscribe. Every week, one Stoic practice to win it." |
| v02 | 05/12 | História real (três correntes) | Epicteto (Manual I, V, XX, XXI; Discursos I.1) | Liberdade: controle, insultos, medo | "[Pessoa] Was [X]. He Was [Y] Than You." | História no meio da ação (a perna) | Ferro + pergaminho + 1 escuro; bars, blur_dissolve, flash_reveal, ink_spread, split, zoom_through; leito frio em lá menor | "If other people's words still own you, subscribe. Every week, we break one more chain." |
| v03 | 06/12 | Diagnóstico (4 sinais) | Marco Aurélio (Meditações XI.18, XII.4, V.6) + Epicteto (Manual XXIII) | Ser "legal" por medo × gentileza genuína; respeito | "You're Not X. You're Y." | Cena com contagem (11 yeses) | Palco (stage, novo) + pergaminho + escuro; curtain, flash_reveal, iris, light_sweep, split, zoom_through, ink_spread; valsa lenta em ré menor (stage_bed) | "If you're the nice one everyone counts on, subscribe. Every week, one Stoic practice to be kind instead." |
| v04 (refeito, v04b) | 07/12 | Carta comentada, série Steadfast Letters (formato v2) | Sêneca (Cartas a Lucílio 10.1, 10.2, 10.4, 10.5) | Solidão: só fortalece quem é boa companhia para si; teste de 3 perguntas | "[Filósofo]'s Warning to Every Man Who [X]" | História no meio da ação (Crates e o rapaz na estrada) | Noite + lamparina (novo) com pinturas CC0 em duotom (Friedrich, Rembrandt, Kersting, Hammershøi, Dahl) e figuras que andam; blur_dissolve, window, iris, meteor, flash_reveal, split, ink_spread, zoom_through; trilha score automatizada + assinatura sonora | "If you spend more nights alone than you admit, subscribe. Every week, a new letter like this one." |
| v05 (refeito, v05b) | 09/12 | Mito × verdade (3 mitos), formato v2 | Epicteto (Discursos III.2, Manual XVI) + Sêneca (Carta 63.1) | Estoicismo não é frieza: sentir sem ser arrastado (o mito do homem de pedra) | "The Stoic Myth That Turns Men [X]" | Afirmação contraintuitiva, com a promessa do título já na 1ª frase (regra dos 5 s) | Refeito em 08/12 depois da recusa do Everson (narração e imagens cruas): colagem de papel (mundo novo, a referência dele de 07/12) com recortes de esculturas e impressões rasgadas CC0, carimbos coral, tiras datilografadas e legenda em blocos de 3 palavras; citações, assinatura e tela final em cartões escuros (charcoal) e inscrição em lamp; transições cut, zoom_through, iris, iris_lock, ink_spread, light_sweep, flash_reveal, blur_dissolve, crack; trilha thaw; voz nova Kokoro am_michael (sem Chatterbox) | "If you were taught that strong men don't feel, subscribe. Every week, one Stoic practice that makes you stronger, not colder." |
| v06 | 11/12 | Duelo de ideias (o mundo × Marco, 3 rounds + o veredito na vida dele) | Marco Aurélio (Meditações VI.6, XI.18, IV.18; Cássio Dio sobre Avídio Cássio) | Vingança: revidar, guardar rancor, "provar que estavam errados"; a vingança é não ficar igual a ele | "The Best [X] [Pessoa] Ever Wrote Down" | Pergunta direta ("Who are you still trying to get even with?"), depois da frase do título (regra dos 5 s) | Arena na colagem (novo): paletas sand, rust e verdigris, estátuas em bronze e pátina, Pollice Verso, Piranesi, Bellows, a cabeça de bronze do Capitólio; sandfall (nova), bars (portão da arena), punch_cut, split, blur_dissolve, cut; sino de ringue nos rounds; trilha arena (percussão seca, ré frígio); voz do canal Qwen3-TTS | "If someone's still living rent-free in your head, subscribe. Every week, one Stoic practice to evict him." |
| long07 (The Exile) | 18/12 | História real | Sêneca (A Hélvia 2, 5 e 8; A Políbio 12–13; Tácito, Anais 13–15) | Perda: o que ninguém tira e o que a gente larga | "[Lugar] Took Everything From [Pessoa]. Except [N] Things." | História no meio da ação (o porto, ano 41) | Vox: papel + escuro. Símbolo: peso de pedra com a estrela. Objetos: mapa, balança, lápide, roda da Fortuna, envelope, etiqueta, celular, cera, contagem, silhueta vazia. Transições: bloom, flip, slices, pan, ink_mix, star_iris, dive, tear_open, sheet_drop, yank, fall_away, burn. Trilha: ré menor, violoncelo e piano, ré maior só nas viradas boas; voz Jett | "If you're rebuilding something this year, subscribe. This channel was made for that." |
