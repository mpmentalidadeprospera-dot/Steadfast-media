#!/usr/bin/env python3
"""Cut-outs for the paper-collage style (collage.py reads longform/assets/<id>/cutout.png).

Two kinds, one command:
  cut  - the subject cut out of its museum photo with rembg (isnet-general-use): statues, busts, reliefs, hands.
  torn - the whole picture as a torn paper print (rough deckled edge, a thin white border like an old photo):
         paintings, engravings and prints, where cutting the subject out would break the picture.

    python longform/tools/cutouts.py cut aichd-262 aic-58135 ...
    python longform/tools/cutouts.py torn aic-24645 wc-15541926 ...

Options: --max 1500 (longest side), --crop x0,y0,x1,y1 (fractions, torn only: keep part of the picture).
Needs: pip install "rembg[cpu]" (the model downloads once, ~180 MB).
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(os.environ.get("STEADFAST_ASSETS", Path(__file__).resolve().parents[1] / "assets"))


def cut(src: str, max_side: int) -> Image.Image:
    from rembg import new_session, remove
    global _SESSION
    try:
        _SESSION
    except NameError:
        _SESSION = new_session("isnet-general-use")
    im = Image.open(ROOT / src / "image.jpg").convert("RGB")
    im.thumbnail((max_side, max_side))
    out = remove(im, session=_SESSION, post_process_mask=True)
    a = np.asarray(out)[..., 3]
    ys, xs = np.nonzero(a > 10)
    if len(xs):
        pad = 6
        out = out.crop((max(0, xs.min() - pad), max(0, ys.min() - pad), min(out.width, xs.max() + pad), min(out.height, ys.max() + pad)))
    return out


def torn(src: str, max_side: int, crop=None, seed: int = 0) -> Image.Image:
    im = Image.open(ROOT / src / "image.jpg").convert("RGB")
    if crop:
        x0, y0, x1, y1 = crop
        im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
    im.thumbnail((max_side, max_side))
    w, h = im.size
    border = max(10, int(min(w, h) * 0.025))
    W, H = w + 2 * border, h + 2 * border
    canvas = Image.new("RGB", (W, H), (244, 238, 224))
    canvas.paste(im, (border, border))
    rng = np.random.default_rng(seed or sum(map(ord, src)))
    # deckled edge: the distance to the edge, pushed in by smooth noise (torn fibres), then a soft step
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.minimum.reduce([xs, ys, W - 1 - xs, H - 1 - ys])
    amp = border * 0.85
    n1 = np.array(Image.fromarray((rng.random((max(2, H // 18), max(2, W // 18))) * 255).astype(np.uint8))
                  .resize((W, H), Image.BICUBIC), np.float32) / 255
    n2 = np.array(Image.fromarray((rng.random((max(2, H // 4), max(2, W // 4))) * 255).astype(np.uint8))
                  .resize((W, H), Image.BICUBIC), np.float32) / 255
    edge = d - amp * (0.7 * n1 + 0.3 * n2)
    a = np.clip(edge / 1.5, 0, 1)
    out = canvas.convert("RGBA")
    out.putalpha(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["cut", "torn"])
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--max", type=int, default=1500)
    ap.add_argument("--crop", default=None)
    a = ap.parse_args()
    crop = tuple(float(v) for v in a.crop.split(",")) if a.crop else None
    for src in a.ids:
        out = cut(src, a.max) if a.mode == "cut" else torn(src, a.max, crop)
        out.save(ROOT / src / "cutout.png")
        print(src, a.mode, out.size)


if __name__ == "__main__":
    main()
