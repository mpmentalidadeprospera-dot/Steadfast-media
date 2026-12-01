"""Drawing kit for The Steadfast long-form videos (1920x1080, skia).

Everything is drawn in code: brand palette, kinetic words that pop in on the
narration, and line-art drawn by a single point of light (the brand's
light-painting signature). Scenes are plain functions of absolute time.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import skia

W, H, FPS = 1920, 1080, 30
ROOT = Path(__file__).resolve().parent
FONT_DIR = ROOT / "fonts"

BG = (8, 7, 6)
GOLD = (201, 168, 76)
GOLD_HI = (232, 184, 48)
TEXT = (240, 237, 230)
DIM = (138, 129, 112)
CARD = (19, 16, 12)
LINE = GOLD_HI  # colour of the light-painted line art


def col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(max(0, min(1, a)) * 255))


# ------------------------------------------------------------------ fonts

_VP = skia.FontArguments.VariationPosition
_cache: dict = {}


def newsreader(weight=500, opsz=72):
    key = ("nr", weight, opsz)
    if key not in _cache:
        tf = skia.Typeface.MakeFromFile(str(FONT_DIR / "Newsreader-VF.ttf"))
        coords = _VP.Coordinates([_VP.Coordinate(0x77676874, weight), _VP.Coordinate(0x6F70737A, opsz)])
        args = skia.FontArguments()
        args.setVariationDesignPosition(_VP(coords))
        _cache[key] = tf.makeClone(args)
    return _cache[key]


def fell(italic=False):
    key = ("fell", italic)
    if key not in _cache:
        name = "IMFellEnglish-Italic.ttf" if italic else "IMFellEnglish-Regular.ttf"
        _cache[key] = skia.Typeface.MakeFromFile(str(FONT_DIR / name))
    return _cache[key]


# ------------------------------------------------------------------ easing

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def prog(t, t0, dur):
    return clamp((t - t0) / dur) if dur > 0 else float(t >= t0)


def ease_out(x):
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    return 4 * x**3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_back(x, s=1.9):
    x -= 1
    return 1 + (s + 1) * x**3 + s * x**2


def lerp(a, b, x):
    return a + (b - a) * x


# ------------------------------------------------------------------ paints

def stroke_paint(rgb, a=1.0, width=4.0, blur=0.0):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=width, Color=col(rgb, a))
    p.setStrokeCap(skia.Paint.kRound_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def fill_paint(rgb, a=1.0, blur=0.0):
    p = skia.Paint(AntiAlias=True, Color=col(rgb, a))
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


# ------------------------------------------------------------------ background

class Backdrop:
    """Warm radial glow on near-black, drifting gold dust and film grain."""

    def __init__(self, seed=3):
        rng = np.random.default_rng(seed)
        self.dust = rng.random((70, 4))  # x, y, size, speed
        self.grain = []
        for _ in range(6):
            noise = (rng.random((H // 2, W // 2)) * 255).astype(np.uint8)
            rgba = np.dstack([noise, noise, noise, np.full_like(noise, 255)])
            img = skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType)
            self.grain.append(img)
        shader = skia.GradientShader.MakeRadial(
            skia.Point(W * 0.5, H * 0.45), W * 0.75, [col((24, 19, 12)), col(BG)], [0.0, 1.0]
        )
        self.glow = skia.Paint(Shader=shader)

    def draw(self, c: skia.Canvas, t: float, warmth=1.0):
        c.clear(col(BG))
        p = skia.Paint(self.glow)
        p.setAlphaf(warmth)
        c.drawRect(skia.Rect(0, 0, W, H), p)
        for x, y, s, v in self.dust:
            px = (x * W + t * (6 + 14 * v)) % W
            py = (y * H - t * (4 + 10 * v)) % H
            a = 0.10 + 0.18 * (0.5 + 0.5 * math.sin(t * (0.6 + v) + x * 9))
            c.drawCircle(px, py, 1.0 + 2.2 * s, fill_paint(GOLD, a, blur=1.2 + 2 * s))

    def grain_over(self, c: skia.Canvas, frame: int):
        img = self.grain[frame % len(self.grain)]
        p = skia.Paint(BlendMode=skia.BlendMode.kOverlay)
        p.setAlphaf(0.045)
        c.drawImageRect(img, skia.Rect(0, 0, W, H), skia.SamplingOptions(), p)
        vig = skia.GradientShader.MakeRadial(
            skia.Point(W / 2, H / 2), W * 0.72, [col(BG, 0.0), col(BG, 0.0), col(BG, 0.85)], [0.0, 0.55, 1.0]
        )
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=vig))


# ------------------------------------------------------------------ text

def text_width(s, font):
    return font.measureText(s)


def glow_text(c, s, x, y, font, rgb, a=1.0, glow=0.0, align="left"):
    w = font.measureText(s)
    if align == "center":
        x -= w / 2
    elif align == "right":
        x -= w
    if glow > 0:
        c.drawString(s, x, y, font, fill_paint(rgb, a * glow * 0.75, blur=font.getSize() * 0.12))
    c.drawString(s, x, y, font, fill_paint(rgb, a))
    return w


@dataclass
class Word:
    text: str
    start: float
    end: float
    gold: bool = False


def layout_words(words, font, max_w, line_gap=1.18):
    """Greedy wrap; returns rows of (word, x_offset_in_row, row_width)."""
    space = font.measureText(" ")
    rows, row, w_row = [], [], 0.0
    for wd in words:
        ww = font.measureText(wd.text)
        add = ww if not row else w_row + space + ww
        if row and add > max_w:
            rows.append((row, w_row))
            row, w_row = [], 0.0
            add = ww
        row.append((wd, (w_row + space) if row else 0.0, ww))
        w_row = add
    if row:
        rows.append((row, w_row))
    return rows, font.getSize() * line_gap


def kinetic(c, words, t, cx, cy, font, max_w=1500, rgb=None, gold_rgb=None, pop=0.22, align="center",
            fade_out_at=None, rise=26, glow_gold=1.0):
    """Words appear one by one at their spoken time with a small pop."""
    rgb = TEXT if rgb is None else rgb
    gold_rgb = GOLD_HI if gold_rgb is None else gold_rgb
    rows, lh = layout_words(words, font, max_w)
    total_h = lh * len(rows)
    y0 = cy - total_h / 2 + font.getSize() * 0.8
    out_a = 1.0 if fade_out_at is None else 1 - prog(t, fade_out_at, 0.35)
    for r, (row, row_w) in enumerate(rows):
        x0 = cx - row_w / 2 if align == "center" else cx
        y = y0 + r * lh
        for wd, off, ww in row:
            k = prog(t, wd.start - 0.04, pop)
            if k <= 0:
                continue
            s = ease_back(k, 2.2) if k < 1 else 1.0
            a = ease_out(k) * out_a
            c.save()
            px, py = x0 + off + ww / 2, y - font.getSize() * 0.3
            c.translate(px, py + (1 - ease_out(k)) * rise)
            c.scale(lerp(0.72, 1.0, s), lerp(0.72, 1.0, s))
            c.translate(-px, -py)
            glow_text(c, wd.text, x0 + off, y, font, gold_rgb if wd.gold else rgb, a, glow=glow_gold if wd.gold else 0)
            c.restore()


# ------------------------------------------------------------------ light painting

@dataclass
class Drawing:
    """Line art as a list of polylines drawn in order by one point of light."""

    strokes: list = field(default_factory=list)

    def add(self, pts):
        self.strokes.append([tuple(p) for p in pts])
        return self

    def length(self):
        return sum(_poly_len(s) for s in self.strokes)

    def draw(self, c, p, rgb=None, width=4.0, a=1.0, glow=1.0, pen=True):
        """Draw the first p (0..1) of the total length; returns pen position."""
        rgb = LINE if rgb is None else rgb
        total = self.length()
        remaining = total * clamp(p)
        tip = None
        path = skia.Path()
        for s in self.strokes:
            if remaining <= 0:
                break
            seg_len = _poly_len(s)
            pts = s if remaining >= seg_len else _cut(s, remaining)
            remaining -= seg_len
            path.moveTo(*pts[0])
            for q in pts[1:]:
                path.lineTo(*q)
            tip = pts[-1]
        if glow:
            c.drawPath(path, stroke_paint(rgb, a * 0.55 * glow, width * 3.2, blur=width * 2.2))
        c.drawPath(path, stroke_paint(rgb, a, width))
        if pen and tip is not None and 0 < p < 1:
            light_point(c, tip, a)
        return tip


def light_point(c, xy, a=1.0, r=9):
    x, y = xy
    c.drawCircle(x, y, r * 3.2, fill_paint(GOLD_HI, 0.35 * a, blur=r * 2.4))
    c.drawCircle(x, y, r * 1.1, fill_paint((255, 236, 180), 0.95 * a, blur=r * 0.5))
    c.drawCircle(x, y, r * 0.45, fill_paint((255, 255, 245), a))


def _poly_len(pts):
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))


def _cut(pts, length):
    out = [pts[0]]
    for i in range(len(pts) - 1):
        d = math.dist(pts[i], pts[i + 1])
        if length <= d:
            f = length / d if d else 0
            out.append((lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)))
            return out
        length -= d
        out.append(pts[i + 1])
    return out


def arc(cx, cy, r, a0, a1, n=40, rx=None, ry=None):
    rx = rx or r
    ry = ry or r
    return [(cx + rx * math.cos(math.radians(lerp(a0, a1, i / n))), cy + ry * math.sin(math.radians(lerp(a0, a1, i / n)))) for i in range(n + 1)]


def bezier(p0, p1, p2, p3, n=30):
    pts = []
    for i in range(n + 1):
        u = i / n
        x = (1 - u) ** 3 * p0[0] + 3 * (1 - u) ** 2 * u * p1[0] + 3 * (1 - u) * u**2 * p2[0] + u**3 * p3[0]
        y = (1 - u) ** 3 * p0[1] + 3 * (1 - u) ** 2 * u * p1[1] + 3 * (1 - u) * u**2 * p2[1] + u**3 * p3[1]
        pts.append((x, y))
    return pts


def rect_pts(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]


def rrect_pts(x, y, w, h, r, n=8):
    pts = []
    for cx, cy, a0 in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        pts += arc(cx, cy, r, a0, a0 + 90, n)
    pts.append(pts[0])
    return pts


# ------------------------------------------------------------------ UI pieces

def pill(c, x, y, s, font, a=1.0, scale=1.0, gold=False, strike=0.0):
    tw = font.measureText(s)
    pad_x, h = 34, font.getSize() * 1.9
    w = tw + pad_x * 2
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    rr = skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), h / 2, h / 2)
    c.drawRRect(rr, fill_paint(CARD, 0.96 * a))
    c.drawRRect(rr, stroke_paint(GOLD_HI if gold else GOLD, a * (1 if gold else 0.7), 2.5))
    if gold:
        c.drawRRect(rr, stroke_paint(GOLD_HI, a * 0.5, 6, blur=10))
    glow_text(c, s, 0, font.getSize() * 0.34, font, GOLD_HI if gold else TEXT, a, align="center")
    if strike > 0:
        c.drawLine(-w / 2 + 18, 0, -w / 2 + 18 + (w - 36) * strike, 0, stroke_paint(GOLD_HI, a, 4))
    c.restore()
    return w, h


def card(c, x, y, w, h, a=1.0, border=GOLD, glow=0.0):
    rr = skia.RRect.MakeRectXY(skia.Rect(x, y, x + w, y + h), 22, 22)
    if glow:
        c.drawRRect(rr, stroke_paint(GOLD_HI, a * glow * 0.6, 10, blur=18))
    c.drawRRect(rr, fill_paint(CARD, 0.97 * a))
    c.drawRRect(rr, stroke_paint(border, a * 0.85, 2.5))


def bubble(c, x, y, s, font, a=1.0, scale=1.0, tail="left", gold=False):
    tw = font.measureText(s)
    w, h = tw + 56, font.getSize() * 2.1
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    rr = skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), 26, 26)
    c.drawRRect(rr, fill_paint(CARD, 0.95 * a))
    c.drawRRect(rr, stroke_paint(GOLD_HI if gold else DIM, a, 2.5))
    tx = -w / 2 + 40 if tail == "left" else w / 2 - 40
    path = skia.Path()
    path.moveTo(tx - 12, h / 2 - 1)
    path.lineTo(tx + (-8 if tail == "left" else 8), h / 2 + 26)
    path.lineTo(tx + 12, h / 2 - 1)
    c.drawPath(path, fill_paint(CARD, 0.95 * a))
    c.drawPath(path, stroke_paint(GOLD_HI if gold else DIM, a, 2.5))
    glow_text(c, s, 0, font.getSize() * 0.34, font, GOLD_HI if gold else TEXT, a, align="center", glow=0.6 if gold else 0)
    c.restore()


def lock_icon(c, x, y, s=1.0, a=1.0, open_=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    body = skia.RRect.MakeRectXY(skia.Rect(-30, -6, 30, 42), 8, 8)
    c.drawRRect(body, fill_paint(GOLD_HI, a))
    sh = skia.Path()
    for i, (px, py) in enumerate(arc(0, -10 - open_ * 16, 19, 180, 360, 24)):
        (sh.moveTo if i == 0 else sh.lineTo)(px, py)
    sh.lineTo(19, -6 - open_ * 16)
    sh.moveTo(-19, -10 - open_ * 16)
    sh.lineTo(-19, -6)
    c.drawPath(sh, stroke_paint(GOLD_HI, a, 7))
    c.drawCircle(0, 14, 6, fill_paint(CARD, a))
    c.restore()
