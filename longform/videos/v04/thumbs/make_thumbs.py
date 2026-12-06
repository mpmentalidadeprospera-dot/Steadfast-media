"""Thumbnails for long-form #4 (Seneca's Warning to Every Man Who Likes Being Alone), 06/12/2026.

Test combination (TITULOS_E_THUMBS.md): marble in a cold blue duotone · two profiles side by side (the young man
and his own darker double: "you are communing with a bad man") · white heavy serif (Newsreader 800).
Face: Portrait Head of Antinous, about 130-138, marble, Art Institute of Chicago (CC0; branch `assets`,
img/aic-13852). The young man of Crates' story, not a portrait of anyone named in the video.
  A  face right, dark mirrored double behind him on the left, "BAD / COMPANY."
  B  the same pair, "NOT / ALONE."
  C  one face, tight crop on the eyes, half in moonlight, "BAD / COMPANY."

  python3 make_thumbs.py HEAD_JPG NEWSREADER_800_TTF OUT_DIR
(the TTF: fontTools instancer on longform/render/fonts/Newsreader-VF.ttf at wght 800, opsz 72)
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont


W, H = 1280, 720
FONT = None
NAVY = np.array([6, 10, 24]) / 255
ICE = np.array([214, 230, 255]) / 255


def cutout(path):
    """Marble head on a dark museum backdrop: alpha from brightness, softened, the dark mount at the bottom dropped."""
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.float32) / 255
    lum = a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11
    alpha = np.clip((lum - 0.22) / 0.16, 0, 1)
    m = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(13))
    m = m.filter(ImageFilter.GaussianBlur(3))
    alpha = np.asarray(m).astype(np.float32) / 255
    return lum, alpha


def duotone(lum, alpha, lo=NAVY, hi=ICE, gamma=1.0, contrast=6.0):
    fg = lum[alpha > 0.8]
    p0, p1 = np.percentile(fg, 2), np.percentile(fg, 99.5)
    v = np.clip((lum - p0) / (p1 - p0), 0, 1) ** gamma
    v = 1 / (1 + np.exp(-(v - 0.5) * contrast))
    v = (v - v.min()) / (v.max() - v.min())
    pil = Image.fromarray((v * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=8, percent=80, threshold=2))
    v = np.asarray(pil).astype(np.float32) / 255
    rgb = lo[None, None] * (1 - v[..., None]) + hi[None, None] * v[..., None]
    return np.dstack([rgb, alpha])


def place(canvas, rgba, cx, cy, h, flip=False, dark=0.0, alpha_k=1.0):
    im = Image.fromarray((np.clip(rgba, 0, 1) * 255).astype(np.uint8), "RGBA")
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    s = h / im.height
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    if dark:
        arr = np.asarray(im).astype(np.float32)
        arr[..., :3] *= (1 - dark)
        arr[..., 3] *= alpha_k
        im = Image.fromarray(arr.astype(np.uint8), "RGBA")
    canvas.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def background():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.exp(-(((x - W * 0.72) / (W * 0.55)) ** 2 + ((y - H * 0.25) / (H * 0.9)) ** 2))
    base = NAVY[None, None] * (1 - g[..., None] * 0.0) + np.array([30, 52, 96])[None, None] / 255 * g[..., None] * 0.9
    rng = np.random.default_rng(3)
    img = Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img)
    for _ in range(70):
        sx, sy, r = rng.uniform(0, W), rng.uniform(0, H * 0.8), rng.uniform(0.6, 1.8)
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(220, 232, 255, int(rng.uniform(70, 200))))
    return img


def words(canvas, lines, x, y, size, gap=0.98, color=(250, 250, 250), gold_last=False):
    fnt = ImageFont.truetype(FONT, size)
    d = ImageDraw.Draw(canvas)
    for i, s in enumerate(lines):
        c = (255, 206, 96) if (gold_last and i == len(lines) - 1) else color
        yy = y + i * size * gap
        shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(shadow).text((x, yy), s, font=fnt, fill=(0, 0, 0, 230))
        canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(10)))
        d.text((x, yy), s, font=fnt, fill=c)


def vignette(canvas, k=0.75):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((x - W / 2) / (W * 0.62)) ** 2 + ((y - H / 2) / (H * 0.62)) ** 2)
    a = np.clip((r - 0.55) / 0.6, 0, 1) * k
    v = Image.fromarray(np.dstack([np.zeros((H, W, 3)), a * 255]).astype(np.uint8), "RGBA")
    canvas.alpha_composite(v)


def make(head_jpg, out_dir):
    out_dir = Path(out_dir)
    lum, alpha = cutout(head_jpg)
    face = duotone(lum, alpha)
    shadow = duotone(lum, alpha, lo=np.array([2, 3, 8]) / 255, hi=np.array([70, 92, 140]) / 255, contrast=7)
    for name, text, gold in (("A_bad_company", ["BAD", "COMPANY."], False), ("B_not_alone", ["NOT", "ALONE."], True)):
        c = background()
        place(c, shadow, 820, 410, 760, flip=True)
        place(c, face, 1075, 400, 790)
        vignette(c)
        words(c, text, 48, 200, 132, gold_last=gold)
        c.convert("RGB").save(out_dir / f"{name}.jpg", quality=92)
    c = background()
    place(c, face, 1010, 470, 1250)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    shade = np.clip((x - 900) / 380, 0, 1) ** 1.3 * 0.85
    c.alpha_composite(Image.fromarray(np.dstack([np.full((H, W, 3), (4, 6, 14)), shade * 255]).astype(np.uint8), "RGBA"))
    vignette(c, 0.6)
    words(c, ["BAD", "COMPANY."], 48, 200, 128, gold_last=True)
    c.convert("RGB").save(out_dir / "C_tight.jpg", quality=92)


if __name__ == "__main__":
    FONT = sys.argv[2]
    make(sys.argv[1], sys.argv[3])
