#!/usr/bin/env python3
"""Format v2 voice (06/12/2026): assemble the narration from the parallel parts, line by line in script order,
and give it the delivery the format asks for: slower (target words per minute), a little deeper and warmer,
quotes slower still with a touch of room, and the script's pauses.

    python voice_v2.py --script videos/v04b/script.json --out NARR_DIR PART_DIR [PART_DIR ...]

PART_DIR = a folder from narrate.py + align.py (lines/<id>.wav, timings.json, words.json, check.json).
Lines with "voice": "quote" in the script are the quotes. Writes narration.wav, timings.json, words.json and
check.json in --out, in the same shape join_narr.py writes, so render.py and sound.py read it as usual.
Needs ffmpeg with the rubberband filter.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

LEAD_IN_S = 0.4


def process(wav: Path, sr: int, pitch_st: float, tempo: float, quote: bool) -> np.ndarray:
    chain = [f"rubberband=pitch={2 ** (pitch_st / 12):.5f}:tempo={tempo:.4f}:transients=smooth:window=long",
             "bass=g=2.5:f=150:w=0.8", "treble=g=-1.2:f=7000"]
    if quote:
        chain.append("aecho=0.85:0.6:38|67:0.16|0.10")
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "o.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-af", ",".join(chain), "-ar", str(sr), "-ac", "1",
                        str(out)], check=True)
        x, _ = sf.read(out, dtype="float32")
    return x


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--wpm", type=float, default=140.0)
    ap.add_argument("--quote-wpm", type=float, default=122.0)
    ap.add_argument("--pitch", type=float, default=-1.5, help="semitones")
    ap.add_argument("parts", nargs="+", type=Path)
    a = ap.parse_args()
    script = json.loads(a.script.read_text())
    src, sr = {}, None
    checks = {}
    for part in a.parts:
        t = json.loads((part / "timings.json").read_text())
        sr = sr or t["stats"]["sample_rate"]
        words = json.loads((part / "words.json").read_text()) if (part / "words.json").exists() else []
        for ln in t["lines"]:
            mine = [w for w in words if ln["start"] - 0.1 <= (w["start"] + w["end"]) / 2 <= ln["end"] + 0.1]
            src[ln["id"]] = {"wav": part / "lines" / f"{ln['id']}.wav", "dur": ln["end"] - ln["start"],
                             "words": [{**w, "start": w["start"] - ln["start"], "end": w["end"] - ln["start"]} for w in mine]}
        if (part / "check.json").exists():
            for c in json.loads((part / "check.json").read_text()).get("lines", []):
                checks[c["id"]] = c
    missing = [ln["id"] for ln in script["lines"] if ln["id"] not in src]
    if missing:
        raise SystemExit(f"linhas sem áudio: {missing}")
    rate = {}
    for kind in ("narr", "quote"):
        ls = [ln for ln in script["lines"] if (ln.get("voice") == "quote") == (kind == "quote")]
        if ls:
            w = sum(len(ln["text"].split()) for ln in ls)
            d = sum(src[ln["id"]]["dur"] for ln in ls)
            rate[kind] = w / d * 60
    target = {"narr": a.wpm, "quote": a.quote_wpm}
    tempo = {k: float(np.clip(target[k] / v, 0.72, 1.05)) for k, v in rate.items()}
    pieces = [np.zeros(int(LEAD_IN_S * sr), np.float32)]
    cursor, lines, words, new_checks = LEAD_IN_S, [], [], []
    for ln in script["lines"]:
        kind = "quote" if ln.get("voice") == "quote" else "narr"
        x = process(src[ln["id"]]["wav"], sr, a.pitch, tempo[kind], kind == "quote")
        dur = len(x) / sr
        k = dur / src[ln["id"]]["dur"]
        entry = {"id": ln["id"], "text": ln["text"], "start": round(cursor, 3), "end": round(cursor + dur, 3)}
        if "say" in ln:
            entry["say"] = ln["say"]
        lines.append(entry)
        for w in src[ln["id"]]["words"]:
            words.append({**w, "start": round(cursor + max(0.0, w["start"]) * k, 3), "end": round(cursor + max(0.0, w["end"]) * k, 3)})
        pieces += [x, np.zeros(int(float(ln.get("pause_after", 0.5)) * sr), np.float32)]
        cursor += dur + float(ln.get("pause_after", 0.5))
        if ln["id"] in checks:
            new_checks.append(checks[ln["id"]])
    full = np.concatenate(pieces)
    full = (full / (np.max(np.abs(full)) or 1.0) * 0.89).astype(np.float32)
    a.out.mkdir(parents=True, exist_ok=True)
    sf.write(a.out / "narration.wav", full, sr)
    stats = {"sample_rate": sr, "duration_s": round(len(full) / sr, 2), "rate_before_wpm": {k: round(v) for k, v in rate.items()},
             "tempo": {k: round(v, 3) for k, v in tempo.items()}, "pitch_st": a.pitch, "parts": [str(p) for p in a.parts]}
    (a.out / "timings.json").write_text(json.dumps({"stats": stats, "lines": lines}, indent=2))
    (a.out / "words.json").write_text(json.dumps(words, indent=1))
    wers = [c["wer"] for c in new_checks if c.get("wer") is not None]
    (a.out / "check.json").write_text(json.dumps({"mean_wer": round(float(np.mean(wers)), 3) if wers else None,
                                                   "worst": sorted(new_checks, key=lambda c: -(c.get("wer") or 0))[:8],
                                                   "lines": new_checks}, indent=1))
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
