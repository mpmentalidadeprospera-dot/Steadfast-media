# Instruções do projeto

## Mapa do código (Graphify)

Este projeto usa o Graphify para economizar tokens: em vez de ler os arquivos um a um, consulte o mapa do código (funções, arquivos e como se ligam).

- **No início da sessão**, se `graphify-out/graph.json` não existir: instale com `pip install graphifyy` (na nuvem: `pip install --break-system-packages graphifyy`) e rode `graphify update .`. Leva segundos, roda local, sem IA e sem custo de tokens. A pasta `graphify-out/` não vai para o repositório.
- **Antes de procurar ou abrir arquivos** para entender o código, rode `graphify query "<pergunta>"`. A resposta mostra `src=<arquivo> loc=L<linha>`: leia só esses arquivos e trechos. Para a ligação entre duas partes use `graphify path "<A>" "<B>"`; para uma função ou conceito, `graphify explain "<nome>"`.
- `graphify-out/GRAPH_REPORT.md` é a visão geral (funções mais conectadas e grupos de arquivos). Leia só quando precisar de uma visão ampla do projeto.
- **Depois de mudar código**, rode `graphify update .` para o mapa acompanhar as mudanças.

## Shorts

- **Formato padrão desde 16/12/2026 (decisão do Everson): Vox × The Steadfast**, em [shorts/vox/README.md](shorts/vox/README.md). História real contada com papel, tinta e dourado, gravuras recortadas, fonte em ouro e os efeitos gravados do `mixer.py`. Todo Short e Reel novo sai nele, com objeto, transições e som diferentes a cada vídeo. Os longos só voltam depois, na mesma identidade (só creme, preto e dourado; Newsreader e IM Fell).
- O código dos Shorts da série The Counter a partir da semana 2 está em `shorts/the_counter_w2/` (README explica as dependências, que ficam no planner `studio/`).
- **Base de toda produção de vídeo curto (Shorts, Reels, TikTok), desde 05/12/2026:** [shorts/REGRAS_RETENCAO.md](shorts/REGRAS_RETENCAO.md). São 7 regras de retenção (frase impossível de ignorar, visual chocante em 0,2 s, texto rápido sem explicação, final aberto, não concluir tudo, ritmo acelerado, padrões visuais), com metas medidas toda semana e checklist antes de renderizar. Nos longos, vale a adaptação no fim do arquivo.

## Skills e ferramentas de vídeo (07/12/2026)

- Skills de vídeo do projeto em `.claude/skills/` (ffmpeg-skill, shorts-from-long, sound-effects, hyperframes, three.js). O que entrou, o que ficou de fora e as edições estão em [.claude/skills/README.md](.claude/skills/README.md).
- Estilo visual dos longos em teste: colagem de papel (`longform/render/collage.py`), a partir da referência que o Everson mandou em 07/12.

## Vídeos longos

- **Narrador desde 17/12/2026 (aprovado pelo Everson): Jett, do Gemini 3.8 Flash TTS**, com a direção e as regras em [longform/voices/NARRADOR.md](longform/voices/NARRADOR.md). Um bloco e um locutor só por trecho.
- **Formato Vox em 16:9 com narrador e música de fundo:** [longform/vox/README.md](longform/vox/README.md). Todo longo leva música própria a 20–30% do volume da voz (pedido do Everson, 17/12/2026). **Padrão definitivo dos longos desde 17/12/2026 (decisão do Everson: "Esse é nosso novo padrão definitivo").** Primeiro filme completo: `exile_full.py` (6:54). Objetos, transições e mundos prontos em `kit.py`; cada filme novo muda a história, os objetos e a ordem das transições. Publicar continua dependendo do OK dele.
- **Formato v2 desde 06/12/2026:** [longform/FORMATO.md](longform/FORMATO.md) (decisão do Everson depois da revisão crítica do #4). Substitui "manter o formato do #1". 3 longos por semana: segunda (série Steadfast Letters), quarta e sexta, às 10:00.

## Autonomia e melhoria contínua (pedido do Everson, 05/12/2026)

O Everson quer que Claude tenha autonomia e iniciativa em tudo que melhora o canal, sem esperar que ele sugira. Em toda sessão neste repositório:

- **Olhe a concorrência sempre.** Visite canais semelhantes, mesmo que nenhum seja igual ao nosso: outliers em vidiq.com/youtube-stats e outlierkit.com, páginas dos canais e as thumbnails (workflow "Imagens" com `yt:VIDEOID`, depois `longform/tools/feed_compare.py`). Anote o que achar em `longform/REFERENCIAS.md`.
- **Transforme o que achar em melhoria.** Pode ser uma regra, uma ferramenta, uma cena ou um ajuste de processo. Se a melhoria é reversível e cabe nas regras de marca e de orçamento, faça e conte depois, dizendo o que mudou e como desfazer. Registre em [MELHORIAS.md](MELHORIAS.md).
- **Peça antes só quando:** gastar dinheiro ou créditos além das regras, mudar horário ou legenda já aprovados, apagar conteúdo publicado, mexer nas linhas `cron` do `motor.yml` ou em `engine/state/`, ou quando a decisão for dele (conta, senha, conexão de ferramenta). Nesses casos, proponha com a recomendação pronta.
- **Sugira ferramentas e conexões** que somem (como o vidIQ), dizendo em uma linha o que cada uma destrava.
