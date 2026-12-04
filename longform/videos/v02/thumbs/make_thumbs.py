"""Thumbnails for long-form #2: Henri Bonnart's engraving of Epictetus (c. 1700, public domain),
inverted so the engraved lines glow gold on iron-black, with a tension element and 1-3 words."""
import sys
from pathlib import Path

import numpy as np
import skia
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "render"))
import art  # noqa: E402
import lf  # noqa: E402

W, H = 1920, 1080
SRC = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/yt/v02/img/wc-74784217.jpg"
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else "/home/claude/yt/v02/thumbs")
GOLD, CREAM, BG = (247, 200, 70), (255, 244, 225), (14, 16, 20)


def engraving_gold():
    """Positive duotone: the paper turns to gold, the engraved lines stay dark; everything outside the
    head and shoulders falls off to black so the face reads at phone size."""
    g = np.asarray(Image.open(SRC).convert("L")).astype(np.float32) / 255
    g = g[150:1250, 300:1100]
    g = np.clip((g - 0.18) / 0.72, 0, 1) ** 1.15
    hh, ww = g.shape
    yy, xx = np.mgrid[0:hh, 0:ww]
    head = np.sqrt(((xx - 330) / 215.0) ** 2 + ((yy - 410) / 270.0) ** 2)
    body = np.sqrt(((xx - 360) / 400.0) ** 2 + ((yy - 930) / 300.0) ** 2)
    mask = np.clip((1.18 - np.minimum(head, body)) / 0.45, 0, 1) ** 1.4
    lum = g * mask
    rgb = np.dstack([lum * 1.0, lum * 0.79, lum * 0.42])
    return np.clip(rgb * 255, 0, 255).astype(np.uint8)


def to_skia(rgb):
    a = np.dstack([rgb, np.full(rgb.shape[:2], 255, np.uint8)])
    return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType)


def canvas():
    lf.set_theme("iron")
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(lf.col(BG))
    return surf, c


def glow(c, x, y, r, rgb, a):
    g = skia.GradientShader.MakeRadial(skia.Point(x, y), r, [lf.col(rgb, a), lf.col(rgb, 0)], [0, 1])
    c.drawCircle(x, y, r, skia.Paint(Shader=g))


def text(c, s, x, y, size, rgb, weight=800, align="center", glow_k=0.9):
    f = lf.font(lf.newsreader(weight, 72), size)
    lf.glow_text(c, s, x + 6, y + 8, f, (0, 0, 0), 0.75, glow=0, align=align, blur=10)
    lf.glow_text(c, s, x, y, f, rgb, 1.0, glow=glow_k, align=align)


def face(c, img, s=1.45, cx=560, cy=470):
    c.save()
    c.translate(cx - 325 * s, cy - 400 * s)
    c.scale(s, s)
    c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(BlendMode=skia.BlendMode.kScreen))
    c.restore()


def broken_chain(c, y=930, x0=1000, x1=1860, gap=70):
    links = art.chain_links(x0, y, x1, y, link=84, w=36)
    mid = len(links) // 2
    for i, d in enumerate(links):
        c.save()
        if i >= mid:
            c.translate(gap, 18)
            c.rotate(6)
        d.draw(c, 1.0, width=8, rgb=GOLD, glow=1.3, pen=False)
        c.restore()
    glow(c, (links and x0 + (x1 - x0) / 2 + gap / 2), y, 120, (255, 220, 150), 0.6)


def save(surf, name):
    img = Image.fromarray(surf.toarray(colorType=skia.kRGBA_8888_ColorType)).convert("RGB").resize((1280, 720), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    img.save(OUT / f"{name}.jpg", quality=92)


eng = to_skia(engraving_gold())

# A · "ARE YOU?" + a broken chain
surf, c = canvas()
glow(c, 560, 470, 620, (120, 90, 40), 0.45)
face(c, eng)
text(c, "ARE", 1430, 420, 250, CREAM, glow_k=0.25)
text(c, "YOU?", 1430, 690, 250, GOLD)
broken_chain(c)
save(surf, "A_are_you")

# B · "OWNED." + a shackle
surf, c = canvas()
glow(c, 560, 470, 620, (120, 90, 40), 0.45)
face(c, eng)
text(c, "OWNED.", 1400, 600, 230, GOLD)
sk = art.shackle(1400, 860, 1.3)
sk["cuff"].draw(c, 1.0, width=8, rgb=CREAM, glow=1.2, pen=False)
sk["ring"].draw(c, 1.0, width=7, rgb=CREAM, glow=1.2, pen=False)
save(surf, "B_owned")

# C · "FREE?" + chain across the face, snapped
surf, c = canvas()
glow(c, 640, 470, 620, (120, 90, 40), 0.45)
face(c, eng, cx=640)
links = art.chain_links(40, 760, 1880, 640, link=90, w=38)
gap = (len(links) // 2, len(links) // 2 + 1)
for i, d in enumerate(links):
    if i in gap:
        continue
    d.draw(c, 1.0, width=8, rgb=GOLD, glow=1.2, pen=False)
gx = 40 + (1880 - 40) * (gap[0] + 1) / len(links)
gy = 760 + (640 - 760) * (gap[0] + 1) / len(links)
glow(c, gx, gy, 150, (255, 222, 150), 0.7)
lf.sparks(c, 0.18, 0.0, gx, gy, n=30, seed=5, spread=260, life=0.9)
text(c, "FREE?", 1440, 420, 240, CREAM, glow_k=0.3)
save(surf, "C_free")
print("ok")
