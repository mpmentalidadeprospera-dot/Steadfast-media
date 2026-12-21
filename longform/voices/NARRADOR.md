# Narrador do canal (aprovado pelo Everson em 17/12/2026)

**Voz: Jett**, do Gemini 3.8 Flash TTS (Google AI Studio, `aistudio.google.com/generate-speech`, uso gratuito sem chave paga). Substitui as vozes anteriores nos vídeos longos.

O que o Everson disse da amostra aprovada: "sensacional"; trabalha a intensidade da frase, acelera no tempo certo e dá para ouvir a respiração.

## Direção aprovada (campo Style)

```
commanding and energetic, rich vocal modulation, strong emphasis, dramatic pauses, full of conviction
```

## Regras

- **Um bloco e um locutor só por trecho.** Dividir em falas com estilos diferentes, alternando Speaker 1 e Speaker 2 (mesmo com a mesma voz), muda um pouco o timbre. Ele percebeu.
- **A emoção vem do texto:** frases curtas, `...` antes da virada, MAIÚSCULA na palavra que leva o peso, `<short pause>`, `<long pause>` e `<breath>`. Pergunta direta a quem assiste.
- **Não use** "intimate", "hushed", "tender" ou "unhurried" para o trecho inteiro: saiu melancólico e monótono.
- **Nada de voz mais grave que o Jett:** ele não gosta de voz muito grave para a narração do nicho. Reservas não testadas: Daro e Ludo ("confident and clear", tom low).
- Nunca vincule uma chave com cobrança. A única chave permitida é a gratuita, de um projeto **sem faturamento**, criada e guardada pelo Everson (abaixo).
- Todo áudio leva a marca d'água inaudível SynthID.

## Gravar pela nuvem (não depende do computador)

`vox/tools/narrate_gemini.py` roda no workflow Narração com o secret `GEMINI_API_KEY` e grava `p1.wav`, `p2.wav`... na branch `narracao`. Pedido: `requests/<filme>.json` com `{"variants": [{"name": "<filme>", "engine": "gemini", "blocks": ""}]}` (`"blocks": "2,5"` regrava só esses).

**Situação em 17/12/2026 (16:59): chave criada e secret `GEMINI_API_KEY` no GitHub; teste do bloco 1 do The Exile passou (voz `en-us-jett`, 22 s, sem cobrança).** A voz da API sai um pouco mais aguda e rápida que a do AI Studio (147 Hz e 175 palavras/min, contra 126 Hz e 162), fora da faixa de 110 a 135 Hz. O Everson ouviu e aprovou: "está diferente, mas ainda está bom". A API passa a ser o caminho padrão. **Regra: nunca misture blocos da API com blocos do AI Studio no mesmo filme.** Cota grátis esgotada responde 429 e não cobra.

**Cota grátis (medida em 21/12/2026): 10 pedidos por dia** no `gemini-3.8-flash-tts` (o erro 429 diz "limit: 10 requests per day on Free Tier"). Um filme tem 9 blocos, então **dá um filme por dia**. A cota zera às 05:00 de Brasília (meia-noite do Pacífico). Regravar um bloco gasta um pedido do dia. Por isso o sábado grava o filme de segunda, e as narrações de quarta e sexta saem na segunda e na terça (ou no dia anterior de cada filme), sempre depois das 05:00.

## Gravar pelo AI Studio (reserva, precisa do computador dele ligado)

1. Chrome do computador dele, aba nova em `aistudio.google.com/generate-speech` (a conta Google dele já está conectada; ~10 s para carregar).
2. "Create new dialog" → botão **Style**: cole a direção aprovada, Escape → cartão do locutor (Speaker settings): busque **Jett** e escolha → feche o painel.
3. Para cada bloco: clique no texto, selecione tudo, cole o bloco, **Run**, espere 20 a 30 s, confira o texto e a duração do player, **Download**. O botão Run sobe quando aparece a barra de download do Chrome: tire um retrato da tela antes de clicar de novo.
4. Os arquivos caem em Downloads como `Generated Audio <mês> <dia>, <ano> - <hh>_<mm>AM.wav` (um segundo no mesmo minuto leva ` (1)`). **Pegue só esses arquivos, pelo nome.** A pasta Downloads tem documentos particulares dele: não liste nem abra mais nada.
5. `python3 vox/tools/voice_in.py <filme> <pasta com p1.wav, p2.wav...>`.

## Roteiro de referência (versão escolhida pelo Everson: a mesma direção, com `<breath>` marcado)

Ele escolheu esta porque ficou equilibrada: narra bem as perguntas e respeita as pausas. Áudio guardado em `longform/vox/audio/exile_jett.flac`.

```
Rome. The year is forty-one. <short pause> A man walks down to the harbor... <breath> and he is NOT coming back. They took his money. They took his POWER. And now... they take his HOME. <breath> His crime? Nobody can really say. His sentence? <short pause> Eight years... on a barren rock called Corsica. <breath> So let me ask you something. What does a man do... when there is NOTHING left to take? <long pause> He picks up a pen. <breath> And he writes to the one person who is hurting MORE than he is. <short pause> His mother. <breath> He tells her that two things will go with him, wherever he goes. Not the house. Not the title. <breath> Two things that NO emperor... <short pause> has ever managed to exile.
```
