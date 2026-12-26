"""Cut an object out of a museum photo with a flat studio background (no network, no rembg): GrabCut from a rectangle,
then a hole fill and a small feather. python3 cutout.py in.jpg out_cut_raw.webp [x0 y0 x1 y1] [--bottom Y]
(--bottom Y: drop everything under row Y first, for a bust on a plinth.)"""
import sys
import cv2
import numpy as np
from PIL import Image


def cut(src, out, rect=None, bottom=None, iters=6):
    im = cv2.imread(src); h, w = im.shape[:2]
    if bottom: im = im[:bottom]; h = bottom
    x0, y0, x1, y1 = rect or (int(w * .02), int(h * .02), int(w * .98), int(h * .98))
    m = np.zeros((h, w), np.uint8); bg = np.zeros((1, 65)); fg = np.zeros((1, 65))
    cv2.grabCut(im, m, (x0, y0, x1 - x0, y1 - y0), bg, fg, iters, cv2.GC_INIT_WITH_RECT)
    a = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(a); k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); a = np.where(lab == k, 255, 0).astype(np.uint8)
    cnt, _ = cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); a = np.zeros_like(a); cv2.drawContours(a, cnt, -1, 255, -1)
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    a = cv2.GaussianBlur(a, (0, 0), 1.3)
    rgba = np.dstack([cv2.cvtColor(im, cv2.COLOR_BGR2RGB), a]); Image.fromarray(rgba).save(out, lossless=False, quality=92)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]; bottom = None
    if '--bottom' in a: i = a.index('--bottom'); bottom = int(a[i + 1]); a = a[:i] + a[i + 2:]
    rect = tuple(int(v) for v in a[2:6]) if len(a) >= 6 else None
    print(cut(a[0], a[1], rect, bottom))
