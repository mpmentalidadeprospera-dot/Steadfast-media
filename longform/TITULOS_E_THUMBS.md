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
4. **Teste no tamanho real:** rode `python3 longform/tools/thumb_check.py thumb1.jpg thumb2.jpg thumb3.jpg --title "…"`. A folha mostra cada thumbnail como no feed do celular e nas sugestões, no tema escuro e no claro. Só passa se o rosto, o elemento de tensão e o texto forem entendidos no tamanho pequeno.
5. **Faça 3 variações por vídeo** (elemento de tensão ou texto diferentes), escolha uma pelo checklist e guarde as outras 2. O Everson pode usar o "Testar e comparar" do YouTube Studio quando quiser.
6. **Créditos** de cada imagem na descrição. Nunca imagem gerada por IA como rosto principal.

## Aprendizado

Aos sábados, compare a CTR (taxa de cliques das impressões) de cada vídeo com o título e a thumbnail usados. Anote aqui o que subiu e o que caiu, e ajuste as regras com os dados.

| Vídeo | Título | Elemento da thumbnail | Texto da thumbnail | CTR 7 dias | Nota |
|---|---|---|---|---|---|
| v01 | The 3 Rules Marcus Aurelius Used to Get Out of Bed | Cabeça de bronze, luz dramática | NOT YET. | (preencher) | |
| v02 | Epictetus Was a Slave. He Was Freer Than You. | Gravura de Epicteto (Bonnart, c. 1700) em dourado, corrente partida atravessando o rosto | FREE? | (preencher) | variações A "ARE YOU?" e B "OWNED." guardadas em videos/v02/thumbs |
| v03 | You're Not Kind. You're Afraid. | Cabeça de mármore de Marco (Heraklion, CC0), metade coberta por máscara de teatro sorridente em traço dourado | THE MASK | (preencher) | variações B "11 YESES" e C "STOP SMILING." em videos/v03/thumbs |
