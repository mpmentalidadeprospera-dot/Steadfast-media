# Instruções do projeto

## Mapa do código (Graphify)

Este projeto usa o Graphify para economizar tokens: em vez de ler os arquivos um a um, consulte o mapa do código (funções, arquivos e como se ligam).

- **No início da sessão**, se `graphify-out/graph.json` não existir: instale com `pip install graphifyy` (na nuvem: `pip install --break-system-packages graphifyy`) e rode `graphify update .`. Leva segundos, roda local, sem IA e sem custo de tokens. A pasta `graphify-out/` não vai para o repositório.
- **Antes de procurar ou abrir arquivos** para entender o código, rode `graphify query "<pergunta>"`. A resposta mostra `src=<arquivo> loc=L<linha>`: leia só esses arquivos e trechos. Para a ligação entre duas partes use `graphify path "<A>" "<B>"`; para uma função ou conceito, `graphify explain "<nome>"`.
- `graphify-out/GRAPH_REPORT.md` é a visão geral (funções mais conectadas e grupos de arquivos). Leia só quando precisar de uma visão ampla do projeto.
- **Depois de mudar código**, rode `graphify update .` para o mapa acompanhar as mudanças.
- **Qualidade vem antes da economia:** o mapa só serve para localizar. Antes de mudar algo, leia o trecho real por inteiro e quem o chama; se o mapa não achar ou parecer desatualizado, procure nos arquivos normalmente. Testes e revisões nunca são cortados para economizar.

## Shorts

- **Formato padrão desde 16/12/2026 (decisão do Everson): Vox × The Steadfast**, em [shorts/vox/README.md](shorts/vox/README.md). História real contada com papel, tinta e dourado, gravuras recortadas, fonte em ouro e os efeitos gravados do `mixer.py`. Todo Short e Reel novo sai nele, com objeto, transições e som diferentes a cada vídeo. Os longos seguem a mesma identidade (só creme, preto e dourado; Newsreader e IM Fell).
- O código dos Shorts da série The Counter a partir da semana 2 está em `shorts/the_counter_w2/` (README explica as dependências, que ficam no planner `studio/`).
- **Base de toda produção de vídeo curto (Shorts, Reels, TikTok), desde 05/12/2026:** [shorts/REGRAS_RETENCAO.md](shorts/REGRAS_RETENCAO.md). São 7 regras de retenção (frase impossível de ignorar, visual chocante em 0,2 s, texto rápido sem explicação, final aberto, não concluir tudo, ritmo acelerado, padrões visuais), com metas medidas toda semana e checklist antes de renderizar. Nos longos, vale a adaptação no fim do arquivo.

## Skills e ferramentas de vídeo (07/12/2026)

- Skills de vídeo do projeto em `.claude/skills/` (ffmpeg-skill, shorts-from-long, sound-effects, hyperframes, three.js). O que entrou, o que ficou de fora e as edições estão em [.claude/skills/README.md](.claude/skills/README.md).

**Skill viral-instagram-reels (21/12/2026):** usar só no plano de sábado, para revisar ganchos, legendas e chamadas de compartilhamento dos Reels e diagnosticar os que foram mal. Não usar no filme do dia. Onde a skill divergir do padrão do Steadfast (visual, voz, formato Vox), vale o padrão. Se a skill não estiver disponível, seguir sem ela.

## Vídeos longos

- **Padrão definitivo desde 17/12/2026 (decisão do Everson: "Esse é nosso novo padrão definitivo"; e depois do filme completo: "Altere nossa máquina e nossos arquivos para esses padrões"): Vox × The Steadfast em 16:9, com narrador, música de fundo e efeitos gravados.** Regras em [longform/FORMATO.md](longform/FORMATO.md); técnica e ferramentas em [longform/vox/README.md](longform/vox/README.md). Filme de referência: `longform/vox/exile_full.py` (6:54).
- **Narrador:** Jett, do Gemini 3.8 Flash TTS, sempre com a direção de [longform/voices/NARRADOR.md](longform/voices/NARRADOR.md). Um bloco e um locutor só por trecho.
- **Música:** trilha própria a 20–30% do volume da voz, em todo longo.
- **Dias e hora:** segunda (série Steadfast Letters), quarta e sexta, às 10:00 de Brasília.
- **Quem faz o quê (pedido do Everson, 17/12/2026):** no sábado o Claude manda o plano e ele dá **um** ok; com esse ok, a madrugada de cada dia de postagem (03:17, com repescagem às 07:17) produz o filme, confere e põe na fila das 10:00 **sem pedir outra confirmação**. Passo a passo: [longform/ROTINA_SABADO.md](longform/ROTINA_SABADO.md) e [longform/ROTINA_MADRUGADA.md](longform/ROTINA_MADRUGADA.md). Sem o ok no arquivo do plano, nada é produzido nem publicado.
- Tudo que é anterior a 17/12 (traço, colagem, Chatterbox, Qwen3, `longform/render/`, `LIBRARY.md`) fica só como histórico. Não use em filme novo.

## Autonomia e melhoria contínua (pedido do Everson, 05/12/2026)

O Everson quer que Claude tenha autonomia e iniciativa em tudo que melhora o canal, sem esperar que ele sugira. Em toda sessão neste repositório:

- **Olhe a concorrência sempre.** Visite canais semelhantes, mesmo que nenhum seja igual ao nosso: outliers em vidiq.com/youtube-stats e outlierkit.com, páginas dos canais e as thumbnails (workflow "Imagens" com `yt:VIDEOID`, depois `longform/tools/feed_compare.py`). Anote o que achar em `longform/REFERENCIAS.md`.
- **Transforme o que achar em melhoria.** Pode ser uma regra, uma ferramenta, uma cena ou um ajuste de processo. Se a melhoria é reversível e cabe nas regras de marca e de orçamento, faça e conte depois, dizendo o que mudou e como desfazer. Registre em [MELHORIAS.md](MELHORIAS.md).
- **Peça antes só quando:** gastar dinheiro ou créditos além das regras, mudar horário ou legenda já aprovados, apagar conteúdo publicado, mexer nas linhas `cron` do `motor.yml` ou em `engine/state/`, ou quando a decisão for dele (conta, senha, conexão de ferramenta). Nesses casos, proponha com a recomendação pronta.
- **Sugira ferramentas e conexões** que somem (como o vidIQ), dizendo em uma linha o que cada uma destrava.
