"""Thumbnails for long-form #3 (You're Not Kind. You're Afraid.).

Marble head of Marcus Aurelius (Heraklion Archaeological Museum, Wikimedia Commons, CC0; on the `assets` branch as
img/wc-39536772) on the stage world's oxblood, half of his face covered by a smiling theatre mask in gold line,
plus 1-3 words that complement the title. Run: python3 make_thumbs.py SRC_JPG OUT_DIR
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "render"))
import numpy as np
import skia
from PIL import Image
from scipy import ndimage

import art
import lf

W, H = 1920, 1080


def cutout_dark_bg(path):
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    mx = im.max(2)
    cand = mx < 0.42
    lab, _ = ndimage.label(cand)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = ndimage.binary_opening(np.isin(lab, list(border)), iterations=3)
    alpha = 1 - ndimage.gaussian_filter(bg.astype(np.float32), 3.0)
    return im, np.clip(alpha, 0, 1)


def grade(im):
    lum = im.mean(2, keepdims=True)
    im = lum + (im - lum) * 0.55                     # keep it marble, not gold
    out = np.clip((im - 0.5) * 1.35 + 0.52, 0, 1) ** 1.1
    return np.clip(out * np.array([1.04, 0.99, 0.94]), 0, 1)


def to_skia(rgb, alpha):
    rgba = np.dstack([rgb * alpha[..., None], alpha])
    return skia.Image.fromarray((rgba * 255).astype(np.uint8), colorType=skia.kRGBA_8888_ColorType,
                                alphaType=skia.kPremul_AlphaType)


def text(c, s, x, y, size, rgb, weight=800, align="left"):
    f = lf.font(lf.newsreader(weight, 72), size)
    lf.glow_text(c, s, x + 6, y + 9, f, (0, 0, 0), 0.75, glow=0, align=align, blur=12)
    lf.glow_text(c, s, x, y, f, rgb, 1.0, glow=0.8, align=align)


def make(src, out, words):
    lf.set_theme("stage")
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(lf.col((20, 7, 9)))
    g = skia.GradientShader.MakeRadial(skia.Point(620, 520), 900, [lf.col((110, 34, 34)), lf.col((20, 7, 9))], [0, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=g))
    im, alpha = cutout_dark_bg(src)
    img = to_skia(grade(im), alpha)
    hgt = 1180
    wid = img.width() * hgt / img.height()
    x0, y0 = 600 - wid / 2, -40
    c.drawImageRect(img, skia.Rect(x0, y0, x0 + wid, y0 + hgt), skia.SamplingOptions(skia.FilterMode.kLinear))
    # rim light from the right, like a footlight
    rim = skia.GradientShader.MakeLinear([skia.Point(900, 0), skia.Point(300, 0)], [lf.col((255, 190, 110), 0.12), lf.col((255, 190, 110), 0)], [0, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=rim, BlendMode=skia.BlendMode.kScreen))
    # the mask over the right half of his face, tilted, solid
    mx, my, ms = 640, 520, 1.5
    mk = art.theatre_mask(mx, my, ms, mood=1.0)
    c.save()
    c.translate(mx, my)
    c.rotate(6)
    c.translate(-mx, -my)
    c.clipRect(skia.Rect(612, 0, W, H))                       # only the right half: his real left eye stays visible
    path = skia.Path()
    pts = mk["outline"]
    path.moveTo(*pts[0])
    for q in pts[1:]:
        path.lineTo(*q)
    path.close()
    c.drawPath(path, lf.fill_paint((40, 14, 16), 0.96))
    for k in ("ribbons", "face", "brows", "eyes", "mouth"):
        mk[k].draw(c, 1.0, width=7, glow=1.4, pen=False, rgb=(250, 204, 92))
    c.restore()
    c.drawLine(600, 230, 600, 860, lf.stroke_paint((250, 204, 92), 0.0, 2))
    # vignette
    vg = skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), W * 0.75, [lf.col((0, 0, 0), 0), lf.col((0, 0, 0), 0.6)], [0.55, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=vg))
    y = 470 if len(words) == 2 else 560
    for i, (wd, gold) in enumerate(words):
        size = 230 if len(wd) <= 5 else (190 if len(wd) <= 7 else 160)
        text(c, wd, 1830, y + i * 230, size, (250, 204, 92) if gold else (246, 238, 226), align="right")
    snap = surf.makeImageSnapshot()
    arr = snap.toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]
    Image.fromarray(np.ascontiguousarray(arr)).resize((1280, 720), Image.LANCZOS).save(out, quality=92)


if __name__ == "__main__":
    src, outd = sys.argv[1], Path(sys.argv[2])
    make(src, outd / "A_the_mask.jpg", [("THE", False), ("MASK", True)])
    make(src, outd / "B_11_yeses.jpg", [("11", True), ("YESES", False)])
    make(src, outd / "C_stop_smiling.jpg", [("STOP", False), ("SMILING.", True)])
