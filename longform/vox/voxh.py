"""Vox x The Steadfast in 16:9 (long videos). Same paper, ink and gold as shorts/vox/vox.py, at 1920x1080, plus what a
narrated film needs: a camera over big maps, engravings on the table, a Roman boat, a statue that breaks into gold."""
import math, sys
from pathlib import Path
import cv2, numpy as np, skia
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / 'shorts/vox'))
import vox as V
V.W, V.H = 1920, 1080
from vox import *                                                   # noqa: E402,F403
W, H = 1920, 1080; CX, CY = W / 2, H / 2; A2 = Path(__file__).resolve().parent / 'assets'; _K = {}
LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def paper_h(seed=1, w=W, h=H, folds=True):
    k = ('p', seed, w, h)
    if k not in _K:
        r = np.random.default_rng(seed); b = np.ones((h, w, 3), np.float32) * np.array(CREAM, np.float32)
        n = (noise(h, w, 260, r) - .5) * 16 + (noise(h, w, 60, r) - .5) * 7 + (r.random((h, w), np.float32) - .5) * 9; fib = cv2.GaussianBlur(r.random((h, w), np.float32), (0, 0), sigmaX=5, sigmaY=.6) - .5
        b += (n + fib * 34)[..., None] * np.array((1, 1.02, 1.1), np.float32)
        if folds:
            for x in (w // 3, 2 * w // 3): xs = np.arange(w) - x - 6 * noise(h, w, 300, r)[:, :1]; b += (np.exp(-(xs / 2.2) ** 2) * -13 + np.exp(-((xs - 7) / 9) ** 2) * 7)[..., None]
            ys = (np.arange(h) - h // 2)[:, None] * np.ones((1, w)); b += (np.exp(-(ys / 2.2) ** 2) * -13 + np.exp(-((ys - 7) / 9) ** 2) * 7)[..., None]
        _K[k] = np.clip(b, 0, 255).astype(np.float32)
    return _K[k]


def vign(a, amt=1.):
    if 'vig' not in _K:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); v = np.clip(((xx / W - .5) ** 2 * 1.35 + (yy / H - .5) ** 2 * 1.35) - .09, 0, 1) * np.ones((1, 1), np.float32); _K['vig'] = [cv2.merge([v * q for q in (70, 92, 128)]).astype(np.uint8), None]
    return cv2.subtract(a, _K['vig'][0]) if amt >= 1 else cv2.addWeighted(a, 1, _K['vig'][0], -amt, 0)


def grain(a, t, amt=1.5):
    if 'gr' not in _K: r = np.random.default_rng(2); _K['gr'] = [cv2.GaussianBlur(r.normal(0, 1, (H + 64, W + 64)).astype(np.float32), (0, 0), .7) for _ in range(2)]; _K['gr'] = [np.clip(128 + g * amt * 1.9, 0, 255).astype(np.uint8) for g in _K['gr']]
    k = int(t * 30); r = np.random.default_rng(k); y, x = r.integers(0, 64, 2); g = _K['gr'][k % 2][y:y + H, x:x + W]; g3 = cv2.merge([g, g, g]); return cv2.addWeighted(a, 1, g3, 1, -128)


def void_h(cx=CX, cy=CY, warm=1.):
    k = ('v', int(cx), int(cy), warm)
    if k not in _K:
        r = np.random.default_rng(4); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.sqrt(((xx - cx) / 1250) ** 2 + ((yy - cy) / 820) ** 2); q = np.clip(1 - d, 0, 1) ** 1.5
        b = np.array(VOID, np.float32) + q[..., None] * np.array((58, 42, 20), np.float32) * warm + ((r.random((H, W)) - .5) * 5 + (noise(H, W, 180, r) - .5) * 7 * q)[..., None]; _K[k] = to_img(np.clip(b, 0, 255))
    return _K[k]


def S(): return skia.Surface(W, H)
def out(sf): return sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].copy()


def key(t, ks):
    """Smooth camera keys: [(t, a, b, c...)]"""
    if t <= ks[0][0]: return ks[0][1:]
    for p, q in zip(ks, ks[1:]):
        if t < q[0]: u = eio((t - p[0]) / (q[0] - p[0])); return tuple(lerp(x, y, u) for x, y in zip(p[1:], q[1:]))
    return ks[-1][1:]


class BigMap:
    """An engraved map larger than the frame, and the camera over it."""
    def __init__(s, lon, lat, ppd, w, h, q=1.5, hills=(), river=None, seed=8):
        s.m = Map(lon, lat, ppd, w / 2, h / 2); s.w, s.h = w, h; sf = skia.Surface(w, h); c = sf.getCanvas(); land = s.m.path(); s.land = land
        m = skia.Surface(w, h); m.getCanvas().clear(skia.ColorBLACK); m.getCanvas().drawPath(land, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True)); L = m.makeImageSnapshot().toarray()[..., 0]
        sea = cv2.distanceTransform((L < 128).astype(np.uint8), cv2.DIST_L2, 5) / q; inl = cv2.distanceTransform((L >= 128).astype(np.uint8), cv2.DIST_L2, 5) / q
        r = np.random.default_rng(seed); wob = (noise(h, w, 46, r) - .5) * 5; b = paper_h(2, w, h).copy(); lm = (L / 255.).astype(np.float32)[..., None]
        b = b * (1 - lm) * np.array((.94, .94, .93), np.float32) + b * lm; b -= (np.exp(-inl / 26) * 36 * lm[..., 0])[..., None] * np.array((.8, 1, 1.35), np.float32); ln = np.zeros((h, w), np.float32)
        for i, d in enumerate((9, 20, 33, 48, 66, 88, 114)): ln += np.exp(-((sea + wob * (i + 1) / 4 - d) / .95) ** 2) * (.64 - .08 * i)
        ln = (ln * (L < 128))[..., None] * .75; b = b * (1 - ln) + np.array(INK, np.float32) * ln; c.drawImage(to_img(b), 0, 0); st = 1 if ppd > 700 else 2
        for lo in np.arange(-10, 40, st): x, _ = s.m.xy(lo, 40); c.drawLine(x, 0, x, h, stroke(INK, .10, 1.1 * q))
        for la in np.arange(30, 56, st): _, y = s.m.xy(10, la); c.drawLine(0, y, w, y, stroke(INK, .10, 1.1 * q))
        if river:
            p = skia.Path(); pts = [s.m.xy(*u) for u in river]; p.moveTo(*pts[0])
            for a, b_ in zip(pts[1:], pts[2:] + [pts[-1]]): p.quadTo(*a, (a[0] + b_[0]) / 2, (a[1] + b_[1]) / 2)
            c.drawPath(p, stroke(INK, .75, 3.4 * q)); c.drawPath(p, stroke((226, 216, 194), 1, 1.6 * q))
        c.drawPath(land, stroke(INK, .92, 2.6 * q))
        for lo, la, n, sp in hills:
            for _ in range(n):
                x, y = s.m.xy(lo + r.normal(0, sp), la + r.normal(0, sp * .7)); z = r.uniform(13, 23) * q
                c.drawLine(x - z, y + z * .55, x, y - z * .6, stroke(INK, .7, 1.7 * q)); c.drawLine(x, y - z * .6, x + z, y + z * .55, stroke(INK, .7, 1.7 * q))
                for j in range(4): u = (j + 1) / 5; c.drawLine(x + z * u, y - z * .6 + z * 1.15 * u, x + z * u - z * .16, y + z * .5, stroke(INK, .45, 1.1 * q))
        s.img = sf.makeImageSnapshot().withDefaultMipmaps()
    def view(s, c, cx, cy, z, rot=0.):
        s.v = (cx, cy, z, rot); c.save(); c.translate(CX, CY); c.rotate(rot); c.scale(z, z); c.translate(-cx, -cy); c.drawImage(s.img, 0, 0, LIN); c.restore()
    def enter(s, c): cx, cy, z, rot = s.v; c.save(); c.translate(CX, CY); c.rotate(rot); c.scale(z, z); c.translate(-cx, -cy)
    def scr(s, lo, la): x, y = s.m.xy(lo, la); return s.pt(x, y)
    def pt(s, x, y): cx, cy, z, rot = s.v; a = math.radians(rot); dx, dy = (x - cx) * z, (y - cy) * z; return CX + dx * math.cos(a) - dy * math.sin(a), CY + dx * math.sin(a) + dy * math.cos(a)


def along(pts, n=200):
    """Catmull-Rom through points -> dense polyline and its length table."""
    P0 = [pts[0]] + list(pts) + [pts[-1]]; o = []
    for i in range(1, len(P0) - 2):
        a, b, c_, d = (np.array(P0[j], float) for j in (i - 1, i, i + 1, i + 2))
        for u in np.linspace(0, 1, n // (len(pts) - 1), endpoint=False): o.append(.5 * ((2 * b) + (-a + c_) * u + (2 * a - 5 * b + 4 * c_ - d) * u * u + (-a + 3 * b - 3 * c_ + d) * u ** 3))
    o.append(np.array(pts[-1], float)); o = np.array(o); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(o, axis=0).T))]); return o, L


def at(q, k): o, L = q; d = clamp(k) * L[-1]; return float(np.interp(d, L, o[:, 0])), float(np.interp(d, L, o[:, 1]))


def dashes(c, q, k, rgb=INK, w=9, gap=30, a=1.):
    d = gap * .5
    while d < clamp(k) * q[1][-1]: x, y = at(q, d / q[1][-1]); c.drawCircle(x, y, w * .62, P(rgb, a)); d += gap


def route(c, q, k, glow=1., w=7, k0=0.):
    if k <= k0: return
    p = skia.Path(); n = 80; p.moveTo(*at(q, k0))
    for i in range(1, n + 1): p.lineTo(*at(q, lerp(k0, k, i / n)))
    if glow: c.drawPath(p, P((240, 180, 50), .55 * glow, Style=skia.Paint.kStroke_Style, StrokeWidth=w * 3.4, MaskFilter=blur(w * 1.8)))
    c.drawPath(p, stroke(INK, 1, w * 1.9)); c.drawPath(p, stroke(NEON, 1, w))


def boat(c, x, y, s=1., t=0., flip=False):
    """A Roman merchant ship, engraved: round hull with planks, swan stern, square sail with seams, two steering oars."""
    c.save(); c.translate(x, y + 2.4 * s * math.sin(t * 3)); c.rotate(2.2 * math.sin(t * 2.3)); c.scale(-s if flip else s, s)
    h = skia.Path(); h.moveTo(-80, -22); h.cubicTo(-70, 20, 34, 30, 62, -6); h.cubicTo(74, -22, 80, -44, 69, -56); h.cubicTo(63, -62, 55, -54, 60, -47); h.cubicTo(61, -30, 44, -15, 24, -14); h.cubicTo(-10, -10, -50, -12, -80, -22); h.close()
    sh = skia.Path(h); sh.offset(5, 10); c.drawPath(sh, P((40, 26, 10), .40, MaskFilter=blur(7))); c.drawPath(h, P((236, 222, 192))); c.save(); c.clipPath(h, skia.ClipOp.kIntersect, True)
    for i in range(7): y0 = -14 + i * 6.2; c.drawLine(-84, y0 - 4, 70, y0, stroke(INK, .8, 1.5))
    for i in range(46): x0 = -82 + i * 3.4; c.drawLine(x0, 34, x0 + 10, 34 - 10 - 30 * (i / 46) ** .8, stroke(INK, .75, 1.2))
    c.restore(); c.drawPath(h, stroke(INK, 1, 2.6)); c.drawLine(50, -24, 72, 16, stroke(INK, 1, 2.6)); c.drawLine(42, -20, 60, 20, stroke(INK, 1, 2.2)); c.drawLine(-6, -12, -4, -122, stroke(INK, 1, 3.6))
    q = skia.Path(); q.moveTo(-58, -108); q.quadTo(-6, -114, 50, -108); q.cubicTo(38, -84, 38, -60, 48, -36); q.quadTo(-4, -24, -56, -36); q.cubicTo(-70, -60, -70, -86, -58, -108); q.close(); c.drawPath(q, P((251, 246, 232))); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
    for i in range(26): x0 = 10 + i * 1.9; c.drawLine(x0 + 10, -112, x0 - 2 + i * .3, -28, stroke(INK, .10 + .02 * i, 1.1))
    for i in range(1, 4): y0 = -108 + i * 18; c.drawLine(-70, y0, 52, y0 + 2, stroke(INK, .4, 1.2))
    for i in (-32, -6, 20): c.drawLine(i, -112, i - 5, -28, stroke(INK, .4, 1.2))
    c.restore(); c.drawPath(q, stroke(INK, 1, 2.4)); c.drawLine(-62, -109, 54, -109, stroke(INK, 1, 3.6))
    for x1 in (-78, 66): c.drawLine(-4, -121, x1, -24 if x1 < 0 else -50, stroke(INK, .7, 1.3))
    c.drawPath(skia.Path().moveTo(-4, -122).lineTo(22, -128).lineTo(-4, -134).close(), P(GOLD)); c.restore()


def engraving(path, tint=True, gamma=1., lo=1, hi=99, clahe=0, crop=None, hatch=0., size=None):
    """A print or photo as ink on the brand paper (float luminance -> cream/ink)."""
    k = ('eng', path, gamma, hatch, crop)
    if k in _K: return _K[k]
    g = cv2.imread(str(A2 / path), 0)
    if crop: x0, y0, x1, y1 = crop; g = g[y0:y1, x0:x1]
    if size: g = cv2.resize(g, None, fx=size, fy=size, interpolation=cv2.INTER_CUBIC)
    if clahe: g = cv2.createCLAHE(clahe, (8, 8)).apply(g)
    g = g.astype(np.float32); a, b = np.percentile(g, (lo, hi)); v = np.clip((g - a) / (b - a), 0, 1) ** gamma
    if hatch:
        h, w = v.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); s = cv2.GaussianBlur(v, (0, 0), 7); ph = (yy * .92 + xx * .38) * 2 * math.pi / 6.6 + s * 20; ln = .5 + .5 * np.sin(ph); th = np.clip(1.12 - v * 1.25, 0, 1); ink = np.clip((th - ln) * 4 + .5, 0, 1); v = np.clip(v * (1 - hatch) + (1 - ink) * hatch * (.35 + .65 * v) + hatch * .1, 0, 1)
    rgb = np.array(INK, np.float32) + (np.array((250, 243, 226), np.float32) - np.array(INK, np.float32)) * v[..., None]; _K[k] = (to_img(rgb).withDefaultMipmaps(), g.shape[1], g.shape[0], v); return _K[k]


def coin(c, which, x, y, d, rot=0., flip=1., a=1.):
    k = ('coin', which)
    if k not in _K:
        from PIL import Image
        im = np.asarray(Image.open(A2 / f'{which}.webp').convert('RGBA')).astype(np.float32); g = im[..., :3].mean(2); v = np.clip((g - 30) / 200, 0, 1) ** .9; col = np.array((56, 34, 6)) * (1 - v[..., None]) + np.array((255, 226, 140)) * v[..., None]; _K[k] = (to_img(np.dstack([col, im[..., 3]])).withDefaultMipmaps(), im.shape[1], im.shape[0])
    im, w, h = _K[k]; c.save(); c.translate(x, y); c.rotate(rot); c.drawOval(skia.Rect(-d / 2 * abs(flip) + 5, -d / 2 + 12, d / 2 * abs(flip) + 5, d / 2 + 14), P((40, 26, 10), .42 * a, MaskFilter=blur(9))); c.scale(max(.06, abs(flip)), 1); c.drawImageRect(im, skia.Rect(-d / 2, -d / 2 * h / w, d / 2, d / 2 * h / w), LIN, skia.Paint(Alphaf=a)); c.restore()


# ---- transitions between two frames (uint8 RGB)
def up2(q): return cv2.resize(q.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]


def field(cx, cy, seed, amp=1.):
    k = ('f', int(cx), int(cy), seed)
    if k not in _K: h, w = H // 2, W // 2; r = np.random.default_rng(seed); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); _K[k] = np.sqrt((xx - cx / 2) ** 2 + ((yy - cy / 2) * 1.05) ** 2) + ((noise(h, w, 60, r) - .5) * 190 + (noise(h, w, 16, r) - .5) * 46 + (noise(h, w, 5, r) - .5) * 14) * amp
    return _K[k]


def ink_mix(a, b, k, cx, cy, seed=33):
    d = field(cx, cy, seed, 1.2); rad = -80 + 1420 * k ** 1.4; m = up2(np.clip((rad - d) / 4, 0, 1)); w = up2(np.clip(1 - np.abs(d - rad - 9) / 11, 0, 1)) * .35; b2 = np.array(INK, np.float32) * .55; kk = clamp((k - .4) / .5)
    o = a.astype(np.float32) * (1 - w) + b2 * w; return np.clip(o * (1 - m) + (b2 * (1 - kk) + b.astype(np.float32) * kk) * m, 0, 255).astype(np.uint8)


def bloom(a, b, k, cx, cy):
    h, w = H // 2, W // 2; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); d = np.sqrt((xx - cx / 2) ** 2 + (yy - cy / 2) ** 2); rad = 1300 * eio(k); m = up2(np.clip((rad - d) / 130, 0, 1)); gl = up2(np.exp(-((d - rad) / 120) ** 2) * math.sin(math.pi * min(1, k * 1.05)))
    return np.clip(a.astype(np.float32) * (1 - m) + b.astype(np.float32) * m + gl * np.array((255, 214, 130), np.float32) * .95, 0, 255).astype(np.uint8)


def sheet_drop(a, b, k, rot=3.):
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); c.drawRect(skia.Rect(0, 0, W, H), P((10, 6, 2), .35 * clamp(k * 1.5))); e = eo(k); y = -(H + 260) * (1 - e); s = 1.06 - .06 * e + .015 * math.sin(math.pi * k)
    c.translate(CX, CY + y); c.rotate(rot * (1 - e)); c.scale(s, s); c.translate(-CX, -CY); c.drawRect(skia.Rect(-10, 10, W + 10, H + 50), P((20, 12, 4), .6, MaskFilter=blur(34))); c.drawImage(to_img(b), 0, 0); c.drawRect(skia.Rect(1, 1, W - 1, H - 1), stroke((255, 252, 244), .8 * (1 - e), 5)); return out(sf)


def tear_open(a, b, k, y0=CY, seed=5):
    r = np.random.default_rng(seed); n = 90; xs = np.linspace(-40, W + 40, n); wk = np.cumsum(r.normal(0, 11, n)); wk -= np.linspace(wk[0], wk[-1], n); ys = y0 + wk + 22 * np.sin(xs / 190); sf = S(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); rip = prog(k, 0, .32); go = eio(prog(k, .22, .78)); c.drawRect(skia.Rect(0, 0, W, H), P((20, 12, 4), .5 * (1 - go))); A_ = to_img(a); q = r.normal(0, 4, n)
    for g in (-1, 1):
        p = skia.Path(); p.moveTo(float(xs[0]), float(ys[0]))
        for x, y in zip(xs, ys): p.lineTo(float(x), float(y))
        p.lineTo(W + 60, -80 if g < 0 else H + 80); p.lineTo(-60, -80 if g < 0 else H + 80); p.close(); c.save(); c.translate(0, 9 * g * rip + g * go * H * .66); c.rotate(g * go * 2.6); c.save(); c.translate(0, -g * 10); c.drawPath(p, P((252, 248, 238))); c.restore(); c.drawPath(p, P((20, 12, 4), .5 * rip, MaskFilter=blur(18)))
        fib = skia.Path(); fib.moveTo(float(xs[0]), float(ys[0]))
        for x, y, z in zip(xs, ys, q): fib.lineTo(float(x), float(y - g * (9 + z)))
        for x, y in zip(xs[::-1], ys[::-1]): fib.lineTo(float(x), float(y + g * 8))
        fib.close(); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(A_, 0, 0); c.restore(); c.drawPath(fib, P((252, 248, 238), rip)); c.restore()
    return out(sf)


def dive(a, b, k, cx, cy, z=6.):
    sf = S(); c = sf.getCanvas(); s = math.exp(math.log(z) * ei(k)); A_ = to_img(a)
    for i in range(12): q = s * (1 + .014 * k * i); c.save(); c.translate(lerp(cx, CX, ei(k)), lerp(cy, CY, ei(k))); c.scale(q, q); c.translate(-cx, -cy); c.drawImage(A_, 0, 0, LIN, skia.Paint(Alphaf=1. / (i + 1))); c.restore()
    if k > .55: q = clamp((k - .55) / .45); s2 = 1 + .22 * (1 - eo(q)); c.save(); c.translate(CX, CY); c.scale(s2, s2); c.translate(-CX, -CY); c.drawImage(to_img(b), 0, 0, LIN, skia.Paint(Alphaf=q)); c.restore()
    return out(sf)


def shake(a, t, hits):
    s = sum(p * math.exp(-(t - h) * 9) for h, p in hits if t >= h)
    if s < .6: return a
    z = 1 + s / 620; M = np.float32([[z, 0, CX - CX * z + s * math.sin(t * 110)], [0, z, CY - CY * z + s * math.sin(t * 91 + 2)]]); return cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def render(module, i, n, name):
    import subprocess
    N = round(module.DUR * 30); a, b = N * i // n, N * (i + 1) // n
    p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 13 -preset veryfast -pix_fmt yuv420p {name}.part{i}.mp4'.split(), stdin=subprocess.PIPE)
    for k in range(a, b): p.stdin.write(np.ascontiguousarray(module.frame(k / 30)).tobytes())
    p.stdin.close(); p.wait()
