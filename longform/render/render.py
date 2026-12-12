#!/usr/bin/env python3
"""Render the pilot: stills for checking, or the full 1920x1080 video.

    python render.py --narr DIR --stills 3.0,9.5,14     # PNG frames to look at
    python render.py --narr DIR --transitions            # the middle of every transition
    python render.py --narr DIR --out pilot.mp4          # full render (sound: sound.py)

Each scene draws in its own theme; transitions composite the outgoing and the
incoming scene, each rendered complete (background, camera, grain) in its theme.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import skia

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lf  # noqa: E402
import pilot_scenes  # noqa: E402
from lf import FPS, H, W, bell, clamp, ease_back, ease_in, ease_in_out, ease_out, lerp, prog  # noqa: E402

SCRIPT = Path(__file__).resolve().parents[1] / "pilot" / "script.json"
DIAG = math.hypot(W, H)
SAMPLING = skia.SamplingOptions(skia.FilterMode.kLinear)


def load_video(video: str | None, shots: Path | None = None):
    """The pilot by default, or longform/videos/<video>/: script.json + shots.json (the shot list, converted by
    lib.build_shotlist) or, for the hand-written early videos, scenes.py. --shots FILE forces a shot list."""
    if not video:
        return json.loads(SCRIPT.read_text()), pilot_scenes.build
    import importlib.util

    folder = Path(__file__).resolve().parents[1] / "videos" / video
    shots_file = Path(shots) if shots else folder / "shots.json"
    if shots or not (folder / "scenes.py").exists():
        import lib

        spec_ = json.loads(shots_file.read_text())
        return json.loads((folder / "script.json").read_text()), (
            lambda narr, script: lib.build_shotlist(narr, script, spec_, video_dir=folder))
    spec = importlib.util.spec_from_file_location(f"scenes_{video}", folder / "scenes.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return json.loads((folder / "script.json").read_text()), mod.build


class Film:
    def __init__(self, narr_dir: Path, video: str | None = None, shots: Path | None = None):
        script, build = load_video(video, shots)
        built = build(narr_dir, script)
        self.scenes = built["scenes"]
        self.cues = built["cues"]
        self.duration = built["end"]
        self.transitions = built["transitions"]
        self.punches = built["punches"]
        self.music = built.get("music", [])
        self.bed = built.get("bed")
        self.score = built.get("score")
        self.music_gain = built.get("music_gain")
        self.fade_out = built.get("fade_out", True)   # false for looping Shorts: the last frame must meet frame 0
        self.back = lf.Backdrop()
        self.surf = [skia.Surface(W, H) for _ in range(3)]  # scene A, scene B, output

    # ------------------------------------------------------------ one scene

    def camera(self, s, t):
        p = ease_in_out(prog(t, s.start, max(s.end - s.start, 0.1)))
        kind, amt = s.cam.get("kind", "push"), s.cam.get("amount", 0.03)
        z, tx, ty = 1.0, 0.0, 0.0
        if kind == "push":
            z = 1 + amt * p
        elif kind == "pull":
            z = 1 + amt * (1 - p)
        elif kind == "drift":
            z, tx = 1.025, amt * (p - 0.5) * 2
        elif kind == "rise":
            z, ty = 1.025, amt * (1 - p)
        for pt, strength in self.punches:
            d = t - pt
            if 0 <= d < 0.8:
                z += strength * (1 - math.exp(-d * 40)) * math.exp(-d * 5)
                if strength >= 0.04:
                    tx += 6 * math.exp(-d * 9) * math.sin(d * 75)
                    ty += 4 * math.exp(-d * 9) * math.cos(d * 63)
        return z, tx, ty

    def draw_scene(self, s, t, n, surf):
        lf.set_theme(s.theme)
        c = surf.getCanvas()
        self.back.draw(c, t)
        z, tx, ty = self.camera(s, t)
        c.save()
        c.translate(W / 2 + tx, H / 2 + ty)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        s.draw(c, t)
        c.restore()
        g = getattr(s, "grade", None)
        if g:
            self._grade(c, surf, g)
        self.back.grain_over(c, n)
        return surf.makeImageSnapshot()

    _GRADES: dict = {}

    def _grade(self, c, surf, g):
        """Colour grade a finished scene frame (08/12/2026, the 'no emotion' note): contrast S-curve, saturation, split
        toning (tint the shadows one way and the highlights another) and a heavy vignette. Built once per grade."""
        key = json.dumps(g, sort_keys=True)
        if key not in self._GRADES:
            con, sat = g.get("contrast", 1.2), g.get("sat", 1.2)
            sh = g.get("shadows", (0, 0, 0))
            hl = g.get("highlights", (0, 0, 0))
            lift = g.get("lift", 0.0)
            tables = []
            for ch in range(3):
                tab = []
                for x in range(256):
                    v = x / 255
                    v = min(1.0, max(0.0, 0.5 + (v - 0.5) * con))
                    v = v * (1 - 0.6) + v * v * (3 - 2 * v) * 0.6
                    v += sh[ch] / 255 * (1 - v) ** 3 + hl[ch] / 255 * v ** 3
                    v = lift + v * (1 - lift)
                    tab.append(int(round(min(1.0, max(0.0, v)) * 255)))
                tables.append(tab)
            lr, lg, lb = 0.2126, 0.7152, 0.0722
            sm = [lr * (1 - sat) + sat, lg * (1 - sat), lb * (1 - sat), 0, 0,
                  lr * (1 - sat), lg * (1 - sat) + sat, lb * (1 - sat), 0, 0,
                  lr * (1 - sat), lg * (1 - sat), lb * (1 - sat) + sat, 0, 0,
                  0, 0, 0, 1, 0]
            cf = skia.ColorFilters.Compose(skia.TableColorFilter.MakeARGB(None, *tables), skia.ColorFilters.Matrix(sm))
            vig = None
            if g.get("vignette", 0) > 0:
                vs = skia.Surface(W, H)
                vs.getCanvas().clear(skia.Color(0, 0, 0, 0))
                sh_ = skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), DIAG * 0.62,
                                                     [lf.col((0, 0, 0), 0.0), lf.col((0, 0, 0), 0.0), lf.col((0, 0, 0), g["vignette"])],
                                                     [0, 0.55, 1])
                vs.getCanvas().drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh_))
                vig = vs.makeImageSnapshot()
            self._GRADES[key] = (cf, vig)
        cf, vig = self._GRADES[key]
        snap = surf.makeImageSnapshot()
        c.drawImage(snap, 0, 0, skia.SamplingOptions(), skia.Paint(ColorFilter=cf))
        if vig is not None:
            c.drawImage(vig, 0, 0)

    # ------------------------------------------------------------ whole frame

    def frame(self, t: float, n: int) -> skia.Surface:
        out = self.surf[2]
        c = out.getCanvas()
        for i, tr in enumerate(self.transitions):
            t0 = tr["at"] - tr["dur"] / 2
            if t0 <= t < t0 + tr["dur"]:
                a = self.draw_scene(self.scenes[i], t, n, self.surf[0])
                b = self.draw_scene(self.scenes[i + 1], t, n, self.surf[1])
                self.composite(c, tr, (t - t0) / tr["dur"], a, b, t)
                break
        else:
            s = self.scene_at(t)
            img = self.draw_scene(s, t, n, self.surf[0])
            c.drawImage(img, 0, 0)
        fade = prog(t, self.duration - 0.9, 0.9) if self.fade_out else 0.0
        if fade > 0:
            c.drawRect(skia.Rect(0, 0, W, H), lf.fill_paint((6, 5, 4), fade))
        return out

    def scene_at(self, t):
        for s in self.scenes:
            if s.start <= t < s.end:
                return s
        return self.scenes[-1]

    # ------------------------------------------------------------ transitions

    @staticmethod
    def _draw(c, img, scale=1.0, alpha=1.0, blur=0.0, cx=W / 2, cy=H / 2):
        p = skia.Paint()
        p.setAlphaf(clamp(alpha))
        if blur > 0.3:
            p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
        c.save()
        c.translate(cx, cy)
        c.scale(scale, scale)
        c.translate(-cx, -cy)
        c.drawImage(img, 0, 0, SAMPLING, p)
        c.restore()

    @staticmethod
    def _clip_circle(c, x, y, r, img, wobble=0.0, t=0.0):
        path = skia.Path()
        if wobble:
            for k in range(181):
                th = 2 * math.pi * k / 180
                rr = r * (1 + wobble * (math.sin(7 * th + t * 3) * 0.6 + math.sin(13 * th - t * 2) * 0.4))
                (path.moveTo if k == 0 else path.lineTo)(x + rr * math.cos(th), y + rr * math.sin(th))
            path.close()
        else:
            path.addCircle(x, y, max(r, 0.01))
        c.save()
        c.clipPath(path, skia.ClipOp.kIntersect, True)
        c.drawImage(img, 0, 0)
        c.restore()
        return path

    @staticmethod
    def _soft_circle(c, x, y, r, img, feather=0.3):
        """Draw img inside a circle whose edge fades out over the outer `feather` fraction of r."""
        c.saveLayer(skia.Rect(0, 0, W, H), None)
        c.drawImage(img, 0, 0)
        mask = skia.GradientShader.MakeRadial(skia.Point(x, y), max(r, 1.0),
                                              [lf.col((0, 0, 0), 1.0), lf.col((0, 0, 0), 1.0), lf.col((0, 0, 0), 0.0)],
                                              [0.0, 1 - feather, 1.0])
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=mask, BlendMode=skia.BlendMode.kDstIn))
        c.restore()

    _SHARDS: dict = {}

    @classmethod
    def _shards(cls, x, y, seed=5):
        """Struck-stone fracture from (x, y): jagged rays out to past the frame edge, cut by two jagged rings.
        Returns (shards, rays): shards are (path, centre, delay, spin); rays are the crack polylines."""
        key = (round(x), round(y), seed)
        if key in cls._SHARDS:
            return cls._SHARDS[key]
        rng = np.random.default_rng(seed)
        n = 11
        angs = np.sort((np.arange(n) + rng.uniform(-0.3, 0.3, n)) * 2 * math.pi / n + rng.uniform(0, 6.28))
        radii = [0.0, rng.uniform(150, 230), rng.uniform(470, 620), rng.uniform(900, 1150), DIAG * 1.2]
        rays = []
        for th in angs:
            pts = []
            for r in radii:
                j = 0 if r == 0 else rng.normal(0, 0.06)
                pts.append((x + r * math.cos(th + j), y + r * math.sin(th + j)))
            fine = [pts[0]]
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                for k in (0.33, 0.66, 1.0):
                    px, py = x1 + (x2 - x1) * k, y1 + (y2 - y1) * k
                    if k < 1:
                        nx, ny = -(y2 - y1), (x2 - x1)
                        ln = math.hypot(nx, ny) or 1
                        off = rng.normal(0, 9 + 0.02 * math.hypot(px - x, py - y))
                        px, py = px + nx / ln * off, py + ny / ln * off
                    fine.append((px, py))
            rays.append(fine)
        shards = []
        per = 3          # fine points per ring segment
        for k in range(n):
            r1, r2 = rays[k], rays[(k + 1) % n]
            for j in range(len(radii) - 1):
                a0, a1 = j * per, (j + 1) * per
                poly = r1[a0:a1 + 1] + list(reversed(r2[a0:a1 + 1]))
                path = skia.Path()
                path.moveTo(*poly[0])
                for q in poly[1:]:
                    path.lineTo(*q)
                path.close()
                cx_ = sum(q[0] for q in poly) / len(poly)
                cy_ = sum(q[1] for q in poly) / len(poly)
                delay = 0.08 * j + rng.uniform(0, 0.22)
                spin = rng.uniform(-14, 14) * (1 + j * 0.3)
                shards.append((path, (cx_, cy_), delay, spin))
        cls._SHARDS[key] = (shards, rays)
        return cls._SHARDS[key]

    _TEARS: dict = {}

    def _tear_paths(self, pos):
        key = tuple(pos)
        if key not in self._TEARS:
            rng = np.random.default_rng(int(pos[0] * 7 + pos[1]))
            y_left, y_right = pos[1] - 140, pos[1] + 140
            pts, x = [], -60.0
            while x <= W + 60:
                u = (x + 60) / (W + 120)
                y = y_left + (y_right - y_left) * u + 26 * math.sin(x / 140 + 1.3) + rng.normal(0, 7)
                pts.append((x, y))
                x += rng.uniform(8, 22)
            top, bot = skia.Path(), skia.Path()
            top.moveTo(-200, -400)
            top.lineTo(W + 200, -400)
            for q in reversed(pts):
                top.lineTo(*q)
            top.close()
            bot.moveTo(-200, H + 400)
            bot.lineTo(W + 200, H + 400)
            for q in reversed(pts):
                bot.lineTo(*q)
            bot.close()
            self._TEARS[key] = (top, bot, pts)
        return self._TEARS[key]

    def composite(self, c, tr, p, a, b, t):
        kind = tr["kind"]
        e = ease_in_out(p)
        gold = (247, 200, 70)
        if kind == "flash_reveal":
            x, y = tr.get("pos", (W / 2, H / 2))
            c.drawImage(a, 0, 0)
            r = ease_in_out(clamp((p - 0.2) / 0.8)) * DIAG * 1.25
            if r > 1:
                self._soft_circle(c, x, y, r, b, feather=0.45)
            shader = skia.GradientShader.MakeRadial(skia.Point(x, y), DIAG * 0.7,
                                                    [lf.col((255, 222, 150), 0.95 * bell(p)), lf.col((255, 214, 140), 0.3 * bell(p))], [0, 1])
            c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=shader, BlendMode=skia.BlendMode.kScreen))
        elif kind == "zoom_through":
            # A flies past the camera; B lands from slightly larger (never smaller: no visible frame edge)
            c.drawImage(b, 0, 0)  # B underneath fills every pixel
            self._draw(c, b, scale=1.14 - 0.14 * e, alpha=1.0, blur=10 * (1 - e))
            self._draw(c, a, scale=1 + 0.45 * e, alpha=1 - ease_in(clamp(p * 1.25)), blur=12 * e)
        elif kind == "iris":
            x, y = tr.get("pos", (W / 2, H / 2))
            c.drawImage(b, 0, 0)
            r = (1 - ease_in_out(p)) * DIAG * 0.62
            if r > 1:
                path = self._clip_circle(c, x, y, r, a)
                c.drawPath(path, lf.stroke_paint(gold, 0.9, 5, blur=6))
                c.drawPath(path, lf.stroke_paint((255, 240, 200), 0.9, 2))
            else:
                lf.set_theme(self.scenes[0].theme)
                lf.light_point(c, (x, y), 1 - p)
        elif kind == "light_sweep":
            x = -260 + (W + 520) * e
            c.drawImage(a, 0, 0)
            c.save()
            c.clipRect(skia.Rect(0, 0, max(x, 0), H))
            c.drawImage(b, 0, 0)
            c.restore()
            band = skia.GradientShader.MakeLinear([skia.Point(x - 160, 0), skia.Point(x + 160, 0)],
                                                  [lf.col(gold, 0), lf.col((255, 240, 200), 0.85), lf.col(gold, 0)],
                                                  [0.0, 0.5, 1.0])
            c.drawRect(skia.Rect(x - 160, 0, x + 160, H), skia.Paint(Shader=band, BlendMode=skia.BlendMode.kPlus))
        elif kind == "split":
            self._draw(c, b, scale=1.06 - 0.06 * e)
            gap = e * H / 2
            for y0, y1, dy in ((0, H / 2, -gap), (H / 2, H, gap)):
                c.save()
                c.translate(0, dy)
                c.clipRect(skia.Rect(0, y0, W, y1))
                c.drawImage(a, 0, 0)
                c.restore()
            for y in (H / 2 - gap, H / 2 + gap):
                c.drawLine(0, y, W, y, lf.stroke_paint(gold, 0.9 * (1 - e * 0.5), 3, blur=0))
                c.drawLine(0, y, W, y, lf.stroke_paint(gold, 0.6, 12, blur=12))
        elif kind == "bars":
            # iron bars fall over the outgoing scene, lock, then lift off the incoming one (vertical only)
            n_bars, bw = 11, 26
            down = ease_in(clamp(p / 0.45))
            up = ease_in_out(clamp((p - 0.55) / 0.45))
            c.drawImage(a if p < 0.5 else b, 0, 0)
            if 0.42 < p < 0.62:
                c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=lf.col((8, 9, 11), 0.55 * bell(clamp((p - 0.42) / 0.2)))))
            y_off = -H * (1 - down) - H * up
            for i in range(n_bars):
                x = (i + 0.5) * W / n_bars
                lag = (i % 3) * 0.04
                yy = y_off - H * lag * (1 - down) * 2
                r = skia.Rect(x - bw / 2, yy, x + bw / 2, yy + H)
                c.drawRect(r, skia.Paint(Color=lf.col((22, 24, 28), 0.96)))
                c.drawRect(skia.Rect(x - bw / 2, yy, x - bw / 2 + 6, yy + H), skia.Paint(Color=lf.col(gold, 0.55)))
                c.drawRect(r, lf.stroke_paint(gold, 0.35, 2))
            for yb in (H * 0.12, H * 0.88):
                yy = yb + y_off
                c.drawRect(skia.Rect(0, yy - 14, W, yy + 14), skia.Paint(Color=lf.col((22, 24, 28), 0.96)))
                c.drawLine(0, yy - 14, W, yy - 14, lf.stroke_paint(gold, 0.5, 2))
        elif kind == "curtain":
            # a velvet drop curtain falls from the fly tower, lands with a small bounce, then rises on the
            # next scene (vertical only; the stage world of long-form #3)
            if p < 0.5:
                k = clamp(p / 0.4)
                y = H * ease_in(k) + (-16 * math.exp(-(p - 0.4) * 40) * math.sin((p - 0.4) * 90) if p > 0.4 else 0)
                c.drawImage(a, 0, 0)
            else:
                y = H * (1 - ease_in_out(clamp((p - 0.6) / 0.4)))
                c.drawImage(b, 0, 0)
            if y > 1:
                y = min(y, H + 30)
                shade = skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y + 90)],
                                                       [lf.col((0, 0, 0), 0.55), lf.col((0, 0, 0), 0)], [0, 1])
                c.drawRect(skia.Rect(0, y, W, y + 90), skia.Paint(Shader=shade))
                hem = skia.Path()
                hem.moveTo(0, -10)
                hem.lineTo(W, -10)
                for i in range(97):
                    xx = W - W * i / 96
                    hem.lineTo(xx, y - 6 + 10 * abs(math.sin(math.pi * xx / 96)))
                hem.close()
                folds = skia.GradientShader.MakeLinear(
                    [skia.Point(0, 0), skia.Point(96, 0)],
                    [lf.col((34, 5, 9)), lf.col((104, 20, 27)), lf.col((128, 30, 34)), lf.col((70, 12, 18)), lf.col((34, 5, 9))],
                    [0.0, 0.35, 0.5, 0.7, 1.0], skia.TileMode.kRepeat)
                c.drawPath(hem, skia.Paint(Shader=folds, AntiAlias=True))
                top_shade = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)],
                                                           [lf.col((0, 0, 0), 0.35), lf.col((0, 0, 0), 0.0)], [0, 1])
                c.drawPath(hem, skia.Paint(Shader=top_shade, AntiAlias=True))
                for dy, wdt, al in ((-34, 3, 0.75), (-26, 10, 0.25)):
                    c.drawLine(0, y + dy, W, y + dy, lf.stroke_paint(gold, al, wdt, blur=0 if wdt < 5 else 6))
                fringe = skia.Path()
                for i in range(0, W, 14):
                    yy = y - 6 + 10 * abs(math.sin(math.pi * i / 96))
                    fringe.moveTo(i, yy - 20)
                    fringe.lineTo(i + 2 * math.sin(t * 9 + i), yy + 4)
                c.drawPath(fringe, lf.stroke_paint(gold, 0.6, 2))
        elif kind == "window":
            # night world (long-form #4): the outgoing scene dims to night, a lit window opens at `pos` with the
            # next scene inside its panes, and the camera flies in through the upper-right pane until it fills
            # the frame (a zoom, never a sideways slide); the cross bars pass out of frame on the way in
            x, y = tr.get("pos", (W / 2, H / 2))
            ww, wh, mull = 230.0, 290.0, 14.0
            grow = clamp(p / 0.32)
            fly = ease_in(clamp((p - 0.3) / 0.7))
            c.drawImage(a, 0, 0)
            c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=lf.col((4, 7, 15), 0.55 * ease_out(grow) + 0.4 * fly)))
            fx_, fy_ = x + ww / 4 + mull / 4, y - wh / 4 - mull / 4          # centre of the upper-right pane
            zmax = max(W / (ww / 2 - mull / 2), H / (wh / 2 - mull / 2)) * 1.08
            z = math.exp(math.log(zmax) * fly) * lerp(0.2, 1.0, ease_back(grow, 1.6) if grow < 1 else 1.0)
            cx_, cy_ = lerp(fx_, W / 2, fly), lerp(fy_, H / 2, fly)
            c.save()
            c.translate(cx_, cy_)
            c.scale(z, z)
            c.translate(-fx_, -fy_)
            glow = skia.GradientShader.MakeRadial(skia.Point(x, y), ww * 1.4, [lf.col((255, 196, 110), 0.45), lf.col((255, 180, 90), 0)], [0, 1])
            c.drawCircle(x, y, ww * 1.4, skia.Paint(Shader=glow, BlendMode=skia.BlendMode.kScreen))
            panes = skia.Path()
            for sx in (-1, 1):
                for sy in (-1, 1):
                    x0 = x if sx > 0 else x - ww / 2
                    y0 = y if sy > 0 else y - wh / 2
                    panes.addRect(skia.Rect(x0 + (mull / 2 if sx > 0 else 0), y0 + (mull / 2 if sy > 0 else 0),
                                            x0 + ww / 2 - (0 if sx > 0 else mull / 2), y0 + wh / 2 - (0 if sy > 0 else mull / 2)))
            c.restore()
            m = skia.Matrix()
            m.setTranslate(cx_, cy_)
            m.preScale(z, z)
            m.preTranslate(-fx_, -fy_)
            panes.transform(m)
            c.save()
            c.clipPath(panes, skia.ClipOp.kIntersect, True)
            c.drawImage(b, 0, 0)
            warm = 0.35 * (1 - fly)
            if warm > 0.01:
                c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=lf.col((255, 190, 100), warm), BlendMode=skia.BlendMode.kMultiply))
            c.restore()
            frame = skia.Path()
            frame.addRect(skia.Rect(x - ww / 2 - 10, y - wh / 2 - 10, x + ww / 2 + 10, y + wh / 2 + 10))
            frame.transform(m)
            c.drawPath(frame, lf.stroke_paint((208, 222, 248), 0.85 * (1 - fly), 4))
            c.drawPath(panes, lf.stroke_paint((255, 214, 140), 0.7 * (1 - fly * 0.6), 2.5))
        elif kind == "meteor":
            # night world (long-form #4): a shower of silver streaks falls down the frame; behind its front edge
            # the next scene is already there (a vertical wipe carried by light)
            e2 = ease_in_out(p)
            front = -120 + (H + 240) * e2
            c.drawImage(b, 0, 0)
            c.save()
            c.clipRect(skia.Rect(0, max(front, 0), W, H))
            c.drawImage(a, 0, 0)
            c.restore()
            band = skia.GradientShader.MakeLinear([skia.Point(0, front - 140), skia.Point(0, front + 30)],
                                                  [lf.col((180, 205, 255), 0), lf.col((225, 236, 255), 0.55), lf.col((200, 220, 255), 0)],
                                                  [0.0, 0.8, 1.0])
            c.drawRect(skia.Rect(0, front - 140, W, front + 30), skia.Paint(Shader=band, BlendMode=skia.BlendMode.kPlus))
            rng = np.random.default_rng(7)
            for i in range(46):
                xx = rng.uniform(0, W)
                lag = rng.uniform(-90, 160)
                ln = rng.uniform(90, 300)
                yy = front - lag
                if yy < -ln or yy > H + ln:
                    continue
                ang = 0.16
                x2, y2 = xx - math.sin(ang) * ln, yy - math.cos(ang) * ln
                sh = skia.GradientShader.MakeLinear([skia.Point(x2, y2), skia.Point(xx, yy)],
                                                    [lf.col((200, 220, 255), 0), lf.col((240, 246, 255), 0.9)], [0, 1])
                c.drawLine(x2, y2, xx, yy, skia.Paint(Shader=sh, StrokeWidth=rng.uniform(1.5, 3.5), AntiAlias=True,
                                                      Style=skia.Paint.kStroke_Style, BlendMode=skia.BlendMode.kPlus))
                c.drawCircle(xx, yy, 3.5, lf.fill_paint((240, 246, 255), 0.8, blur=3))
        elif kind == "crack":
            # marble world (long-form #5): the frame cracks from `pos` like struck stone, warm light leaks through
            # the fissures, then the shards fall straight down with gravity and the next scene is behind them
            x, y = tr.get("pos", (W / 2, H / 2))
            shards, rays = self._shards(x, y)
            q1 = clamp(p / 0.36)
            q2 = clamp((p - 0.34) / 0.66)
            c.drawImage(b, 0, 0)
            if q2 > 0:
                g = skia.GradientShader.MakeRadial(skia.Point(x, y), DIAG * 0.5,
                                                   [lf.col((255, 214, 150), 0.35 * (1 - q2)), lf.col((255, 200, 130), 0)], [0, 1])
                c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=g, BlendMode=skia.BlendMode.kPlus))
            for path, (cx_, cy_), delay, spin in shards:
                tt = clamp((q2 - delay) / max(0.05, 1 - delay))
                dy = 1.9 * H * tt * tt
                if cy_ + dy - 700 > H:
                    continue
                c.save()
                c.translate(0, dy)
                c.rotate(spin * tt, cx_, cy_)
                c.clipPath(path, skia.ClipOp.kIntersect, True)
                c.drawImage(a, 0, 0)
                if tt > 0:
                    c.drawRect(skia.Rect(0, 0, W, H), lf.fill_paint((0, 0, 0), 0.35 * tt))
                c.restore()
                if tt > 0 and tt < 0.6:
                    c.save()
                    c.translate(0, dy)
                    c.rotate(spin * tt, cx_, cy_)
                    c.drawPath(path, lf.stroke_paint((255, 226, 170), 0.5 * (1 - tt / 0.6), 2.0, blur=1.5))
                    c.restore()
            if q2 < 0.25:
                fade = 1 - q2 / 0.25
                for ray in rays:
                    total = len(ray) - 1
                    upto = q1 * total
                    path = skia.Path()
                    path.moveTo(*ray[0])
                    for i in range(1, int(upto) + 1):
                        path.lineTo(*ray[i])
                    frac = upto - int(upto)
                    if frac > 0 and int(upto) < total:
                        (x1, y1), (x2, y2) = ray[int(upto)], ray[int(upto) + 1]
                        path.lineTo(x1 + (x2 - x1) * frac, y1 + (y2 - y1) * frac)
                    c.drawPath(path, lf.stroke_paint((10, 10, 12), 0.75 * fade, 5.0, blur=1.0))
                    c.drawPath(path, lf.stroke_paint((255, 214, 140), 0.85 * fade, 2.2, blur=5.0))
                    c.drawPath(path, lf.stroke_paint((255, 244, 214), 0.9 * fade, 1.2))
                puff = bell(clamp(p / 0.3))
                if puff > 0:
                    c.drawCircle(x, y, 60 + 120 * clamp(p / 0.3), lf.fill_paint((230, 232, 238), 0.25 * puff, blur=30))
        elif kind == "tear":
            # paper collage (08/12/2026): the frame rips along a jagged diagonal (the tear runs left to right in the
            # first fifth), then the top half is pulled up and the bottom half falls down with gravity, both turning
            # a little; the next scene is underneath. Vertical motion only.
            top, bot, edge = self._tear_paths(tr.get("pos", (W / 2, H / 2)))
            c.drawImage(b, 0, 0)
            q1 = clamp(p / 0.22)
            q2 = clamp((p - 0.2) / 0.8)
            m = q2 * q2
            for path, dy, rot in ((top, -1.05 * H * m, -5 * m), (bot, 1.15 * H * m, 6 * m)):
                c.save()
                c.translate(0, dy)
                c.rotate(rot, W / 2, H / 2)
                c.save()
                c.translate(10, 16)
                c.drawPath(path, lf.fill_paint((0, 0, 0), 0.45 * clamp(q2 * 4), blur=14))
                c.restore()
                c.save()
                c.clipPath(path, skia.ClipOp.kIntersect, True)
                c.drawImage(a, 0, 0)
                c.restore()
                c.restore()
            n = max(2, int(len(edge) * q1))
            for dy, rot in ((-1.05 * H * m, -5 * m), (1.15 * H * m, 6 * m)):
                c.save()
                c.translate(0, dy)
                c.rotate(rot, W / 2, H / 2)
                ep = skia.Path()
                ep.moveTo(*edge[0])
                for pt in edge[1:n]:
                    ep.lineTo(*pt)
                c.drawPath(ep, lf.stroke_paint((250, 246, 236), 0.95, 7))
                c.drawPath(ep, lf.stroke_paint((210, 200, 180), 0.6, 2))
                c.restore()
        elif kind == "punch_cut":
            # a hard cut on a hit: the next scene slams in 8% too big and settles in 0.2 s, with a white flash frame
            c.drawImage(b, 0, 0)
            k = clamp(p / 0.35)
            if p < 0.18:
                c.drawImage(a, 0, 0)
            else:
                self._draw(c, b, scale=1.08 - 0.08 * ease_out(k), alpha=1.0, blur=6 * (1 - k))
            fl = bell(clamp((p - 0.1) / 0.25))
            if fl > 0:
                c.drawRect(skia.Rect(0, 0, W, H), lf.fill_paint((255, 250, 240), 0.32 * fl))
        elif kind == "sandfall":
            # arena world (long-form #6, 10/12/2026): sand pours down the frame like an hourglass emptying; above the
            # uneven falling front the next scene is already there, with a dust band and streaking grains at the
            # edge. Vertical only.
            e2 = ease_in_out(p)
            front = -180 + (H + 360) * e2
            c.drawImage(a, 0, 0)
            edge = skia.Path()
            edge.moveTo(0, 0)
            xs_ = np.linspace(0, W, 49)
            fy = front + 34 * np.sin(xs_ / 210 + 2.0 * p) + 16 * np.sin(xs_ / 77 + 1.3)
            for xx, yy in zip(xs_, fy):
                edge.lineTo(float(xx), float(yy))
            edge.lineTo(W, 0)
            edge.close()
            c.save()
            c.clipPath(edge, skia.ClipOp.kIntersect, True)
            c.drawImage(b, 0, 0)
            c.restore()
            band = skia.GradientShader.MakeLinear([skia.Point(0, front - 200), skia.Point(0, front + 50)],
                                                  [lf.col((214, 170, 104), 0), lf.col((226, 186, 120), 0.7),
                                                   lf.col((196, 150, 90), 0)], [0.0, 0.82, 1.0])
            c.drawRect(skia.Rect(0, front - 200, W, front + 50), skia.Paint(Shader=band))
            rng = np.random.default_rng(13)
            gx = rng.uniform(0, W, 900)
            lag = rng.uniform(-40, 300, 900)
            ln = rng.uniform(4, 20, 900)
            gy = front - lag + 30 * np.sin(gx / 210 + 2.0 * p)
            for k_, colr in enumerate(((236, 204, 140), (196, 140, 76), (150, 98, 50))):
                sel = slice(k_ * 300, (k_ + 1) * 300)
                pts = []
                for xx, yy, l_ in zip(gx[sel], gy[sel], ln[sel]):
                    if -30 < yy < H + 30:
                        pts += [skia.Point(float(xx), float(yy - l_)), skia.Point(float(xx), float(yy))]
                if pts:
                    c.drawPoints(skia.Canvas.kLines_PointMode, pts,
                                 skia.Paint(Color=lf.col(colr, 0.85), StrokeWidth=2.2 + k_ * 0.6, AntiAlias=True,
                                            StrokeCap=skia.Paint.kRound_Cap))
        elif kind == "calendar":
            # weekly library (12/12/2026): the outgoing scene is a wall-calendar page. It lifts on the ring binding at
            # the top and flips up towards the camera (perspective: its bottom edge widens as it comes closer and
            # rises to the hinge), darkening as it turns away from the light, while it casts a shadow on the next
            # scene below. Vertical motion only. For time passing: a night, a year, the days of an exile.
            c.drawImage(b, 0, 0)
            q = ease_in(clamp(p / 0.82))
            th = q * math.pi / 2
            if th < math.pi / 2 - 0.01:
                hy = H * math.cos(th)
                spread = 1 + 0.24 * math.sin(th)
                sh_a = 0.5 * math.sin(th * 2) + 0.15 * math.sin(th)
                shade = skia.GradientShader.MakeLinear([skia.Point(0, hy), skia.Point(0, hy + 220)],
                                                       [lf.col((0, 0, 0), sh_a), lf.col((0, 0, 0), 0)], [0, 1])
                c.drawRect(skia.Rect(0, hy, W, min(H, hy + 220)), skia.Paint(Shader=shade))
                m = skia.Matrix()
                m.setPolyToPoly([skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)],
                                [skia.Point(0, 0), skia.Point(W, 0), skia.Point(W / 2 + W / 2 * spread, hy),
                                 skia.Point(W / 2 - W / 2 * spread, hy)])
                c.save()
                c.concat(m)
                c.drawImage(a, 0, 0)
                c.drawRect(skia.Rect(0, 0, W, H), lf.fill_paint((10, 8, 6), 0.55 * math.sin(th) ** 1.5))
                curl = skia.GradientShader.MakeLinear([skia.Point(0, H - 120), skia.Point(0, H)],
                                                      [lf.col((255, 246, 226), 0), lf.col((255, 246, 226), 0.35 * math.sin(th))], [0, 1])
                c.drawRect(skia.Rect(0, H - 120, W, H), skia.Paint(Shader=curl))
                c.restore()
            ring = bell(clamp(p / 0.95))
            if ring > 0.02:
                c.drawRect(skia.Rect(0, 0, W, 34), lf.fill_paint((20, 16, 14), 0.85 * ring))
                for i in range(24):
                    rx = (i + 0.5) * W / 24
                    c.drawOval(skia.Rect(rx - 9, 6, rx + 9, 48), lf.stroke_paint((196, 190, 178), 0.9 * ring, 4))
        elif kind == "cut":
            # a hard cut softened by a few frames of crossfade (the outliers' edit: cuts every 3-6 s)
            c.drawImage(a, 0, 0)
            self._draw(c, b, alpha=clamp(p * 1.4))
        elif kind == "blur_dissolve":
            self._draw(c, a, alpha=1.0, blur=22 * e)
            self._draw(c, b, alpha=e, blur=22 * (1 - e))
        elif kind == "ink_spread":
            x, y = tr.get("pos_ref", {}).get("xy", (W / 2, H / 2))
            c.drawImage(a, 0, 0)
            r = ease_in(clamp(p * 1.1)) ** 0.8 * DIAG * 1.05
            if r > 1:
                self._clip_circle(c, x, y, r, b, wobble=0.06, t=t)
        elif kind == "iris_lock":
            x, y = tr.get("pos", (W / 2, H / 2))
            # close onto the lock, hold a spark of light, open the next scene from that same point
            c.clear(lf.col(lf.THEMES["dark"].bg))
            q1 = clamp(p / 0.5)
            r1 = (1 - ease_in(q1)) * DIAG
            if r1 > 1:
                path = self._clip_circle(c, x, y, r1, a)
                c.drawPath(path, lf.stroke_paint(gold, 0.9, 5, blur=6))
                c.drawPath(path, lf.stroke_paint((255, 240, 200), 0.8, 2))
            q2 = clamp((p - 0.55) / 0.45)
            if q2 > 0:
                path = self._clip_circle(c, x, y, ease_out(q2) * DIAG * 1.1, b)
                c.drawPath(path, lf.stroke_paint(gold, 0.8 * (1 - q2), 5, blur=6))
            hold = bell(clamp((p - 0.38) / 0.3))
            if hold > 0:
                g = skia.GradientShader.MakeRadial(skia.Point(x, y), 90, [lf.col((255, 236, 180), hold), lf.col(gold, 0)], [0, 1])
                c.drawCircle(x, y, 90, skia.Paint(Shader=g, BlendMode=skia.BlendMode.kPlus))
        else:
            self._draw(c, a)
            self._draw(c, b, alpha=e)

    # ------------------------------------------------------------ outputs

    def stills(self, times, out_dir: Path):
        out_dir.mkdir(parents=True, exist_ok=True)
        for t in times:
            surf = self.frame(t, int(t * FPS))
            surf.makeImageSnapshot().save(str(out_dir / f"still_{t:06.2f}.png"), skia.kPNG)

    def transition_times(self):
        return [round(tr["at"] - tr["dur"] / 2 + tr["dur"] * f, 3) for tr in self.transitions for f in (0.3, 0.6)]

    def scene_bounds(self):
        n_total = int(round(self.duration * FPS))
        bounds = [(s.name, int(round(s.start * FPS)), int(round(s.end * FPS))) for s in self.scenes]
        bounds[-1] = (bounds[-1][0], bounds[-1][1], n_total)
        return bounds

    def render(self, workdir: Path, part_of: tuple[int, int] | None = None):
        """Render every scene to its own file, then join them. part_of=(i, n) renders only the
        scenes i, i+n, i+2n... (to split the work across processes or machines); join with concat()."""
        workdir.mkdir(parents=True, exist_ok=True)
        for idx, (name, f0, f1) in enumerate(self.scene_bounds()):
            if part_of and idx % part_of[1] != part_of[0]:
                continue
            part = workdir / f"scene_{name}.mp4"
            if part.exists() and part_of:
                continue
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
            print(f"cena {name}: {f1 - f0} quadros", flush=True)
        if part_of:
            return None
        return self.concat(workdir)

    def concat(self, workdir: Path):
        parts = [workdir / f"scene_{name}.mp4" for name, _, _ in self.scene_bounds()]
        missing = [p.name for p in parts if not p.exists()]
        if missing:
            raise SystemExit(f"faltam cenas: {missing}")
        listing = workdir / "concat.txt"
        listing.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
        silent = workdir / "video_silent.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy",
                        str(silent)], check=True)
        themes = [(s.start, s.end, s.theme) for s in self.scenes]
        (workdir / "cues.json").write_text(json.dumps({"duration": self.duration, "cues": self.cues, "themes": themes,
                                                       "music": self.music, "bed": self.bed,
                                                       "score": self.score, "music_gain": self.music_gain}))
        return silent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--narr", required=True, type=Path)
    ap.add_argument("--stills", default="")
    ap.add_argument("--transitions", action="store_true")
    ap.add_argument("--out", action="store_true", help="render the full video into --work")
    ap.add_argument("--work", type=Path, default=Path("work"))
    ap.add_argument("--video", default=None, help="folder name under longform/videos (default: the pilot)")
    ap.add_argument("--part", default=None, help="i/n: render only every n-th scene starting at i (parallel runs)")
    ap.add_argument("--concat", action="store_true", help="join the scene files already in --work")
    ap.add_argument("--shots", type=Path, default=None, help="use this shot list instead of the video's scenes.py")
    ap.add_argument("--check", action="store_true", help="build only: print the shot list warnings and stop")
    args = ap.parse_args()
    film = Film(args.narr, args.video, args.shots)
    print(f"duração {film.duration:.2f}s, {len(film.scenes)} cenas, {len(film.transitions)} transições, {len(film.cues)} efeitos")
    if args.check:
        return
    if args.stills:
        film.stills([float(x) for x in args.stills.split(",")], args.work / "stills")
    if args.transitions:
        film.stills(film.transition_times(), args.work / "transitions")
    if args.out:
        part = tuple(int(x) for x in args.part.split("/")) if args.part else None
        result = film.render(args.work, part)
        if result:
            print(f"vídeo sem som: {result}")
    if args.concat:
        print(f"vídeo sem som: {film.concat(args.work)}")


if __name__ == "__main__":
    main()
