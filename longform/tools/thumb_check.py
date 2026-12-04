"""Show thumbnails the way YouTube shows them: mobile feed and suggested sidebar, dark and light theme.

    python3 longform/tools/thumb_check.py a.jpg b.jpg c.jpg --title "Seneca Lost Everything. Then He Wrote This." \
        --out thumb_check.jpg

A thumbnail passes only if the face, the tension element and the words read at the small sizes.
"""
import argparse
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

THEMES = {"dark": ((15, 15, 15), (241, 241, 241), (170, 170, 170)),
          "light": ((255, 255, 255), (15, 15, 15), (96, 96, 96))}
FEED = (320, 180)      # mobile home feed, roughly
SIDE = (168, 94)       # "up next" / suggested column


def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", "Arial Bold.ttf" if bold else "Arial.ttf"]
    for name in names:
        for base in ("/usr/share/fonts/truetype/dejavu", "/usr/share/fonts", "/Library/Fonts", ""):
            try:
                return ImageFont.truetype(str(Path(base) / name) if base else name, size)
            except OSError:
                continue
    return ImageFont.load_default()


def rounded(img, size, radius):
    im = img.convert("RGB").resize(size, Image.LANCZOS)
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius, fill=255)
    return im, mask


def panel(img, title, theme):
    bg, fg, sub = THEMES[theme]
    W, H = 560, 290
    out = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(out)
    im, m = rounded(img, FEED, 10)
    out.paste(im, (12, 12), m)
    lines = textwrap.wrap(title, 30)[:2]
    for i, line in enumerate(lines):
        d.text((12, 12 + FEED[1] + 8 + i * 20), line, fill=fg, font=font(15, True))
    d.text((12, 12 + FEED[1] + 8 + len(lines) * 20 + 2), "The Steadfast · 1.2K views · 3 hours ago", fill=sub, font=font(12))
    im, m = rounded(img, SIDE, 6)
    out.paste(im, (348, 12), m)
    for i, line in enumerate(textwrap.wrap(title, 14)[:3]):
        d.text((348, 12 + SIDE[1] + 6 + i * 15), line, fill=fg, font=font(11, True))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("thumbs", nargs="+")
    ap.add_argument("--title", required=True)
    ap.add_argument("--out", default="thumb_check.jpg")
    a = ap.parse_args()
    rows = []
    for p in a.thumbs:
        img = Image.open(p)
        row = Image.new("RGB", (1120, 290))
        row.paste(panel(img, a.title, "dark"), (0, 0))
        row.paste(panel(img, a.title, "light"), (560, 0))
        rows.append(row)
    sheet = Image.new("RGB", (1120, 290 * len(rows)))
    for i, r in enumerate(rows):
        sheet.paste(r, (0, i * 290))
    sheet.save(a.out, quality=90)
    print(a.out)


if __name__ == "__main__":
    main()
