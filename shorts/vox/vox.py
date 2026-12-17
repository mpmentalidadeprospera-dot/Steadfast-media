"""Storyboard + type test for the 'Vox history x The Steadfast' look. Every scene is a pure function of time."""
import json, math
from pathlib import Path
import cv2
import numpy as np
import skia

W, H = 1080, 1920
HERE = Path(__file__).resolve().parent
A = HERE / 'assets'
R = HERE.parents[1] / 'longform/render/fonts'
VOID, GOLD, NEON, LIGHT = (8, 7, 6), (201, 168, 76), (232, 184, 48), (240, 237, 230)
INK = (24, 19, 14)
CREAM = (240, 232, 214)
HI = (255, 236, 170)
_C = {}
_VP = skia.FontArguments.VariationPosition


def clamp(x, a=0., b=1.): return max(a, min(b, x))
def prog(t, t0, d): return clamp((t - t0) / d)
def eo(x): return 1 - (1 - x) ** 3
def ei(x): return x ** 3
def eio(x): return 3 * x * x - 2 * x ** 3
def lerp(a, b, k): return a + (b - a) * k
def mix(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))
def C(rgb, a=1.): return skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, clamp(a))


def nr(w=500, opsz=72):
    k = ('nr', w, opsz)
    if k not in _C:
        tf = skia.Typeface.MakeFromFile(str(R / 'Newsreader-VF.ttf'))
        co = _VP.Coordinates([_VP.Coordinate(0x77676874, w), _VP.Coordinate(0x6F70737A, opsz)])
        a = skia.FontArguments(); a.setVariationDesignPosition(_VP(co)); _C[k] = tf.makeClone(a)
    return _C[k]


def fell(it=False):
    k = ('fell', it)
    if k not in _C:
        _C[k] = skia.Typeface.MakeFromFile(str(R / ('IMFellEnglish-Italic.ttf' if it else 'IMFellEnglish-Regular.ttf')))
    return _C[k]


def F(tf, s):
    f = skia.Font(tf, s); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); return f


def P(rgb=INK, a=1., **k): return skia.Paint(Color4f=C(rgb, a), AntiAlias=True, **k)
def stroke(rgb, a, w, **k): return P(rgb, a, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, **k)
def blur(s): return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s)


def to_img(a):
    a = np.clip(a, 0, 255).astype(np.uint8)
    if a.shape[2] == 3: a = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)


def noise(h, w, sc, rng):
    g = rng.random((max(2, h // sc + 2), max(2, w // sc + 2))).astype(np.float32)
    return cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)


# ---------------------------------------------------------------- the two worlds
def paper_arr(seed=1):
    k = ('paper', seed)
    if k in _C: return _C[k]
    r = np.random.default_rng(seed)
    b = np.ones((H, W, 3), np.float32) * np.array(CREAM, np.float32)
    n = (noise(H, W, 260, r) - .5) * 16 + (noise(H, W, 60, r) - .5) * 7 + (r.random((H, W)) - .5) * 9
    fib = cv2.GaussianBlur(r.random((H, W)).astype(np.float32), (0, 0), sigmaX=5, sigmaY=.6) - .5
    b += (n + fib * 34)[..., None] * np.array((1, 1.02, 1.1))
    for x in (360, 722):                                   # soft folds, like an old map
        xs = np.arange(W) - x - 6 * noise(H, W, 300, r)[:, :1]
        b += (np.exp(-(xs / 2.2) ** 2) * -13 + np.exp(-((xs - 7) / 9) ** 2) * 7)[..., None]
    for y in (640, 1282):
        ys = (np.arange(H) - y)[:, None] * np.ones((1, W))
        b += (np.exp(-(ys / 2.2) ** 2) * -13 + np.exp(-((ys - 7) / 9) ** 2) * 7)[..., None]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = np.clip(((xx / W - .5) ** 2 * 1.5 + (yy / H - .46) ** 2 * 1.5) - .1 + (noise(H, W, 90, r) - .5) * .06, 0, 1)
    b -= v[..., None] * np.array((70, 92, 128))
    _C[k] = np.clip(b, 0, 255); return _C[k]


def paper(seed=1):
    k = ('pimg', seed)
    if k not in _C: _C[k] = to_img(paper_arr(seed))
    return _C[k]


def void_arr():
    if 'void' in _C: return _C['void']
    r = np.random.default_rng(4)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - 540) / 900) ** 2 + ((yy - 820) / 1150) ** 2)
    k = np.clip(1 - d, 0, 1) ** 1.5
    b = np.array(VOID, np.float32) + k[..., None] * np.array((58, 42, 20), np.float32)
    b += ((r.random((H, W)) - .5) * 7 + (noise(H, W, 180, r) - .5) * 7 * k)[..., None]
    _C['void'] = np.clip(b, 0, 255); return _C['void']


def void():
    if 'vimg' not in _C: _C['vimg'] = to_img(void_arr())
    return _C['vimg']


# ---------------------------------------------------------------- type
def text_path(s, f, cx, y):
    """Glyph outlines of a centred line (kerning via advance widths)."""
    w = f.measureText(s)
    gl = f.textToGlyphs(s); adv = f.getWidths(gl)
    x = cx - sum(adv) / 2
    p = skia.Path()
    for g, a in zip(gl, adv):
        q = f.getPath(g)
        if q: q.offset(x, y); p.addPath(q)
        x += a
    z = skia.Op(p, skia.Path(), skia.PathOp.kUnion_PathOp)      # merge overlapping contours of the variable font
    return z if z is not None else p


def line(c, s, f, cx, y, rgb=INK, a=1., track=0.):
    if a <= 0: return
    if track:
        ws = [f.measureText(ch) for ch in s]; x = cx - (sum(ws) + track * (len(s) - 1)) / 2
        for ch, w in zip(s, ws): c.drawString(ch, x, y, f, P(rgb, a)); x += w + track
    else:
        c.drawString(s, cx - f.measureText(s) / 2, y, f, P(rgb, a))


def left(c, s, f, x, y, rgb=INK, a=1.): c.drawString(s, x, y, f, P(rgb, a))


def gold_shader(y0, y1, hot=0.):
    cols = [mix((255, 238, 176), (255, 255, 244), hot), mix((246, 200, 74), (255, 238, 170), hot), mix((196, 134, 28), (250, 206, 90), hot)]
    return skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [C(x).toColor() for x in cols], [0, .5, 1])


def neon(c, path, a=1., hot=0., glow=1.):
    """Gold lit from inside: wide halo, tight halo, metal gradient, thin bright lip."""
    b = path.getBounds()
    for s, al in ((70, .34), (30, .42), (10, .55)):
        c.drawPath(path, P((222, 142, 30) if s > 10 else (255, 186, 70), al * a * glow, MaskFilter=blur(s), BlendMode=skia.BlendMode.kPlus))
    c.drawPath(path, skia.Paint(Shader=gold_shader(b.top(), b.bottom(), hot), AntiAlias=True, Alphaf=a))
    c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
    c.drawPath(path, stroke(HI, .75 * a, 3)); c.restore()


def molten(c, p, h):
    """Ink that turned to gold on paper: deep metal gradient, an ink outline that burns away, a tight warm halo."""
    b = p.getBounds(); k = h ** 4
    c.drawPath(p, stroke((92, 48, 4), 1 - .5 * k, 9)); c.drawPath(p, P((255, 170, 40), .35 + .4 * k, MaskFilter=blur(16)))
    cols = [mix((255, 226, 130), (255, 252, 226), k), mix((226, 160, 26), (255, 226, 130), k), mix((150, 88, 8), (246, 180, 50), k)]
    g = skia.GradientShader.MakeLinear([skia.Point(0, b.top()), skia.Point(0, b.bottom())], [C(x).toColor() for x in cols], [0, .5, 1])
    c.drawPath(p, skia.Paint(Shader=g, AntiAlias=True))
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawPath(p, stroke((255, 244, 200), .9, 4)); c.restore()


def marker(c, x0, x1, y, h, k, seed=3, rgb=NEON, a=.82):
    """Highlighter swipe under a word, drawn left to right with dry-brush ends."""
    if k <= 0: return
    r = np.random.default_rng(seed); n = 13
    xe = lerp(x0, x1, k)
    c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kMultiply, Alphaf=a))
    for i in range(n):
        yy = y - h / 2 + h * (i + .5) / n
        a0, a1 = x0 + r.uniform(-16, 14), min(xe + r.uniform(-26, 12), x1 + 14)
        if a1 <= a0: continue
        c.drawLine(a0, yy + 5, a1, yy - 5, P(mix(rgb, (255, 226, 120), r.uniform(0, .22)), 1, Style=skia.Paint.kStroke_Style, StrokeWidth=h / n + 3))
    c.restore()


def strike(c, x0, x1, y, k, w=11, rgb=INK, seed=1):
    if k <= 0: return
    r = np.random.default_rng(seed); ph = r.uniform(0, 6); n = 40
    pts = [(lerp(x0, x1, i / n), y + 7 * math.sin(i / n * 5 + ph) - 10 * (i / n - .5)) for i in range(int(n * k) + 1)]
    for i in range(1, len(pts)):
        u = i / n
        c.drawLine(*pts[i - 1], *pts[i], stroke(rgb, .96, w * (.65 + .5 * math.sin(math.pi * min(1, u * 1.05)) ** .6)))


def note(c, s, cx, cy, rot, f, pad=34, h=104, seed=1, a=1., k_strike=0., dy=0.):
    """A torn paper slip with a word; k_strike crosses it out in ink."""
    w = f.measureText(s) + pad * 2
    r = np.random.default_rng(seed)
    c.save(); c.translate(cx, cy + dy); c.rotate(rot)
    p = skia.Path(); xs = np.linspace(-w / 2, w / 2, 26)
    p.moveTo(-w / 2, -h / 2)
    for x in xs: p.lineTo(x, -h / 2 + r.uniform(-2, 2))
    for y in np.linspace(-h / 2, h / 2, 8): p.lineTo(w / 2 + r.uniform(-4, 3), y)
    for x in xs[::-1]: p.lineTo(x, h / 2 + r.uniform(-4, 4))
    for y in np.linspace(h / 2, -h / 2, 8): p.lineTo(-w / 2 + r.uniform(-3, 4), y)
    p.close()
    c.save(); c.translate(6, 12); c.drawPath(p, P((40, 26, 10), .42 * a, MaskFilter=blur(12))); c.restore()
    c.drawPath(p, P((252, 248, 238), a)); c.drawPath(p, stroke((206, 190, 160), .6 * a, 1.5))
    line(c, s, f, 0, f.getSize() * .31, INK, a)
    strike(c, -w / 2 + 12, w / 2 - 12, 4, k_strike, 10, INK, seed)
    c.restore()


def sparkle(c, x, y, r, a=1., rot=0., rgb=HI, glow=True):
    """The brand's four-pointed star."""
    p = skia.Path()
    for i in range(4):
        an = rot + i * math.pi / 2; t = (x + r * math.sin(an), y - r * math.cos(an))
        m = an + math.pi / 4; q = (x + r * .13 * math.sin(m), y - r * .13 * math.cos(m))
        p.moveTo(*t) if i == 0 else p.lineTo(*t); p.lineTo(*q)
    p.close()
    if glow:
        c.drawPath(p, P(NEON, .8 * a, MaskFilter=blur(r * .35 + 1), BlendMode=skia.BlendMode.kPlus))
    c.drawPath(p, P(rgb, a))


def light(c, x, y, r, a, rgb=(255, 200, 90)):
    if a <= 0: return
    g = skia.GradientShader.MakeRadial(skia.Point(x, y), r, [C(rgb, a).toColor(), C(rgb, a * .35).toColor(), C(rgb, 0).toColor()], [0, .35, 1])
    c.drawCircle(x, y, r, skia.Paint(Shader=g, BlendMode=skia.BlendMode.kPlus))


# ---------------------------------------------------------------- the map (Natural Earth 10m, public domain)
def _land():
    if 'land' in _C: return _C['land']
    t = json.load(open(A / 'land-10m.json')  # npm pack world-atlas@2 -> package/land-10m.json
)
    sx, sy = t['transform']['scale']; tx, ty = t['transform']['translate']
    arcs = []
    for a in t['arcs']:
        q = np.cumsum(np.array(a, np.float64), 0); arcs.append(q * (sx, sy) + (tx, ty))
    polys = []
    for g in t['objects']['land']['geometries']:
        for poly in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]):
            ring = []
            for i in poly[0]:
                s = arcs[i] if i >= 0 else arcs[~i][::-1]
                ring.append(s if not ring else s[1:])
            polys.append(np.vstack(ring))
    _C['land'] = [p for p in polys if p[:, 0].max() > 3 and p[:, 0].min() < 22 and p[:, 1].max() > 33 and p[:, 1].min() < 50]
    return _C['land']


class Map:
    def __init__(s, lon, lat, ppd, cx=540, cy=1080):
        s.lon, s.lat, s.k, s.cx, s.cy = lon, lat, ppd, cx, cy
        s.m0 = s.merc(lat)
    def merc(s, la): return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(la) / 2)))
    def xy(s, lo, la): return s.cx + (lo - s.lon) * s.k, s.cy - (s.merc(la) - s.m0) * s.k

    def path(s, only=None):
        out = skia.Path()
        for p in _land():
            if only and not only(p): continue
            la = np.clip(p[:, 1], -80, 80)
            m = np.degrees(np.log(np.tan(np.pi / 4 + np.radians(la) / 2)))
            q = np.stack([s.cx + (p[:, 0] - s.lon) * s.k, s.cy - (m - s.m0) * s.k], 1)
            keep = np.ones(len(q), bool)
            q = np.clip(q, -6000, 8000)
            out.addPoly([skia.Point(float(x), float(y)) for x, y in q[keep]], True)
        return out

    def image(s, labels=True):
        """Engraved antique map on the brand paper: coast in ink, echo lines in the sea, hachured hills."""
        sf = skia.Surface(W, H); c = sf.getCanvas()
        land = s.path()
        m = skia.Surface(W, H); m.getCanvas().clear(skia.ColorBLACK); m.getCanvas().drawPath(land, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True))
        L = m.makeImageSnapshot().toarray()[..., 0]
        sea = cv2.distanceTransform((L < 128).astype(np.uint8), cv2.DIST_L2, 5)
        inl = cv2.distanceTransform((L >= 128).astype(np.uint8), cv2.DIST_L2, 5)
        r = np.random.default_rng(8); wob = (noise(H, W, 40, r) - .5) * 5
        b = paper_arr(2).copy(); lm = (L / 255.)[..., None]
        b = b * (1 - lm) * np.array((.955, .955, .945)) + b * lm
        b -= (np.exp(-inl / 26) * 34 * lm[..., 0])[..., None] * np.array((.8, 1, 1.35))
        ln = np.zeros((H, W), np.float32)
        for i, d in enumerate((9, 20, 33, 48, 66, 88)):
            ln += np.exp(-((sea + wob * (i + 1) / 4 - d) / .95) ** 2) * (.62 - .09 * i)
        b = b * (1 - (ln * (L < 128))[..., None] * .75) + np.array(INK) * (ln * (L < 128))[..., None] * .75
        c.drawImage(to_img(b), 0, 0)
        for lo in range(0, 26, 2):
            x, _ = s.xy(lo, 40); c.drawLine(x, 0, x, H, stroke(INK, .10, 1.4))
        for la in range(32, 52, 2):
            _, y = s.xy(10, la); c.drawLine(0, y, W, y, stroke(INK, .10, 1.4))
        c.drawPath(land, stroke(INK, .9, 3.2))
        sc = s.k / 166
        spine = [(7.2, 44.3), (8.6, 44.5), (9.8, 44.4), (11, 44.05), (12.3, 43.4), (13.3, 42.6), (13.9, 41.9), (14.8, 41.2), (15.8, 40.4), (16.3, 39.4)]
        pts = []
        for (a, b_), (a2, b2) in zip(spine, spine[1:]):
            for u in np.arange(0, 1, .27): pts.append((lerp(a, a2, u), lerp(b_, b2, u)))
        pts += [(8.95, 42.5), (9.1, 42.28), (9.05, 42.05), (9.2, 41.85), (9.1, 40.6), (9.25, 40.1), (8.6, 39.3)]
        for lo, la in pts:
            x, y = s.xy(lo + r.uniform(-.09, .09), la + r.uniform(-.06, .06)); z = r.uniform(17, 27) * sc
            c.drawLine(x - z, y + z * .55, x, y - z * .6, stroke(INK, .7, 2.2 * sc ** .5)); c.drawLine(x, y - z * .6, x + z, y + z * .55, stroke(INK, .7, 2.2 * sc ** .5))
            for j in range(4):
                u = (j + 1) / 5; c.drawLine(x + z * u, y - z * .6 + z * 1.15 * u, x + z * u - z * .16, y + z * .5, stroke(INK, .45, 1.5))
        return sf.makeImageSnapshot()


def get_map(key, *a):
    if key not in _C:
        m = Map(*a); _C[key] = (m, m.image())
    return _C[key]


CORSICA = lambda p: p[:, 0].min() > 8.4 and p[:, 0].max() < 9.7 and p[:, 1].min() > 41.3 and p[:, 1].max() < 43.2 and len(p) > 60


# ---------------------------------------------------------------- Seneca (Vorsterman after Rubens, 1638, CC0, Art Institute of Chicago)
def seneca():
    if 'sen' in _C: return _C['sen']
    from PIL import Image
    im = np.asarray(Image.open(A / 'seneca_cut_raw.webp').convert('RGBA')).astype(np.float32)
    src = np.asarray(Image.open(A / 'aic-223289.jpg').convert('RGB').crop((28, 28, 812, 1112)).resize((im.shape[1], im.shape[0]), Image.LANCZOS)).astype(np.float32)
    a = (im[..., 3] > 100).astype(np.uint8)
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
    cs, _ = cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); a[:] = 0
    cv2.drawContours(a, [max(cs, key=cv2.contourArea)], -1, 1, -1)
    af = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1.2)
    lum = src.mean(2); lum = np.clip((lum - 22) / 205, 0, 1) ** .95
    rgb = np.array(INK) + (np.array((250, 244, 228)) - np.array(INK)) * lum[..., None]
    pad = 60
    af = np.pad(af, pad); rgb = np.pad(rgb, ((pad, pad), (pad, pad), (0, 0)), constant_values=250)
    edge = cv2.GaussianBlur(cv2.dilate((af > .5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27))).astype(np.float32), (0, 0), 1.6)
    out = np.where(af[..., None] > 0, rgb * af[..., None] + np.array((252, 248, 238)) * (1 - af[..., None]), np.array((252, 248, 238)))
    body = to_img(np.dstack([out, edge * 255]))
    sh = cv2.GaussianBlur(edge, (0, 0), 20)
    shadow = to_img(np.dstack([np.zeros_like(out) + np.array((30, 18, 6)), sh * 150]))
    _C['sen'] = (body, shadow, edge.shape[1], edge.shape[0], lum); return _C['sen']


def put(c, img, x, y, w, h, a=1., blend=None):
    p = skia.Paint(Alphaf=a)
    if blend: p.setBlendMode(blend)
    c.drawImageRect(img, skia.Rect(x, y, x + w, y + h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p)


# ---------------------------------------------------------------- scene A/B: the hook and the Gold Break
T_HEAT, T_BREAK, T_BACK = 2.2, 2.75, 3.8
WORD_Y, WORD_S = 796, 238


def word():
    if 'word' not in _C: _C['word'] = text_path('3 things', F(nr(760), WORD_S), 540, WORD_Y)
    return _C['word']


def shards():
    if 'sh' in _C: return _C['sh']
    p = word(); b = p.getBounds(); r = np.random.default_rng(12); g = 46
    nx, ny = int(b.width() / g) + 3, int(b.height() / g) + 3
    P_ = np.zeros((ny, nx, 2))
    for j in range(ny):
        for i in range(nx): P_[j, i] = (b.left() + (i - 1 + .5 * (j % 2)) * g + r.uniform(-17, 17), b.top() + (j - 1) * g + r.uniform(-17, 17))
    out = []
    for j in range(ny - 1):
        for i in range(nx - 1):
            for tri in ((P_[j, i], P_[j, i + 1], P_[j + 1, i]), (P_[j, i + 1], P_[j + 1, i + 1], P_[j + 1, i])):
                q = skia.Path(); q.addPoly([skia.Point(float(x), float(y)) for x, y in tri], True)
                z = skia.Op(p, q, skia.PathOp.kIntersect_PathOp)
                if z is None or z.isEmpty(): continue
                bb = z.getBounds()
                if bb.width() * bb.height() < 30: continue
                cx, cy = bb.centerX(), bb.centerY(); z.offset(-cx, -cy)
                d = np.array((cx - 540, (cy - WORD_Y + 80) * 1.6)) + r.normal(0, 70, 2); d /= np.linalg.norm(d) + 1e-6
                out.append(dict(p=z, c=(cx, cy), d=d, v=r.uniform(150, 760), w=r.uniform(-420, 420), f=r.uniform(4, 13), ph=r.uniform(0, 6.28), z=r.uniform(-.35, 1.5) ** 1 if r.random() < .75 else r.uniform(1.5, 3.2)))
    _C['sh'] = out; return out


def sparks():
    if 'sp' not in _C:
        r = np.random.default_rng(5); n = 420
        an = r.uniform(0, 2 * math.pi, n); v = r.gamma(2.2, 760, n)
        x0 = 540 + r.uniform(-400, 400, n); y0 = WORD_Y - 80 + r.uniform(-80, 80, n)
        _C['sp'] = np.stack([x0, y0, np.cos(an) * v, np.sin(an) * v * .9, r.uniform(.5, 1.6, n), r.uniform(1.2, 4.2, n), r.random(n)], 1)
    return _C['sp']


def hook_layout(c, t, ink, dark=False, lines=('This year took', 'from you.')):
    f = F(nr(540), 112)
    line(c, lines[0], f, 540, 530, ink); line(c, lines[1], f, 540, 960, ink)


def scene_hook(c, t, noword=False):
    c.drawImage(paper(1), 0, 0)
    m, im = get_map('m_ghost', 10.5, 42.0, 150, 540, 1000)
    put(c, im, 0, 0, W, H, .20, skia.BlendMode.kMultiply)
    h = prog(t, T_HEAT, .46)
    if not noword: marker(c, 96, 984, WORD_Y - 58, 138, 1., 7, NEON, .88 * (1 - eio(h)) + .02)   # the word drinks the highlighter's gold
    hook_layout(c, t, INK)
    p = word(); b = p.getBounds()
    jit = h * 5
    c.save(); c.translate(jit * math.sin(t * 97), jit * math.sin(t * 83 + 1)); c.scale(1, 1)
    if noword: pass
    elif h <= 0: c.drawPath(p, P(INK))
    else:                                                   # ink turns to molten gold, left to right
        xe = lerp(b.left() - 120, b.right() + 120, eio(h))
        c.drawPath(p, P(INK))
        c.save(); c.clipRect(skia.Rect(0, 0, xe, H)); molten(c, p, h); c.restore()
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        g = skia.GradientShader.MakeLinear([skia.Point(xe - 130, 0), skia.Point(xe + 26, 0)], [C((255, 250, 220), 0).toColor(), C((255, 252, 232), 1).toColor(), C((255, 170, 40), 0).toColor()], [0, .8, 1])
        c.drawRect(skia.Rect(xe - 130, b.top(), xe + 26, b.bottom()), skia.Paint(Shader=g)); c.restore()
        light(c, xe, WORD_Y - 80, 200, .30 * math.sin(math.pi * h))
    c.restore()
    fn = F(nr(600, 40), 66)
    for i, (s, x, y, ro, t0) in enumerate((('the job', 300, 1180, -4, .5), ('the plan', 742, 1216, 3, .95), ('her', 520, 1352, -2, 1.4))):
        k = eio(prog(t, t0, .22)); d = 7 * math.sin(math.pi * prog(t, t0 + .1, .25))
        note(c, s, x, y, ro, fn, seed=20 + i, k_strike=k, dy=d, h=116)


def scene_him(c, t):
    """The same layout in the dark world: white text, the word in neon gold."""
    c.drawImage(void(), 0, 0)
    tb = t - T_BACK
    if tb > -.02:
        light(c, 540, WORD_Y - 70, 900, .62 * math.exp(-tb * 4.5) + .10)
    a1 = eo(prog(t, T_BACK - .18, .3)); a2 = eo(prog(t, T_BACK + .12, .3))
    f = F(nr(540), 112)
    c.save(); c.translate(0, (1 - a1) * 40); line(c, 'Rome took', f, 540, 530, LIGHT, a1); c.restore()
    c.save(); c.translate(0, (1 - a2) * 40); line(c, 'from him, too.', f, 540, 960, LIGHT, a2); c.restore()
    a3 = eo(prog(t, T_BACK + .3, .4))
    if a3 > 0:
        sparkle(c, 540, 1130, 30 * a3, a3, 0)
    r = np.random.default_rng(3)
    for i in range(70):                                     # gold dust hanging in the air
        x, y, v, s, ph = r.uniform(0, W), r.uniform(0, H), r.uniform(6, 30), r.uniform(1, 3.4), r.uniform(0, 6.28)
        yy = (y - t * v) % H
        c.drawCircle(x + 14 * math.sin(t * .7 + ph), yy, s, P((255, 214, 120), (.22 + .22 * math.sin(t * 2 + ph)) * prog(t, T_BREAK, .5)))


def burn(t, base, dark):
    """The paper burns open from the word; a glowing gold rim eats outward."""
    tau = t - T_BREAK; k = prog(tau, 0, .62); h, w = H // 2, W // 2
    if 'bn' not in _C:
        r = np.random.default_rng(21); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((xx - 270) * 1.0) ** 2 + ((yy - (WORD_Y - 80) / 2) * .82) ** 2)
        _C['bn'] = d + (noise(h, w, 60, r) - .5) * 190 + (noise(h, w, 16, r) - .5) * 46 + (noise(h, w, 5, r) - .5) * 14
    d = _C['bn']; rad = -60 + 1120 * (1 - (1 - k) ** 1.7)
    m = np.clip((rad - d) / 5, 0, 1)
    rim = np.exp(-((d - rad - 2) / 7) ** 2); halo = np.exp(-np.clip(d - rad, 0, None) / 46) * (d > rad); ch = np.exp(-np.clip(d - rad, 0, None) / 24) * (d > rad - 4)
    up = lambda q: cv2.resize(q.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    fade = 1 - prog(tau, .5, .15)
    o = base.astype(np.float32) * (1 - .82 * up(ch)) ; o = o * (1 - up(m)) + dark.astype(np.float32) * up(m)
    o += up(rim) * np.array((255, 206, 100), np.float32) * 1.05 * fade + up(halo) * np.array((190, 112, 24), np.float32) * .42 * fade
    return np.clip(o, 0, 255).astype(np.uint8)


def draw_shards(c, t):
    tau = t - T_BREAK; T = T_BACK - T_BREAK
    if tau < 0: return
    out = 1 - math.exp(-5.2 * min(tau, .62)) ; hang = .10 * clamp((tau - .3) / .4)
    back = prog(tau, .62, T - .62); e = (out + hang) * (1 - back ** 2.6)
    if tau >= T:
        return
    glow = skia.Path(); items = []
    for s in shards():
        x = s['c'][0] + s['d'][0] * s['v'] * e; y = s['c'][1] + s['d'][1] * s['v'] * 1.15 * e + 150 * e * math.sin(math.pi * prog(tau, 0, T)) * .6
        sc = 1 + s['z'] * e * .62; rot = s['w'] * e; fl = math.cos(s['f'] * e + (0 if e < .02 else 0)); fl = fl if abs(fl) > .14 else .14
        m = skia.Matrix(); m.setScale(sc * fl, sc); m.postRotate(rot); m.postTranslate(x, y)
        q = skia.Path(); s['p'].transform(m, q); items.append((s['z'], q, abs(fl), s, e)); glow.addPath(q)
    c.drawPath(glow, P(NEON, .50, MaskFilter=blur(34), BlendMode=skia.BlendMode.kPlus)); c.drawPath(glow, P((255, 200, 90), .5, MaskFilter=blur(9), BlendMode=skia.BlendMode.kPlus))
    for z, q, fl, s, e in sorted(items, key=lambda v: v[0]):
        col = mix((150, 96, 18), (255, 232, 150), fl ** 1.5); b = q.getBounds()
        big = z > 1.5 and e > .35
        g = skia.GradientShader.MakeLinear([skia.Point(b.left(), b.top()), skia.Point(b.right(), b.bottom())], [C(mix(col, (255, 255, 240), .55)).toColor(), C(col).toColor(), C(mix(col, (110, 64, 8), .5)).toColor()], [0, .45, 1])
        pt = skia.Paint(Shader=g, AntiAlias=True)
        if big: pt.setMaskFilter(blur(3.2 * (z - 1)))
        c.drawPath(q, pt)
        if not big: c.drawPath(q, stroke(HI, .8, 1.5))


def draw_sparks(c, t):
    tau = t - T_BREAK
    if tau <= 0 or tau > 1.8: return
    for x0, y0, vx, vy, life, s, u in sparks():
        if tau > life: continue
        k = (1 - math.exp(-3.2 * tau)) / 3.2; k0 = (1 - math.exp(-3.2 * max(0, tau - .035))) / 3.2
        x, y = x0 + vx * k, y0 + vy * k + 260 * tau * tau; xa, ya = x0 + vx * k0, y0 + vy * k0 + 260 * max(0, tau - .035) ** 2
        a = (1 - tau / life) ** .8
        if u > .955: sparkle(c, x, y, 16 + 26 * s / 4, a, tau * 2 + u * 9)
        else: c.drawLine(xa, ya, x, y, stroke(mix((255, 250, 220), (240, 170, 50), tau / life), a, s))


def frame_open(t):
    """0 .. ~4.6 s: hook, heat, Gold Break, same sentence in the dark world."""
    sf = skia.Surface(W, H); c = sf.getCanvas()
    if t < T_BREAK:
        z = 1 + .035 * eio(prog(t, 0, T_BREAK)); c.save(); c.translate(540, WORD_Y - 60); c.scale(z, z); c.translate(-540, -(WORD_Y - 60)); scene_hook(c, t); c.restore()
        return sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
    tau = t - T_BREAK
    sh = 26 * math.exp(-tau * 7) + (15 * math.exp(-(t - T_BACK) * 9) if t >= T_BACK else 0)
    dx, dy = sh * math.sin(t * 110), sh * math.sin(t * 91 + 2)
    d = skia.Surface(W, H); cd = d.getCanvas(); scene_him(cd, t); base = d.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
    if tau < .65:
        if 'pbase' not in _C:
            q = skia.Surface(W, H); cq = q.getCanvas(); z = 1.035; cq.translate(540, WORD_Y - 60); cq.scale(z, z); cq.translate(-540, -(WORD_Y - 60)); scene_hook(cq, T_HEAT - .01, True)
            _C['pbase'] = q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
        base = burn(t, _C['pbase'], base)
    c.clear(skia.ColorBLACK); c.save(); c.translate(540, 960); c.scale(1 + sh / 420, 1 + sh / 420); c.translate(-540 + dx, -960 + dy); c.drawImage(to_img(base), 0, 0)
    light(c, 540, WORD_Y - 80, 1150, .95 * math.exp(-tau * 9), (255, 236, 180))
    draw_shards(c, t); draw_sparks(c, t)
    if t >= T_BACK:
        tb = t - T_BACK; s = 1 + .10 * math.exp(-tb * 11); c.save(); c.translate(540, WORD_Y - 80); c.scale(s, s); c.translate(-540, -(WORD_Y - 80))
        neon(c, word(), 1, math.exp(-tb * 5), 1 + 1.1 * math.exp(-tb * 5) + .06 * math.sin(t * 9)); c.restore()
    c.restore()
    return sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]


# ---------------------------------------------------------------- stills of the rest of the pilot
def still_map():
    sf = skia.Surface(W, H); c = sf.getCanvas()
    m, im = get_map('m_main', 10.95, 42.25, 196, 540, 1190); c.drawImage(im, 0, 0)
    g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 820)], [C(CREAM, .97).toColor(), C(CREAM, .88).toColor(), C(CREAM, 0).toColor()], [0, .62, 1]); c.drawRect(skia.Rect(0, 0, W, 820), skia.Paint(Shader=g))
    cor = m.path(CORSICA)
    c.drawPath(cor, P(NEON, .85, BlendMode=skia.BlendMode.kMultiply)); c.drawPath(cor, stroke(INK, 1, 5))
    x0, y0 = m.xy(12.35, 41.78); x1, y1 = m.xy(9.62, 42.1)
    p = skia.Path(); p.moveTo(x0, y0); p.cubicTo(x0 - 150, y0 + 190, x1 + 190, y1 + 230, x1, y1)
    c.drawPath(p, P(NEON, .5, Style=skia.Paint.kStroke_Style, StrokeWidth=26, MaskFilter=blur(14)))
    c.drawPath(p, stroke(INK, 1, 13)); c.drawPath(p, stroke(NEON, 1, 7))
    xr, yr = m.xy(12.5, 41.9); c.drawCircle(xr, yr, 19, P(INK)); c.drawCircle(xr, yr, 9, P(CREAM))
    c.drawCircle(x1, y1, 46, P((255, 206, 90), .9, MaskFilter=blur(22))); sparkle(c, x1, y1, 62, 1, .2, (255, 250, 226))
    f = F(nr(700), 64)
    note(c, 'Rome', xr + 20, yr - 92, 2, f, 26, 96, 31); note(c, 'Corsica', m.xy(9.05, 43.35)[0] + 62, m.xy(9, 43.28)[1], -3, f, 26, 96, 32)
    fi = F(fell(True), 50); c.save(); c.translate(560, 1560); c.rotate(-8); line(c, 'Tyrrhenian Sea', fi, 0, 0, INK, .62); c.restore()
    fb = F(nr(760), 272); w = fb.measureText('AD 41')
    marker(c, 540 - w / 2 - 20, 540 + w / 2 + 20, 466, 138, 1, 9, NEON, .88); line(c, 'AD 41', fb, 540, 528)
    f2 = F(nr(540), 74); line(c, 'Exiled to an island.', f2, 540, 660)
    return sf


def still_seneca():
    sf = skia.Surface(W, H); c = sf.getCanvas()
    m, im = get_map('m_cor', 9.3, 42.0, 520, 430, 1180); c.drawImage(im, 0, 0)
    c.drawPath(m.path(CORSICA), P(NEON, .42, BlendMode=skia.BlendMode.kMultiply))
    c.drawRect(skia.Rect(0, 0, W, H), P(CREAM, .42))
    c.save(); c.translate(660, 1130); c.drawCircle(8, 14, 430, P((40, 26, 10), .30, MaskFilter=blur(22))); c.drawCircle(0, 0, 430, P((226, 178, 52))); c.drawCircle(0, 0, 404, stroke(INK, .35, 2.5)); c.restore()
    b, s, w, h, _ = seneca(); hh = 1210; ww = hh * w / h; x, y = 250, 690
    put(c, s, x + 18, y + 26, ww, hh); put(c, b, x, y, ww, hh)
    f = F(nr(600, 40), 78)
    for i, (z, xx, yy, ro) in enumerate((('wealth', 270, 372, -3), ('high office', 676, 412, 2.5), ('influence', 330, 552, 2))):
        note(c, z, xx, yy, ro, f, 36, 128, 40 + i, 1, 1)
    f3 = F(nr(760), 116); note(c, 'Seneca', 300, 1560, -3, f3, 44, 168, 50)
    c.save(); c.translate(318, 1672); c.rotate(-3); fs = F(nr(600, 12), 33); wl = 470
    c.drawRect(skia.Rect(-wl / 2, -32, wl / 2, 22), P(INK)); line(c, 'STOIC PHILOSOPHER', fs, 0, 8, (240, 204, 110), 1, 3.2); c.restore()
    return sf


def still_quote():
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.drawImage(void(), 0, 0)
    lum = seneca()[4]; h, w = lum.shape
    crop = lum[int(h * .05):int(h * .62), int(w * .10):int(w * .86)]
    g = (np.array((20, 12, 4)) + (np.array((236, 182, 80)) - np.array((20, 12, 4))) * crop[..., None] ** 1.25)
    yy, xx = np.mgrid[0:crop.shape[0], 0:crop.shape[1]]; v = np.clip(1.15 - 2.1 * np.sqrt((xx / crop.shape[1] - .52) ** 2 + (yy / crop.shape[0] - .5) ** 2), 0, 1)
    hh = 1300; ww = hh * crop.shape[1] / crop.shape[0]; put(c, to_img(np.dstack([g, v * 255])), 540 - ww / 2, 330, ww, hh, .30)
    s1, s2 = 'He kept ', 'two.'; f0 = F(nr(560), 118); f1 = F(nr(760), 190); w1 = f0.measureText(s1); w2 = f1.measureText(s2); x = 540 - (w1 + w2) / 2
    left(c, s1, f0, x, 520, LIGHT); neon(c, text_path(s2, f1, x + w1 + w2 / 2, 520), 1, .15, 1)
    fq = F(fell(), 92); ls = ('“…two most', 'excellent things', 'will accompany us…”')
    for i, s in enumerate(ls): line(c, s, fq, 540, 800 + i * 112, (250, 244, 232))
    sparkle(c, 540, 1128, 30, 1); fs = F(nr(600, 12), 34); line(c, 'SENECA, TO HELVIA 8', fs, 540, 1222, (226, 186, 92), 1, 6); line(c, 'tr. Aubrey Stewart', F(fell(True), 40), 540, 1276, (190, 168, 128))
    r = np.random.default_rng(9)
    for i in range(80): c.drawCircle(r.uniform(0, W), r.uniform(0, H), r.uniform(1, 3.4), P((255, 214, 120), r.uniform(.1, .5)))
    return sf


def still_loop():
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.drawImage(paper(1), 0, 0)
    m, im = get_map('m_ghost', 10.5, 42.0, 150, 540, 1000); put(c, im, 0, 0, W, H, .20, skia.BlendMode.kMultiply)
    f = F(nr(540), 132); line(c, 'Count what’s', f, 540, 560)
    fb = F(nr(760), WORD_S); w = fb.measureText('left.'); marker(c, 540 - w / 2 - 24, 540 + w / 2 + 24, WORD_Y - 58, 138, 1, 7, NEON, .88); line(c, 'left.', fb, 540, WORD_Y)
    r = np.random.default_rng(15); tx = text_path('3', F(nr(760), 560), 540, 1420); bb = tx.getBounds()
    n = 0
    while n < 1500:                                         # gold dust gathering into the next "3"
        x, y = r.uniform(bb.left(), bb.right()), r.uniform(bb.top(), bb.bottom())
        if not tx.contains(x, y): continue
        n += 1; u = r.random() ** 2.6; an = r.uniform(0, 6.28); q = u * 330
        xx, yy = x + math.cos(an) * q, y + math.sin(an) * q * .8; s = r.uniform(1.6, 5.2) * (1 - .35 * u)
        c.drawCircle(xx, yy, s, P(mix((176, 116, 14), (236, 186, 50), r.random()), .92 - .5 * u))
    for i in range(7): a = r.uniform(0, 6.28); sparkle(c, 540 + math.cos(a) * r.uniform(170, 330), 1230 + math.sin(a) * r.uniform(150, 260), r.uniform(16, 34), 1, 0, (214, 152, 30), False)
    return sf


def arr(sf): return sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]


# ================================================================ motion library for the Shorts (17/12/2026)
def spring(tau, w=15., z=.62):
    if tau <= 0: return 0.
    wd = w * math.sqrt(1 - z * z)
    return 1 - math.exp(-z * w * tau) * (math.cos(wd * tau) + z * w / wd * math.sin(wd * tau))


def surf(): return skia.Surface(W, H)
def snap(sf): return sf.makeImageSnapshot()


def scene_img(fn, *a):
    sf = surf(); c = sf.getCanvas(); fn(c, *a); return snap(sf)


def rise(c, s, f, cx, y, t, t0, rgb=INK, out=None, dy=46, d=.28):
    """One line that rises out of a soft fade."""
    k = eo(prog(t, t0, d)); a = k * (1 - prog(t, out, .2) if out is not None else 1)
    if a > 0: line(c, s, f, cx, y + (1 - k) * dy, rgb, a)


def words(c, s, f, cx, y, t, t0, per=.07, rgb=LIGHT, gold=(), d=.26, a=1.):
    """A line that comes in word by word; words in `gold` light up as neon."""
    ws = s.split(' '); sp = f.measureText(' '); wd = [f.measureText(w) for w in ws]; x = cx - (sum(wd) + sp * (len(ws) - 1)) / 2
    for i, (w, l) in enumerate(zip(ws, wd)):
        k = eo(prog(t, t0 + i * per, d))
        if k > 0:
            if w in gold:
                hot = math.exp(-max(0, t - t0 - i * per - .1) * 4); c.save(); c.translate(0, (1 - k) * 30); neon(c, text_path(w, f, x + l / 2, y), k * a, hot * .7, .7 + hot * .6); c.restore()
            else: c.drawString(w, x, y + (1 - k) * 30, f, P(rgb, k * a))
        x += l + sp


def drop_note(c, s, cx, cy, rot, f, t, t0, strike_at=None, **k):
    """A slip of paper thrown on the table (falls from above the lens, lands with a small bounce)."""
    u = prog(t, t0, .2)
    if u <= 0: return
    sc = 1 + .9 * (1 - eo(u)) - .05 * math.sin(math.pi * prog(t, t0 + .2, .16)); a = clamp(u * 2.4)
    c.save(); c.translate(cx, cy); c.scale(sc, sc); c.rotate((1 - eo(u)) * 14); c.translate(-cx, -cy)
    ks = eio(prog(t, strike_at, .2)) if strike_at is not None else 0
    note(c, s, cx, cy, rot, f, k_strike=ks, a=a, dy=6 * math.sin(math.pi * prog(t, (strike_at or 99) + .08, .22)), **k); c.restore()


def dust(c, t, n=70, seed=3, a=1., rgb=(255, 214, 120)):
    r = np.random.default_rng(seed)
    for i in range(n):
        x, y, v, s, ph = r.uniform(0, W), r.uniform(0, H), r.uniform(6, 34), r.uniform(1, 3.6), r.uniform(0, 6.28)
        c.drawCircle(x + 14 * math.sin(t * .7 + ph), (y - t * v) % H, s, P(rgb, (.24 + .22 * math.sin(t * 2 + ph)) * a))


def embers(c, t, t0, n=160, seed=8, y0=1500, dur=2.6):
    """Glowing scraps that rise from a fire that started at t0."""
    r = np.random.default_rng(seed); tau = t - t0
    if tau < 0: return
    for i in range(n):
        b, x, v, s, ph, l = r.uniform(0, 1.1), r.uniform(60, W - 60), r.uniform(260, 900), r.uniform(1.6, 6.5), r.uniform(0, 6.28), r.uniform(.9, dur)
        q = tau - b
        if q < 0 or q > l: continue
        y = y0 + r.uniform(-500, 300) - v * q; xx = x + 46 * math.sin(q * 3 + ph) + 20 * math.sin(q * 7 + ph); a = math.sin(math.pi * min(1, q / l)) ** .6
        col = mix((255, 240, 190), (226, 120, 24), q / l)
        c.drawCircle(xx, y, s * 2.6, P((240, 150, 40), .22 * a)); c.drawCircle(xx, y, s, P(col, a))


def _field(cx, cy, seed, ay=.82, amp=1.):
    k = ('field', int(cx), int(cy), seed)
    if k not in _C:
        h, w = H // 2, W // 2; r = np.random.default_rng(seed); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        _C[k] = np.sqrt((xx - cx / 2) ** 2 + ((yy - cy / 2) * ay) ** 2) + ((noise(h, w, 60, r) - .5) * 190 + (noise(h, w, 16, r) - .5) * 46 + (noise(h, w, 5, r) - .5) * 14) * amp
    return _C[k]


def up2(q): return cv2.resize(q.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]


def burn_mix(a, b, k, cx, cy, seed=21, fade=1.):
    """a burns open from (cx, cy) and shows b; gold rim, charred edge. k 0..1."""
    d = _field(cx, cy, seed); rad = -60 + 1260 * (1 - (1 - k) ** 1.7)
    m = np.clip((rad - d) / 5, 0, 1); rim = np.exp(-((d - rad - 2) / 7) ** 2); o_ = np.clip(d - rad, 0, None); out = d > rad
    o = a.astype(np.float32) * (1 - .82 * up2(np.exp(-o_ / 24) * (d > rad - 4))); mm = up2(m); o = o * (1 - mm) + b.astype(np.float32) * mm
    o += up2(rim) * np.array((255, 206, 100), np.float32) * 1.05 * fade + up2(np.exp(-o_ / 46) * out) * np.array((190, 112, 24), np.float32) * .42 * fade
    return np.clip(o, 0, 255).astype(np.uint8)


def ink_mix(a, b, k, cx, cy, seed=33):
    """Black ink spreads from a point and becomes the dark world."""
    d = _field(cx, cy, seed, 1., 1.25); rad = -80 + 1300 * k ** 1.5
    m = up2(np.clip((rad - d) / 4, 0, 1)); w = up2(np.clip(1 - np.abs(d - rad - 9) / 11, 0, 1)) * .35
    b2 = np.array(INK, np.float32) * .55; kk = clamp((k - .45) / .5)
    o = a.astype(np.float32) * (1 - w) + b2 * w; tgt = b2 * (1 - kk) + b.astype(np.float32) * kk
    return np.clip(o * (1 - m) + tgt * m, 0, 255).astype(np.uint8)


def sheet_drop(a, b, k, rot=5., seed=1):
    """Scene b is a sheet thrown on the table over a: falls from the top, lands with a small overshoot."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); c.drawRect(skia.Rect(0, 0, W, H), P((10, 6, 2), .35 * clamp(k * 1.5)))
    e = eo(k); y = -(H + 320) * (1 - e); s = 1.07 - .07 * e + .02 * math.sin(math.pi * k)
    c.translate(540, 960 + y); c.rotate(rot * (1 - e)); c.scale(s, s); c.translate(-540, -960)
    c.drawRect(skia.Rect(-10, 10, W + 10, H + 60), P((20, 12, 4), .6, MaskFilter=blur(38))); c.drawImage(to_img(b), 0, 0)
    c.drawRect(skia.Rect(1, 1, W - 1, H - 1), stroke((255, 252, 244), .8 * (1 - e), 5))
    return arr(sf)


def flip_up(a, b, k):
    """Scene a is the top page of a pad: it lifts from the bottom edge and turns over the top towards the lens."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); an = eio(k) * 1.62
    c.drawRect(skia.Rect(0, 0, W, H), P((20, 12, 4), .5 * (1 - k)))
    hh = H * math.cos(an); w2 = W * (1 + .55 * math.sin(min(an, 1.57)))
    if hh > 4:
        src = [skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)]; dst = [skia.Point(0, 0), skia.Point(W, 0), skia.Point(540 + w2 / 2, hh), skia.Point(540 - w2 / 2, hh)]
        m = skia.Matrix(); m.setPolyToPoly(src, dst); c.save(); c.concat(m); c.drawImage(to_img(a), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint()); c.drawRect(skia.Rect(0, 0, W, H), P((20, 12, 4), .55 * math.sin(min(an, 1.57)) ** 2)); c.restore()
        g = skia.GradientShader.MakeLinear([skia.Point(0, hh), skia.Point(0, hh + 130)], [C((20, 12, 4), .55).toColor(), C((20, 12, 4), 0).toColor()]); c.drawRect(skia.Rect(0, hh, W, hh + 130), skia.Paint(Shader=g))
    return arr(sf)


def tear_open(a, b, k, y0=1000, seed=5):
    """Scene a is ripped across the middle; the two halves leave up and down, white torn fibres on the edges."""
    r = np.random.default_rng(seed); n = 60; xs = np.linspace(-40, W + 40, n); walk = np.cumsum(r.normal(0, 13, n)); walk -= np.linspace(walk[0], walk[-1], n); ys = y0 + walk + 26 * np.sin(xs / 170)
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); rip = prog(k, 0, .32); go = eio(prog(k, .22, .78)); c.drawRect(skia.Rect(0, 0, W, H), P((20, 12, 4), .5 * (1 - go)))
    for sgn in (-1, 1):
        p = skia.Path(); off = 9 * sgn * rip
        p.moveTo(xs[0], ys[0])
        for x, y in zip(xs, ys): p.lineTo(float(x), float(y))
        p.lineTo(W + 60, -80 if sgn < 0 else H + 80); p.lineTo(-60, -80 if sgn < 0 else H + 80); p.close()
        c.save(); c.translate(0, off + sgn * go * (H * .62)); c.rotate(sgn * go * 4.5)
        c.save(); c.translate(0, -sgn * 10); c.drawPath(p, P((252, 248, 238), 1)); c.restore()
        c.drawPath(p, P((20, 12, 4), .5 * rip, MaskFilter=blur(18)))
        fib = skia.Path(); q = r.normal(0, 4, n); fib.moveTo(xs[0], ys[0])
        for x, y, z in zip(xs, ys, q): fib.lineTo(float(x), float(y - sgn * (9 + z)))
        for x, y in zip(xs[::-1], ys[::-1]): fib.lineTo(float(x), float(y + sgn * 8))
        fib.close()
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(a), 0, 0); c.restore(); c.drawPath(fib, P((252, 248, 238), rip))
        c.restore()
    return arr(sf)


def bloom(a, b, k, cx, cy):
    """Light opens from a point of gold and leaves the paper behind."""
    h, w = H // 2, W // 2; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); d = np.sqrt((xx - cx / 2) ** 2 + (yy - cy / 2) ** 2); rad = 1250 * eio(k)
    m = np.clip((rad - d) / 130, 0, 1); gl = np.exp(-((d - rad) / 120) ** 2) * math.sin(math.pi * min(1, k * 1.05))
    return np.clip(a.astype(np.float32) * (1 - up2(m)) + b.astype(np.float32) * up2(m) + up2(gl) * np.array((255, 214, 130), np.float32) * .95, 0, 255).astype(np.uint8)


def zoom_into(a, b, k, cx, cy, z=5.):
    """Camera dives into a point of a; b comes up from slightly behind it."""
    sf = surf(); c = sf.getCanvas(); s = math.exp(math.log(z) * ei(k)); n = 5
    for i in range(n):
        q = s * (1 + .05 * k * i); c.save(); c.translate(lerp(cx, 540, ei(k)), lerp(cy, 960, ei(k))); c.scale(q, q); c.translate(-cx, -cy); c.drawImage(to_img(a), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=1. / (i + 1))); c.restore()
    if k > .62:
        q = clamp((k - .62) / .38); s2 = 1 + .28 * (1 - eo(q)); c.save(); c.translate(540, 960); c.scale(s2, s2); c.translate(-540, -960); c.drawImage(to_img(b), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=q)); c.restore()
    return arr(sf)


def shake(a, t, hits):
    """Camera shake after each hit: [(time, pixels)]."""
    s = sum(p * math.exp(-(t - h) * 9) for h, p in hits if t >= h)
    if s < .6: return a
    z = 1 + s / 420; M = np.float32([[z, 0, 540 - 540 * z + s * math.sin(t * 110)], [0, z, 960 - 960 * z + s * math.sin(t * 91 + 2)]])
    return cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def cut(path, raw=None, crop=None, gamma=1., lo=1., hi=99.5, hatch=0., contrast=1., close=0, border=27):
    """A museum photo as a printed cut-out: black-and-white with local contrast, an optional engraver's line screen, a
    white paper edge and a soft shadow. Returns (body, shadow, w, h, luminance)."""
    k = ('cut', path, hatch)
    if k in _C: return _C[k]
    from PIL import Image
    im = np.asarray(Image.open(path).convert('RGBA')).astype(np.float32); al = im[..., 3] > 110
    if close: al = cv2.morphologyEx(al.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (close, close))) > 0
    ys, xs = np.nonzero(al); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max(); im, al = im[y0:y1 + 1, x0:x1 + 1], al[y0:y1 + 1, x0:x1 + 1]
    g = (im[..., :3] @ np.array((.3, .59, .11), np.float32)).astype(np.float32)
    g8 = cv2.createCLAHE(contrast * 3, (6, 6)).apply(np.clip(g, 0, 255).astype(np.uint8)).astype(np.float32); a, b = np.percentile(g8[al], (lo, hi)); v = np.clip((g8 - a) / (b - a), 0, 1) ** gamma
    if hatch:
        h, w = v.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); s = cv2.GaussianBlur(v, (0, 0), 9); ph = (yy * .92 + xx * .38) * 2 * math.pi / 7.2 + s * 22
        ln = .5 + .5 * np.sin(ph); th = np.clip(1.12 - v * 1.25, 0, 1); ink = np.clip((th - ln) * 4 + .5, 0, 1); v = v * (1 - hatch) + (1 - ink) * hatch * (.35 + .65 * v) + hatch * .12
        v = np.clip(v, 0, 1)
    rgb = np.array(INK) + (np.array((250, 244, 228)) - np.array(INK)) * v[..., None]; pad = 60
    af = np.pad(cv2.GaussianBlur(al.astype(np.float32), (0, 0), 1.2), pad); rgb = np.pad(rgb, ((pad, pad), (pad, pad), (0, 0)), constant_values=250)
    e = cv2.GaussianBlur(cv2.dilate((af > .5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (border, border))).astype(np.float32), (0, 0), 1.6)
    out = rgb * af[..., None] + np.array((252, 248, 238)) * (1 - af[..., None])
    sh = cv2.GaussianBlur(e, (0, 0), 20); _C[k] = (to_img(np.dstack([out, e * 255])), to_img(np.dstack([np.zeros_like(out) + np.array((30, 18, 6)), sh * 150])), e.shape[1], e.shape[0], v)
    return _C[k]


def put_cut(c, K, x, y, hh, rot=0., sh=1.):
    b, s, w, h = K[:4]; ww = hh * w / h; c.save(); c.translate(x, y); c.rotate(rot); put(c, s, -ww / 2 + 18, -hh / 2 + 26, ww, hh, sh); put(c, b, -ww / 2, -hh / 2, ww, hh); c.restore()


def disc(c, x, y, r):
    c.drawCircle(x + 8, y + 14, r, P((40, 26, 10), .30, MaskFilter=blur(22))); c.drawCircle(x, y, r, P((226, 178, 52))); c.drawCircle(x, y, r - 26, stroke(INK, .35, 2.5))


def run(module, frame, dur, out, wav=None):
    """python3 module.py i n  -> renders part i of n."""
    import subprocess, sys
    i, n = int(sys.argv[1]), int(sys.argv[2]); N = round(dur * 30); a, b = N * i // n, N * (i + 1) // n
    p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p {out}.part{i}.mp4'.split(), stdin=subprocess.PIPE)
    for k in range(a, b): p.stdin.write(np.ascontiguousarray(frame(k / 30)).tobytes())
    p.stdin.close(); p.wait()
