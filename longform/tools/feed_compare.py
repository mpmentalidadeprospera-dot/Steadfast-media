"""Put our thumbnails in a fake YouTube feed next to the outliers they compete with, at the real feed size.

    python3 longform/tools/feed_compare.py ours_a.jpg ours_b.jpg --refs REFS_DIR [--ids ID1,ID2,...] --out feed.png

REFS_DIR holds yt-<id>/thumb.jpg folders (branch `assets`, folder refs/, filled by the "Imagens" workflow with
queries like "yt:VIDEOID"). Ours alternate with the references, so each one is judged beside the competition:
does it stand out at 320x180, is the face as big and bright, are the words as big? A thumbnail that looks
darker, smaller or busier than its neighbours loses the click.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw

W, H, GAP = 320, 180, 10


def load(p):
    im = Image.open(p).convert("RGB")
    w, h = im.size
    if abs(w / h - 16 / 9) > 0.05:                 # hqdefault is 4:3 with black bars
        nh = int(w * 9 / 16)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize((W, H), Image.LANCZOS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ours", nargs="+")
    ap.add_argument("--refs", required=True, type=Path)
    ap.add_argument("--ids", default="", help="reference video ids, in order (default: all in REFS_DIR)")
    ap.add_argument("--cols", type=int, default=3)
    ap.add_argument("--out", default="feed_compare.png")
    args = ap.parse_args()
    ids = [i for i in args.ids.split(",") if i] or sorted(p.name[3:] for p in args.refs.glob("yt-*"))
    refs = [args.refs / f"yt-{i}" / "thumb.jpg" for i in ids]
    tiles, ri = [], 0
    for o in args.ours:                            # each of ours between two references
        for _ in range(2):
            if ri < len(refs):
                tiles.append(("ref", refs[ri]))
                ri += 1
        tiles.append(("ours", Path(o)))
    tiles += [("ref", r) for r in refs[ri:ri + (-len(tiles)) % args.cols]]
    rows = (len(tiles) + args.cols - 1) // args.cols
    sheet = Image.new("RGB", (args.cols * (W + GAP) + GAP, rows * (H + GAP) + GAP), (15, 15, 15))
    d = ImageDraw.Draw(sheet)
    for k, (kind, p) in enumerate(tiles):
        x, y = GAP + (k % args.cols) * (W + GAP), GAP + (k // args.cols) * (H + GAP)
        sheet.paste(load(p), (x, y))
        if kind == "ours":
            d.rectangle([x - 3, y - 3, x + W + 2, y + H + 2], outline=(232, 184, 48), width=2)
    sheet.save(args.out)
    print(args.out)


if __name__ == "__main__":
    main()
