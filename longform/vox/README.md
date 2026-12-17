# Vox × The Steadfast nos vídeos longos (16:9, com narrador e música)

Teste aprovável feito em 17/12/2026: **"The Exile"**, 47 s, `exile.py`. Mesma identidade dos Shorts (`shorts/vox/README.md`): só creme, preto-tinta e dourado, Newsreader e IM Fell, gravuras reais de domínio público. O que muda é que **a voz é o relógio**: cada gesto está preso à palavra que o narrador diz.

## Camadas de som (pedido do Everson, 17/12)

1. **Narrador** Jett ([../voices/NARRADOR.md](../voices/NARRADOR.md)), sempre na frente.
2. **Música de fundo** a 20–30% do volume da voz, que acompanha a história, recua quando ele fala e cresce nas pausas. Trilha própria (`score.py` + um arquivo de partitura por vídeo), tocada por instrumentos **gravados** da VSCO 2 Community Edition (CC0, `git clone https://github.com/sgossner/VSCO-2-CE`). Sem risco de reivindicação de direitos.
3. **Efeitos gravados** do `shorts/vox/mixer.py`, mais baixos do que nos Shorts.

`mix.py` mede tudo: porcentagem da música sob a fala e nas pausas, LUFS e pico. Meta: -14,5 LUFS, pico abaixo de -2 dBFS, cada palavra uns 7 dB acima de música + efeitos.

## Como produzir

```
pip install --break-system-packages skia-python opencv-python-headless scipy soundfile pocketsphinx
cd longform/vox
python3 align_words.py                              # tempo de cada palavra (voz em n16.wav, 16 kHz; troque o texto T)
VSCO=/caminho/VSCO-2-CE python3 score.py exile_score music.wav
python3 sheet.py exile folha.png 0,1.2,3.5 3 .33    # folha de quadros para revisar
python3 exile.py 0 2 & python3 exile.py 1 2 ; wait  # render em 2 núcleos (~3 min para 47 s)
python3 mix.py exile voz.wav music.wav mix.wav 32   # 32 de entrada dá ~22% medidos sob a fala e ~32% nas pausas
```

## Regras que funcionaram

- Na tela, só a palavra-chave da frase, nunca a narração inteira.
- Música em silêncio antes da pergunta ("nothing") e o primeiro acorde maior guardado para a última palavra.
- Objeto real por cena: mapa, água-forte de Roma (1636), moedas romanas, manuscrito dos Diálogos (Milão, C 90 inf.), Augusto de Prima Porta. A legenda do manuscrito diz "Dialogues" porque a página fotografada é do *De vita beata*, não da carta a Hélvia.
- A Quebra de Ouro vira a estátua estilhaçando, uma vez por vídeo.
