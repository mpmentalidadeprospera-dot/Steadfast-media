import sys
sys.path.insert(0, "/home/claude/steadfast-media/longform/render")
import numpy as np, skia
from PIL import Image, ImageFilter
from scipy import ndimage
import lf, art

A = "/home/claude/yt/assets/img"
W, H = 1920, 1080


def cutout_light_bg(path):
    """Remove a flat light background: low-saturation bright pixels connected to the border."""
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    mx, mn = im.max(2), im.min(2)
    sat = (mx - mn) / (mx + 1e-6)
    cand = (mx > 0.62) & (sat < 0.16)
    lab, _ = ndimage.label(cand)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    bg = ndimage.binary_opening(bg, iterations=2)
    alpha = 1 - ndimage.gaussian_filter(bg.astype(np.float32), 2.0)
    return im, np.clip(alpha, 0, 1)


def grade(im, warm=(1.10, 0.97, 0.80), contrast=1.25, gamma=0.95):
    lum = im.mean(2, keepdims=True)
    out = (im - 0.5) * contrast + 0.5
    out = np.clip(out, 0, 1) ** gamma
    out = out * np.array(warm)
    return np.clip(out, 0, 1)


def to_skia(rgb, alpha=None):
    a = np.ones(rgb.shape[:2], np.float32) if alpha is None else alpha
    rgba = np.dstack([rgb * a[..., None], a])
    arr = (rgba * 255).astype(np.uint8)
    return skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)


def base_canvas():
    lf.set_theme("dark")
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(lf.col((10, 8, 6)))
    return surf, c


def glow(c, x, y, r, rgb, a):
    g = skia.GradientShader.MakeRadial(skia.Point(x, y), r, [lf.col(rgb, a), lf.col(rgb, 0)], [0, 1])
    c.drawCircle(x, y, r, skia.Paint(Shader=g))


def text(c, s, x, y, size, rgb, weight=800, align="left", glow_k=0.9, shadow=True):
    f = lf.font(lf.newsreader(weight, 72), size)
    if shadow:
        lf.glow_text(c, s, x + 6, y + 8, f, (0, 0, 0), 0.7, glow=0, align=align, blur=10)
    lf.glow_text(c, s, x, y, f, rgb, 1.0, glow=glow_k, align=align)
    return f.measureText(s)


def save(surf, name):
    img = Image.fromarray(surf.toarray(colorType=skia.kRGBA_8888_ColorType)).convert("RGB").resize((1280, 720), Image.LANCZOS)
    img.save(f"/home/claude/yt/thumbs/{name}.jpg", quality=92)
    return img


GOLD = (247, 200, 70)
CREAM = (255, 244, 225)

# ---------------- A: bronze head, "NOT YET."
im, al = cutout_light_bg(f"{A}/wc-145689130/image.jpg")
im = grade(im)
surf, c = base_canvas()
glow(c, 1260, 470, 760, (150, 100, 35), 0.55)
img = to_skia(im, al)
h_target = 1300
s = h_target / img.height()
c.save(); c.translate(1880 - img.width() * s, -140); c.scale(s, s)
c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear))
c.restore()
g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(1100, 0)], [lf.col((10, 8, 6), 1.0), lf.col((10, 8, 6), 0.0)], [0.45, 1.0])
c.drawRect(skia.Rect(0, 0, 1100, H), skia.Paint(Shader=g))
text(c, "NOT", 90, 470, 300, GOLD)
text(c, "YET.", 90, 760, 300, GOLD)
cl = art.bed_parts()["clock"]
c.save(); c.translate(-880, 230); c.scale(1.6, 1.6)
cl.draw(c, 1.0, width=6, rgb=CREAM, glow=1.4, pen=False)
c.restore()
save(surf, "A_not_yet")

# ---------------- B: marble bust, "5 MORE MINUTES" struck through
mb = np.asarray(Image.open(f"{A}/wc-84488018/image.jpg").convert("RGB")).astype(np.float32) / 255
lum = mb.mean(2)
mono = np.dstack([lum, lum, lum])
mono = np.clip((mono - 0.5) * 1.35 + 0.52, 0, 1) * np.array([1.0, 0.93, 0.80])
yy, xx = np.mgrid[0:mb.shape[0], 0:mb.shape[1]]
cx, cy = mb.shape[1] * 0.52, mb.shape[0] * 0.36
d = np.sqrt(((xx - cx) / (mb.shape[1] * 0.34)) ** 2 + ((yy - cy) / (mb.shape[0] * 0.55)) ** 2)
vig = np.clip(1.25 - d, 0, 1) ** 1.6
mono = mono * vig[..., None]
surf, c = base_canvas()
img = to_skia(mono)
s = 1250 / img.height()
c.save(); c.translate(2060 - img.width() * s, -60); c.scale(s, s)
c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear))
c.restore()
g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(1150, 0)], [lf.col((10, 8, 6), 1.0), lf.col((10, 8, 6), 0.0)], [0.5, 1.0])
c.drawRect(skia.Rect(0, 0, 1150, H), skia.Paint(Shader=g))
w1 = text(c, "5 MORE", 80, 430, 168, CREAM, glow_k=0.2)
w2 = text(c, "MINUTES", 80, 610, 168, CREAM, glow_k=0.2)
p = lf.stroke_paint(GOLD, 1.0, 26, blur=0)
c.drawLine(60, 330, 100 + max(w1, w2), 580, p)
c.drawLine(60, 330, 100 + max(w1, w2), 580, lf.stroke_paint(GOLD, 0.6, 40, blur=18))
text(c, "MARCUS AURELIUS SAID NO.", 85, 790, 62, GOLD, weight=700, glow_k=0.5)
save(surf, "B_5_more_minutes")

# ---------------- C: bronze head small + gold coin, "3 RULES"
surf, c = base_canvas()
glow(c, 640, 520, 700, (150, 100, 35), 0.5)
img = to_skia(im, al)
s = 1250 / img.height()
c.save(); c.translate(-60, -100); c.scale(s, s)
c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear))
c.restore()
g = skia.GradientShader.MakeLinear([skia.Point(820, 0), skia.Point(1920, 0)], [lf.col((10, 8, 6), 0.0), lf.col((10, 8, 6), 1.0)], [0.0, 0.45])
c.drawRect(skia.Rect(820, 0, W, H), skia.Paint(Shader=g))
text(c, "HIS 3", 1440, 450, 230, CREAM, align="center", glow_k=0.2)
text(c, "RULES", 1440, 690, 230, GOLD, align="center")
text(c, "TO GET OUT OF BED", 1440, 820, 64, CREAM, weight=650, align="center", glow_k=0.1)
save(surf, "C_his_3_rules")

for n in ("A_not_yet", "B_5_more_minutes", "C_his_3_rules"):
    Image.open(f"/home/claude/yt/thumbs/{n}.jpg").resize((320, 180), Image.LANCZOS).save(f"/home/claude/yt/thumbs/{n}_small.png")
