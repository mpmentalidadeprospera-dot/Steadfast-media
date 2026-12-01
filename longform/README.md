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
