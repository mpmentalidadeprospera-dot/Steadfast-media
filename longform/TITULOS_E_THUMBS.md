# Títulos e thumbnails: impossível não clicar

Pedido do Everson (04/12/2026), depois do vídeo #1 no ar:

- **Título:** impactante, que chame a atenção de cara.
- **Thumbnail:** quem vê no YouTube tem que querer clicar de todo jeito para saber o que é.

O título e a thumbnail decidem se o vídeo é visto. Gaste neles o mesmo cuidado do roteiro.

## Título

1. **Gere 10 candidatos** e dê nota de 1 a 5 em cada critério: curiosidade (deixa uma pergunta aberta), impacto emocional (incomoda, confronta, intriga), especificidade (número, cena, pessoa, consequência), clareza (dá para entender em 1 segundo) e marca (sério, filosófico, nada de caça-clique barato). Fica o de maior soma. Registre os 3 melhores no plano.
2. **Gancho nas primeiras palavras.** Até 55 caracteres, e a parte forte nos primeiros 40, porque o celular corta o resto.
3. **Use pelo menos um gatilho:**
   - afirmação contra o senso comum ("You're Not Lazy. You're Comfortable.");
   - aposta alta ou consequência ("…Before It Ruins Your Life");
   - lacuna de curiosidade, com o quem, o quê ou porquê em aberto ("What Marcus Aurelius Did When Rome Burned");
   - confronto em segunda pessoa;
   - promessa de história ("Seneca Lost Everything. Then He Wrote This.").
4. **Nome do filósofo quando dá autoridade ou busca** (Marcus Aurelius é ímã de busca), mas o gancho vem antes.
5. **Nunca mentir.** O vídeo precisa entregar o que o título promete nos primeiros 60 s. Se prometer e não entregar, a retenção desaba.
6. **Inspiração:** as estruturas dos outliers em [REFERENCIAS.md](REFERENCIAS.md), adaptadas e nunca copiadas. A mesma estrutura de título no máximo 1 vez a cada 4 vídeos ([VARIEDADE.md](VARIEDADE.md)).

## Thumbnail: fase de testes, sem estilo fixo (desde 05/12/2026)

Pedido do Everson (05/12): **thumbnail não tem regra de estilo até os dados mostrarem qual funciona para nós.** A v3 do #3 (mármore branco, amarelo e branco) ficou boa, mas é um teste, não um padrão. Cada vídeo testa formas e cores diferentes, e a CTR decide. Só vira regra o que os números confirmarem, e com o ok dele.

**O que é fixo** (para ser legível e honesto, não estilo):
1. Lê-se a 320 px. Teste com `tools/thumb_check.py` (feed do celular e sugestões, tema escuro e claro) e com `tools/feed_compare.py` (a nossa entre os outliers, no tamanho real; thumbnails dos outliers via workflow "Imagens" com `yt:VIDEOID`, para estudo, nunca para usar).
2. Complementa o título e não repete. A thumbnail mostra o "o quê" e o título dá o "por quê", ou o contrário. Com o título "Seneca Lost Everything. Then He Wrote This.", ela não diz "Seneca" nem "lost": diz "8 YEARS ALONE".
3. Imagem real de licença livre, com os créditos na descrição. Rosto gerado por IA nunca é o visual principal.
4. Três variações por vídeo, guardadas em `videos/vNN/thumbs`, para o "Testar e comparar" do YouTube Studio.

**O que testar** (cada vídeo muda pelo menos 3 destas variáveis em relação aos 2 anteriores; anote a combinação na tabela abaixo):

| Variável | Opções |
|---|---|
| Imagem | mármore branco em P&B · bronze ou mármore na cor real · gravura ou pintura antiga · personagem em traço do próprio vídeo · cena ou objeto sem rosto · close extremo (só os olhos) |
| Cor | amarelo + branco no escuro · vermelho + branco · dourado + marfim (marca) · texto preto em fundo claro (pergaminho, pedra) · fundo de cor forte (azul, vermelho, verde) · duotom frio |
| Composição | rosto de um lado e texto do outro · rosto no centro com texto em cima ou embaixo · figura inteira com gesto · dois elementos lado a lado (contraste, antes e depois) · muito espaço vazio com um objeto pequeno |
| Elemento | objeto que diz a ideia (cordas, prato, vela) · seta ou círculo vermelho · número grande · rachadura ou efeito no rosto · nenhum |
| Texto | 1 palavra · 2–3 palavras de ordem · pergunta · frase de 4–5 palavras · número |
| Fonte | condensada pesada (Anton) · serifada da marca (Newsreader pesada) · escrita à mão (pincel) |

**Nota do vidIQ** (`vidiq_score_thumbnail`, 5 créditos): serve para comparar as variações de um mesmo vídeo e para ler as dicas ("crop tighter", "too chaotic"). Não é porteira e não decide estilo: quem decide é a CTR real. Para pontuar, suba a imagem em `thumbtest/` na branch `media` (Pages: `https://mpmentalidadeprospera-dot.github.io/Steadfast-media/thumbtest/<arquivo>`) e passe o título e o id de um vídeo nosso. Gaste só dentro do orçamento em `REFERENCIAS.md`.

## Aprendizado

Aos sábados, compare a CTR (taxa de cliques das impressões) de cada vídeo com a combinação da thumbnail. Quando uma combinação ganhar de forma clara em vários vídeos (não em um só), proponha ao Everson virar regra.

| Vídeo | Título | Combinação (imagem · cor · composição · elemento · texto · fonte) | Texto da thumbnail | CTR 7 dias | Nota |
|---|---|---|---|---|---|
| v01 | The 3 Rules Marcus Aurelius Used to Get Out of Bed | bronze na cor real · dourado + marfim · rosto de um lado · nenhum · 2 palavras · serifada | NOT YET. | (preencher) | |
| v02 | Epictetus Was a Slave. He Was Freer Than You. | gravura antiga · dourado + marfim · rosto de um lado · corrente partida · 1 palavra (pergunta) · serifada | FREE? | (preencher) | variações A "ARE YOU?" e B "OWNED." guardadas em videos/v02/thumbs |
| v03 | You're Not Kind. You're Afraid. | mármore branco em P&B · amarelo + branco no escuro · rosto de um lado · cordas de marionete · 2 palavras · Anton | YES MAN. | (preencher) | **v3 B, nota vidIQ 83.** Histórico em 05/12: v1 "THE MASK" (máscara em traço dourado) e v2 "YES MAN." em bronze dourado (vidIQ 54) foram recusadas pelo Everson, a v2 por ficar parecida com a v1. Reservas: v3 A "NOBODY RESPECTS A YES MAN." (80), v3 D, mais fechada (82), e v3 C "STOP SAYING YES.", todas em videos/v03/thumbs |
| v04 | Seneca's Warning to Every Man Who Likes Being Alone | mármore na cor fria (duotom azul) · duotom frio + branco · dois elementos lado a lado (o rosto e o duplo escuro dele) · nenhum · 2 palavras · serifada da marca (Newsreader 800) | BAD COMPANY. | (preencher) | **A em uso.** Reservas em videos/v04/thumbs: B "NOT ALONE." (com "ALONE." em dourado) e C (um rosto só, bem fechado, meio na sombra). Rosto: Portrait Head of Antinous (AIC, CC0) |
| v05 | The Stoic Myth That Turns Men Cold | close extremo nos olhos (mármore em P&B) · texto preto em pedra clara (placa de mármore embaixo) · olhos em cima, texto embaixo · rachadura com luz dourada + uma lágrima dourada · 3 palavras · Anton | NOT A STATUE | (preencher) | **A em uso.** Reservas em videos/v05/thumbs: B (rosto inteiro no preto, "NOT A / STATUE" em branco e amarelo) e C ("STONE COLD?"). Sem nota do vidIQ: a linha de notas da semana 05–11/12 já foi gasta. |
| v06 | The Best Revenge Marcus Aurelius Ever Wrote Down | bronze na cor real · fundo vermelho forte + texto branco · rosto no centro, texto em cima · punho cerrado em traço · 3 palavras · escrita à mão (Permanent Marker) | NOT LIKE HIM. | (preencher) | **A em uso.** Reservas em videos/v06/thumbs: B "DON'T / GET EVEN." (rosto à direita) e C (fundo quase preto, texto vermelho, sem punho). Rosto: cabeça de bronze da estátua equestre do Capitólio (foto de Wilfredo Rodríguez, Wikimedia Commons, CC0), a mesma imagem da cena 1 |
| long07 (The Exile) | Rome Took Everything From Seneca. Except Two Things. | gravura antiga (Vorsterman, a partir de Rubens, 1638) sobre disco dourado · creme + tinta + ouro (marca, fundo claro) · rosto de um lado · marca-texto dourado na palavra · 3 palavras (ordem) · serifada da marca (Newsreader 800) | TAKE IT ALL. | (preencher) | **A em uso.** Primeira no padrão Vox. Reservas em vox/thumbs: B "WHAT’S LEFT?" (a silhueta vazia com as duas estrelas) e C "2 LEFT." (mármore em ouro no escuro) |
| long08 (Alone) | Seneca's Warning to Every Man Who Likes Being Alone | porta entreaberta desenhada, sem rosto · fundo escuro + creme + ouro (marca) · texto de um lado, porta do outro · brilho dourado · 3 palavras · serifada da marca (Newsreader 800) | WHO’S IN HERE? | (preencher) | **B em uso** (escolha do Everson, 21/12). O quadro 0 do filme continua sendo a A. Reservas em vox/thumbs/f08: A "BAD COMPANY." (espelho de bronze sobre creme) e C "ALONE?" (Pseudo-Sêneca em gravura, meio na sombra) |
| long09 (The Father) | How to Control Your Emotions Without Going Cold | busto de Marco Aurélio em mármore frio (Wikimedia Commons) com rachaduras de luz dourada · fundo escuro + ouro + creme (marca) · texto de um lado, busto do outro · rachadura dourada · 3 palavras (ordem) · serifada da marca (Newsreader 800) | FEEL IT. STAY. | (preencher) | **C em uso** (complementa o título, regra 2: o título promete o "como", a thumbnail dá a resposta em 3 palavras). Reservas em vox/thumbs/f09: A "NOT COLD." (mão de gesso de Rodin + mãozinha dourada, também o quadro 0 do filme) e B "HE RAN." (porta aberta em luz dourada; repete o objeto porta do long08, por isso ficou de reserva) |
| long10 (December) | Rome Went Wild Every December. Seneca Wrote This. | A "IS THIS IT?": o pão de Pompeia sozinho num prato, fundo creme, texto preto, "IT?" a marca-texto dourado (o pão aparece também no quadro 0 do filme, com "DECEMBER = A YEAR.") · creme + tinta + ouro (marca) · texto de um lado, pão do outro · 2 palavras + ponto de interrogação (curiosidade) | IS THIS IT? | (preencher) | **A em uso** (pergunta curta que o filme só responde no fim). Reservas em vox/thumbs/f10: B "DEC = A YEAR." (afresco de banquete em gravura, faixa preta com texto dourado) e C "PRACTICE POOR." (busto de Sêneca em ouro no escuro, uma vela) |
| f11 (Audit) | Where Did Your Year Go? Seneca Had Three Answers. | A "WHERE DID IT GO?": a ânfora de terracota com três fios de ouro vazando, "GO?" na marca-texto dourada (é o quadro 0 do filme) · creme + tinta + ouro (marca) · texto de um lado, ânfora do outro · 4 palavras + ponto de interrogação (curiosidade) | WHERE DID IT GO? | (preencher) | **A em uso** (pergunta curta que o filme responde em três colunas). Reservas em vox/thumbs/f11: B "TAKEN. FILCHED. SLIPPED." (as três palavras sobre uma página de livro-caixa, a última na marca-texto) e C "A POOR MAN." (busto de Sêneca em ouro no escuro, com um ábaco) |
