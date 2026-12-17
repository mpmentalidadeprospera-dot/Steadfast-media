# Vox × The Steadfast nos vídeos longos (16:9, com narrador e música)

**Padrão definitivo dos longos desde 17/12/2026 (decisão do Everson).** Primeiro trecho aprovado: "The Exile", 47 s, `exile.py`. Mesma identidade dos Shorts (`shorts/vox/README.md`): só creme, preto-tinta e dourado, Newsreader e IM Fell, gravuras reais de domínio público. O que muda é que **a voz é o relógio**: cada gesto está preso à palavra que o narrador diz.

## Camadas de som (pedido do Everson, 17/12)

1. **Narrador** Jett ([../voices/NARRADOR.md](../voices/NARRADOR.md)), sempre na frente.
2. **Música de fundo** a 20–30% do volume da voz, que acompanha a história, recua quando ele fala e cresce nas pausas. Trilha própria (`score.py` + um arquivo de partitura por vídeo), tocada por instrumentos **gravados** da VSCO 2 Community Edition (CC0, `git clone https://github.com/sgossner/VSCO-2-CE`). Sem risco de reivindicação de direitos.
3. **Efeitos gravados** do `shorts/vox/mixer.py`, mais baixos do que nos Shorts.

`mix.py` mede tudo: porcentagem da música sob a fala e nas pausas, LUFS e pico. Meta: -14,5 LUFS, pico abaixo de -2 dBFS, cada palavra uns 7 dB acima de música + efeitos.

## Como produzir um filme novo

`exile.py` e `exile_full.py` são a referência; filme novo nasce de `_modelo.py` e usa `film.py` (relógio das palavras, montagem, câmera, efeitos). Nomes: `fNN_<nome>` para roteiro, módulo e áudio.

```
tools/setup.sh                                          # bibliotecas e instrumentos (VSCO 2 CE, CC0); uma vez por sessão
python3 tools/script.py <filme>                         # palavras e duração prevista de cada bloco
python3 tools/voice_in.py <filme> <pasta dos p1.wav…>    # alinha cada palavra, confere a leitura, guarda em audio/
python3 tools/cutout.py foto.jpg <nome> x0,y0,x1,y1      # recorte de objeto de museu (--coin para moedas)
cp _modelo.py <filme>.py                                # cenas, montagem, efeitos e trilha
python3 sheet.py <filme> folha.png 1,3,5,7 4 .25         # folha de quadros, bloco a bloco
python3 tools/audit.py <filme>                          # palavra na cena errada, cena que quebra, cena longa
VSCO=... tools/finish.sh <filme> <pasta> &              # voz → render → trilha → mixagem → encode → porteira (~45 min para 7 min)
python3 tools/gate.py <filme> final.mp4 mix.json         # a porteira sozinha
```

Pronúncia de nome próprio que falte: `tools/pron.json`. Plano da semana: `tools/plan.py`. Narração pela nuvem: `tools/narrate_gemini.py`.

## Regras que funcionaram

- Na tela, só a palavra-chave da frase, nunca a narração inteira.
- Música em silêncio antes da pergunta ("nothing") e o primeiro acorde maior guardado para a última palavra.
- Objeto real por cena: mapa, água-forte de Roma (1636), moedas romanas, manuscrito dos Diálogos (Milão, C 90 inf.), Augusto de Prima Porta. A legenda do manuscrito diz "Dialogues" porque a página fotografada é do *De vita beata*, não da carta a Hélvia.
- A Quebra de Ouro vira a estátua estilhaçando, uma vez por vídeo.

## Filme completo (referência de produção): `exile_full.py`, 6:54

"Rome Took Everything From Seneca. Except Two Things.": a abertura aprovada (`exile.py`) sem mudanças, mais 9 blocos de narração, 59 cenas e 12 tipos de transição. Cada arquivo tem um papel:

| Arquivo | O que faz |
|---|---|
| `scripts/exile_full.md` | roteiro com as marcas de voz, fontes conferidas, título, descrição e capítulos |
| `kit.py` | objetos reutilizáveis (peso com a estrela, roda da Fortuna, balança, lápide, envelope, etiqueta, celular, cera, traços de contagem), recortes de museu em papel ou em ouro, transições (página, tiras, câmera, íris de estrela, folha puxada, quadro que cai, queima) |
| `exile_full.py` | as cenas e a tabela de montagem `edit()`: início, cena, papel ou escuro, transição |
| `exile_full_cues.py` | som: cada transição traz o seu, cada objeto pousa com o seu |
| `exile_full_score.py` | trilha própria em um tom só: ré menor no exílio, fá para a mãe, ré maior só quando algo é dele de verdade |
| `voice_join.py` | junta os blocos da voz no relógio do filme, com o mesmo corpo e volume (até 3 dB por faixa) |
| `exile_thumbs.py` | as 3 thumbnails |

Ordem: roteiro → Jett por blocos de 60 a 130 palavras → alinhamento palavra a palavra → cenas → folhas de quadros a cada 1,9 s → trilha → mixagem → render em 8 partes, 2 por vez (a mixagem de 7 min usa ~4 GB: rode depois do render, nunca junto).

O que aprendemos neste filme:

- **Um símbolo que atravessa o filme.** "A segunda coisa" é um peso de pedra com a nossa estrela: ele cai, fica no chão, e volta para a mão. Quem perde uma frase entende pela imagem.
- **A câmera nunca para:** cada cena tem um avanço ou recuo lento de 3,4%, menos a assinatura e a tela final.
- **Impacto não cai em cima da palavra que leva o peso.** O golpe entra 0,1 s depois, senão cobre "life", "refuses", "back".
- **Voz:** os blocos saem com altura diferente (110 a 135 Hz). O bloco colado na abertura foi regravado até ficar perto dela.
- No AI Studio, o botão Run muda de altura quando a barra de download aparece. Confira o texto e a duração do player antes de baixar.
