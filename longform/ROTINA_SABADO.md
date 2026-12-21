# Sábado: o plano que o Everson aprova

Um ok por semana (pedido dele, 17/12/2026: "Eu aprovo o plano no sábado, e aí você gera no dia sem precisar de confirmação"). O que sai daqui precisa deixar a madrugada só com a produção.

## 1. Olhar a semana

- `engine/data/RELATORIO.md`, `engine/data/unified/posts.csv` e as curvas em `engine/data/youtube/retention/`. Números ruins junto com os bons. Só conclua de post com 3+ dias no ar.
- Compare o formato novo (`format` = `long-vox` e `vox-history`) com o antigo.
- Métricas do TikTok pelo Metricool → `engine/data/tiktok/posts.json` ([../engine/README.md](../engine/README.md)).
- Concorrência: outliers em `REFERENCIAS.md` (páginas grátis do vidiq.com e do outlierkit.com; vidIQ só dentro do orçamento da semana).

## 2. Escrever o plano: `plano/<domingo>.json`, `"aprovado": false`

- **3 longos** (segunda, quarta, sexta, 10:00) e **7 Shorts/Reels** (um por dia, 10:00), sendo 2 Shorts-ponte por longo. Formato do arquivo em [plano/README.md](plano/README.md).
- Cada longo já vai com **roteiro completo** em `vox/scripts/<filme>.md` (marcas de voz, um `## N · nome` por bloco, fontes conferidas, título, 3 ideias de thumbnail, descrição, capítulos) e com **o roteiro de cenas** (bloco a bloco: o que se vê, qual objeto de museu, qual transição, qual símbolo). Confira com `python3 vox/tools/script.py <filme>`.
- Regras: [FORMATO.md](FORMATO.md), [VARIEDADE.md](VARIEDADE.md), [TITULOS_E_THUMBS.md](TITULOS_E_THUMBS.md). Um dos 3 títulos responde a uma busca.

## 3. Pedir o ok

- Um doc curto (Claude Docs) com a semana numa tabela e os 3 roteiros. Mensagem com o link, o que as métricas mostraram em 3 linhas e **uma** pergunta: "Posso produzir e publicar esta semana assim?"
- Se ele mudar algo, mude e siga. Se aprovar só parte, ponha `"aprovado": false` nos itens que ficaram de fora.

## 4. Com o ok, na mesma conversa

1. `"aprovado": true` e `"aprovado_em"` no plano. Commit. **Só o "sim" do Everson muda esse campo.**
2. **Gravar as narrações** (é o que depende de mais coisa, então vem primeiro). A cota grátis do Gemini é de 10 pedidos por dia, ou seja, um filme de 9 blocos por dia ([voices/NARRADOR.md](voices/NARRADOR.md)): no sábado, grave o filme de segunda; agende (send_later para esta conversa) a de quarta para domingo depois das 05:00 e a de sexta para segunda depois das 05:00:
   - **Nuvem:** commit de `requests/<filme>.json` com `{"variants": [{"name": "<filme>", "engine": "gemini", "blocks": ""}]}`. O workflow Narração grava na branch `narracao` (pasta `<filme>/`). Precisa do secret `GEMINI_API_KEY`. Um pedido por push, e espere um terminar antes do outro (a branch é reescrita a cada rodada).
   - **Reserva, se o secret falhar ou a cota acabar:** AI Studio pelo Chrome do computador dele ([voices/NARRADOR.md](voices/NARRADOR.md), "Gravar pelo AI Studio"). Precisa do computador ligado.
   - **Se nenhum dos dois der:** diga a ele na hora, em uma frase, o que falta. A madrugada não grava voz pelo computador.
   - Traga os blocos com `python3 vox/tools/voice_in.py <filme> <pasta>` (exit 1 = regravar o bloco) e faça commit de `vox/audio/<filme>_p*`.
3. **Baixar as imagens** dos 3 filmes pelo workflow "Imagens" (branch `assets`).
4. **Produzir e agendar os 7 Shorts** ([../shorts/vox/README.md](../shorts/vox/README.md)): Instagram e YouTube pela fila do motor, TikTok pelo Metricool (até 20 por mês).
5. `python3 vox/tools/plan.py check` tem que mostrar os 3 filmes como PRODUZIR. Mande a ele a lista do que ficou agendado e do que a madrugada vai fazer.

## Pedidos do Everson para o próximo plano (19/12/2026)

- **Segunda 21/12, 10:00 (Steadfast Letters): "Seneca's Warning to Every Man Who Likes Being Alone"**, no padrão Vox definitivo (decisão do Everson em 17/12). O plano de sábado traz o roteiro completo. A produção é na madrugada de segunda (03:17), não antes. Não regravar nem produzir adiantado.
- O The Exile (18/12) termina chamando esse vídeo. Na tela final dele fica o último vídeo enviado; na segunda, depois que o Seneca's entrar no ar, trocar o elemento de vídeo para ele, com o ok do Everson para mexer no YouTube Studio.
