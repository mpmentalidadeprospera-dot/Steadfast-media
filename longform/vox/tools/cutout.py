"""Cuts an object out of a museum photo into assets/<name>.webp, ready for sticker(), goldcut() or lay().
python3 tools/cutout.py photo.jpg name x0,y0,x1,y1 [--coin] [--fg x0,y0,x1,y1] [--bg x0,y0,x1,y1] [--size 1300]
Boxes are fractions of the picture (0 to 1). --fg is surely the object, --bg surely not. --coin cuts a round edge. Look at the sheet it saves in /tmp."""
import argparse, cv2, numpy as np
from pathlib import Path
from PIL import Image
A = Path(__file__).resolve().parents[1] / 'assets'
def box(s): return tuple(float(q) for q in s.split(','))
p = argparse.ArgumentParser(); p.add_argument('src'); p.add_argument('name'); p.add_argument('rect', type=box); p.add_argument('--coin', action='store_true'); p.add_argument('--fg', type=box, action='append', default=[]); p.add_argument('--bg', type=box, action='append', default=[]); p.add_argument('--size', type=int, default=1300); a = p.parse_args()
im = cv2.imread(a.src); h, w = im.shape[:2]; x0, y0, x1, y1 = a.rect
if a.coin: im = im[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]; h, w = im.shape[:2]
s = min(1, a.size / max(h, w)); g = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); H, W = g.shape[:2]
if a.coin:
    L = cv2.cvtColor(g, cv2.COLOR_BGR2LAB).astype(np.float32); c = np.median(np.concatenate([L[:12, :12].reshape(-1, 3), L[-12:, -12:].reshape(-1, 3)]), 0); m = (cv2.GaussianBlur(np.sqrt(((L - c) ** 2).sum(2)), (0, 0), 2) > 12).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m[:] = 0; cv2.fillPoly(m, [cv2.convexHull(max(cs, key=cv2.contourArea))], 1); m = cv2.erode(m, np.ones((3, 3), np.uint8))
else:
    q = np.full((H, W), cv2.GC_BGD, np.uint8); r = lambda b: (slice(int(b[1] * H), int(b[3] * H)), slice(int(b[0] * W), int(b[2] * W))); q[r(a.rect)] = cv2.GC_PR_FGD
    for b in a.fg: q[r(b)] = cv2.GC_FGD
    for b in a.bg: q[r(b)] = cv2.GC_BGD
    cv2.grabCut(g, q, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); m = ((q == 1) | (q == 3)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(1 - m)
    for i in range(1, n):
        if st[i, 4] < .002 * H * W: m[l == i] = 1
f = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.1); ys, xs = np.nonzero(f > .1); o = np.dstack([g[..., ::-1], (f * 255).astype(np.uint8)])[max(0, ys.min() - 4):ys.max() + 4, max(0, xs.min() - 4):xs.max() + 4]; Image.fromarray(o, 'RGBA').save(A / f'{a.name}.webp', quality=92)
k = o[..., 3:] / 255.; cv2.imwrite(f'/tmp/cut_{a.name}.jpg', (o[..., :3] * k + np.array((60, 140, 90)) * (1 - k)).astype(np.uint8)[..., ::-1]); print(f'assets/{a.name}.webp', o.shape[:2], f'· confira /tmp/cut_{a.name}.jpg')
