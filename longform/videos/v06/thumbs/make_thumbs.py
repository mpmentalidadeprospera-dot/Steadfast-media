"""Thumbnails for long-form #6 (The Best Revenge Marcus Aurelius Ever Wrote Down), 10/12/2026.

Test combination (TITULOS_E_THUMBS.md; changes image, colour, composition, element and font from #4 and #5):
bronze in its real colour, a strong red ground with white text, the face in the centre with the words above it,
a clenched fist drawn in line, brush lettering (Permanent Marker, Apache-2.0, from the @fontsource npm package).
The words complement the title (the title says "revenge", the thumbnail says what the revenge is).

Face: bronze head of the equestrian Marcus Aurelius (Capitoline Museums), photo by Wilfredo Rodriguez,
Wikimedia Commons, CC0 (branch `assets`, img/wc-145689130; cut-out made with tools/cutouts.py).
  A  face centre, red ground, fist in line, "NOT LIKE HIM."
  B  face right, red ground, "DON'T / GET EVEN."
  C  face centre on near-black, red brush text "NOT LIKE HIM.", no fist

  python3 make_thumbs.py CUTOUT_PNG BRUSH_TTF OUT_DIR
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H = 1280, 720


def ground(c_mid, c_edge, seed=3):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W * 0.5) / (W * 0.62)) ** 2 + ((y - H * 0.42) / (H * 0.75)) ** 2)
    k = np.clip(d, 0, 1)[..., None] ** 1.4
    rgb = np.array(c_mid, np.float32) * (1 - k) + np.array(c_edge, np.float32) * k
    rng = np.random.default_rng(seed)
    grain = rng.normal(0, 4, (H, W, 1)).astype(np.float32)
    mottle = np.asarray(Image.fromarray((rng.random((H // 48, W // 48)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
                        .filter(ImageFilter.GaussianBlur(28)), np.float32)[..., None] / 255 - 0.5
    rgb = np.clip(rgb + grain + mottle * 26, 0, 255)
    return Image.fromarray(rgb.astype(np.uint8))


def face(cutout_png, height):
    im = Image.open(cutout_png).convert("RGBA")
    bbox = im.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox()
    im = im.crop(bbox)
    im = im.resize((int(im.width * height / im.height), height), Image.LANCZOS)
    rgb, a = im.convert("RGB"), im.getchannel("A")
    rgb = ImageEnhance.Contrast(rgb).enhance(1.35)
    rgb = ImageEnhance.Color(rgb).enhance(1.25)
    rgb = ImageEnhance.Brightness(rgb).enhance(1.12)
    arr = np.asarray(rgb, np.float32)
    arr = np.clip(arr * np.array([1.06, 1.0, 0.9]) + np.array([6, 2, -4]), 0, 255)   # warm the bronze a little
    out = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    out.putalpha(a)
    return out


def paste_with_shadow(base, im, x, y, glow=(255, 190, 120)):
    a = im.getchannel("A")
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * 0.75)))
    base.alpha_composite(sh, (x + 18, y + 22))
    rim = Image.new("RGBA", im.size, glow + (0,))
    rim.putalpha(a.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.55)))
    base.alpha_composite(rim, (x - 6, y - 4))
    base.alpha_composite(im, (x, y))


def brush_text(base, text, font_path, size, cx, cy, fill, rot=-4, outline=(20, 6, 4)):
    f = ImageFont.truetype(font_path, size)
    tmp = Image.new("RGBA", (W * 2, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    bb = d.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    ox, oy = (tmp.width - tw) // 2 - bb[0], (tmp.height - th) // 2 - bb[1]
    sh = Image.new("RGBA", tmp.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((ox + 8, oy + 10), text, font=f, fill=outline + (220,))
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    tmp.alpha_composite(sh)
    d.text((ox, oy), text, font=f, fill=fill + (255,), stroke_width=4, stroke_fill=outline + (255,))
    tmp = tmp.rotate(rot, resample=Image.BICUBIC, center=(tmp.width / 2, tmp.height / 2))
    base.alpha_composite(tmp, (int(cx - tmp.width / 2), int(cy - tmp.height / 2)))


def fist(base, cx, cy, s, color=(255, 255, 255), rot=-12):
    """A clenched fist from the front, drawn in thick line: four knuckle segments, the thumb folded across them,
    the back of the hand and the wrist."""
    S = 4
    layer = Image.new("RGBA", (int(420 * s) * S, int(520 * s) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    k = s * S
    lw = int(11 * k)

    def P(x, y):
        return (x * k, y * k)

    fingers = [(60, 150, 140, 250), (135, 135, 215, 245), (210, 140, 290, 250), (285, 160, 355, 255)]
    for x0, y0, x1, y1 in fingers:                                   # finger rolls seen from the front
        d.rounded_rectangle([*P(x0, y0), *P(x1, y1)], radius=int(38 * k), outline=color, width=lw)
        d.arc([*P(x0 + 14, y0 + 18), *P(x1 - 14, y0 + 62)], 200, 340, fill=color, width=int(6 * k))   # knuckle crease
    d.line([P(62, 240), P(80, 330), P(150, 372), P(300, 368), P(352, 300), P(352, 250)], fill=color, width=lw, joint="curve")
    d.rounded_rectangle([*P(70, 250), *P(250, 318)], radius=int(32 * k), outline=color, width=lw)   # thumb across
    d.line([P(120, 372), P(120, 470)], fill=color, width=lw)                                      # wrist
    d.line([P(300, 368), P(300, 470)], fill=color, width=lw)
    layer = layer.resize((layer.width // S, layer.height // S), Image.LANCZOS).rotate(rot, resample=Image.BICUBIC, expand=True)
    glow = Image.new("RGBA", layer.size, (255, 200, 120, 0))
    glow.putalpha(layer.getchannel("A").filter(ImageFilter.GaussianBlur(9)))
    base.alpha_composite(glow, (int(cx - layer.width / 2), int(cy - layer.height / 2)))
    base.alpha_composite(layer, (int(cx - layer.width / 2), int(cy - layer.height / 2)))


def main(cutout, brush, out_dir):
    out = Path(out_dir)
    RED, RED_EDGE = (204, 24, 30), (70, 4, 8)
    # A: face centre, words above, fist lower left
    a = ground(RED, RED_EDGE).convert("RGBA")
    f = face(cutout, 690)
    paste_with_shadow(a, f, (W - f.width) // 2 + 40, H - f.height + 90)
    fist(a, 215, 470, 1.05)
    brush_text(a, "NOT LIKE HIM.", brush, 150, W / 2, 112, (255, 255, 255), rot=-3)
    a.convert("RGB").save(out / "A_not_like_him.jpg", quality=92)
    # B: face right, two lines left
    b = ground(RED, RED_EDGE, seed=5).convert("RGBA")
    f = face(cutout, 700)
    paste_with_shadow(b, f, W - f.width + 40, H - f.height + 60)
    brush_text(b, "DON'T", brush, 150, 330, 250, (255, 255, 255), rot=-5)
    brush_text(b, "GET EVEN.", brush, 132, 345, 420, (255, 226, 120), rot=-5)
    b.convert("RGB").save(out / "B_dont_get_even.jpg", quality=92)
    # C: near-black ground, red brush words, no fist
    c = ground((48, 30, 22), (6, 4, 3), seed=7).convert("RGBA")
    f = face(cutout, 650)
    paste_with_shadow(c, f, (W - f.width) // 2, H - f.height + 70, glow=(255, 120, 60))
    brush_text(c, "NOT LIKE HIM.", brush, 150, W / 2, 112, (230, 30, 36), rot=-3, outline=(255, 240, 230))
    c.convert("RGB").save(out / "C_dark_red.jpg", quality=92)


if __name__ == "__main__":
    main(*sys.argv[1:4])
