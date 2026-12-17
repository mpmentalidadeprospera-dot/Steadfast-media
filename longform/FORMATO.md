# Formato dos vídeos longos: Vox × The Steadfast (padrão definitivo desde 17/12/2026)

O Everson aprovou o teste ("Esse é nosso novo padrão definitivo") e depois o filme inteiro ("Ficou tudo excelente", "Os elementos, efeitos, TUDO FICOU INSANO"), e mandou passar a máquina e os arquivos para ele. Filme de referência: **"Rome Took Everything From Seneca. Except Two Things."** (`vox/exile_full.py`, 6:54). O formato anterior está em [historico/FORMATO_v2.md](historico/FORMATO_v2.md).

Como se faz: [vox/README.md](vox/README.md). Quando se faz: [ROTINA_SABADO.md](ROTINA_SABADO.md) e [ROTINA_MADRUGADA.md](ROTINA_MADRUGADA.md).

## 1. Identidade (não muda)

- **Três cores:** papel creme, preto-tinta e dourado. Nada de vermelho, verde, azul ou laranja.
- **Duas fontes:** Newsreader em tudo; IM Fell nas citações, legendas e viradas em itálico.
- **Dois mundos:** papel claro para a história; o preto da marca com ouro em neon para a virada.
- **Imagem real de museu** (domínio público ou CC0) em trama de gravura ou em ouro. Nunca imagem gerada por IA.
- **Estrela de 4 pontas**, caneta de luz, marca-texto dourado, risco a tinta.

## 2. História

- **6 a 8 minutos**, uma história real com começo, queda e volta, e um homem de hoje dentro dela. 850 a 1.050 palavras, em 8 a 10 blocos de 60 a 130 palavras.
- **Um símbolo atravessa o filme.** Em "The Exile" é o peso de pedra com a estrela: cai, fica no chão, volta para a mão. Quem perde uma frase entende pela imagem.
- **Os primeiros 5 s confirmam o clique:** a primeira frase entrega a promessa do título, e a imagem da thumbnail aparece logo no começo.
- **Promessa com loop aberto** até 0:50, o pedido de inscrição logo depois (retomando a palavra da promessa) e a primeira parte prometida antes de 1:30.
- **A virada que ninguém conta** no meio (a carta em que Sêneca implora). É ela que separa o nosso vídeo de um resumo.
- **"You":** perto do fim, a história vira um gesto que ele faz hoje, com papel e caneta.
- **Fim:** pedido de envio pessoal, chamada do próximo vídeo e a despedida fixa "Stay steadfast."
- **Nada inventado.** Todo fato conferido em fonte (Tácito, Cássio Dio, as cartas), citação exata de tradução em domínio público, e a dúvida dos historiadores aparece quando existe.

## 3. Voz, música e efeitos

- **Narrador Jett**, com a direção de [voices/NARRADOR.md](voices/NARRADOR.md). A emoção vem do texto: frase curta, `...` antes da virada, MAIÚSCULA na palavra que pesa, `<short pause>`, `<long pause>`, `<breath>`, pergunta direta.
- **A voz é o relógio:** cada gesto da tela nasce na palavra que ele diz.
- **Música própria a 20–30% da voz** em todo longo (pedido do Everson), tocada por instrumentos gravados. Ela acompanha a história, some antes da frase principal e guarda o primeiro acorde maior para a virada boa.
- **Efeitos gravados**, com o golpe 0,1 s depois da palavra que leva o peso.

## 4. Tela

- Só a **palavra-chave**, nunca a frase da narração.
- **Uma cena a cada 6 a 7 s**, em média; nenhuma parada por 3 s; a câmera sempre avança ou recua um pouco.
- **Objetos que agem:** balança que pende, carta que é riscada, moeda que gira, sombra que fica no papel quando ele vai embora.
- **Regra Zero:** cada filme traz objetos, transições, símbolo e tom musical diferentes dos 3 anteriores ([VARIEDADE.md](VARIEDADE.md)). `vox/kit.py` é ponto de partida, não molde.

## 5. Séries, playlists e agenda

- **Segunda: Steadfast Letters**, uma carta estoica lida para a vida de hoje. Playlists `["Steadfast Letters", "Seneca | Stoic Philosophy"]`. A assinatura da abertura leva o nome da série, e a despedida é "Until the next letter. Stay steadfast."
- **Quarta e sexta:** os outros formatos do catálogo em [VARIEDADE.md](VARIEDADE.md). Playlist `"<Filósofo> | Stoic Philosophy"`.
- **10:00 de Brasília**, só no YouTube. Os 2 Shorts-ponte de cada longo saem no dia e no dia seguinte.
- Título e thumbnail: [TITULOS_E_THUMBS.md](TITULOS_E_THUMBS.md).

## 6. Porteira de qualidade (sem ninguém olhando)

Como a madrugada publica sem confirmação, o filme só entra na fila se passar nas duas:

1. **`vox/tools/gate.py`:** 1080p, menos de 100 MB, -16 a -13 LUFS, pico abaixo de -1 dBFS, música entre 15 e 32% da voz, nenhuma tela preta nem 3 s parados, nenhuma cor fora da marca.
2. **Olho crítico na folha de quadros** (um quadro a cada 2 s): texto sobre texto, palavra na cena errada, objeto cortado, rosto tapado, figura sem sentido.

Não passou e não deu para corrigir até 09:30? O dia fica sem longo (`pulado`, com o motivo) e o Everson é avisado. Melhor pular do que publicar um vídeo fraco.

## Como medir

Retenção aos 0:30, 1:00 e no meio, CTR, de onde vêm as views e inscritos por vídeo, contra os longos #1 a #6. Referência do #1: 52% aos 0:30, 41% em 1:00, média de 24% do vídeo. Só concluir com 3+ dias no ar.
