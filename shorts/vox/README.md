# Vox × The Steadfast: o formato padrão dos Shorts e Reels (desde 16/12/2026)

Decisão do Everson (16/12/2026): motion graphics no estilo "história Vox" com as cores e fontes da marca. Ele aprovou o teste da fonte dourada explodindo e o storyboard do Sêneca ("ficou super bacana"). Substitui a caneta de luz como padrão. Os longos usam a mesma identidade desde 17/12/2026, com narrador e música ([../../longform/FORMATO.md](../../longform/FORMATO.md)); o #6, em vermelho, verde e laranja, foi recusado por não ter a ver com a marca.

## O que é fixo (a identidade)

- **Só três cores:** papel creme, preto-tinta e dourado (`CREAM`, `INK`, `GOLD`/`NEON`). Nada de vermelho, verde, azul ou laranja; fogo e brasa saem em dourado-âmbar.
- **Fontes:** Newsreader em tudo, IM Fell só nas citações e legendas de gravura. Nada de monoespaçada.
- **Dois mundos:** papel claro (a história) e o preto da marca com neon dourado (a virada e a citação).
- **Uma palavra em ouro por virada.** A Quebra de Ouro (a palavra explode, o papel queima, os cacos voltam em neon) é usada no máximo uma vez por vídeo, e não em todo vídeo.
- **Assinaturas:** estrela de 4 pontas, caneta de luz que traça rotas e desenha figuras, marca-texto dourado, riscos a tinta.
- **Imagens reais** (domínio público ou CC0) em preto e branco com trama de gravura (`cut(..., hatch=.55)`), borda de papel branco e sombra. Nunca imagem gerada por IA.
- **Sem narração.**

## A estrutura (17 a 19 s)

1. **Gancho no quadro 0** (inteiro): a dor do homem de hoje, com um número. Algo muda até 0,2 s.
2. **A mesma dor há 2 mil anos:** data, personagem e um objeto real (mapa, cartas, lâmpada).
3. **O detalhe que ninguém conta**, com a fonte antiga conferida.
4. **Virada no escuro:** uma palavra em ouro.
5. **Citação curta**, exata, com crédito na tela.
6. **Pergunta ou ordem curta que emenda no quadro 0** (o último quadro é igual ao primeiro).

Tempo de leitura: 0,5 s + 0,27 s por palavra, contado do fim da entrada de cada bloco.

## O que muda de um vídeo para outro (Regra Zero)

| Vídeo | Objeto | Transições | Efeito de fonte | Som |
|---|---|---|---|---|
| 01 Três coisas (17/12) | mapa do exílio | quebra de ouro, folha jogada na mesa, mergulho no mapa, tinta que se espalha, luz que abre | tinta vira ouro e explode; pó de ouro que escreve | cacos, sino grave, ré menor |
| 02 Dia 9 (18/12) | cartas lacradas | carta dobrada, chuva de cartas, pilha queimando, folha jogada | número que rola; "Unread." em brasa | contagem, papel, fogo, mi menor |
| 03 A lâmpada (19/12) | recibo, catálogo de museu, lâmpada | papel rasgado ao meio, página virada, escuro que fecha na chama, luz que abre | contador de preço; "It didn't." quando a chama apaga | impressora, moeda, sopro, dó menor |
| 04 Dez minutos (21/12) | celular a tinta, espelho de mão de bronze | tela do celular que vira a cena, íris no disco do espelho, página puxada para baixo, clarão dourado | relógio "0:00 alone" e notificações que empilham; "bad man!" em neon | notificações, vidro, fá menor |
| 05 A porta fechada (22/12) | porta de Sêneca a tinta (folhas com cravos e argolas), Sêneca em ouro lá dentro, áureo de Nero | o quadro abre como porta dupla, áureo gigante que rola por cima, duas folhas escuras fecham numa linha de luz, fresta de luz que abre o escuro | tiras de Tácito empurradas por baixo da porta; o "124" montado com 124 cartas | porta batendo, três batidas sem resposta, moedas, carimbo, sol menor |
| 06 Ele saiu (23/12) | planta de casa romana a tinta com o quarto dela aceso, pegadas, Epicteto (edição de 1889) | a cena enrola como planta no rolo, a cena encolhe para dentro de um cômodo, a casa apaga cômodo por cômodo, o papel volta cômodo por cômodo | "naturally." acende letra por letra como lamparinas; o nome do cômodo apaga letra por letra quando a pessoa sai | passos, lamparina, coração, lá menor |
| 07 A estátua (24/12) | jovem de mármore de estela funerária (c. 380 a.C.), torso de mármore (séc. II), tábua de mármore com a citação | a câmera gira em volta da estátua (cubo), pó de mármore varre o quadro, rachaduras de ouro saem da palavra e o quadro apaga em pedaços, o escuro quebra e cai | letras cinzeladas na pedra; "statue," dourada dentro do corte; a estátua racha no compasso com ouro dentro | pedra rachando, cinzel, cacos, si menor |
| 08 Pão duro (25/12) | pão redondo de 8 cunhas a tinta (feito a partir do pão carbonizado de Pompeia: não há foto PD/CC0), folha de calendário "17 DECEMBER", velas de cera e figurinhas de barro a tinta, gorros de liberto, Sêneca (Vorsterman) | o quadro quebra nas 8 cunhas do pão, a página derrete como vela, pano grosso que varre, a página esfarela em migalhas, vapor de pão que sobe e limpa | data carimbada; mordida no "hard" dourado; a pergunta final esfarela letra por letra | migalhas, gotas de cera, pano, fá sustenido menor |
| 09 O quarto copo (26/12) | taça de vinho a tinta que enche de ouro, olhos que piscam juntos no compasso, kantharos de terracota (310–280 a.C., AIC 183), Sêneca | vinho dourado que sobe e cobre o quadro, câmera bêbada que gira e chicoteia, gota que cai e abre o escuro em anéis, estrela de 4 pontas que abre o papel | as palavras da multidão balançam como bêbados e "different" em ouro fica parado e acalma as outras; o fim rola para dentro do gancho | brindes de vidro subindo de tom, vinho derramado, si bemol maior festivo caindo em si bemol menor |

Próximos objetos: moeda romana, jornal, tabuinha de cera, planta de casa, balança, dados, ampulheta, selo postal.

## Como produzir

```
pip install --break-system-packages skia-python opencv-python-headless scipy soundfile
cd shorts/vox
python3 sheet.py s02_day_nine folha.png 0,1.2,3.5,5.5 8      # folha de quadros para revisar
python3 s02_day_nine.py 0 2 & python3 s02_day_nine.py 1 2 ; wait   # render em 2 núcleos (~2 min)
python3 mixer.py s02_day_nine                                  # som
./final.sh s02_day_nine final.mp4                              # junta, -15 LUFS, pico abaixo de -2 dBFS
python3 ../check_start.py final.mp4                            # tem que dar ok
```

- `vox.py`: biblioteca (papel, mapa, gravura, fontes, ouro, transições). Cada vídeo é um módulo com `frame(t)`, `DUR`, `CUES`, `BED` e `PULSE`.
- `mixer.py`: efeitos **gravados** (CC0, skill sound-effects) com o ataque no quadro certo e volume percebido igualado; por baixo, a nossa trilha de cordas e pulsos que sempre caem nos cortes. O Everson pediu para continuar melhorando os barulhos.
- Recorte de estátua: `rembg` (`isnet-general-use`), salvar em `assets/`.

## Como medir

`format: "vox-history"` na fila. Comparar com os Reps 08–13 da The Counter: gancho (mediana 42%), chegam ao fim (~20%) e compartilhamentos (~0). Só concluir com 3+ dias no ar.

## Publicação (desde 17/12/2026)

Instagram e YouTube pelo motor (`engine/queue/`, com `instagram.enabled: true`); TikTok pelo Metricool, **só a rede `tiktok`** (se o Instagram ficar nos dois, sai duplicado). Se a Meta voltar a responder "API access blocked", ponha `"enabled": false` no Instagram da fila e só então agende o reel pelo Metricool.
