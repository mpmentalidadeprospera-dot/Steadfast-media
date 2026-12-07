"""Thumbnails for long-form #5 (The Stoic Myth That Turns Men Cold), 07/12/2026.

Test combination (TITULOS_E_THUMBS.md, at least 3 variables changed from #3 and #4): extreme close-up on the eyes,
pale stone with black text, a crack with warm light inside and one gold tear, Anton. The words complement the title
(the title says "cold", the thumbnail says what a Stoic is not).

Face: Portrait Head of a Youth, Roman, 14-68 (Art Institute of Chicago 262, CC0; branch `assets`, img/aichd-262, 1686 px).
  A  eyes close-up, pale stone, black text        "NOT A / STATUE"
  B  the whole face on black, white + yellow      "NOT A / STATUE"
  C  eyes close-up, pale stone, black text        "STONE / COLD?"

  python3 make_thumbs.py FACE_JPG ANTON_TTF OUT_DIR
"""
import math
import sys
from pathlib import Path

import numpy as np
import skia
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "render"))
import lib  # noqa: E402  (crack geometry, the same as in the video)

W, H = 1920, 1080
YELLOW = (255, 214, 10)
GOLD = (255, 196, 96)


def col(rgb, a=1.0):
    return skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def marble(face_jpg, dark_bg):
    """Grey marble with strong local contrast; on dark_bg the light museum background is pushed to black."""
    im = Image.open(face_jpg).convert("L")
    v = np.asarray(im).astype(np.float32) / 255
    lo, hi = np.percentile(v, 1.0), np.percentile(v, 99.5)
    v = np.clip((v - lo) / (hi - lo), 0, 1)
    v = 1 / (1 + np.exp(-(v - 0.5) * 5.0))
    v = (v - v.min()) / (v.max() - v.min())
    pil = Image.fromarray((v * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=8, percent=80, threshold=2))
    v = np.asarray(pil).astype(np.float32) / 255
    alpha = np.ones_like(v)
    if dark_bg:
        # the museum backdrop and the stand fade out: only a soft ellipse round the head stays (premultiplied alpha)
        hh, ww = v.shape
        ys, xs = np.mgrid[0:hh, 0:ww]
        d = ((xs - ww * 0.5) / (ww * 0.38)) ** 2 + ((ys - hh * 0.40) / (hh * 0.40)) ** 2
        alpha = np.clip((1.0 - d) / 0.25, 0, 1)
    rgb = np.dstack([v * 0.96, v * 0.975, v * 1.0]) * alpha[..., None]
    rgba = np.dstack([rgb, alpha])
    return skia.Image.fromarray(np.ascontiguousarray((np.clip(rgba, 0, 1) * 255).astype(np.uint8)),
                                colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)


def place(c, img, cx, cy, scale):
    w, h = img.width() * scale, img.height() * scale
    c.drawImageRect(img, skia.Rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2),
                    skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))


def crack(c, x, y, r, seed, width):
    for pts, depth in lib._crack_paths(x, y, r, 6, seed):
        path = skia.Path()
        path.moveTo(*pts[0])
        for p in pts[1:]:
            path.lineTo(*p)
        w = width * (1.0 if depth == 0 else 0.6)
        for rgb, a, sw, blur in (((0, 0, 0), 0.85, w * 2.4, 1.5), (GOLD, 0.7, w * 3.2, 9), ((255, 240, 200), 1.0, w * 0.7, 0)):
            p = skia.Paint(Color4f=col(rgb, a), Style=skia.Paint.kStroke_Style, StrokeWidth=sw, AntiAlias=True,
                           StrokeJoin=skia.Paint.kRound_Join)
            if blur:
                p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
            c.drawPath(path, p)


def tear(c, x, y, length, r):
    trail = skia.Path()
    trail.moveTo(x, y)
    for i in range(1, 21):
        q = i / 20
        trail.lineTo(x + math.sin(q * 2.2) * 14, y + q * length)
    for rgb, a, sw, blur in ((GOLD, 0.6, r * 1.1, 10), ((255, 236, 190), 1.0, r * 0.35, 0)):
        p = skia.Paint(Color4f=col(rgb, a), Style=skia.Paint.kStroke_Style, StrokeWidth=sw, AntiAlias=True,
                       StrokeCap=skia.Paint.kRound_Cap)
        if blur:
            p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        c.drawPath(trail, p)
    xx, yy = x + math.sin(2.2) * 14, y + length
    glow = skia.Paint(Color4f=col(GOLD, 0.7), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r))
    c.drawCircle(xx, yy, r * 2.2, glow)
    drop = skia.Path()
    drop.moveTo(xx, yy - r * 1.9)
    drop.quadTo(xx + r * 1.15, yy + r * 0.1, xx, yy + r)
    drop.quadTo(xx - r * 1.15, yy + r * 0.1, xx, yy - r * 1.9)
    c.drawPath(drop, skia.Paint(Color4f=col((255, 214, 120)), AntiAlias=True))
    c.drawCircle(xx - r * 0.3, yy - r * 0.2, r * 0.3, skia.Paint(Color4f=col((255, 255, 240)), AntiAlias=True))


def words(c, lines, x, y, size, colors, anton, align="left", halo=(255, 255, 255), halo_a=0.0, lh=0.98):
    tf = skia.Typeface.MakeFromFile(anton)
    f = skia.Font(tf, size)
    for i, (s, rgb) in enumerate(zip(lines, colors)):
        w = f.measureText(s)
        xx = x - w / 2 if align == "center" else (x - w if align == "right" else x)
        yy = y + i * size * lh
        if halo_a:
            c.drawString(s, xx, yy, f, skia.Paint(Color4f=col(halo, halo_a), AntiAlias=True,
                                                  MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18)))
        c.drawString(s, xx, yy, f, skia.Paint(Color4f=col(rgb), AntiAlias=True))


def render(face, anton, out, variant):
    """Source geometry (aichd-262, 1686 x 2091): eyes centre ~(840, 820), right eye ~(1080, 850), crown ~(840, 330)."""
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    if variant in ("A", "C"):
        img = marble(face, dark_bg=False)
        c.clear(col((200, 202, 206)))
        sc = 1.9                                   # eyes close-up: the eyes span about half the frame
        ex, ey = 960, 400                          # where the eyes land
        place(c, img, ex + (843 - 840) * sc, ey + (1045 - 820) * sc, sc)
        g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)],
                                           [col((0, 0, 0), 0.22), col((0, 0, 0), 0.0), col((0, 0, 0), 0.0)], [0, 0.3, 1])
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=g))
        crack(c, 930, 120, 560, 4, 6.5)
        tear(c, ex + (1080 - 840) * sc, ey + (870 - 820) * sc, 230, 24)
        # a pale stone plaque across the bottom, the words cut in black (light stone, black text)
        top = 780
        c.drawRect(skia.Rect(0, top - 18, W, top + 10), skia.Paint(Color4f=col((0, 0, 0), 0.45), AntiAlias=True,
                                                                     MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
        plaque = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, H)],
                                                [col((226, 227, 230)), col((206, 207, 211))], [0, 1])
        c.drawRect(skia.Rect(0, top, W, H), skia.Paint(Shader=plaque))
        rng = np.random.default_rng(3)
        for _ in range(9):                         # faint veins in the plaque
            x0, y0 = rng.uniform(0, W), rng.uniform(top, H)
            path = skia.Path()
            path.moveTo(x0, y0)
            for k in range(12):
                x0, y0 = x0 + rng.uniform(40, 90), y0 + rng.normal(0, 14)
                path.lineTo(x0, min(H, max(top, y0)))
            c.drawPath(path, skia.Paint(Color4f=col((150, 152, 160), 0.35), Style=skia.Paint.kStroke_Style, StrokeWidth=2,
                                        AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2)))
        text = ["NOT A STATUE"] if variant == "A" else ["STONE COLD?"]
        words(c, text, 960, 1032, 250, [(10, 10, 12)], anton, align="center")
    else:
        img = marble(face, dark_bg=True)
        c.clear(col((6, 6, 7)))
        sc = 0.5
        cx, cy = 560, 610
        place(c, img, cx, cy, sc)
        crack(c, cx + (840 - 843) * sc, cy + (600 - 1045) * sc, 300, 4, 5.0)
        tear(c, cx + (1080 - 843) * sc, cy + (870 - 1045) * sc, 230, 18)
        words(c, ["NOT A", "STATUE"], 1120, 480, 300, [(250, 250, 248), YELLOW], anton, align="left")
    snap = surf.makeImageSnapshot()
    im = Image.frombytes("RGBA", (W, H), snap.tobytes(), "raw", "BGRA" if snap.colorType() == skia.kBGRA_8888_ColorType else "RGBA")
    im = im.convert("RGB").resize((1280, 720), Image.LANCZOS)
    im.save(out, quality=92)
    return out


if __name__ == "__main__":
    face, anton, out_dir = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    out_dir.mkdir(parents=True, exist_ok=True)
    for v, name in (("A", "A_not_a_statue.jpg"), ("B", "B_dark.jpg"), ("C", "C_stone_cold.jpg")):
        print(render(face, anton, out_dir / name, v))
