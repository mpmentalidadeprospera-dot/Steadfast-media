#!/usr/bin/env python3
"""Narrate a script one line at a time, with Chatterbox (MIT, default) or Kokoro (Apache-2.0, --engine kokoro).

    python narrate.py --script longform/pilot/script.json --out out/default
    python narrate.py --script ... --ref longform/voices/ref_bm_lewis.wav --out out/lewis
    python narrate.py --script ... --engine kokoro --voice am_fenrir --speed 0.92 --out out/fenrir

Kokoro reads "say_kokoro" when a line has it, else the on-screen text without quote marks (its own G2P knows
"Stoic"; the "say" spellings like "Stowick" are tuned for Chatterbox).

Writes, in --out:
  lines/<id>.wav     each line, trimmed of leading/trailing silence
  narration.wav      all lines joined with the script's pauses
  timings.json       start/end of every line inside narration.wav + speed stats

Runs on CPU (GitHub Actions has no GPU); the model downloads from Hugging Face.
"""

from __future__ import annotations

import argparse
import json
import os
import time
from pathlib import Path

import numpy as np
import soundfile as sf
import torch

LEAD_IN_S = 0.4


def trim(wav: np.ndarray, sr: int) -> np.ndarray:
    import librosa

    trimmed, _ = librosa.effects.trim(wav, top_db=38, frame_length=1024, hop_length=256)
    pad = np.zeros(int(0.05 * sr), dtype=np.float32)
    return np.concatenate([pad, trimmed, pad])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ref", default=None, help="reference clip to clone (optional)")
    ap.add_argument("--exaggeration", type=float, default=0.5)
    ap.add_argument("--cfg", type=float, default=0.45)
    ap.add_argument("--temperature", type=float, default=0.8)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--engine", default="chatterbox", choices=["chatterbox", "kokoro"])
    ap.add_argument("--voice", default="am_michael", help="Kokoro voice (a* = American, b* = British); 'x,y' blends")
    ap.add_argument("--speed", type=float, default=1.0, help="Kokoro speaking speed")
    args = ap.parse_args()

    torch.set_num_threads(os.cpu_count() or 4)
    t0 = time.time()
    if args.engine == "kokoro":
        from kokoro import KPipeline

        pipe = KPipeline(lang_code=args.voice.split(",")[0][0])
        sr = 24000

        def speak(line):
            text = line.get("say_kokoro") or line["text"].replace("“", "").replace("”", "").replace("…", "").strip()
            chunks = []
            for r in pipe(text, voice=args.voice, speed=args.speed, split_pattern=None):
                a = r.audio if hasattr(r, "audio") else r[2]
                chunks.append(a.cpu().numpy() if hasattr(a, "cpu") else np.asarray(a))
            return np.concatenate(chunks).astype(np.float32)
    else:
        from chatterbox.tts import ChatterboxTTS

        model = ChatterboxTTS.from_pretrained(device="cpu")
        sr = model.sr

        def speak(line):
            wav = model.generate(line.get("say", line["text"]), audio_prompt_path=args.ref,
                                 exaggeration=args.exaggeration, cfg_weight=args.cfg, temperature=args.temperature)
            return wav.squeeze(0).cpu().numpy().astype(np.float32)
    load_s = time.time() - t0

    script = json.loads(Path(args.script).read_text(encoding="utf-8"))
    out = Path(args.out)
    (out / "lines").mkdir(parents=True, exist_ok=True)

    pieces: list[np.ndarray] = [np.zeros(int(LEAD_IN_S * sr), dtype=np.float32)]
    cursor = LEAD_IN_S
    timings = []
    gen_s = 0.0
    for i, line in enumerate(script["lines"]):
        torch.manual_seed(args.seed + i)
        t1 = time.time()
        wav = speak(line)
        gen_s += time.time() - t1
        audio = trim(wav, sr)
        sf.write(out / "lines" / f"{line['id']}.wav", audio, sr)
        dur = len(audio) / sr
        entry = {"id": line["id"], "text": line["text"], "start": round(cursor, 3), "end": round(cursor + dur, 3)}
        if "say" in line:
            entry["say"] = line["say"]
        timings.append(entry)
        pieces.append(audio)
        pause = float(line.get("pause_after", 0.4))
        pieces.append(np.zeros(int(pause * sr), dtype=np.float32))
        cursor += dur + pause
        print(f"{line['id']}: {dur:.2f}s audio in {time.time() - t1:.1f}s", flush=True)

    narration = np.concatenate(pieces)
    peak = float(np.max(np.abs(narration))) or 1.0
    narration = (narration / peak * 0.89).astype(np.float32)
    sf.write(out / "narration.wav", narration, sr)
    total_audio = sum(t["end"] - t["start"] for t in timings)
    stats = {
        "voice": (f"kokoro:{args.voice}@{args.speed}" if args.engine == "kokoro"
                  else (Path(args.ref).stem if args.ref else "chatterbox-default")),
        "sample_rate": sr,
        "duration_s": round(len(narration) / sr, 2),
        "model_load_s": round(load_s, 1),
        "generation_s": round(gen_s, 1),
        "seconds_of_compute_per_second_of_audio": round(gen_s / max(total_audio, 0.1), 2),
        "settings": {"exaggeration": args.exaggeration, "cfg_weight": args.cfg, "temperature": args.temperature},
    }
    (out / "timings.json").write_text(json.dumps({"stats": stats, "lines": timings}, indent=2), encoding="utf-8")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
