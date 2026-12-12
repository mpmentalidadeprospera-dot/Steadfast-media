"""Paper-collage motion for the long videos (07/12/2026): the style Everson chose as the model (a Framelab-style reel):
aged cream paper with watercolour washes, a big mustard sun, torn-paper hills, vintage cut-outs (statues,
engravings) that enter with a spring and sway like paper puppets, coral corner brackets with little monospace tags,
coral stamped titles, typewriter paper strips, floating laurel leaves, a hand-drawn marker circle and word-by-word
captions at the bottom. Everything is ours: public-domain pictures, procedural paper, the brand fonts.

Shot list keys (lib.build_shotlist), all optional:
  "collage": {"seed": 1, "sun": [x, y, r], "hills": true, "wash": true}
  "cut":    [{"src", "at", "out", "x", "y", "s" (height / frame), "enter": "up|down|left|right|pop", "exit": "...",
              "sway": 1.5, "tone": "bw|sepia|warm", "shadow": true, "to": [x, y, s] (slow drift target)}]
  "anno":   [{"at", "out", "box": [x0, y0, x1, y1], "tag": "feelings: 0", "tag2": "feelings: 100", "at2": anchor}]
  "stamp":  [{"s", "at", "out", "x", "y", "size": 150, "rot": -3, "color": "coral|ink|gold"}]
  "strip":  [{"s", "at", "out", "x", "y", "rot": -2, "w": 620}]
  "leaves": {"n": 8, "seed": 3}
  "marker": [{"at", "x", "y", "rx", "ry", "dur": 0.7, "out"}]
  spec-level "captions": true  -> word-by-word captions on every shot
"""
from __future__ import annotations

import math
import os
from pathlib import Path

import numpy as np
import skia

import lf
from lf import H, W, clamp, ease_in_out, ease_out, prog

ROOT = Path(os.environ.get("STEADFAST_ASSETS", Path(__file__).resolve().parents[1] / "assets"))
FONTS = Path(__file__).resolve().parent / "fonts"
MONO = "/usr/share/fonts/truetype/google-fonts/ofl/anonymouspro/AnonymousPro-Bold.ttf"
PAPER = (236, 227, 205)
CORAL = (210, 104, 82)
MUSTARD = (210, 168, 66)
INK = (34, 28, 22)
COLORS = {"coral": CORAL, "ink": INK, "gold": (186, 140, 40), "mustard": MUSTARD,
          "crimson": (186, 26, 30), "cream": (246, 236, 214), "blood": (150, 14, 20), "amber": (238, 156, 40),
          "bronze": (176, 112, 46), "sand": (240, 214, 160)}
_C: dict = {}

# Colour script (08/12/2026, the "no emotion" note): each part of a video gets a mood, so the colour follows the story.
# paper = base paper, washes = watercolour stains (colour, count), sun = disc colour, hills = three bands, vig = how
# dark the burnt edges get (0..1), dark = True when the paper is dark (stamps and tags then use light colours).
MOODS = {
    "classic": {"paper": (239, 231, 210), "washes": (((132, 182, 180), 3), ((168, 194, 168), 2), ((218, 178, 166), 2)),
                "sun": MUSTARD, "hills": ((178, 192, 158), (216, 178, 164), (146, 162, 114)), "vig": 0.16, "dark": False},
    # the myth of stone: cold steel paper, ink-blue stains, a pale cold disc, slate hills; crimson is the one warm note
    "cold": {"paper": (200, 208, 214), "washes": (((58, 84, 118), 3), ((96, 128, 160), 2), ((150, 164, 178), 2)),
             "sun": (226, 232, 238), "hills": ((92, 108, 128), (60, 74, 96), (34, 44, 60)), "vig": 0.55, "dark": False},
    # grief and tears: burnt orange paper, blood-red stains, a low red sun, maroon hills
    "ember": {"paper": (232, 190, 140), "washes": (((196, 82, 40), 3), ((150, 30, 24), 2), ((236, 150, 70), 2)),
              "sun": (214, 52, 30), "hills": ((150, 60, 36), (104, 30, 24), (58, 18, 16)), "vig": 0.6, "dark": False},
    # distance and loneliness: night-blue paper, a cream moon, near-black hills
    "night": {"paper": (30, 40, 66), "washes": (((54, 76, 122), 3), ((20, 26, 44), 2), ((80, 96, 140), 1)),
              "sun": (244, 236, 214), "hills": ((40, 52, 80), (24, 32, 52), (12, 16, 28)), "vig": 0.7, "dark": True},
    # the storm (being dragged): dark teal-green paper, foam-white disc, black-teal hills
    "storm": {"paper": (40, 70, 74), "washes": (((22, 40, 44), 3), ((70, 112, 112), 2), ((120, 150, 140), 1)),
              "sun": (226, 236, 226), "hills": ((34, 62, 64), (20, 40, 44), (8, 20, 22)), "vig": 0.65, "dark": True},
    # the answer: gold dawn paper, amber and rose stains, a big gold sun, warm hills
    "dawn": {"paper": (246, 214, 150), "washes": (((240, 160, 60), 3), ((214, 110, 80), 2), ((250, 200, 110), 2)),
             "sun": (244, 176, 30), "hills": ((206, 130, 60), (170, 82, 50), (110, 50, 34)), "vig": 0.45, "dark": False},
    # arena world (long-form #6, 10/12/2026): the fight in daylight: sand paper, sienna and ochre stains, a white-hot
    # sun, the arena's tiers as three bands of baked clay
    "sand": {"paper": (226, 196, 146), "washes": (((176, 104, 52), 3), ((214, 160, 80), 2), ((196, 128, 100), 2)),
             "sun": (252, 236, 196), "hills": ((168, 120, 72), (124, 82, 48), (78, 50, 30)), "vig": 0.5, "dark": False},
    # the grudge (#6): oxblood night, rust stains, a dull red sun, near-black tiers
    "rust": {"paper": (64, 30, 22), "washes": (((110, 44, 26), 3), ((36, 14, 10), 2), ((150, 70, 34), 1)),
             "sun": (226, 96, 44), "hills": ((70, 30, 20), (44, 18, 12), (20, 8, 6)), "vig": 0.7, "dark": True},
    # the answer (#6): bronze gone green with time, verdigris paper with bronze showing through, a warm sun
    "verdigris": {"paper": (124, 160, 142), "washes": (((52, 104, 92), 3), ((176, 200, 180), 2), ((150, 110, 60), 1)),
                  "sun": (236, 208, 150), "hills": ((70, 110, 96), (44, 78, 70), (22, 44, 40)), "vig": 0.55, "dark": False},
    # weekly library, 12/12/2026. The 2 a.m. mind (overthinking, Steadfast Letters on Letter 13): indigo paper lit by
    # one warm bedside lamp; the "sun" is the lamp's amber pool, the hills are the dark folds of a blanket
    "midnight": {"paper": (34, 32, 64), "washes": (((70, 60, 120), 3), ((18, 16, 36), 2), ((150, 96, 60), 1)),
                 "sun": (255, 196, 120), "hills": ((52, 44, 86), (34, 28, 60), (16, 14, 30)), "vig": 0.72, "dark": True},
    # exile at sea (Seneca on Corsica): grey-green sea paper, salt-white stains, a pale low sun, slate-blue swells
    "tide": {"paper": (150, 168, 160), "washes": (((84, 112, 116), 3), ((214, 222, 210), 2), ((110, 92, 70), 1)),
             "sun": (246, 236, 212), "hills": ((92, 120, 124), (60, 86, 94), (30, 48, 58)), "vig": 0.5, "dark": False},
}


def _img(arr):
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType,
                                alphaType=skia.kPremul_AlphaType)


def _blur(a, r):
    from PIL import Image, ImageFilter
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255


def _noise(shape, scale, rng):
    """Smooth value noise: small random grid scaled up (bicubic)."""
    from PIL import Image
    h, w = shape
    small = rng.random((max(2, h // scale), max(2, w // scale))).astype(np.float32)
    im = Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return np.asarray(im).astype(np.float32) / 255


def paper(seed=1, wash=True, mood="classic"):
    """Aged paper in the mood's colour: fine fibre grain, a mottle, watercolour washes with a darker dried rim, two
    stains and burnt edges (a vignette as dark as the mood asks; baked once)."""
    key = ("paper", seed, wash, mood)
    if key in _C:
        return _C[key]
    M = MOODS[mood]
    rng = np.random.default_rng(seed)
    h, w = H, W
    base = np.ones((h, w, 3), np.float32) * np.array(M["paper"], np.float32)
    base += ((rng.random((h, w)).astype(np.float32) - 0.5) * 7 + (_noise((h, w), 120, rng) - 0.5) * 9)[..., None]
    if wash:
        for col, n in M["washes"]:
            for _ in range(n):
                cx, cy = rng.uniform(-100, w + 100), rng.uniform(60, h * 0.7)
                rx, ry = rng.uniform(260, 560), rng.uniform(110, 240)
                ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
                d = np.sqrt(((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2)
                wob = (_noise((h, w), 70, rng) - 0.5) * 0.7 + (_noise((h, w), 22, rng) - 0.5) * 0.25
                inside = np.clip((1.0 + wob - d) / 0.12, 0, 1)
                body = inside * rng.uniform(0.30, 0.42) * (0.8 + 0.4 * _noise((h, w), 30, rng))
                rim = np.clip(1 - np.abs(d - 1.0 - wob) / 0.05, 0, 1) * inside.max() * 0.12
                a = np.clip(body + rim, 0, 0.55)[..., None]
                base = base * (1 - a) + np.array(col, np.float32) * a
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    for _ in range(2):          # pale coffee rings
        cx, cy, r = rng.uniform(0, w), rng.uniform(0, h * 0.6), rng.uniform(40, 90)
        d = np.sqrt((xs - cx) ** 2 + (ys - cy) ** 2) / r
        ring = np.clip(1 - np.abs(d - 1) / 0.08, 0, 1) * 0.10
        base -= (ring * 60)[..., None] * np.array((0.5, 0.75, 1.0))
    vig = ((xs / w - 0.5) ** 2 + (ys / h - 0.5) ** 2) * 1.4
    if mood == "classic":
        base -= (np.clip(vig - 0.2, 0, 1) * 40)[..., None] * np.array((0.6, 0.8, 1.0))
    else:                       # burnt edges: multiply towards black, with a little noise so the burn is uneven
        burn = np.clip((vig - 0.12) * 1.6 + (_noise((h, w), 60, rng) - 0.5) * 0.25, 0, 1) * M["vig"]
        base *= (1 - burn)[..., None]
    img = _img(np.dstack([np.clip(base, 0, 255), np.full((h, w), 255.0)]))
    _C[key] = img
    return img


def hills(seed=1, mood="classic"):
    """Torn-paper hills along the bottom: three smooth rolling bands, each with a thin irregular white torn edge and a
    soft shadow on the band behind (baked once)."""
    key = ("hills", seed, mood)
    if key in _C:
        return _C[key]
    rng = np.random.default_rng(seed + 50)
    hc = MOODS[mood]["hills"]
    s = skia.Surface(W + 200, 420)
    c = s.getCanvas()
    c.clear(skia.Color(0, 0, 0, 0))
    bands = [(hc[0], 175), (hc[1], 235), (hc[2], 300)]
    for col, top in bands:
        pts = []
        a1, a2 = rng.uniform(22, 40), rng.uniform(8, 16)
        f1, f2 = rng.uniform(380, 640), rng.uniform(140, 220)
        p1, p2 = rng.uniform(0, 6), rng.uniform(0, 6)
        x = -40.0
        while x < W + 260:
            pts.append((x, top + a1 * math.sin(x / f1 + p1) + a2 * math.sin(x / f2 + p2)))
            x += 10
        path = skia.Path()
        path.moveTo(-40, 440)
        for p in pts:
            path.lineTo(*p)
        path.lineTo(W + 260, 440)
        path.close()
        sh = skia.Paint(Color4f=skia.Color4f(0.2, 0.15, 0.1, 0.25), AntiAlias=True,
                        MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8))
        c.save()
        c.translate(0, -5)
        c.drawPath(path, sh)
        c.restore()
        edge = skia.Path()
        edge.moveTo(pts[0][0], pts[0][1] - 2)
        for p in pts[1:]:
            edge.lineTo(p[0], p[1] - 2.5 + rng.normal(0, 1.1))
        c.drawPath(edge, skia.Paint(Color4f=skia.Color4f(0.99, 0.97, 0.93, 0.95), Style=skia.Paint.kStroke_Style,
                                    StrokeWidth=4, AntiAlias=True))
        c.drawPath(path, skia.Paint(Color4f=skia.Color4f(col[0] / 255, col[1] / 255, col[2] / 255, 1), AntiAlias=True))
    img = s.makeImageSnapshot()
    arr = np.array(Image_from(img)).astype(np.float32)
    rngt = np.random.default_rng(seed + 9)
    tex = (_noise(arr.shape[:2], 26, rngt) - 0.5) * 16 + (rngt.random(arr.shape[:2]) - 0.5) * 9
    a = arr[..., 3:4] / 255
    arr[..., :3] = np.clip(arr[..., :3] + tex[..., None] * a, 0, 255)
    out = _img(arr)
    _C[key] = out
    return out


def Image_from(img):
    from PIL import Image
    arr = img.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    return Image.fromarray(arr, "RGBA")


def sun_sprite(r, color=MUSTARD):
    key = ("sun", int(r), tuple(color))
    if key in _C:
        return _C[key]
    rng = np.random.default_rng(int(r))
    n = int(r * 2 + 8)
    ys, xs = np.mgrid[0:n, 0:n]
    d = np.sqrt((xs - n / 2) ** 2 + (ys - n / 2) ** 2)
    a = np.clip((r - d) / 1.5, 0, 1)
    col = np.ones((n, n, 3), np.float32) * np.array(color, np.float32)
    col += ((_noise((n, n), 40, rng) - 0.5) * 12 + (rng.random((n, n)) - 0.5) * 6)[..., None]
    col -= (np.clip((d - r * 0.82) / (r * 0.18), 0, 1) * 18)[..., None]
    out = _img(np.dstack([col * a[..., None], a * 255]))
    _C[key] = out
    return out


# Dramatic grades for cut-outs (08/12/2026): a hard key light from one side, deep shadow on the other, local contrast,
# a rim of light on the lit edge and split toning. shadow, mid, highlight, rim.
DRAMA = {
    "steel": ((6, 9, 16), (92, 110, 134), (240, 244, 250), (200, 226, 255)),
    "bronze": ((10, 6, 2), (128, 78, 34), (255, 220, 160), (255, 170, 80)),       # #6: cast bronze in hard sun
    "patina": ((6, 14, 12), (58, 112, 96), (222, 240, 222), (255, 206, 130)),      # #6: verdigris with a warm rim
    "gold": ((14, 8, 4), (150, 96, 40), (255, 234, 190), (255, 196, 96)),
    "blood": ((12, 4, 4), (134, 40, 30), (255, 222, 196), (255, 110, 70)),
    "moon": ((4, 7, 16), (70, 92, 130), (236, 238, 246), (226, 236, 255)),
    "marble": ((10, 10, 12), (124, 120, 116), (252, 250, 246), (255, 236, 200)),
}


def _relight(arr, alpha, light, grade):
    """Key light from `light` (left | right | top), local contrast, crushed blacks, split toning and a rim light."""
    h, w = alpha.shape
    lum = arr[..., 0] * 0.3 + arr[..., 1] * 0.59 + arr[..., 2] * 0.11
    fg = lum[alpha > 0.5]
    lo, hi = np.percentile(fg, 1.0), np.percentile(fg, 99.6)
    v = np.clip((lum - lo) / max(1e-3, hi - lo), 0, 1)
    v = np.clip(v + 0.9 * (v - _blur(v, 18)), 0, 1)                 # local contrast: the carving reads
    ys, xs = np.nonzero(alpha > 0.5)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    X = (np.arange(w)[None, :] - x0) / max(1, x1 - x0)
    Y = (np.arange(h)[:, None] - y0) / max(1, y1 - y0)
    k = {"left": 1 - X, "right": X, "top": 1 - Y + 0 * X}.get(light, 0.5 + 0 * X)
    k = np.clip(k, 0, 1) * np.ones((h, w))
    key = 0.22 + 1.05 * (k ** 1.4)                                    # dark side falls to ~22%
    v = np.clip(v * key, 0, 1)
    v = np.clip((v - 0.06) / 0.94, 0, 1)
    v = 1 / (1 + np.exp(-(v - 0.48) * 6.0))
    v = (v - v.min()) / max(1e-6, v.max() - v.min())
    sh, mid, hl, rim = (np.array(c_, np.float32) / 255 for c_ in DRAMA[grade])
    lo_ = np.clip(v / 0.5, 0, 1)[..., None]
    hi_ = np.clip((v - 0.5) / 0.5, 0, 1)[..., None]
    rgb = np.where(v[..., None] < 0.5, sh + (mid - sh) * lo_, mid + (hl - mid) * hi_)
    inner = _blur((alpha > 0.5).astype(np.float32), 6)
    edge = np.clip((alpha - inner) * 3.0, 0, 1) * (k ** 2)          # the lit edge only
    rgb = np.clip(rgb + rim[None, None, :] * edge[..., None] * 1.1, 0, 1)
    return rgb


def cutout(src, tone, light=None):
    """A cut-out in vintage print tones (black-and-white, sepia or warm) with its drop shadow, or, with `light`, a
    dramatic relit grade (tone = steel | gold | blood | moon | marble)."""
    key = ("cut", src, tone, light)
    if key in _C:
        return _C[key]
    from PIL import Image
    im = Image.open(ROOT / src / "cutout.png").convert("RGBA")
    im.thumbnail((2200, 2200) if tone in DRAMA else (1500, 1500))
    arr = np.asarray(im).astype(np.float32) / 255
    alpha = np.where(arr[..., 3] > 0.05, arr[..., 3], 0)
    lum = arr[..., 0] * 0.3 + arr[..., 1] * 0.59 + arr[..., 2] * 0.11
    fg = lum[alpha > 0.5]
    lo, hi = np.percentile(fg, 1.5), np.percentile(fg, 99.5)
    v = np.clip((lum - lo) / max(1e-3, hi - lo), 0, 1)
    v = 1 / (1 + np.exp(-(v - 0.5) * 4.2))
    v = (v - v.min()) / max(1e-6, v.max() - v.min())
    if tone in DRAMA:
        rgb = _relight(arr, alpha, light, tone)
    elif tone == "pop":                 # a painting or print in punchy colour: contrast and saturation up
        rgb = arr[..., :3]
        m = rgb.mean(axis=2, keepdims=True)
        rgb = np.clip(m + (rgb - m) * 1.45, 0, 1)
        rgb = np.clip((rgb - 0.05) / 0.9, 0, 1)
        rgb = rgb * rgb * (3 - 2 * rgb)
    elif tone == "color":
        rgb = arr[..., :3]
    else:
        dark, light = {"bw": ((22, 22, 24), (246, 244, 238)), "sepia": ((40, 28, 18), (244, 230, 204)),
                       "warm": ((52, 30, 16), (250, 222, 176))}[tone]
        dark, light = np.array(dark, np.float32) / 255, np.array(light, np.float32) / 255
        rgb = dark + (light - dark) * v[..., None]
    body = _img(np.dstack([rgb * alpha[..., None], alpha]) * 255)
    sh = _blur(alpha, 14 if tone in DRAMA else 10) * (0.62 if tone in DRAMA else 0.42)
    shadow = _img(np.dstack([np.zeros_like(rgb), sh]) * 255)
    out = {"body": body, "shadow": shadow, "w": alpha.shape[1], "h": alpha.shape[0]}
    _C[key] = out
    return out


# Closed-form damped spring (step response 0 -> 1, zero initial velocity), ported from Barty-Bart/motion-graphics
# (skills/motion-broll/engine/motion.js, MIT (c) 2026 Bart). Every value is a pure function of t, so parallel and
# partial renders stay identical. Presets (omega, zeta): MORPH 15/0.84, FAST 27/0.86, SLOW 12.5/0.9, PAPER 11/0.55
# (paper puppet: visible overshoot and settle), STAMP 45/1 then 22/0.72 (press dip).
SPRINGS = {"MORPH": (15, 0.84), "FAST": (27, 0.86), "SLOW": (12.5, 0.9), "SOFT": (10, 0.95), "CAM": (7.5, 1.0),
           "PAPER": (11, 0.55)}


def spring(tau, w=11.0, z=0.55):
    if tau <= 0:
        return 0.0
    if z < 1:
        wd = w * math.sqrt(1 - z * z)
        return 1 - math.exp(-z * w * tau) * (math.cos(wd * tau) + z * w / wd * math.sin(wd * tau))
    if z > 1 + 1e-6:
        q = w * math.sqrt(z * z - 1)
        r1, r2 = -z * w + q, -z * w - q
        return 1 - (r2 * math.exp(r1 * tau) - r1 * math.exp(r2 * tau)) / (r2 - r1)
    return 1 - math.exp(-w * tau) * (1 + w * tau)


def _spring(k):
    """0..1 with overshoot and settle over k in 0..1 (0.7 s of time), the PAPER preset."""
    if k >= 1:
        return 1.0
    return spring(k * 0.7, *SPRINGS["PAPER"])


OFFSCREEN = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}


def cut_layer(src, t0, out, x, y, s, enter="up", exit_="down", sway=1.2, tone="bw", shadow=True, drift=None,
              t_end=None, seed=0, light=None, push=0.05):
    def layer(c, t):
        if t < t0 - (0.6 if enter == "none" else 0.01):   # on a hard cut it is already there during the transition
            return
        A = cutout(src, tone, light)
        sc = s * H / A["h"]
        w, h = A["w"] * sc, A["h"] * sc
        k = clamp((t - t0) / 0.7)
        px, py = x, y
        if t_end:
            q = ease_in_out(prog(t, t0, max(0.1, t_end - t0)))
            if drift:
                px, py = x + (drift[0] - x) * q, y + (drift[1] - y) * q
                sc *= 1 + (drift[2] - 1) * q if len(drift) > 2 else 1
            else:
                sc *= 1 + push * q          # a slow push on every cut-out
            w, h = A["w"] * sc, A["h"] * sc
        rot = 0.0
        scale = 1.0
        if enter == "none":             # already there on the cut (hard cuts on a hit)
            pass
        elif enter == "pop":
            scale = _spring(k)
            rot = (1 - _spring(k)) * -6
        else:
            dx, dy = OFFSCREEN[enter]
            sp = _spring(k)
            px += dx * (1 - sp) * (W * 0.6)
            py += dy * (1 - sp) * (H * 0.9)
            rot = (1 - sp) * 8 * (dx or dy)
        if out is not None and t > out:
            ke = clamp((t - out) / 0.55)
            e = ke * ke
            dx, dy = OFFSCREEN.get(exit_, (0, 1))
            px += dx * e * W * 0.8
            py += dy * e * H * 1.1
            rot += 10 * e * (dx or dy)
            if ke >= 1:
                return
        rot += sway * math.sin(t * 1.1 + seed)
        c.save()
        c.translate(px, py)
        c.rotate(rot)
        c.scale(scale, scale)
        samp = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
        if shadow:
            c.drawImageRect(A["shadow"], skia.Rect(-w / 2 + 14, -h / 2 + 18, w / 2 + 14, h / 2 + 18), samp, skia.Paint())
        c.drawImageRect(A["body"], skia.Rect(-w / 2, -h / 2, w / 2, h / 2), samp, skia.Paint())
        c.restore()
    return layer


def _mono(size):
    key = ("mono", size)
    if key not in _C:
        tf = skia.Typeface.MakeFromFile(MONO) or skia.Typeface.MakeFromName("monospace", skia.FontStyle.Bold())
        _C[key] = skia.Font(tf, size)
    return _C[key]


def _tag(c, x, y, text, a):
    f = _mono(30)
    w = f.measureText(text)
    c.drawRect(skia.Rect(x, y - 34, x + w + 28, y + 12), lf.fill_paint((18, 16, 14), 0.92 * a))
    c.drawString(text, x + 14, y, f, skia.Paint(Color4f=skia.Color4f(0.96, 0.93, 0.86, a), AntiAlias=True))


def anno_layer(t0, out, box, tag=None, tag2=None, t2=None):
    """Coral corner brackets that draw themselves around a subject, plus a monospace tag (retyped at t2)."""
    x0, y0, x1, y1 = box

    def layer(c, t):
        if t < t0:
            return
        a = 1 - prog(t, out, 0.3) if out is not None else 1.0
        if a <= 0:
            return
        k = ease_out(prog(t, t0, 0.35))
        L = 60 * k
        p = lf.stroke_paint(CORAL, 0.95 * a, 4.0)
        for (cx, cy, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            c.drawLine(cx, cy, cx + sx * L, cy, p)
            c.drawLine(cx, cy, cx, cy + sy * L, p)
        if tag:
            txt = tag
            if tag2 and t2 is not None and t >= t2:
                n = int(clamp((t - t2) / 0.5) * len(tag2))
                txt = tag2[:max(1, n)] + ("▌" if n < len(tag2) else "")
            else:
                n = int(clamp((t - t0 - 0.2) / 0.4) * len(tag))
                txt = tag[:n]
            if txt:
                _tag(c, x1 - 10, y0 + 6, txt, a)
    return layer


def stamp_layer(s, t0, out, x, y, size=150, rot=-3, color="coral"):
    rgb = COLORS.get(color, CORAL)
    f = lf.font(lf.newsreader(800, 72), size)

    def layer(c, t):
        if t < t0:
            return
        a = 1 - prog(t, out, 0.25) if out is not None else 1.0
        if a <= 0:
            return
        k = clamp((t - t0) / 0.18)
        sc = 1.35 - 0.35 * ease_out(k)
        shake = (1 - clamp((t - t0) / 0.35)) * 6 * math.sin(t * 90)
        w = f.measureText(s)
        c.save()
        c.translate(x + shake, y)
        c.rotate(rot)
        c.scale(sc, sc)
        p = skia.Paint(Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, 0.93 * a * clamp(k * 2)), AntiAlias=True)
        c.drawString(s, -w / 2, size * 0.35, f, p)
        c.restore()
    return layer


def strip_layer(s, t0, out, x, y, rot=-2, w=None):
    f = _mono(34)

    def layer(c, t):
        if t < t0:
            return
        a = 1 - prog(t, out, 0.3) if out is not None else 1.0
        if a <= 0:
            return
        k = _spring(clamp((t - t0) / 0.6))
        tw = f.measureText(s)
        ww = w or tw + 80
        px = x - (1 - k) * 900
        c.save()
        c.translate(px, y)
        c.rotate(rot + (1 - k) * -8)
        rng = np.random.default_rng(len(s))
        path = skia.Path()
        path.moveTo(-ww / 2, -34)
        xs = np.linspace(-ww / 2, ww / 2, 24)
        for xx in xs:
            path.lineTo(xx, -34 + rng.uniform(-3, 3))
        for xx in xs[::-1]:
            path.lineTo(xx, 34 + rng.uniform(-3, 3))
        path.close()
        c.drawPath(path, lf.fill_paint((0, 0, 0), 0.25 * a, blur=8))
        c.drawPath(path, lf.fill_paint((240, 230, 206), a))
        c.drawRect(skia.Rect(-ww / 2 - 10, -46, -ww / 2 + 50, -22), lf.fill_paint((226, 214, 170), 0.8 * a))   # tape
        n = int(clamp((t - t0 - 0.25) / 0.6) * len(s))
        c.drawString(s[:n], -tw / 2, 12, f, skia.Paint(Color4f=skia.Color4f(0.13, 0.11, 0.09, a), AntiAlias=True))
        c.restore()
    return layer


def leaf_sprite(seed):
    key = ("leaf", seed)
    if key in _C:
        return _C[key]
    rng = np.random.default_rng(seed)
    s = skia.Surface(120, 60)
    c = s.getCanvas()
    c.clear(skia.Color(0, 0, 0, 0))
    col = [(112, 128, 70), (138, 142, 74), (176, 126, 62), (96, 118, 74)][seed % 4]
    path = skia.Path()
    path.moveTo(6, 30)
    path.quadTo(60, -8 + rng.uniform(-4, 4), 114, 30)
    path.quadTo(60, 68 + rng.uniform(-4, 4), 6, 30)
    path.close()
    c.drawPath(path, skia.Paint(Color4f=skia.Color4f(col[0] / 255, col[1] / 255, col[2] / 255, 1), AntiAlias=True))
    c.drawLine(10, 30, 110, 30, skia.Paint(Color4f=skia.Color4f(0.95, 0.92, 0.8, 0.5), StrokeWidth=1.6, AntiAlias=True))
    _C[key] = s.makeImageSnapshot()
    return _C[key]


def leaves_layer(n=8, seed=3, t0=0.0):
    rng = np.random.default_rng(seed)
    P = rng.random((n, 6))

    def layer(c, t):
        tt = t - t0
        for i, (x, y, v, r, ph, sz) in enumerate(P):
            life = (tt * (0.05 + 0.05 * v) + y) % 1.0
            px = (x * W + tt * (30 + 40 * v)) % (W + 200) - 100 + 50 * math.sin(tt * 0.8 + ph * 6)
            py = -60 + life * (H + 120)
            ang = (tt * (60 + 80 * r) + ph * 360) % 360
            img = leaf_sprite(i % 4)
            w = 60 + 50 * sz
            c.save()
            c.translate(px, py)
            c.rotate(ang)
            c.scale(1, 0.55 + 0.45 * abs(math.sin(tt * 2 + ph * 5)))
            c.drawImageRect(img, skia.Rect(-w / 2, -w / 4, w / 2, w / 4), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())
            c.restore()
    return layer


def marker_layer(t0, x, y, rx, ry, dur=0.7, out=None):
    rng = np.random.default_rng(int(x + y))
    pts = []
    turns = 1.12
    ph = rng.uniform(0, 6)
    for i in range(121):
        q = i / 120
        ang = -1.9 + q * turns * 2 * math.pi
        wob = 1 + 0.04 * math.sin(q * 7 + ph) + q * 0.06
        pts.append((x + rx * wob * math.cos(ang), y + ry * wob * math.sin(ang)))

    def layer(c, t):
        k = ease_in_out(prog(t, t0, dur))
        if k <= 0:
            return
        a = 1 - prog(t, out, 0.3) if out is not None else 1.0
        n = max(2, int(len(pts) * k))
        path = skia.Path()
        path.moveTo(*pts[0])
        for p in pts[1:n]:
            path.lineTo(*p)
        pp = lf.stroke_paint(CORAL, 0.9 * a, 7)
        pp.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPath(path, pp)
    return layer


def leak_layer(t0, t1, color=(255, 150, 60), strength=0.45, seed=1):
    """A film light leak: two soft warm blobs that drift across the frame and breathe (screen blend)."""
    rng = np.random.default_rng(seed)
    P = rng.random((2, 4))

    def layer(c, t):
        if t < t0 or t > t1:
            return
        k = clamp((t - t0) / 0.8) * clamp((t1 - t) / 0.8)
        for i, (a, b, ph, sz) in enumerate(P):
            u = (t - t0) / max(1.0, t1 - t0)
            x = (-0.2 + 1.4 * ((a + u * (0.35 + 0.3 * b)) % 1.0)) * W
            y = (0.15 + 0.7 * b) * H + 120 * math.sin(t * 0.5 + ph * 6)
            r = (500 + 500 * sz) * (1 + 0.15 * math.sin(t * 0.9 + ph * 4))
            al = strength * k * (0.55 + 0.45 * math.sin(t * 0.7 + ph * 5)) * (0.7 if i else 1.0)
            g = skia.GradientShader.MakeRadial(skia.Point(x, y), r, [lf.col(color, al), lf.col(color, 0.0)], [0, 1])
            c.drawCircle(x, y, r, skia.Paint(Shader=g, BlendMode=skia.BlendMode.kScreen))
    return layer


def collage_bg_layer(seed=1, sun=None, show_hills=True, wash=True, t0=0.0, mood="classic"):
    M = MOODS[mood]

    def layer(c, t):
        tt = t - t0
        c.drawImage(paper(seed, wash, mood), 0, 0)
        if sun:
            sx, sy, r = sun
            r2 = r * (1 + 0.015 * math.sin(tt * 0.6))
            if mood != "classic":           # the disc glows into the paper (moon, red sun, gold dawn)
                g = skia.GradientShader.MakeRadial(skia.Point(sx, sy), r * 2.4,
                                                   [lf.col(M["sun"], 0.42 if M["dark"] else 0.30), lf.col(M["sun"], 0.0)], [0, 1])
                c.drawCircle(sx, sy, r * 2.4, skia.Paint(Shader=g, BlendMode=skia.BlendMode.kScreen if M["dark"] else skia.BlendMode.kSrcOver))
            img = sun_sprite(r, M["sun"])
            c.drawImageRect(img, skia.Rect(sx - r2, sy - r2, sx + r2, sy + r2), skia.SamplingOptions(skia.FilterMode.kLinear),
                            skia.Paint())
    return layer


def hills_layer(seed=1, t0=0.0, mood="classic"):
    def layer(c, t):
        dx = -40 - 30 * math.sin((t - t0) * 0.15)
        c.drawImage(hills(seed, mood), dx, H - 380)
    return layer


def captions_layer(words, s0, s1):
    """Word-by-word captions: chunks of up to 3 words (a chunk ends at punctuation), white serif with a soft shadow
    over a gentle dark band at the bottom."""
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 3 or w.text.rstrip()[-1:] in ".,;:?!":
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    f = lf.font(lf.newsreader(560, 48), 66)
    # 16:9: captions at the bottom edge. 9:16: above the bottom 420 px the Shorts/Reels UI covers.
    band_top, band_bot, cap_y = (H - 260, H, H - 78) if not lf.VERTICAL else (H - 760, H - 470, H - 540)
    band = None

    def layer(c, t):
        nonlocal band
        if band is None:
            if "band" not in _C:
                g = skia.GradientShader.MakeLinear([skia.Point(0, band_top), skia.Point(0, band_bot)],
                                                   [lf.col((20, 16, 12), 0.0), lf.col((20, 16, 12), 0.55)], [0, 1])
                sf = skia.Surface(W, H)
                sf.getCanvas().clear(skia.Color(0, 0, 0, 0))
                sf.getCanvas().drawRect(skia.Rect(0, band_top, W, band_bot), skia.Paint(Shader=g))
                if lf.VERTICAL:     # fade the band back out below the captions (platform UI lives there)
                    g2 = skia.GradientShader.MakeLinear([skia.Point(0, band_bot), skia.Point(0, band_bot + 160)],
                                                        [lf.col((20, 16, 12), 0.55), lf.col((20, 16, 12), 0.0)], [0, 1])
                    sf.getCanvas().drawRect(skia.Rect(0, band_bot, W, band_bot + 160), skia.Paint(Shader=g2))
                _C["band"] = sf.makeImageSnapshot()
            band = _C["band"]
        c.drawImage(band, 0, 0)
        live = None
        for ch in chunks:
            if ch[0].start - 0.05 <= t < (ch[-1].end + 0.25):
                live = ch
        if not live:
            return
        shown = [w for w in live if t >= w.start - 0.05]
        if not shown:
            return
        text = " ".join(w.text for w in shown)
        full = " ".join(w.text for w in live)
        wfull = f.measureText(full)
        x = W / 2 - wfull / 2
        y = cap_y
        c.drawString(text, x + 2, y + 3, f, lf.fill_paint((0, 0, 0), 0.55, blur=5))
        c.drawString(text, x, y, f, skia.Paint(Color4f=skia.Color4f(1, 0.99, 0.96, 1), AntiAlias=True))
    return layer


# ---------------------------------------------------------------- weekly library, 12/12/2026

_FLAP_GLYPHS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
FLAP_FLIP = 0.06


def _flap_glyph(c, f, g, cx, top, ch, size, rgb, a, y0=None, y1=None, cw=0.0):
    w = f.measureText(g)
    c.save()
    if y0 is not None:
        c.clipRect(skia.Rect(cx - cw, y0, cx + cw, y1))
    c.drawString(g, cx - w / 2, top + ch / 2 + size * 0.36, f,
                 skia.Paint(Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a), AntiAlias=True))
    c.restore()


def flap_tile(c, cx, top, size, f, cur, nxt=None, ph=0.0, a=1.0, rgb=(246, 236, 214), tile=(28, 24, 22)):
    """One split-flap cell at (cx, top): a dark rounded tile with the split line and hinge pins, showing `cur`; with
    `nxt` and a phase 0..1 it shows the flip in progress (the top half of `cur` folds down over the split, then the
    bottom half of `nxt` unfolds below it). Used by the 'flap' text layer and the 'clock' scene type."""
    cw, ch = size * 0.78, size * 1.22
    r = skia.RRect.MakeRectXY(skia.Rect(cx - cw / 2, top, cx + cw / 2, top + ch), size * 0.08, size * 0.08)
    c.save()
    c.translate(4, 7)
    c.drawRRect(r, lf.fill_paint((0, 0, 0), 0.35 * a, blur=6))
    c.restore()
    c.drawRRect(r, skia.Paint(Color4f=skia.Color4f(tile[0] / 255, tile[1] / 255, tile[2] / 255, 0.97 * a), AntiAlias=True))
    sh = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, top + ch)],
                                        [lf.col((255, 255, 255), 0.08 * a), lf.col((0, 0, 0), 0.0), lf.col((0, 0, 0), 0.2 * a)],
                                        [0.0, 0.5, 1.0])
    c.drawRRect(r, skia.Paint(Shader=sh, AntiAlias=True))
    mid = top + ch / 2
    hw = cw / 2
    if nxt is None or nxt == cur:
        _flap_glyph(c, f, cur, cx, top, ch, size, rgb, a)
    elif ph < 0.5:
        q = ph * 2                                   # top flap of `cur` falls from the top edge to the split
        _flap_glyph(c, f, nxt, cx, top, ch, size, rgb, a, top, mid, hw)
        _flap_glyph(c, f, cur, cx, top, ch, size, rgb, a, mid, top + ch, hw)
        y_edge = top + (mid - top) * q
        c.drawRect(skia.Rect(cx - hw, y_edge, cx + hw, mid), skia.Paint(Color4f=skia.Color4f(
            tile[0] / 255 * 0.8, tile[1] / 255 * 0.8, tile[2] / 255 * 0.8, a)))
        c.save()
        c.clipRect(skia.Rect(cx - hw, y_edge, cx + hw, mid))
        c.translate(0, mid)
        c.scale(1, 1 - q)
        c.translate(0, -mid)
        _flap_glyph(c, f, cur, cx, top, ch, size, rgb, a * (1 - 0.6 * q))
        c.restore()
    else:
        q = (ph - 0.5) * 2                           # bottom flap of `nxt` unfolds from the split down
        _flap_glyph(c, f, nxt, cx, top, ch, size, rgb, a, top, mid, hw)
        _flap_glyph(c, f, cur, cx, top, ch, size, rgb, a, mid, top + ch, hw)
        y_edge = mid + (top + ch - mid) * q
        c.drawRect(skia.Rect(cx - hw, mid, cx + hw, y_edge), skia.Paint(Color4f=skia.Color4f(
            tile[0] / 255, tile[1] / 255, tile[2] / 255, a)))
        c.save()
        c.clipRect(skia.Rect(cx - hw, mid, cx + hw, y_edge))
        c.translate(0, mid)
        c.scale(1, max(q, 0.02))
        c.translate(0, -mid)
        _flap_glyph(c, f, nxt, cx, top, ch, size, rgb, a * (0.4 + 0.6 * q))
        c.restore()
    c.drawLine(cx - hw, mid, cx + hw, mid, lf.stroke_paint((0, 0, 0), 0.8 * a, max(2.0, size * 0.025)))
    for sx_ in (-1, 1):
        x_ = cx + sx_ * hw
        c.drawRect(skia.Rect(x_ - 4, mid - size * 0.05, x_ + 4, mid + size * 0.05), lf.fill_paint((96, 90, 82), 0.95 * a))


def flap_layer(s, t0, out, x, y, size=120, color="cream", per=0.07, spins=6, tile=(28, 24, 22)):
    """Split-flap text (a station departures board): one dark tile per character; each tile riffles through
    `spins` random glyphs, the top half folding down over the bottom on every flip, and lands on its letter, left
    to right `per` seconds apart. Spaces stay empty. For counts, clock times and one-word verdicts ("2:40 AM",
    "40 TIMES", "NOT YET"). Shot list key "flap"; the parser puts a 'ticks' cue on every second letter."""
    rgb = COLORS.get(color, MUSTARD) if isinstance(color, str) else tuple(color)
    f = lf.font(lf.newsreader(800, 72), size)
    cw, ch, gap = size * 0.78, size * 1.22, size * 0.08
    total = len(s) * cw + (len(s) - 1) * gap
    rng = np.random.default_rng(len(s) * 7 + int(size))
    seq = [[_FLAP_GLYPHS[int(v)] for v in rng.integers(0, len(_FLAP_GLYPHS), spins)] + [c_] for c_ in s]

    def layer(c, t):
        if t < t0:
            return
        a = 1 - prog(t, out, 0.25) if out is not None else 1.0
        if a <= 0:
            return
        x0 = x - total / 2
        top = y - ch / 2
        for i, frames in enumerate(seq):
            if frames[-1] == " ":
                continue
            ti = t0 + i * per
            k_in = clamp((t - (ti - 0.1)) / 0.1)
            if k_in <= 0:
                continue
            cx = x0 + i * (cw + gap) + cw / 2
            idx_f = max(0.0, (t - ti) / FLAP_FLIP)
            idx = int(min(idx_f, len(frames) - 1))
            if idx >= len(frames) - 1:
                flap_tile(c, cx, top, size, f, frames[-1], a=a * k_in, rgb=rgb, tile=tile)
            else:
                flap_tile(c, cx, top, size, f, frames[idx], frames[idx + 1], idx_f - idx, a * k_in, rgb, tile)
    return layer
