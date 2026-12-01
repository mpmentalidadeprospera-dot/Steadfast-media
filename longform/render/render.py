#!/usr/bin/env python3
"""Render the pilot: stills for checking, or the full 1920x1080 video.

    python render.py --narr DIR --stills 3.0,9.5,14     # PNG frames to look at
    python render.py --narr DIR --out pilot.mp4         # full render (+ sound from sound.py)
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import skia

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lf  # noqa: E402
import pilot_scenes  # noqa: E402
from lf import FPS, H, W, clamp, ease_in_out, prog  # noqa: E402

SCRIPT = Path(__file__).resolve().parents[1] / "pilot" / "script.json"


class Film:
    def __init__(self, narr_dir: Path):
        script = json.loads(SCRIPT.read_text())
        self.scenes, self.cues, self.duration = pilot_scenes.build(narr_dir, script)
        self.back = lf.Backdrop()
        self.surface = skia.Surface(W, H)

    def scene_at(self, t):
        for s in self.scenes:
            if s.start <= t < s.end:
                return s
        return self.scenes[-1]

    def frame(self, t: float, n: int) -> skia.Surface:
        c = self.surface.getCanvas()
        self.back.draw(c, t)
        s = self.scene_at(t)
        last = s is self.scenes[-1]
        a_in = 1.0 if s is self.scenes[0] else prog(t, s.start, 0.25)
        a_out = 1 - prog(t, s.end - (0.9 if last else 0.2), 0.9 if last else 0.2)
        alpha = clamp(a_in * a_out)
        z = 1 + 0.03 * ease_in_out(prog(t, s.start, max(s.end - s.start, 0.1)))
        c.save()
        c.saveLayerAlpha(None, int(255 * alpha))
        c.translate(W / 2, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        s.draw(c, t)
        c.restore()
        c.restore()
        self.back.grain_over(c, n)
        if last:
            fade = prog(t, self.duration - 0.9, 0.9)
            if fade > 0:
                c.drawRect(skia.Rect(0, 0, W, H), lf.fill_paint(lf.BG, fade))
        return self.surface

    def stills(self, times, out_dir: Path):
        out_dir.mkdir(parents=True, exist_ok=True)
        for t in times:
            surf = self.frame(t, int(t * FPS))
            surf.makeImageSnapshot().save(str(out_dir / f"still_{t:06.2f}.png"), skia.kPNG)

    def render(self, out: Path, workdir: Path):
        workdir.mkdir(parents=True, exist_ok=True)
        parts = []
        n_total = int(round(self.duration * FPS))
        bounds = [(s.name, int(round(s.start * FPS)), int(round(s.end * FPS))) for s in self.scenes]
        bounds[-1] = (bounds[-1][0], bounds[-1][1], n_total)
        for name, f0, f1 in bounds:
            part = workdir / f"scene_{name}.mp4"
            tmp = workdir / f"scene_{name}.tmp.mp4"
            cmd = [
                "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
                "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", str(tmp),
            ]
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
            for n in range(f0, f1):
                surf = self.frame(n / FPS, n)
                arr = surf.toarray(colorType=skia.kRGBA_8888_ColorType)
                proc.stdin.write(np.ascontiguousarray(arr).tobytes())
            proc.stdin.close()
            if proc.wait() != 0:
                raise SystemExit(f"ffmpeg falhou na cena {name}")
            os.replace(tmp, part)
            parts.append(part)
            print(f"cena {name}: {f1 - f0} quadros", flush=True)
        listing = workdir / "concat.txt"
        listing.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
        silent = workdir / "video_silent.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy", str(silent)], check=True)
        return silent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--narr", required=True, type=Path)
    ap.add_argument("--stills", default="")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, default=Path("work"))
    args = ap.parse_args()
    film = Film(args.narr)
    print(f"duração {film.duration:.2f}s, {len(film.scenes)} cenas, {len(film.cues)} efeitos")
    if args.stills:
        film.stills([float(x) for x in args.stills.split(",")], args.work / "stills")
    if args.out:
        silent = film.render(args.out, args.work)
        (args.work / "cues.json").write_text(json.dumps({"duration": film.duration, "cues": film.cues}))
        print(f"vídeo sem som: {silent}")


if __name__ == "__main__":
    main()
