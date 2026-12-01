# Long-form (horizontal) — The Steadfast

System for 8–15 min horizontal YouTube videos: script → narration → code-drawn scenes
(1920×1080) → sound effects on the words → render → upload through `engine/`.

- `pilot/script.json` — the ~70 s pilot (cold open of a long video).
- `voices/` — reference clips for voice cloning. Only voices we have the right to use:
  the current ones are synthetic (Kokoro, Apache-2.0), no real person.
- `tools/narrate.py` — Chatterbox (MIT) narration, one line at a time, on CPU.
- `tools/align.py` — faster-whisper word timings + per-line check (word error rate).
- `requests/*.json` — pushing one runs the **Narração** workflow; results land on the
  `narracao` branch (force-pushed, so audio never accumulates in history).
- `render/` — the drawing kit (`lf.py`, `art.py`), the pilot's scenes (`pilot_scenes.py`),
  the renderer (`render.py`, 1920×1080 @ 30 fps via skia + ffmpeg) and `sound.py`
  (effects and the drone bed synthesized from scratch: nothing for Content ID to claim).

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
