"""Checks the first second of a Short against what kills Shorts (shorts/REGRAS_RETENCAO.md, "O que mata um Short").

    python3 shorts/check_start.py final.mp4 [more.mp4 ...]

- black screen at the start: mean brightness of frame 0 (0-255) and of the first second; below 22 reads as a black screen;
- silence in the first second: loudness of the first second against the whole track; it must not be quieter;
- something changes by 0.2 s: how much the picture moves between frame 0 and 0.2 s (and up to 1 s).
"""
import subprocess
import sys

import numpy as np


def frames(path, times):
    out = []
    for t in times:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", "-vf", "scale=270:480",
                              "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
        out.append(np.frombuffer(raw, np.uint8).reshape(480, 270).astype(np.float32))
    return out


def audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def main():
    bad = 0
    for path in sys.argv[1:]:
        f0, f02, f1 = frames(path, [0.0, 0.2, 1.0])
        a = audio(path)
        first, whole = db(a[:16000]), db(a)
        move02, move1 = np.abs(f02 - f0).mean(), np.abs(f1 - f0).mean()
        issues = []
        if f0.mean() < 22:
            issues.append(f"quadro 0 escuro ({f0.mean():.0f}/255; mínimo 22)")
        if first < whole:
            issues.append(f"primeiro segundo mais baixo que o resto ({first:.1f} dB contra {whole:.1f} dB)")
        if move1 < 1.0:
            issues.append(f"quase nada muda até 1 s (diferença média {move1:.2f})")
        bad += bool(issues)
        print(f"{path}: quadro 0 {f0.mean():.0f}/255 · 1º segundo {first:.1f} dB (vídeo {whole:.1f} dB) · "
              f"mudança até 0,2 s {move02:.2f}, até 1 s {move1:.2f} → " + ("; ".join(issues) if issues else "ok"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
