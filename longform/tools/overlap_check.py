"""Overlap check for a long video: finds moments where two different things on screen collide.

It builds the video exactly like render.py, then walks through every scene every 0.25 s (outside transitions)
on a recording canvas (nothing is rasterised, so the whole video takes about a minute) and records:
  - every piece of text drawn (kinetic lines, chips, bubbles, slams, quotes, labels) with its on-screen box;
  - every line drawing (art) with the box of its strokes.
Then it reports
  TEXTO x TEXTO   two different text layers whose boxes overlap (one covers the other: always a bug);
  TEXTO x ARTE    text sitting on a line drawing that is more than half drawn (check the frame: a faint
                  background drawing is fine, a lit subject behind the words is not).

  python3 tools/overlap_check.py --video v03 --narr /path/to/narr/joined [--step 0.25] [--art]

Run it before the full render (it takes about a minute) and fix every TEXTO x TEXTO line.
"""
import argparse
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "render"))

import skia  # noqa: E402

import lf  # noqa: E402
import lib  # noqa: E402
import pilot_scenes  # noqa: E402
import render  # noqa: E402

STATE = {"owner": None, "boxes": []}
KIND = {}
_orig_glow_text = lf.glow_text
_orig_draw = lf.Drawing.draw


def _rect(c, l, t, r, b):
    return c.getTotalMatrix().mapRect(skia.Rect(l, t, r, b))


def glow_text(c, s, x, y, fnt, rgb, a=1.0, glow=0.0, align="left", blur=0.0):
    w = _orig_glow_text(c, s, x, y, fnt, rgb, a, glow, align, blur)
    if a > 0.35 and s.strip() not in ("", "\u201c", "\u201d") and STATE["owner"] is not None:   # big quote marks are ornaments
        x0 = x - (w / 2 if align == "center" else w if align == "right" else 0)
        size = fnt.getSize()
        STATE["boxes"].append(("text", STATE["owner"], _rect(c, x0, y - size * 0.72, x0 + w, y + size * 0.2), s))
    return w


def drawing_draw(self, c, p, rgb=None, width=4.0, a=1.0, glow=1.0, pen=True):
    tip = _orig_draw(self, c, p, rgb=rgb, width=width, a=a, glow=glow, pen=pen)
    if a > 0.5 and p >= 0.5 and STATE["owner"] is not None and self.strokes:
        xs = [q[0] for s in self.strokes for q in s]
        ys = [q[1] for s in self.strokes for q in s]
        STATE["boxes"].append(("art", STATE["owner"], _rect(c, min(xs), min(ys), max(xs), max(ys)), ""))
    return tip


def install():
    lf.glow_text = lib.glow_text = pilot_scenes.glow_text = glow_text
    lf.Drawing.draw = drawing_draw
    orig_add = lib.Shot.add

    def add(self, fn):
        oid = len(KIND)
        KIND[oid] = fn.__qualname__.split(".")[1] if "." in fn.__qualname__ else fn.__qualname__

        def wrapped(c, t, fn=fn, oid=oid):
            prev = STATE["owner"]
            STATE["owner"] = oid
            try:
                fn(c, t)
            finally:
                STATE["owner"] = prev
        return orig_add(self, wrapped)
    lib.Shot.add = add


def inter(a, b):
    l, t, r, bt = max(a.left(), b.left()), max(a.top(), b.top()), min(a.right(), b.right()), min(a.bottom(), b.bottom())
    return max(0.0, r - l) * max(0.0, bt - t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--narr", required=True, type=Path)
    ap.add_argument("--shots", type=Path, default=None)
    ap.add_argument("--step", type=float, default=0.25)
    ap.add_argument("--art", action="store_true", help="also list text over line drawings")
    args = ap.parse_args()
    install()
    film = render.Film(args.narr, args.video, args.shots)
    windows = [(tr["at"] - tr["dur"] / 2, tr["at"] + tr["dur"] / 2) for tr in film.transitions]
    hits = defaultdict(list)       # (scene, kind, owner_a, owner_b) -> [times]
    labels = {}
    for s in film.scenes:
        t = s.start + 0.05
        while t < s.end:
            if not any(a <= t < b for a, b in windows):
                rec = skia.PictureRecorder()
                c = rec.beginRecording(skia.Rect(0, 0, lf.W, lf.H))
                lf.set_theme(s.theme)
                z, tx, ty = film.camera(s, t)
                c.translate(lf.W / 2 + tx, lf.H / 2 + ty)
                c.scale(z, z)
                c.translate(-lf.W / 2, -lf.H / 2)
                STATE["boxes"] = []
                s.draw(c, t)
                rec.finishRecordingAsPicture()
                texts = defaultdict(list)
                arts = []
                for kind, owner, box, txt in STATE["boxes"]:
                    if kind == "text":
                        texts[owner].append((box, txt))
                    else:
                        arts.append((owner, box))
                owners = list(texts)
                for i, oa in enumerate(owners):
                    for ob in owners[i + 1:]:
                        hit = [(ta, tb) for ba, ta in texts[oa] for bb, tb in texts[ob] if inter(ba, bb) > 40]
                        if hit:
                            key = (s.name, "TEXTO x TEXTO", oa, ob)
                            hits[key].append(t)
                            labels.setdefault(key, f"{KIND[oa]} '{hit[0][0]}' x {KIND[ob]} '{hit[0][1]}'")
                    if args.art:
                        for owner, abox in arts:
                            if owner == oa:
                                continue
                            for bt, txt in texts[oa]:
                                area = max(1.0, bt.width() * bt.height())
                                if inter(bt, abox) / area > 0.5:
                                    key = (s.name, "TEXTO x ARTE", oa, owner)
                                    hits[key].append(t)
                                    labels.setdefault(key, f"{KIND[oa]} '{txt}' sobre desenho")
                                    break
            t += args.step
    if not hits:
        print("sem sobreposições")
        return 0
    n_bad = 0
    for key in sorted(hits, key=lambda k: hits[k][0]):
        ts = hits[key]
        n_bad += key[1] == "TEXTO x TEXTO"
        print(f"{key[1]}  [{key[0]}] {ts[0]:.2f}–{ts[-1]:.2f}s ({len(ts)} amostras): {labels[key]}")
    print(f"\n{n_bad} colisões de texto")
    return 1 if n_bad else 0


if __name__ == "__main__":
    sys.exit(main())
