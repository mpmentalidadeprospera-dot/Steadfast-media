# Thumbnails do longo #6 (The Best Revenge Marcus Aurelius Ever Wrote Down)

- Rosto: cabeça de bronze da estátua equestre de Marco Aurélio (Museus Capitolinos), foto de Wilfredo Rodríguez, Wikimedia Commons, CC0 (https://commons.wikimedia.org/wiki/File:Ancient_statue_of_emperor_Marcus_Aurelius.jpg). Branch `assets`, img/wc-145689130; recorte com `tools/cutouts.py cut`.
- Fonte: Permanent Marker (Apache-2.0), do pacote npm `@fontsource/permanent-marker` (convertida de WOFF para TTF com fontTools).
- A (em uso): rosto no centro, fundo vermelho, punho cerrado em traço, "NOT LIKE HIM." em branco.
- B: rosto à direita, "DON'T / GET EVEN." (branco e amarelo).
- C: fundo quase preto, "NOT LIKE HIM." em vermelho, sem punho.
- Gerar de novo: `python3 make_thumbs.py ../../../assets/wc-145689130/cutout.png PermanentMarker.ttf .`
