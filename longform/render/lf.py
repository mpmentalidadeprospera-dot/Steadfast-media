"""Drawing kit for The Steadfast long-form videos (1920x1080, skia).

Two themes alternate by section to keep long videos from going visually flat:
  dark  — warm deep brown, gold light-painting (hooks, quotes, epic moments)
  light — parchment and ink with gold accents (explanations, lists, examples)
Colours are module globals swapped by set_theme(), and every helper reads
them at call time, so a scene simply draws "lf.GOLD" and gets its theme.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import skia

# Frame size: 1920x1080 for the long videos; STEADFAST_SIZE=1080x1920 renders the same kit natively in 9:16
# (Shorts-ponte, shorts-from-long skill). Shot lists carry their own coordinates for the size they target.
import os as _os
W, H = (int(v) for v in _os.environ.get("STEADFAST_SIZE", "1920x1080").lower().split("x"))
FPS = 30
VERTICAL = H > W
ROOT = Path(__file__).resolve().parent
FONT_DIR = ROOT / "fonts"


@dataclass(frozen=True)
class Theme:
    name: str
    bg: tuple
    glow_center: tuple
    gold: tuple
    gold_hi: tuple
    text: tuple
    dim: tuple
    card: tuple
    line: tuple
    glow_k: float        # how much glow helpers add (glow reads as haze on paper)
    ink_pen: bool        # pen tip: ink dot on paper, point of light on dark
    grain_alpha: float
    vignette: tuple
    vignette_alpha: float


THEMES = {
    "dark": Theme("dark", (24, 19, 14), (78, 59, 33), (226, 186, 92), (247, 200, 70), (250, 244, 232),
                  (176, 160, 132), (40, 32, 24), (247, 200, 70), 1.0, False, 0.045, (10, 8, 6), 0.8),
    "light": Theme("light", (238, 229, 210), (252, 248, 238), (168, 118, 28), (178, 112, 8), (30, 25, 19),
                   (112, 98, 78), (250, 245, 234), (58, 42, 26), 0.32, True, 0.06, (196, 180, 150), 0.55),
    # iron: cold slate night with forge-gold light (long-form #2, the chains)
    "iron": Theme("iron", (17, 19, 23), (52, 58, 68), (222, 184, 98), (248, 202, 82), (236, 238, 242),
                  (150, 157, 168), (30, 34, 40), (248, 202, 82), 0.95, False, 0.05, (6, 7, 9), 0.85),
    # stage: oxblood velvet theatre with warm footlights and a spotlight haze (long-form #3, masks and strings)
    "stage": Theme("stage", (22, 9, 11), (86, 30, 30), (228, 184, 96), (250, 204, 92), (250, 241, 230),
                   (190, 156, 146), (46, 18, 21), (250, 204, 92), 1.0, False, 0.05, (7, 2, 3), 0.86),
    # night: blue-black sky, silver moonlight for the line art, warm lamplight gold for the turn words
    # (long-form #4, Seneca's letter 10: a young man walking alone outside the city)
    "night": Theme("night", (8, 12, 23), (28, 42, 72), (226, 190, 112), (250, 210, 118), (234, 238, 247),
                   (148, 160, 186), (17, 24, 41), (208, 222, 248), 1.0, False, 0.05, (2, 4, 9), 0.88),
    # lamp: a room lit by one oil lamp, warm amber mid-tones (format v2, 06/12/2026): the "bright" scenes of a
    # dark video without the white flash of parchment
    "lamp": Theme("lamp", (40, 26, 15), (132, 86, 42), (240, 196, 112), (255, 214, 132), (252, 242, 224),
                  (206, 176, 136), (58, 38, 22), (250, 224, 176), 0.9, False, 0.05, (12, 7, 3), 0.78),
    # marble: cold grey stone lit from above, faint veins drifting, stone dust falling; pictures become white marble
    # (long-form #5, "not a statue": the cold half of the video)
    "marble": Theme("marble", (40, 43, 49), (92, 98, 110), (230, 192, 110), (252, 212, 124), (246, 247, 250),
                    (172, 178, 190), (56, 60, 68), (226, 231, 240), 0.85, False, 0.05, (9, 10, 13), 0.82),
    # charcoal: deep charcoal and amber lamplight (long-form #5 remake, 07/12: the grade of the niche's outliers);
    # the light, dust and fog come from the shot's "atmo" layer, the statues from "statue"
    "charcoal": Theme("charcoal", (13, 12, 11), (46, 34, 22), (232, 184, 98), (255, 208, 120), (248, 240, 226),
                      (178, 160, 136), (30, 25, 20), (255, 214, 158), 1.0, False, 0.07, (0, 0, 0), 0.92),
    # paper: the collage world (07/12/2026, the style Everson chose): cream paper, ink, coral and mustard; the paper,
    # washes and hills themselves come from the shot's "collage" layer
    "paper": Theme("paper", (236, 227, 205), (240, 232, 212), (186, 140, 40), (210, 104, 82), (34, 28, 22),
                   (110, 96, 80), (244, 236, 216), (34, 28, 22), 0.3, True, 0.05, (90, 64, 36), 0.30),
    # hearth: human warmth, a low rose-ember glow with sparks rising; pictures turn warm rose (long-form #5, the
    # warm half: tears, friends, fathers)
    "hearth": Theme("hearth", (36, 15, 14), (126, 46, 36), (242, 184, 98), (255, 208, 122), (252, 240, 230),
                    (210, 166, 150), (54, 24, 21), (248, 200, 172), 0.95, False, 0.05, (9, 3, 3), 0.84),
}

TH: Theme = THEMES["dark"]
BG = GOLD = GOLD_HI = TEXT = DIM = CARD = LINE = (0, 0, 0)


def set_theme(name: str) -> Theme:
    global TH, BG, GOLD, GOLD_HI, TEXT, DIM, CARD, LINE
    TH = THEMES[name]
    BG, GOLD, GOLD_HI, TEXT, DIM, CARD, LINE = TH.bg, TH.gold, TH.gold_hi, TH.text, TH.dim, TH.card, TH.line
    return TH


set_theme("dark")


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


def font(tf, size):
    return skia.Font(tf, size)


# ------------------------------------------------------------------ easing

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def prog(t, t0, dur):
    return clamp((t - t0) / dur) if dur > 0 else float(t >= t0)


def ease_out(x):
    return 1 - (1 - x) ** 3


def ease_in(x):
    return x**3


def ease_in_out(x):
    return 4 * x**3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_back(x, s=1.9):
    x -= 1
    return 1 + (s + 1) * x**3 + s * x**2


def spring(x, freq=3.2, damp=5.0):
    """0 -> 1 with a damped overshoot (for swinging, landing)."""
    if x <= 0:
        return 0.0
    return 1 - math.exp(-damp * x) * math.cos(2 * math.pi * freq * x)


def lerp(a, b, x):
    return a + (b - a) * x


def bell(x):
    return math.sin(math.pi * clamp(x)) ** 2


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
    """Dark: warm glow + drifting gold dust. Light: parchment fibres + soft vignette."""

    def __init__(self, seed=3):
        rng = np.random.default_rng(seed)
        self.dust = rng.random((70, 4))
        self.grain = []
        for _ in range(6):
            noise = (rng.random((H // 2, W // 2)) * 255).astype(np.uint8)
            self.grain.append(_gray_image(noise))
        # parchment: soft blotches (tiny noise scaled up smoothly) + short faint fibres
        self.blotches = _gray_image((150 + rng.random((H // 60 + 2, W // 60 + 2)) * 105).astype(np.uint8))
        self.fibres = _gray_image((185 + rng.random((H // 2, W // 18)) * 70).astype(np.uint8))
        self._glow = {}
        self._vig = {}

    def _glow_paint(self):
        if TH.name not in self._glow:
            shader = skia.GradientShader.MakeRadial(
                skia.Point(W * 0.5, H * 0.46), W * 0.78, [col(TH.glow_center), col(TH.bg)], [0.0, 1.0]
            )
            self._glow[TH.name] = skia.Paint(Shader=shader)
        return self._glow[TH.name]

    def _stage_light(self, c, t):
        """Stage: footlight glow from the floor and a soft spotlight cone from the fly tower."""
        if "stage_foot" not in self._glow:
            self._glow["stage_foot"] = skia.Paint(Shader=skia.GradientShader.MakeRadial(
                skia.Point(W * 0.5, H * 1.08), W * 0.62, [col((255, 170, 90), 0.20), col((255, 150, 80), 0.0)], [0.0, 1.0]))
        self._blit(c, "stage_foot_img", self._glow["stage_foot"])
        sway = 26 * math.sin(t * 0.23)
        cone = skia.Path()
        cone.moveTo(W * 0.5 - 40 + sway, -20)
        cone.lineTo(W * 0.5 + 40 + sway, -20)
        cone.lineTo(W * 0.5 + 520 + sway * 3, H)
        cone.lineTo(W * 0.5 - 520 + sway * 3, H)
        cone.close()
        c.drawPath(cone, fill_paint((255, 226, 170), 0.045, blur=60))

    def _night_sky(self, c, t):
        """Night: a cold moon halo high on the right, twinkling stars in the upper sky and a low mist bank
        drifting along the bottom (all slow, so text stays the focus)."""
        if "night_moon" not in self._glow:
            self._glow["night_moon"] = skia.Paint(Shader=skia.GradientShader.MakeRadial(
                skia.Point(W * 0.82, H * 0.14), W * 0.42,
                [col((190, 210, 255), 0.16), col((150, 175, 230), 0.05), col((120, 150, 210), 0.0)], [0.0, 0.35, 1.0]))
            rng = np.random.default_rng(41)
            self._stars = np.column_stack([rng.random(140) * W, (rng.random(140) ** 1.6) * H * 0.72,
                                           rng.uniform(0.6, 2.1, 140), rng.uniform(0.3, 1.6, 140), rng.uniform(0, 6.3, 140)])
        self._blit(c, "night_moon_img", self._glow["night_moon"])
        for x, y, r, sp, ph in self._stars:
            a = 0.22 + 0.5 * (0.5 + 0.5 * math.sin(t * sp + ph)) ** 3
            c.drawCircle(x, y, r, fill_paint((222, 232, 255), a, blur=0.6 + r * 0.4))
        for k, (yy, amp, spd, al) in enumerate(((H * 0.93, 60, 9.0, 0.07), (H * 1.0, 80, -6.0, 0.09))):
            x0 = (t * spd + k * 500) % (W * 0.5)
            for j in range(-1, 4):
                cx = x0 + j * W * 0.5
                c.drawOval(skia.Rect(cx - W * 0.34, yy - amp, cx + W * 0.34, yy + amp),
                           fill_paint((150, 170, 210), al, blur=50))

    def _lamp_light(self, c, t):
        """Lamp: a warm pool of light from low on the left that breathes like a flame."""
        f = 0.85 + 0.1 * math.sin(t * 7.3) * math.sin(t * 3.1 + 1) + 0.05 * math.sin(t * 13.7)
        g = skia.GradientShader.MakeRadial(skia.Point(W * 0.3, H * 0.78), W * 0.6,
                                           [col((255, 170, 80), 0.26), col((255, 150, 70), 0.0)], [0.0, 1.0])
        self._blit(c, "lamp_img", skia.Paint(Shader=g), f)

    def _baked(self, key, paint, alpha=1.0):
        """Full-frame gradients cost ~30 ms each on the CPU rasterizer: draw each one once into an image, then blit it
        (~1 ms), with the paint alpha for the ones that breathe (lamp, hearth)."""
        if key not in self._glow or not isinstance(self._glow[key], skia.Image):
            s = skia.Surface(W, H)
            s.getCanvas().clear(skia.Color(0, 0, 0, 0))
            s.getCanvas().drawRect(skia.Rect(0, 0, W, H), paint)
            self._glow[key] = s.makeImageSnapshot()
        p = skia.Paint()
        p.setAlphaf(max(0.0, min(1.0, alpha)))
        return self._glow[key], p

    def _blit(self, c, key, paint, alpha=1.0):
        img, p = self._baked(key, paint, alpha)
        c.drawImage(img, 0, 0, skia.SamplingOptions(), p)

    def _dot(self, rgb):
        """A soft round sprite (drawn once) for dust and embers: far cheaper than a blurred circle per particle."""
        key = ("dot", rgb)
        if key not in self._glow:
            s = skia.Surface(64, 64)
            cc = s.getCanvas()
            cc.clear(skia.Color(0, 0, 0, 0))
            g = skia.GradientShader.MakeRadial(skia.Point(32, 32), 30, [col(rgb, 1.0), col(rgb, 0.55), col(rgb, 0.0)], [0.0, 0.35, 1.0])
            cc.drawCircle(32, 32, 30, skia.Paint(Shader=g))
            self._glow[key] = s.makeImageSnapshot()
        return self._glow[key]

    def _sprite(self, c, img, x, y, r, a):
        p = skia.Paint()
        p.setAlphaf(max(0.0, min(1.0, a)))
        c.drawImageRect(img, skia.Rect(x - r, y - r, x + r, y + r), skia.SamplingOptions(skia.FilterMode.kLinear), p)

    def _marble(self, c, t):
        """Marble: a cold skylight from above, a few soft veins drifting slowly across the stone, fine dust falling.
        The veins are drawn once into an image (blurred strokes are expensive) and only moved each frame."""
        if "marble_top" not in self._glow:
            self._glow["marble_top"] = skia.Paint(Shader=skia.GradientShader.MakeRadial(
                skia.Point(W * 0.5, -H * 0.18), W * 0.75, [col((225, 234, 250), 0.16), col((200, 212, 235), 0.0)], [0.0, 1.0]))
            rng = np.random.default_rng(23)
            surf = skia.Surface(W + 80, H + 60)
            vc = surf.getCanvas()
            vc.clear(skia.Color(0, 0, 0, 0))
            for _ in range(7):
                x0, y0 = rng.uniform(-200, W), rng.uniform(-100, H)
                ang = rng.uniform(-0.6, 0.6) + (math.pi / 2 if rng.random() < 0.3 else 0)
                path, x, y = skia.Path(), x0 + 40, y0 + 30
                path.moveTo(x, y)
                for k in range(60):
                    ang += rng.normal(0, 0.12)
                    x, y = x + math.cos(ang) * 28, y + math.sin(ang) * 28
                    path.lineTo(x, y)
                wdt, al = rng.uniform(0.6, 2.4), rng.uniform(0.03, 0.08)
                vc.drawPath(path, stroke_paint((236, 240, 248), al, wdt, blur=1.5 + wdt))
                vc.drawPath(path, stroke_paint((18, 20, 24), al * 0.6, wdt * 2.5, blur=6))
            self._glow["marble_veins"] = surf.makeImageSnapshot()
            self._mdust = rng.random((60, 4))
        self._blit(c, "marble_top_img", self._glow["marble_top"])
        dx, dy = 14 * math.sin(t * 0.05), 8 * math.cos(t * 0.04)
        c.drawImage(self._glow["marble_veins"], -40 + dx, -30 + dy)
        dot = self._dot((232, 236, 244))
        for x, y, s, v in self._mdust:
            px = (x * W + 10 * math.sin(t * 0.3 + y * 7)) % W
            py = (y * H + t * (10 + 18 * v)) % H
            self._sprite(c, dot, px, py, 2.0 + 3.0 * s, 0.10 + 0.14 * v)

    def _hearth(self, c, t):
        """Hearth: a low rose-ember glow that breathes, and sparks rising and flickering out."""
        f = 0.85 + 0.12 * math.sin(t * 2.1) * math.sin(t * 0.7 + 1) + 0.04 * math.sin(t * 9.3)
        g = skia.GradientShader.MakeRadial(skia.Point(W * 0.5, H * 1.12), W * 0.7,
                                           [col((255, 120, 70), 0.30), col((220, 80, 60), 0.10), col((200, 70, 50), 0.0)],
                                           [0.0, 0.5, 1.0])
        self._blit(c, "hearth_img", skia.Paint(Shader=g), f)
        dot = self._dot((255, 170, 90))
        for x, y, s, v in self.dust[:46]:
            life = (t * (0.08 + 0.1 * v) + y) % 1.0
            px = x * W + 40 * math.sin(t * (0.5 + v) + x * 11) * life
            py = H * (1.05 - life * 0.9)
            a = (0.5 + 0.5 * math.sin(t * (7 + 5 * v) + x * 30)) * (1 - life) * 0.55
            self._sprite(c, dot, px, py, 3.0 + 4.0 * s, a)

    def draw(self, c: skia.Canvas, t: float):
        c.clear(col(BG))
        self._blit(c, ("glow_img", TH.name), self._glow_paint())
        if TH.name in ("charcoal", "paper"):
            return
        if TH.name == "marble":
            self._marble(c, t)
            return
        if TH.name == "hearth":
            self._hearth(c, t)
            return
        if TH.name == "lamp":
            self._lamp_light(c, t)
        if TH.name == "stage":
            self._stage_light(c, t)
        if TH.name == "night":
            self._night_sky(c, t)
        elif TH.name in ("dark", "stage", "lamp"):
            for x, y, s, v in self.dust:
                px = (x * W + t * (6 + 14 * v)) % W
                py = (y * H - t * (4 + 10 * v)) % H
                a = 0.12 + 0.2 * (0.5 + 0.5 * math.sin(t * (0.6 + v) + x * 9))
                c.drawCircle(px, py, 1.0 + 2.2 * s, fill_paint(GOLD, a, blur=1.2 + 2 * s))
        else:
            lin = skia.SamplingOptions(skia.FilterMode.kLinear)
            for img, alpha in ((self.blotches, 0.09), (self.fibres, 0.09)):
                p = skia.Paint(BlendMode=skia.BlendMode.kMultiply)
                p.setAlphaf(alpha)
                c.drawImageRect(img, skia.Rect(0, 0, W, H), lin, p)

    def grain_over(self, c: skia.Canvas, frame: int):
        img = self.grain[frame % len(self.grain)]
        p = skia.Paint(BlendMode=skia.BlendMode.kOverlay)
        p.setAlphaf(TH.grain_alpha)
        c.drawImageRect(img, skia.Rect(0, 0, W, H), skia.SamplingOptions(), p)
        if TH.name not in self._vig:
            shader = skia.GradientShader.MakeRadial(
                skia.Point(W / 2, H / 2), W * 0.72,
                [col(TH.vignette, 0.0), col(TH.vignette, 0.0), col(TH.vignette, TH.vignette_alpha)], [0.0, 0.55, 1.0],
            )
            self._vig[TH.name] = skia.Paint(Shader=shader)
        self._blit(c, ("vig_img", TH.name), self._vig[TH.name])


def _gray_image(arr: np.ndarray) -> skia.Image:
    rgba = np.dstack([arr, arr, arr, np.full_like(arr, 255)])
    return skia.Image.fromarray(np.ascontiguousarray(rgba), colorType=skia.kRGBA_8888_ColorType)


# ------------------------------------------------------------------ text

def glow_text(c, s, x, y, fnt, rgb, a=1.0, glow=0.0, align="left", blur=0.0):
    w = fnt.measureText(s)
    if align == "center":
        x -= w / 2
    elif align == "right":
        x -= w
    g = glow * TH.glow_k
    if g > 0:
        c.drawString(s, x, y, fnt, fill_paint(rgb, a * g * 0.75, blur=fnt.getSize() * 0.12))
    c.drawString(s, x, y, fnt, fill_paint(rgb, a, blur=blur))
    return w


@dataclass
class Word:
    text: str
    start: float
    end: float
    gold: bool = False


def layout_words(words, fnt, max_w, line_gap=1.18):
    space = fnt.measureText(" ")
    rows, row, w_row = [], [], 0.0
    for wd in words:
        ww = fnt.measureText(wd.text)
        add = ww if not row else w_row + space + ww
        if row and add > max_w:
            rows.append((row, w_row))
            row, w_row = [], 0.0
            add = ww
        row.append((wd, (w_row + space) if row else 0.0, ww))
        w_row = add
    if row:
        rows.append((row, w_row))
    return rows, fnt.getSize() * line_gap


def kinetic(c, words, t, cx, cy, fnt, max_w=1500, rgb=None, gold_rgb=None, pop=0.22, align="center",
            rise=26, glow_gold=1.0, style="pop", underline=False, alpha=1.0):
    """Words appear one by one at their spoken time.

    style: pop (scale bounce) | rise (slides up out of a mask) | blur (focus pull) |
           forge (each word lands white-hot and cools to its colour, with a small hammer settle) |
           spot (each word is lit by a small spotlight: a pool of light opens on it and fades, leaving the word) |
           frost (each word condenses out of cold air: a wide, pale, blurred breath that tightens into the word,
                  warms to its colour and leaves a small star glint on landing; night world, long-form #4)
    underline: gold words get a hand-drawn underline traced after they land.
    """
    rgb = TEXT if rgb is None else rgb
    gold_rgb = GOLD_HI if gold_rgb is None else gold_rgb
    rows, lh = layout_words(words, fnt, max_w)
    y0 = cy - lh * len(rows) / 2 + fnt.getSize() * 0.8
    size = fnt.getSize()
    for r, (row, row_w) in enumerate(rows):
        x0 = cx - row_w / 2 if align == "center" else cx
        y = y0 + r * lh
        for wd, off, ww in row:
            k = prog(t, wd.start - (0.08 if style == "frost" else 0.04), pop if style == "pop" else pop * 1.4)
            if k <= 0:
                continue
            color = gold_rgb if wd.gold else rgb
            g = glow_gold if wd.gold else 0
            a = ease_out(k) * alpha
            if style == "pop":
                s = ease_back(k, 2.2) if k < 1 else 1.0
                px, py = x0 + off + ww / 2, y - size * 0.3
                c.save()
                c.translate(px, py + (1 - ease_out(k)) * rise)
                c.scale(lerp(0.72, 1.0, s), lerp(0.72, 1.0, s))
                c.translate(-px, -py)
                glow_text(c, wd.text, x0 + off, y, fnt, color, a, glow=g)
                c.restore()
            elif style == "rise":
                c.save()
                c.clipRect(skia.Rect(x0 + off - 10, y - size * 1.05, x0 + off + ww + 10, y + size * 0.35))
                glow_text(c, wd.text, x0 + off, y + (1 - ease_out(k)) * size * 1.1, fnt, color, alpha, glow=g)
                c.restore()
            elif style == "forge":
                heat = 1 - clamp((t - wd.start) / 0.7)
                hot = (255, 236, 190)
                col_now = tuple(int(lerp(cc, hc, heat ** 1.5)) for cc, hc in zip(color, hot))
                drop = (1 - ease_out(clamp(k * 1.6))) * size * 0.22
                px, py = x0 + off + ww / 2, y - size * 0.3
                sc = lerp(1.12, 1.0, ease_out(clamp(k * 1.4)))
                c.save()
                c.translate(px, py - drop)
                c.scale(sc, sc)
                c.translate(-px, -py)
                glow_text(c, wd.text, x0 + off, y, fnt, col_now, min(1.0, k * 2.5) * alpha, glow=max(g, 0.9 * heat))
                c.restore()
            elif style == "spot":
                px, py = x0 + off + ww / 2, y - size * 0.32
                k2 = prog(t, wd.start - 0.06, 0.5)
                r = (ww * 0.5 + size * 0.5) * (0.35 + 0.65 * ease_out(k2))
                pool = bell(clamp(k2 * 0.9)) * 0.55 * alpha
                if pool > 0.01:
                    sh = skia.GradientShader.MakeRadial(skia.Point(px, py), r * 1.25,
                                                        [col((255, 230, 180), pool), col((255, 210, 150), 0)], [0, 1])
                    c.drawCircle(px, py, r * 1.25, skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kScreen))
                c.save()
                clip = skia.Path()
                clip.addOval(skia.Rect(px - r * 1.4, py - r, px + r * 1.4, py + r))
                c.clipPath(clip, skia.ClipOp.kIntersect, True)
                warm = tuple(int(lerp(cc, 255, 0.5 * pool)) for cc in color)
                glow_text(c, wd.text, x0 + off, y, fnt, warm, min(1.0, k2 * 2.2) * alpha, glow=max(g, pool))
                c.restore()
            elif style == "frost":
                k3 = prog(t, wd.start - 0.08, 0.55)
                e3 = ease_out(k3)
                px, py = x0 + off + ww / 2, y - size * 0.32
                cold = (196, 214, 250)
                col_now = tuple(int(lerp(cc, kc, (1 - e3) ** 1.4)) for cc, kc in zip(color, cold))
                c.save()
                c.translate(px, py - (1 - e3) * size * 0.12)
                c.scale(lerp(1.22, 1.0, e3), lerp(0.94, 1.0, e3))
                c.translate(-px, -py)
                glow_text(c, wd.text, x0 + off, y, fnt, col_now, min(1.0, k3 * 2.0) * alpha,
                          glow=max(g, 0.5 * (1 - e3)), blur=(1 - e3) ** 1.5 * size * 0.22)
                c.restore()
                gl = bell(clamp((t - wd.start - 0.3) / 0.45))
                if gl > 0.02 and len(wd.text) > 3:
                    gx, gy, gs = x0 + off + ww - size * 0.08, y - size * 0.78, size * 0.16 * gl
                    for dx, dy in ((gs, 0), (0, gs)):
                        c.drawLine(gx - dx, gy - dy, gx + dx, gy + dy, stroke_paint((235, 242, 255), gl * alpha, 2.0))
                    c.drawCircle(gx, gy, size * 0.06, fill_paint((220, 232, 255), gl * 0.6 * alpha, blur=5))
            else:  # blur
                glow_text(c, wd.text, x0 + off, y, fnt, color, a, glow=g, blur=(1 - ease_out(k)) * size * 0.18)
            if underline and wd.gold:
                u = ease_in_out(prog(t, wd.start + 0.15, 0.35))
                if u > 0:
                    pts = [(x0 + off + ww * i / 12, y + size * 0.16 + math.sin(i * 0.9) * 1.6) for i in range(13)]
                    Drawing().add(pts).draw(c, u, rgb=gold_rgb, width=max(3, size * 0.06), a=alpha, glow=0.6, pen=False)


def typewriter(c, words, t, cx, cy, fnt, max_w=1300, rgb=None, gold_rgb=None, caret=True):
    """Characters appear across each word's spoken time; gold words glow."""
    rgb = TEXT if rgb is None else rgb
    gold_rgb = GOLD_HI if gold_rgb is None else gold_rgb
    rows, lh = layout_words(words, fnt, max_w)
    y0 = cy - lh * len(rows) / 2 + fnt.getSize() * 0.8
    last = None
    for r, (row, row_w) in enumerate(rows):
        x0 = cx - row_w / 2
        y = y0 + r * lh
        for wd, off, ww in row:
            n = len(wd.text)
            k = prog(t, wd.start, max(0.12, (wd.end - wd.start) * 0.85))
            shown = int(round(n * k))
            if shown <= 0:
                continue
            part = wd.text[:shown]
            glow_text(c, part, x0 + off, y, fnt, gold_rgb if wd.gold else rgb, 1.0, glow=0.9 if wd.gold else 0)
            last = (x0 + off + fnt.measureText(part), y)
    if caret and last and (int(t * 2.5) % 2 == 0):
        c.drawRect(skia.Rect(last[0] + 4, last[1] - fnt.getSize() * 0.75, last[0] + 7, last[1] + 6), fill_paint(GOLD_HI, 0.8))


# ------------------------------------------------------------------ light painting

@dataclass
class Drawing:
    """Line art as polylines traced in order by one point of light (or an ink tip on paper)."""

    strokes: list = field(default_factory=list)

    def add(self, pts):
        self.strokes.append([tuple(p) for p in pts])
        return self

    def extend(self, other: "Drawing"):
        self.strokes += other.strokes
        return self

    def length(self):
        return sum(_poly_len(s) for s in self.strokes)

    def draw(self, c, p, rgb=None, width=4.0, a=1.0, glow=1.0, pen=True):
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
        g = glow * TH.glow_k
        if g:
            c.drawPath(path, stroke_paint(rgb, a * 0.55 * g, width * 3.2, blur=width * 2.2))
        c.drawPath(path, stroke_paint(rgb, a, width))
        if pen and tip is not None and 0 < p < 1:
            light_point(c, tip, a)
        return tip


def light_point(c, xy, a=1.0, r=9):
    x, y = xy
    if TH.ink_pen:
        c.drawCircle(x, y, r * 2.2, fill_paint(GOLD_HI, 0.25 * a, blur=r))
        c.drawCircle(x, y, r * 0.75, fill_paint(TEXT, a))
        return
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


# ------------------------------------------------------------------ effects

def sparks(c, t, t0, x, y, n=26, seed=1, spread=320, life=0.9):
    """A burst of gold sparks from (x, y) starting at t0."""
    k = (t - t0) / life
    if not 0 < k < 1:
        return
    rng = np.random.default_rng(seed)
    for ang, sp, sz in zip(rng.uniform(0, 2 * math.pi, n), rng.uniform(0.35, 1.0, n), rng.uniform(1.5, 4.0, n)):
        d = ease_out(k) * spread * sp
        px, py = x + math.cos(ang) * d, y + math.sin(ang) * d * 0.7 + 60 * k * k
        c.drawCircle(px, py, sz * (1 - k), fill_paint(GOLD_HI, (1 - k) * 0.95, blur=1.2))


def flash(c, t, t0, x, y, strength=1.0, dur=0.5, radius=900):
    k = (t - t0) / dur
    if not 0 < k < 1:
        return
    a = (1 - k) ** 2 * 0.55 * strength * TH.glow_k
    shader = skia.GradientShader.MakeRadial(skia.Point(x, y), radius * (0.6 + 0.6 * k),
                                            [col(GOLD_HI, a), col(GOLD_HI, 0)], [0.0, 1.0])
    mode = skia.BlendMode.kPlus if TH.name in ("dark", "night", "lamp") else skia.BlendMode.kSrcOver
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=shader, BlendMode=mode))


def glints(c, t, pts, seed=4, every=0.9):
    """Little star glints popping on random points (leaves, edges)."""
    rng = np.random.default_rng(seed)
    order = rng.permutation(len(pts))
    for i, idx in enumerate(order[:18]):
        ph = ((t + i * every * 0.37) % every) / every
        if ph > 0.35:
            continue
        a = bell(ph / 0.35)
        x, y = pts[idx]
        s = 10 * a
        for dx, dy in ((s, 0), (0, s)):
            c.drawLine(x - dx, y - dy, x + dx, y + dy, stroke_paint((255, 240, 200), a, 2.2))
        c.drawCircle(x, y, 6, fill_paint(GOLD_HI, a * 0.6, blur=6))


# ------------------------------------------------------------------ UI pieces

def pill(c, x, y, s, fnt, a=1.0, scale=1.0, gold=False, strike=0.0):
    tw = fnt.measureText(s)
    pad_x, h = 36, fnt.getSize() * 1.9
    w = tw + pad_x * 2
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    rr = skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), h / 2, h / 2)
    if TH.name == "light":
        c.drawRRect(rr.makeOffset(0, 6), fill_paint((90, 70, 40), 0.12 * a, blur=10))
    c.drawRRect(rr, fill_paint(CARD, 0.97 * a))
    c.drawRRect(rr, stroke_paint(GOLD_HI if gold else GOLD, a * (1 if gold else 0.75), 2.8))
    if gold:
        c.drawRRect(rr, stroke_paint(GOLD_HI, a * 0.5 * TH.glow_k, 6, blur=10))
    glow_text(c, s, 0, fnt.getSize() * 0.34, fnt, GOLD_HI if gold else TEXT, a, align="center")
    if strike > 0:
        c.drawLine(-w / 2 + 18, 0, -w / 2 + 18 + (w - 36) * strike, 0, stroke_paint(GOLD_HI, a, 4))
    c.restore()
    return w, h


def card(c, x, y, w, h, a=1.0, border=None, glow=0.0):
    border = GOLD if border is None else border
    rr = skia.RRect.MakeRectXY(skia.Rect(x, y, x + w, y + h), 24, 24)
    if TH.name == "light":
        c.drawRRect(rr.makeOffset(0, 10), fill_paint((90, 70, 40), 0.14 * a, blur=16))
    if glow:
        c.drawRRect(rr, stroke_paint(GOLD_HI, a * glow * 0.6 * max(TH.glow_k, 0.6), 10, blur=18))
    c.drawRRect(rr, fill_paint(CARD, 0.98 * a))
    c.drawRRect(rr, stroke_paint(border, a * 0.9, 2.8))


def bubble(c, x, y, s, fnt, a=1.0, scale=1.0, tail="left", gold=False):
    tw = fnt.measureText(s)
    w, h = tw + 60, fnt.getSize() * 2.1
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    rr = skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), 28, 28)
    edge = GOLD_HI if gold else DIM
    if TH.name == "light":
        c.drawRRect(rr.makeOffset(0, 6), fill_paint((90, 70, 40), 0.12 * a, blur=10))
    c.drawRRect(rr, fill_paint(CARD, 0.97 * a))
    c.drawRRect(rr, stroke_paint(edge, a, 2.8))
    tx = -w / 2 + 42 if tail == "left" else w / 2 - 42
    path = skia.Path()
    path.moveTo(tx - 13, h / 2 - 1)
    path.lineTo(tx + (-9 if tail == "left" else 9), h / 2 + 28)
    path.lineTo(tx + 13, h / 2 - 1)
    c.drawPath(path, fill_paint(CARD, 0.97 * a))
    c.drawPath(path, stroke_paint(edge, a, 2.8))
    glow_text(c, s, 0, fnt.getSize() * 0.34, fnt, GOLD_HI if gold else TEXT, a, align="center", glow=0.6 if gold else 0)
    c.restore()


def lock_icon(c, x, y, s=1.0, a=1.0, open_=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    body = skia.RRect.MakeRectXY(skia.Rect(-32, -6, 32, 44), 9, 9)
    c.drawRRect(body, fill_paint(GOLD_HI, a))
    sh = skia.Path()
    for i, (px, py) in enumerate(arc(0, -10 - open_ * 16, 20, 180, 360, 24)):
        (sh.moveTo if i == 0 else sh.lineTo)(px, py)
    sh.lineTo(20, -6 - open_ * 16)
    sh.moveTo(-20, -10 - open_ * 16)
    sh.lineTo(-20, -6)
    c.drawPath(sh, stroke_paint(GOLD_HI, a, 7.5))
    c.drawCircle(0, 15, 6.5, fill_paint(CARD, a))
    c.restore()
