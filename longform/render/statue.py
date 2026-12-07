"""Statues and atmosphere for the long videos (07/12/2026, the #5 remake).

What the niche's outliers do, translated to the brand (see longform/REFERENCIAS.md): the subject is cut out of its
museum photo and set in our dark world (2.5D: it moves on its own, the light and dust move at other depths), graded
charcoal -> amber (or cold steel for "the myth"), with a gold rim light; the opening of a shot can be the gold pen
tracing the silhouette on black before the statue lights up under it. Atmosphere: a volumetric beam from above,
dust motes that glitter inside it, soft out-of-focus specks in front, slow fog.

Shot list keys (lib.build_shotlist):
  "statue": [{"src": "aichd-262", "at", "to"/"out", "from": [x, y, s], "kb": [x, y, s], "grade": "warm"|"cold",
              "trace": 1.2, "rim": 0.8, "sweep": "word", "fade": 0.6}]   s = height as a fraction of the frame
  "atmo":   {"beam": 0.5, "beam_x": 760, "motes": 80, "bokeh": 10, "fog": 0.10, "warm": true}
"""
from __future__ import annotations

import math
import os
from pathlib import Path

import numpy as np
import skia

import lf
from lf import W, H, clamp, ease_in_out, ease_out, prog

_CACHE: dict = {}
ROOT = Path(os.environ.get("STEADFAST_ASSETS", Path(__file__).resolve().parents[1] / "assets"))
GRADES = {   # shadow, mid, highlight
    "warm": ((10, 8, 7), (150, 96, 50), (255, 226, 178)),
    "cold": ((9, 10, 13), (96, 104, 118), (226, 232, 242)),
}


def _img(arr):
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType,
                                alphaType=skia.kPremul_AlphaType)


def _blur(a, r):
    from PIL import Image, ImageFilter
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255


def assets(src, grade):
    """Graded statue, its gold rim and its outline (computed once per picture and grade)."""
    key = (src, grade)
    if key in _CACHE:
        return _CACHE[key]
    from PIL import Image
    im = Image.open(ROOT / src / "cutout.png").convert("RGBA")
    im.thumbnail((1800, 1800))
    arr = np.asarray(im).astype(np.float32) / 255
    alpha = arr[..., 3]
    alpha = np.where(alpha > 0.04, alpha, 0)
    lum = arr[..., 0] * 0.3 + arr[..., 1] * 0.59 + arr[..., 2] * 0.11
    fg = lum[alpha > 0.5]
    lo, hi = np.percentile(fg, 2), np.percentile(fg, 99.3)
    v = np.clip((lum - lo) / max(1e-3, hi - lo), 0, 1)
    v = 1 / (1 + np.exp(-(v - 0.5) * 5.0))
    v = (v - v.min()) / max(1e-6, v.max() - v.min())
    sh, md, hl = (np.array(c, np.float32) / 255 for c in GRADES[grade])
    lo_part = np.clip(v / 0.5, 0, 1)[..., None]
    hi_part = np.clip((v - 0.5) / 0.5, 0, 1)[..., None]
    rgb = np.where(v[..., None] < 0.5, sh + (md - sh) * lo_part, md + (hl - md) * hi_part)
    # light falls from above: the lower part of the statue sinks into the dark
    hh, ww = alpha.shape
    ys = np.linspace(0, 1, hh)[:, None, None]
    rgb = rgb * (1.0 - 0.45 * np.clip((ys - 0.45) / 0.55, 0, 1))
    body = _img(np.dstack([rgb * alpha[..., None], alpha]) * 255)
    # rim: the inner edge of the silhouette plus a soft outer halo, stronger towards the top-left (the light)
    inner = np.clip(alpha - _blur(alpha, 6), 0, 1) * 2.2
    outer = _blur(alpha, 22) * (1 - alpha) * 0.9
    xs = np.linspace(0, 1, ww)[None, :]
    side = np.clip(1.25 - 0.9 * xs - 0.8 * ys[..., 0], 0.25, 1.0)
    rim_a = np.clip((inner + outer) * side, 0, 1)
    gold = np.array((255, 196, 104), np.float32) / 255 if grade == "warm" else np.array((210, 224, 255), np.float32) / 255
    rim = _img(np.dstack([gold * rim_a[..., None], rim_a]) * 255)
    # outline for the pen: the longest contours, thinned to ~1 point every 6 px
    from skimage import measure
    cs = sorted(measure.find_contours(alpha, 0.5), key=len, reverse=True)
    paths = []
    for cpts in cs[:3]:
        if len(cpts) < 80:
            continue
        step = max(1, len(cpts) // 900)
        paths.append([(float(p[1]), float(p[0])) for p in cpts[::step]])
    out = {"body": body, "rim": rim, "paths": paths, "w": ww, "h": hh, "alpha": alpha}
    _CACHE[key] = out
    return out


def statue_layer(src, t0, t1, frm, kb, grade="warm", trace=0.0, rim=0.8, fade=0.6, out=None, sweep=None, pen_rgb=None):
    """frm / kb = (x, y, s): centre of the statue on screen and its height as a fraction of the frame."""
    from lib import fade_out

    def layer(c, t):
        if t < t0 - 0.02:
            return
        A = assets(src, grade)
        ww, hh = A["w"], A["h"]
        k = ease_in_out(prog(t, t0, max(0.1, t1 - t0)))
        x, y, s = (frm[i] + (kb[i] - frm[i]) * k for i in range(3))
        sc = s * H / hh
        a_out = fade_out(t, out, 0.4)
        fill = ease_out(prog(t, t0 + trace * 0.8, fade)) * a_out
        c.save()
        c.translate(x - ww * sc / 2, y - hh * sc / 2)
        c.scale(sc, sc)
        samp = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
        if fill > 0.003:
            p = skia.Paint()
            p.setAlphaf(clamp(fill))
            c.drawImage(A["body"], 0, 0, samp, p)
            if rim > 0:
                pr = skia.Paint(BlendMode=skia.BlendMode.kPlus)
                pr.setAlphaf(clamp(rim * fill * (0.85 + 0.15 * math.sin(t * 1.3))))
                c.drawImage(A["rim"], 0, 0, samp, pr)
        if sweep is not None and 0 <= t - sweep <= 1.4:
            q = (t - sweep) / 1.4
            c.saveLayer(skia.Rect(0, 0, ww, hh), None)
            bx = -ww * 0.4 + q * ww * 1.8
            band = skia.GradientShader.MakeLinear([skia.Point(bx - 160, 0), skia.Point(bx + 160, hh * 0.35)],
                                                  [lf.col((255, 230, 180), 0), lf.col((255, 236, 196), 0.55), lf.col((255, 230, 180), 0)],
                                                  [0, 0.5, 1])
            c.drawRect(skia.Rect(0, 0, ww, hh), skia.Paint(Shader=band))
            c.drawImage(A["body"], 0, 0, samp, skia.Paint(BlendMode=skia.BlendMode.kDstIn))
            c.restore()
        c.restore()
        if trace > 0:
            kt = prog(t, t0, trace)
            line_a = (1 - prog(t, t0 + trace * 0.8 + fade, 0.8)) * a_out
            if kt > 0 and line_a > 0.01:
                rgb = pen_rgb or (lf.GOLD_HI if grade == "warm" else (232, 236, 248))
                for path in A["paths"]:
                    n = max(2, int(len(path) * ease_in_out(kt)))
                    pts = [(x - ww * sc / 2 + px * sc, y - hh * sc / 2 + py * sc) for px, py in path[:n]]
                    sp = skia.Path()
                    sp.moveTo(*pts[0])
                    for q in pts[1:]:
                        sp.lineTo(*q)
                    c.drawPath(sp, lf.stroke_paint(rgb, 0.45 * line_a, 9, blur=8))
                    c.drawPath(sp, lf.stroke_paint(rgb, 0.95 * line_a, 2.6))
                    if kt < 1:
                        c.drawCircle(*pts[-1], 9, lf.fill_paint((255, 246, 220), 0.9 * line_a, blur=6))
                        c.drawCircle(*pts[-1], 3.5, lf.fill_paint((255, 255, 250), line_a))
    return layer


def _beam_image(x0, warm):
    key = ("beam", round(x0), warm)
    if key not in _CACHE:
        s = skia.Surface(W, H)
        c = s.getCanvas()
        c.clear(skia.Color(0, 0, 0, 0))
        rgb = (255, 206, 140) if warm else (200, 214, 240)
        cone = skia.Path()
        cone.moveTo(x0 - 70, -40)
        cone.lineTo(x0 + 70, -40)
        cone.lineTo(x0 + 620, H + 40)
        cone.lineTo(x0 - 380, H + 40)
        cone.close()
        g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)], [lf.col(rgb, 0.30), lf.col(rgb, 0.06)], [0, 1])
        p = skia.Paint(Shader=g, AntiAlias=True)
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 70))
        c.drawPath(cone, p)
        _CACHE[key] = s.makeImageSnapshot()
    return _CACHE[key]


def _fog_image(seed):
    key = ("fog", seed)
    if key not in _CACHE:
        rng = np.random.default_rng(seed)
        small = rng.random((9, 16)).astype(np.float32)
        from PIL import Image, ImageFilter
        im = Image.fromarray((small * 255).astype(np.uint8)).resize((W * 2 // 4, H // 4), Image.BICUBIC)
        im = im.filter(ImageFilter.GaussianBlur(18)).resize((W * 2, H), Image.BICUBIC)
        v = np.asarray(im).astype(np.float32) / 255
        v = np.clip((v - 0.35) / 0.65, 0, 1) ** 1.5
        rgba = np.dstack([v, v, v, v]) * 255
        _CACHE[key] = _img(rgba)
    return _CACHE[key]


def atmo_layer(beam=0.5, beam_x=760, motes=80, bokeh=10, fog=0.1, warm=True, seed=5, t0=0.0, front=False):
    rng = np.random.default_rng(seed)
    pm = rng.random((motes, 5))
    pb = rng.random((bokeh, 5))
    dot = None

    def sprite(rgb):
        key = ("dot", rgb)
        if key not in _CACHE:
            s = skia.Surface(64, 64)
            cc = s.getCanvas()
            cc.clear(skia.Color(0, 0, 0, 0))
            g = skia.GradientShader.MakeRadial(skia.Point(32, 32), 30, [lf.col(rgb, 1), lf.col(rgb, 0.5), lf.col(rgb, 0)], [0, 0.35, 1])
            cc.drawCircle(32, 32, 30, skia.Paint(Shader=g))
            _CACHE[key] = s.makeImageSnapshot()
        return _CACHE[key]

    def draw_sprite(c, img, x, y, r, a):
        p = skia.Paint()
        p.setAlphaf(clamp(a))
        c.drawImageRect(img, skia.Rect(x - r, y - r, x + r, y + r), skia.SamplingOptions(skia.FilterMode.kLinear), p)

    def layer(c, t):
        tt = t - t0
        mote_rgb = (255, 214, 150) if warm else (220, 230, 250)
        if not front:
            if beam > 0:
                sway = 2.0 * math.sin(tt * 0.25)
                c.save()
                c.rotate(sway, beam_x, -40)
                p = skia.Paint(BlendMode=skia.BlendMode.kScreen)
                p.setAlphaf(clamp(beam * (0.9 + 0.1 * math.sin(tt * 1.7))))
                c.drawImage(_beam_image(beam_x, warm), 0, 0, skia.SamplingOptions(), p)
                c.restore()
            if fog > 0:
                img = _fog_image(seed)
                off = (tt * 22) % W
                p = skia.Paint(BlendMode=skia.BlendMode.kScreen)
                p.setAlphaf(clamp(fog))
                c.drawImage(img, -off, 0, skia.SamplingOptions(skia.FilterMode.kLinear), p)
            spr = sprite(mote_rgb)
            for x, y, r, v, ph in pm:
                px = (x * W + 18 * math.sin(tt * (0.2 + 0.3 * v) + ph * 6)) % W
                py = (y * H + tt * (6 + 10 * v) * (1 if ph > 0.5 else -1)) % H
                # brighter inside the beam
                axis = beam_x + (px - beam_x) * 0 + (py / H) * 120
                inbeam = math.exp(-((px - axis) / (220 + py * 0.3)) ** 2) if beam > 0 else 0.4
                a = (0.08 + 0.55 * inbeam) * (0.5 + 0.5 * math.sin(tt * (1.5 + 3 * v) + ph * 10))
                draw_sprite(c, spr, px, py, 1.6 + 3.2 * r, a)
        else:
            spr = sprite((255, 196, 120) if warm else (210, 222, 245))
            for x, y, r, v, ph in pb:
                px = (x * W - tt * (14 + 26 * v)) % (W + 200) - 100
                py = y * H + 30 * math.sin(tt * 0.3 + ph * 6)
                draw_sprite(c, spr, px, py, 26 + 60 * r, 0.05 + 0.08 * v)
    return layer
