# Vídeos longos (horizontais) · The Steadfast

**Padrão definitivo desde 17/12/2026: Vox × The Steadfast em 16:9, com narrador, música e efeitos gravados.** 3 por semana: segunda, quarta e sexta, 10:00.

| Leia | Para |
|---|---|
| [FORMATO.md](FORMATO.md) | as regras do formato |
| [vox/README.md](vox/README.md) | como se faz um filme, com as ferramentas |
| [voices/NARRADOR.md](voices/NARRADOR.md) | a voz (Jett) e como gravar |
| [ROTINA_SABADO.md](ROTINA_SABADO.md) · [ROTINA_MADRUGADA.md](ROTINA_MADRUGADA.md) | o plano com um ok, e a produção sozinha de madrugada |
| [plano/README.md](plano/README.md) | o arquivo da semana |
| [TITULOS_E_THUMBS.md](TITULOS_E_THUMBS.md) · [VARIEDADE.md](VARIEDADE.md) · [REFERENCIAS.md](REFERENCIAS.md) | título, thumbnail, variedade e concorrência |

Imagens: workflow "Imagens" → branch `assets`. Narração: workflow "Narração" (engine `gemini`) → branch `narracao`.

---

# Histórico: o sistema até 16/12/2026 (não usar em filme novo)

Serve aos longos #1 a #6: lista de cenas (`LIBRARY.md`), `render/`, vozes Chatterbox, Kokoro e Qwen3. Regras antigas em [historico/FORMATO_v2.md](historico/FORMATO_v2.md).

System for 8–15 min horizontal YouTube videos: script → narration → code-drawn scenes
(1920×1080) → sound effects on the words → render → upload through `engine/`.

- `pilot/script.json` — the ~70 s pilot (cold open of a long video).
- `voices/` — reference clips for voice cloning. Only voices we have the right to use:
  the current ones are synthetic (Kokoro, Apache-2.0), no real person.
- `tools/narrate.py` — Chatterbox (MIT) narration, one line at a time, on CPU.
- `tools/align.py` — faster-whisper word timings + per-line check (word error rate).
- `requests/*.json` — pushing one runs the **Narração** workflow; results land on the
  `narracao` branch (force-pushed, so audio never accumulates in history).
- `videos/vNN/` — one folder per video: `script.json` (the lines), `shots.json` (the shot list: since #3, a
  short file that `render/lib.py` turns into scenes; format in [LIBRARY.md](LIBRARY.md), "Lista de cenas"),
  `extra.py` only for the odd custom layer, `thumbs/`. #1 and #2 are hand-written `scenes.py` files.
- `render/` — the drawing kit (`lf.py`, `art.py`), the pilot's scenes (`pilot_scenes.py`),
  the renderer (`render.py`, 1920×1080 @ 30 fps via skia + ffmpeg) and `sound.py`
  (effects and the drone bed synthesized from scratch: nothing for Content ID to claim).

A video from its shot list (check first, then render in parallel parts):

```bash
python longform/render/render.py --video v03 --narr NARR_DIR --check      # retention warnings only
python longform/tools/overlap_check.py --video v03 --narr NARR_DIR       # text colliding with text (fix all)
python longform/render/render.py --video v03 --narr NARR_DIR --out --work work --part 0/2 &
python longform/render/render.py --video v03 --narr NARR_DIR --out --work work --part 1/2; wait
python longform/render/render.py --video v03 --narr NARR_DIR --concat --work work
```

Pilot render, from a narration folder (the `narracao` branch has one per voice):

```bash
pip install skia-python numpy soundfile librosa scipy
python longform/render/render.py --narr NARR_DIR --out pilot.mp4 --work work
python longform/render/sound.py --narr NARR_DIR --cues work/cues.json --out work/mix.wav
ffmpeg -i work/video_silent.mp4 -i work/mix.wav -map 0:v -map 1:a -c:v copy \
  -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k -shortest pilot.mp4
```

Measured on the pilot (CPU): Chatterbox takes 7–12 s of compute per second of speech
on a free GitHub runner (a 12 min video ≈ 1.5–2.5 h, or ~25 min split across 6 parallel
jobs); the renderer draws ~9 frames/s (a 12 min video ≈ 40 min).
