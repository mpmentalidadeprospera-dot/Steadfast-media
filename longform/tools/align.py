#!/usr/bin/env python3
"""Word-level timestamps + a quality check for a narration made by narrate.py.

    python align.py --dir out/default

Adds to --dir:
  words.json   every spoken word with start/end (for syncing text and sound effects)
  check.json   per line: what was heard vs the script, word error rate, pitch

Uses faster-whisper (MIT) on CPU. A high error rate on a line usually means the
voice model skipped, repeated or mangled words there: that line gets re-generated.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import numpy as np
import soundfile as sf


def norm(text: str) -> list[str]:
    return re.sub(r"[^a-z0-9' ]+", " ", text.lower().replace("’", "'")).split()


def wer(ref: list[str], hyp: list[str]) -> float:
    d = np.zeros((len(ref) + 1, len(hyp) + 1), dtype=int)
    d[:, 0] = range(len(ref) + 1)
    d[0, :] = range(len(hyp) + 1)
    for i in range(1, len(ref) + 1):
        for j in range(1, len(hyp) + 1):
            d[i, j] = min(d[i - 1, j] + 1, d[i, j - 1] + 1, d[i - 1, j - 1] + (ref[i - 1] != hyp[j - 1]))
    return round(d[-1, -1] / max(len(ref), 1), 3)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--model", default="small.en")
    args = ap.parse_args()
    folder = Path(args.dir)
    timings = json.loads((folder / "timings.json").read_text())

    from faster_whisper import WhisperModel

    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(
        str(folder / "narration.wav"), language="en", word_timestamps=True, vad_filter=False, beam_size=5
    )
    words = []
    for seg in segments:
        for w in seg.words or []:
            words.append({"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)})
    (folder / "words.json").write_text(json.dumps(words, indent=1), encoding="utf-8")

    import librosa

    audio, sr = sf.read(folder / "narration.wav", dtype="float32")
    checks = []
    for line in timings["lines"]:
        heard = [w["word"] for w in words if line["start"] - 0.25 <= (w["start"] + w["end"]) / 2 <= line["end"] + 0.25]
        seg = audio[int(line["start"] * sr) : int(line["end"] * sr)]
        f0 = librosa.pyin(seg, fmin=60, fmax=300, sr=sr)[0] if len(seg) > sr // 4 else np.array([np.nan])
        checks.append(
            {
                "id": line["id"],
                "script": line["text"],
                "heard": " ".join(heard),
                "wer": wer(norm(line.get("say", line["text"])), norm(" ".join(heard))),
                "median_f0_hz": None if np.all(np.isnan(f0)) else round(float(np.nanmedian(f0)), 1),
            }
        )
    summary = {
        "mean_wer": round(float(np.mean([c["wer"] for c in checks])), 3),
        "worst": sorted(checks, key=lambda c: -c["wer"])[:3],
        "lines": checks,
    }
    (folder / "check.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps({"mean_wer": summary["mean_wer"], "worst": [(c["id"], c["wer"]) for c in summary["worst"]]}))


if __name__ == "__main__":
    main()
