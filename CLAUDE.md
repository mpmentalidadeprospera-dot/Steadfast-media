# Instruções do projeto

## Mapa do código (Graphify)

Este projeto usa o Graphify para economizar tokens: em vez de ler os arquivos um a um, consulte o mapa do código (funções, arquivos e como se ligam).

- **No início da sessão**, se `graphify-out/graph.json` não existir: instale com `pip install graphifyy` (na nuvem: `pip install --break-system-packages graphifyy`) e rode `graphify update .`. Leva segundos, roda local, sem IA e sem custo de tokens. A pasta `graphify-out/` não vai para o repositório.
- **Antes de procurar ou abrir arquivos** para entender o código, rode `graphify query "<pergunta>"`. A resposta mostra `src=<arquivo> loc=L<linha>`: leia só esses arquivos e trechos. Para a ligação entre duas partes use `graphify path "<A>" "<B>"`; para uma função ou conceito, `graphify explain "<nome>"`.
- `graphify-out/GRAPH_REPORT.md` é a visão geral (funções mais conectadas e grupos de arquivos). Leia só quando precisar de uma visão ampla do projeto.
- **Depois de mudar código**, rode `graphify update .` para o mapa acompanhar as mudanças.

## Shorts

- O código dos Shorts da série The Counter a partir da semana 2 está em `shorts/the_counter_w2/` (README explica as dependências, que ficam no planner `studio/`).
