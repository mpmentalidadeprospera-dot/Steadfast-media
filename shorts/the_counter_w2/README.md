# The Counter, semana 2 (Reps 08–13, 07–12/12/2026)

Shorts verticais (1080×1920, 30 fps) no formato caneta de luz, com a casca da série The Counter ajustada pelas métricas da semana 1
(`tc_shell2.py`): segunda virada visual perto dos 10 s, citação por cima da cena em movimento, chamada final curta
("Send it to him.", ~1,6 s), 18–22 s no total.

**05/12/2026:** aplicada a regra 2 de [../REGRAS_RETENCAO.md](../REGRAS_RETENCAO.md). O contador vira em 0,25 s (`T_RESET`) e a contagem começa em 0,7 s (`RUN`), embaixo do gancho. Antes eram 3 s de quadro parado. As 6 Reps foram re-renderizadas e trocadas na fila, com um impacto sonoro no quadro 0 (`tc_w2_audio.py`) e o encode final mais claro (filtros em `../REGRAS_RETENCAO.md`, "O que mata um Short").

| Arquivo | O que é |
|---|---|
| `tc_shell2.py` | casca v2: `init_shell2`, `shell_text2`, `schedule()` (tempos que cumprem a regra de leitura) |
| `tc_w2.py` | peças comuns da semana: sala, IK da mão, figura numa altura (`FigY`), render e prévia |
| `tc_w2_audio.py` | trilha de cada rep (sem voz): uma paleta por rep |
| `tc_ep08_alone.py` … `tc_ep13_saturdays.py` | os 6 reps |
| `render_all.sh` | renderiza todos em fila (2 workers) |

Dependências (ficam no planner, `studio/`): `tc_shell.py`, `w48_kit.py`, `w48_audio_kit.py`, `w47_kit.py`, `w47_audio_kit.py`,
`w45_text.py`, `w45_reel13p_poses.py`, `w44_reel10_boy.py`, `w44_reel10v2_boy.py`, `lightpaint_figures2/3/5.py`,
`lightpaint_encode.py`, `qc_frames.py`, e as fontes em `/home/claude/steadfast/fonts/` (Newsreader instanciada + IM Fell).
Salve tudo lado a lado em `/home/claude/steadfast/` (os `.py.txt` do planner viram `.py`).

```bash
python3 tc_w2_audio.py tc_ep08_alone out/tc_ep08_alone.wav
python3 lightpaint_encode.py tc_ep08_alone /abs/out/tc_ep08_alone.mp4 /abs/out/tc_ep08_alone.wav
ffmpeg -i out/tc_ep08_alone.mp4 -c:v libx264 -preset medium -crf 23 -c:a aac -b:a 192k -ar 48000 -movflags +faststart final.mp4
```
