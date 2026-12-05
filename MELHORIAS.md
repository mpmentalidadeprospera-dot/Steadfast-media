# Melhorias do canal

Ideias e ajustes que Claude puxa por conta própria (regra em [CLAUDE.md](CLAUDE.md), "Autonomia e melhoria contínua"). Cada linha diz o que é, por que, o status e como medir. Quando um resultado sair, anote na coluna "Resultado".

| Data | Melhoria | Por quê | Status | Como medir | Resultado |
|---|---|---|---|---|---|
| 05/12 | Thumbnail do longo #3 refeita no padrão dos outliers ("YES MAN.", cordas de marionete, Anton, rosto grande e claro) | a v1 "THE MASK" ficou escura, com rótulo neutro; os outliers do tema usam rosto grande + gesto + 2–3 palavras enormes | feito, sai com o vídeo em 06/12 | CTR de 7 dias do #3 contra #1 e #2 (`TITULOS_E_THUMBS.md`) | |
| 05/12 | `tools/overlap_check.py`: acha texto sobre texto no longo inteiro em ~1 min | no #3 achou 7 colisões que os stills não mostraram | feito, entra no passo 4b do LIBRARY | colisões por vídeo (meta: 0 antes de renderizar) | 7 no #3, todas corrigidas |
| 05/12 | Thumbnails de referência para estudo (`yt:ID` no workflow "Imagens") + `tools/feed_compare.py` | dá para ver as thumbnails dos concorrentes e pôr a nossa ao lado no tamanho do feed | feito | — | |
| 05/12 | Refazer as thumbnails do #1 ("NOT YET.") e do #2 ("FREE?") no padrão novo e trocar no YouTube | as duas têm serifada, imagem escura e texto menor que o dos outliers | próximo: o motor precisa de um comando para trocar a thumbnail de um vídeo já publicado | CTR antes × depois da troca | |
| 05/12 | Conectar o vidIQ no claude.ai | traz outliers, estatísticas de canal e "thumbnails parecidas" direto, sem montar à mão | **depende do Everson** (um clique em Conectores) | — | |
| 05/12 | Chave do Instagram do motor (issue #1, "API access blocked") | sem ela o motor não posta nem lê métricas do Instagram; os reels estão indo pelo Metricool | **depende do Everson** (gerar a chave de novo no painel da Meta) | métricas do Instagram aparecendo em `engine/data/RELATORIO.md` | |
| 05/12 | Testar "Trial Reels" no Instagram (primeiro só para quem não segue) em 1–2 reels por semana | conta pequena: o teste mostra o reel para gente nova sem queimar o alcance com seguidores | ideia para o plano de 13/12 | alcance de não seguidores, trial × normal | |
| 05/12 | Usar o "Testar e comparar" do YouTube Studio com as 3 thumbnails de cada longo | o YouTube escolhe a de maior tempo assistido; não há API para isso | **depende do Everson** (manual no Studio) | vencedora de cada teste | |
