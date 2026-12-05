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

## Thumbnail

1. **Um ponto focal.** O rosto real de um busto ou estátua (bronze ou mármore, de licença livre) ocupa de 40% a 60% do quadro, com olhos visíveis e luz dramática, dourado sobre preto. É a linha da thumbnail aprovada do #1.
2. **Um elemento de tensão** que faça a pessoa perguntar "o que é isso?". Exemplos: uma rachadura no rosto, metade em sombra, olhos fechados, um objeto moderno fora de lugar (celular, despertador, garrafa) ao lado do busto, uma corrente quebrada, uma vela apagada, uma data ou número riscado. Varie o elemento de um vídeo para o outro.
3. **Texto de 1 a 3 palavras**, enorme, no máximo 2 cores (marfim + dourado). **Complementa o título, não repete.** A thumbnail mostra o "o quê" e o título dá o "por quê", ou o contrário. Com título "Seneca Lost Everything. Then He Wrote This.", a thumbnail não diz "Seneca" nem "lost": diz "8 YEARS ALONE".
4. **Linguagem dos outliers (aprendido em 05/12/2026, depois da thumbnail "THE MASK" do #3 não convencer o Everson).** As thumbnails que estouraram no nicho (Stoic Saga 10,8x, Stoic Journal, Einzelgänger; folha em `REFERENCIAS.md`, "Thumbnails") têm em comum:
   - **rosto grande e claro:** o rosto ocupa a altura toda de uma metade, com os olhos perto de 40–50% da altura. **Mármore branco em preto e branco duro**, fundo cinza-escuro esfumaçado. Nada de busto dourado sobre preto: o Everson achou a v2 do #3 (bronze dourado) parecida demais com a v1, e o vidIQ deu 54 para ela contra 83 para a versão em mármore branco;
   - **um gesto ou objeto que já diz a ideia:** mão de "pare", corda de marionete, corrente. Precisa ser lido sem o texto;
   - **2 a 3 palavras enormes**, numa fonte pesada e condensada (usamos **Anton**, OFL), **branco + amarelo vivo** (#FFD60A), com contorno e sombra pretos, ocupando a outra metade do quadro. Ordem, insulto ou pergunta ("YES MAN.", "SAY NO."), nunca um rótulo neutro ("THE MASK");
   - **fundo preto liso**, sem textura, com um brilho quente atrás da cabeça.
   A serifada da marca continua nos vídeos. Na thumbnail, quem manda é a leitura a 320 px.
5. **Nota do vidIQ antes de usar (desde 05/12/2026).** Suba as candidatas para `thumbtest/` na branch `media` (o Pages serve em `https://mpmentalidadeprospera-dot.github.io/Steadfast-media/thumbtest/<arquivo>`) e rode `vidiq_score_thumbnail` com o título e o id de um vídeo nosso (5 créditos cada). Só sobe para a fila uma thumbnail com nota **80 ou mais**. Use as dicas que vierem ("crop tighter", "too chaotic") para ajustar. Respeite o orçamento de créditos em `REFERENCIAS.md`.
6. **Compare no feed:** `python3 longform/tools/feed_compare.py nossa_a.jpg nossa_b.jpg --refs REFS --ids ID1,ID2,... --out feed.png` coloca as nossas entre os outliers no tamanho real. Para baixar as thumbnails dos outliers, rode o workflow "Imagens" com buscas `yt:VIDEOID` (elas vão para `refs/` na branch `assets`, só para estudo, nunca para usar). Se a nossa ficar mais escura, menor ou mais confusa que as vizinhas, refaça.
7. **Teste no tamanho real:** rode `python3 longform/tools/thumb_check.py thumb1.jpg thumb2.jpg thumb3.jpg --title "…"`. A folha mostra cada thumbnail como no feed do celular e nas sugestões, no tema escuro e no claro. Só passa se o rosto, o elemento de tensão e o texto forem entendidos no tamanho pequeno.
8. **Faça 3 variações por vídeo** (elemento de tensão ou texto diferentes), escolha uma pelo checklist e guarde as outras 2. O Everson pode usar o "Testar e comparar" do YouTube Studio quando quiser.
9. **Créditos** de cada imagem na descrição. Nunca imagem gerada por IA como rosto principal.

## Aprendizado

Aos sábados, compare a CTR (taxa de cliques das impressões) de cada vídeo com o título e a thumbnail usados. Anote aqui o que subiu e o que caiu, e ajuste as regras com os dados.

| Vídeo | Título | Elemento da thumbnail | Texto da thumbnail | CTR 7 dias | Nota |
|---|---|---|---|---|---|
| v01 | The 3 Rules Marcus Aurelius Used to Get Out of Bed | Cabeça de bronze, luz dramática | NOT YET. | (preencher) | |
| v02 | Epictetus Was a Slave. He Was Freer Than You. | Gravura de Epicteto (Bonnart, c. 1700) em dourado, corrente partida atravessando o rosto | FREE? | (preencher) | variações A "ARE YOU?" e B "OWNED." guardadas em videos/v02/thumbs |
| v03 | You're Not Kind. You're Afraid. | Busto de mármore branco de Marco (Glyptothek de Munique, domínio público) em preto e branco duro, com cordas de marionete amarelas na testa e nas têmporas | YES MAN. | (preencher) | **v3 B, nota vidIQ 83.** Histórico em 05/12: v1 "THE MASK" (máscara em traço dourado) e v2 "YES MAN." em bronze dourado (vidIQ 54) foram recusadas pelo Everson, a v2 por ficar parecida com a v1. Reservas: v3 A "NOBODY RESPECTS A YES MAN." (80), v3 D, mais fechada (82), e v3 C "STOP SAYING YES.", todas em videos/v03/thumbs |
