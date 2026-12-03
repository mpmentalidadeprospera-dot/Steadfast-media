#!/usr/bin/env python3
"""Join narrations made in parts (parallel jobs) into one, in order.

    python join_narr.py --out DIR PART1 PART2 ...

Each part is a folder from narrate.py + align.py (narration.wav, timings.json,
words.json, check.json). Parts after the first lose their 0.4 s lead-in; all times
are shifted so the result reads like a single narration.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import soundfile as sf

LEAD_IN_S = 0.4


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("parts", nargs="+", type=Path)
    args = ap.parse_args()
    audio, lines, words, checks, offset, sr = [], [], [], [], 0.0, None
    for i, part in enumerate(args.parts):
        wav, part_sr = sf.read(part / "narration.wav", dtype="float32")
        if wav.ndim > 1:
            wav = wav.mean(axis=1)
        sr = sr or part_sr
        if part_sr != sr:
            raise SystemExit(f"{part}: sample rate {part_sr} != {sr}")
        cut = 0.0 if i == 0 else LEAD_IN_S
        wav = wav[int(cut * sr):]
        shift = offset - cut
        t = json.loads((part / "timings.json").read_text())
        for ln in t["lines"]:
            ln = dict(ln)
            ln["start"], ln["end"] = round(ln["start"] + shift, 3), round(ln["end"] + shift, 3)
            lines.append(ln)
        if (part / "words.json").exists():
            for w in json.loads((part / "words.json").read_text()):
                if w["start"] + shift >= offset - 0.05 or i == 0:
                    words.append({**w, "start": round(w["start"] + shift, 3), "end": round(w["end"] + shift, 3)})
        if (part / "check.json").exists():
            checks += json.loads((part / "check.json").read_text()).get("lines", [])
        audio.append(wav)
        offset += len(wav) / sr
    args.out.mkdir(parents=True, exist_ok=True)
    full = np.concatenate(audio)
    sf.write(args.out / "narration.wav", full, sr)
    stats = {"sample_rate": sr, "duration_s": round(len(full) / sr, 2), "parts": [str(p) for p in args.parts]}
    (args.out / "timings.json").write_text(json.dumps({"stats": stats, "lines": lines}, indent=2))
    (args.out / "words.json").write_text(json.dumps(words, indent=1))
    wers = [c["wer"] for c in checks if c.get("wer") is not None]
    worst = sorted(checks, key=lambda c: -(c.get("wer") or 0))[:8]
    (args.out / "check.json").write_text(json.dumps({"mean_wer": round(float(np.mean(wers)), 3) if wers else None,
                                                     "worst": worst, "lines": checks}, indent=1))
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
