"""Thumbnails v3 for long-form #3 (You're Not Kind. You're Afraid.), 05/12/2026.

Everson's notes: v1 ("THE MASK") wasn't interesting, v2 ("YES MAN.", gold bronze) looked too much like v1.
v3 follows the look of the outliers on this topic (REFERENCIAS.md, "Thumbnails dos outliers"):
white marble in hard black and white, the face huge on one side, 3 lines of heavy condensed type in white and
bright yellow on the other, a dark smoky background, and one element that says the idea.

Face: Marcus Aurelius, Glyptothek Munich (Wikimedia Commons "Marcus Aurelius Glyptothek München.jpg", public
domain; branch `assets`, img/wc-84488018), cut out with rembg (isnet-general-use).
  A  marionette strings in yellow into his brow and temples      "NOBODY / RESPECTS / A YES MAN."
  B  the same, shorter words                                     "YES / MAN."
  C  no strings; the toga in deep red                            "STOP / SAYING / YES."
  D  B cropped tighter, bigger words                             "YES / MAN."   (chosen: vidIQ score, see CREDITS.md)
Font: Anton (OFL).

  python3 make_thumbs_v3.py CUTOUT_PNG ANTON_TTF OUT_DIR [ABC]
"""
import sys
from pathlib import Path

import numpy as np
import skia
from PIL import Image, ImageFilter

W, H = 1920, 1080
YELLOW = (255, 214, 10)
WHITE = (250, 250, 248)
RED = (150, 22, 24)


def col(rgb, a=1.0):
    return skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def marble(cutout_png, red_toga=False):
    """Hard black-and-white marble with extra local contrast; optionally the drapery below the beard in deep red."""
    im = Image.open(cutout_png).convert("RGBA")
    rgb = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    alpha = np.asarray(im.split()[-1]).astype(np.float32) / 255
    lum = rgb[..., 0] * 0.3 + rgb[..., 1] * 0.59 + rgb[..., 2] * 0.11
    fg = lum[alpha > 0.9]
    lo, hi = np.percentile(fg, 1.5), np.percentile(fg, 99.6)
    v = np.clip((lum - lo) / (hi - lo), 0, 1)
    v = 1 / (1 + np.exp(-(v - 0.5) * 6.0))                       # S-curve: deep shadows, bright marble
    v = (v - v.min()) / (v.max() - v.min())
    # clarity: boost mid-frequency detail (curls, eyes, beard)
    pil = Image.fromarray((v * 255).astype(np.uint8))
    sharp = np.asarray(pil.filter(ImageFilter.UnsharpMask(radius=10, percent=90, threshold=2))).astype(np.float32) / 255
    sharp = np.asarray(Image.fromarray((sharp * 255).astype(np.uint8)).filter(
        ImageFilter.UnsharpMask(radius=2, percent=60, threshold=1))).astype(np.float32) / 255
    out = np.dstack([sharp * 0.985, sharp * 0.99, sharp * 1.0])
    if red_toga:
        h = out.shape[0]
        yy = np.linspace(0, 1, h)[:, None]
        drape = np.clip((yy - 0.68) / 0.08, 0, 1)                   # below the beard: the toga and the shoulders
        tint = np.dstack([0.08 + sharp * 0.78, sharp * 0.10, sharp * 0.11])   # oxblood, keeps the folds
        out = out * (1 - drape[..., None]) + np.clip(tint, 0, 1) * drape[..., None]
    # the far (left) shoulder melts into the dark so it never sits under the words
    hh, ww = alpha.shape
    xs, ys = np.meshgrid(np.linspace(0, 1, ww), np.linspace(0, 1, hh))
    fade = np.clip((xs - 0.12) / 0.16, 0, 1)
    fade = np.where(ys > 0.6, fade + (1 - fade) * np.clip((0.68 - ys) / 0.08, 0, 1), 1.0)
    alpha = alpha * fade
    rgba = np.dstack([out * alpha[..., None], alpha])
    return skia.Image.fromarray(np.ascontiguousarray((np.clip(rgba, 0, 1) * 255).astype(np.uint8)),
                                colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)


def background(c):
    c.clear(col((6, 6, 7)))
    g = skia.GradientShader.MakeRadial(skia.Point(1380, 420), 980, [col((70, 70, 74)), col((6, 6, 7), 0)], [0, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=g))
    # a little smoke: soft noise blobs, fixed seed
    rng = np.random.default_rng(7)
    for _ in range(26):
        x, y, r = rng.uniform(700, 1920), rng.uniform(0, 1080), rng.uniform(80, 260)
        p = skia.Paint(Color4f=col((120, 120, 126), rng.uniform(0.03, 0.07)), AntiAlias=True,
                       MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.6))
        c.drawCircle(x, y, r, p)


def bust(c, img, face_cx, face_cy, scale):
    """Place the cutout so the face centre (source px 850, 640) lands on (face_cx, face_cy)."""
    w, h = img.width() * scale, img.height() * scale
    x0, y0 = face_cx - 850 * scale, face_cy - 640 * scale
    rim = skia.Paint(ImageFilter=skia.ImageFilters.Blur(34, 34), ColorFilter=skia.ColorFilters.Blend(col((255, 255, 255), 0.22),
                     skia.BlendMode.kSrcIn))
    c.drawImageRect(img, skia.Rect(x0, y0, x0 + w, y0 + h), skia.SamplingOptions(skia.FilterMode.kLinear), rim)
    c.drawImageRect(img, skia.Rect(x0, y0, x0 + w, y0 + h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    return x0, y0, scale


def string_line(c, a, b, width=5.0):
    halo = skia.Paint(Color4f=col((0, 0, 0), 0.8), Style=skia.Paint.kStroke_Style, StrokeWidth=width * 3.2, AntiAlias=True,
                      MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4))
    glow = skia.Paint(Color4f=col(YELLOW, 0.55), Style=skia.Paint.kStroke_Style, StrokeWidth=width * 2.4, AntiAlias=True,
                      MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
    core = skia.Paint(Color4f=col(YELLOW), Style=skia.Paint.kStroke_Style, StrokeWidth=width, AntiAlias=True,
                      StrokeCap=skia.Paint.kRound_Cap)
    for p in (halo, glow, core):
        c.drawLine(*a, *b, p)


def strings(c, place):
    """Marionette cross at the top edge and three strings: temples and the middle of the brow."""
    x0, y0, s = place
    P = lambda x, y: (x0 + x * s, y0 + y * s)
    cx, y = P(850, 0)[0], 64
    hw = 330
    bar = skia.Path()
    bar.addRRect(skia.RRect.MakeRectXY(skia.Rect(cx - hw, y - 15, cx + hw, y + 15), 14, 14))
    cross = skia.Path()
    cross.addRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 17, y - 90, cx + 17, y + 92), 14, 14))
    for path in (cross, bar):
        c.drawPath(path, skia.Paint(Color4f=col((0, 0, 0), 0.8), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8)))
        c.drawPath(path, skia.Paint(Color4f=col((92, 62, 34)), AntiAlias=True))                     # wood
        c.drawPath(path, skia.Paint(Color4f=col(YELLOW), Style=skia.Paint.kStroke_Style, StrokeWidth=4, AntiAlias=True))
    ends = [(cx - hw + 20, y), (cx, y + 76), (cx + hw - 20, y)]
    anchors = [P(560, 560), P(850, 450), P(1130, 560)]            # left temple, brow, right temple
    for e, a in zip(ends, anchors):
        string_line(c, e, a)
        c.drawCircle(*a, 14, skia.Paint(Color4f=col((0, 0, 0), 0.8), AntiAlias=True))
        c.drawCircle(*a, 9, skia.Paint(Color4f=col(YELLOW), AntiAlias=True))


def words(c, tf, lines, x, y, lead=0.94):
    """lines: [(text, size, rgb)], left-aligned at x; y is the first baseline."""
    yy = y
    for s, size, rgb in lines:
        f = skia.Font(tf, size)
        sh = skia.Paint(Color4f=col((0, 0, 0), 0.9), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        c.drawString(s, x + 7, yy + 10, f, sh)
        c.drawString(s, x, yy, f, skia.Paint(Color4f=col((0, 0, 0)), Style=skia.Paint.kStroke_Style, StrokeWidth=size * 0.05,
                                             AntiAlias=True, StrokeJoin=skia.Paint.kRound_Join))
        c.drawString(s, x, yy, f, skia.Paint(Color4f=col(rgb), AntiAlias=True))
        yy += size * lead
    return yy


def underline(c, x, y, w):
    p = skia.Path()
    p.moveTo(x, y)
    p.quadTo(x + w / 2, y + 16, x + w, y - 6)
    c.drawPath(p, skia.Paint(Color4f=col((214, 30, 30)), Style=skia.Paint.kStroke_Style, StrokeWidth=16, AntiAlias=True,
                             StrokeCap=skia.Paint.kRound_Cap))


def render(cutout_png, anton, out_dir, which="ABC"):
    tf = skia.Typeface.MakeFromFile(str(anton))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    plain, red = None, None
    for name in which:
        surf = skia.Surface(W, H)
        c = surf.getCanvas()
        background(c)
        if name == "C":
            red = red or marble(cutout_png, red_toga=True)
            place = bust(c, red, 1400, 470, 0.86)
            yy = words(c, tf, [("STOP", 250, WHITE), ("SAYING", 250, WHITE), ("YES.", 250, YELLOW)], 70, 300)
            underline(c, 80, yy - 205, 330)
        elif name in "AB":
            plain = plain or marble(cutout_png)
            place = bust(c, plain, 1400, 500, 0.86)
            strings(c, place)
            if name == "A":
                words(c, tf, [("NOBODY", 215, WHITE), ("RESPECTS", 215, WHITE), ("A YES MAN.", 215, YELLOW)], 70, 330)
            else:
                words(c, tf, [("YES", 400, YELLOW), ("MAN.", 400, WHITE)], 70, 480, lead=0.92)
        elif name == "D":
            # B, cropped tighter (vidIQ score 83 asked for less empty space): the face fills the right half
            plain = plain or marble(cutout_png)
            place = bust(c, plain, 1390, 560, 1.02)
            strings(c, place)
            words(c, tf, [("YES", 420, YELLOW), ("MAN.", 420, WHITE)], 60, 500, lead=0.92)
        arr = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
        Image.fromarray(arr).resize((1280, 720), Image.LANCZOS).save(out / f"v3_{name}.jpg", quality=93)
        print(out / f"v3_{name}.jpg")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "ABC")
