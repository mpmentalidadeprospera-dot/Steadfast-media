"""Short 8: 'Rome took days off for December. Seneca: eat hard bread.' (the Saturnalia and Seneca's Letter 18, tr. Gummere).
Bridge Short for the long f10_december, out on Christmas Day. Object: a round loaf in eight wedges drawn in ink after the
carbonized bread of Pompeii (no public-domain/CC0 photo of the loaf exists in our sources), with Seneca (Vorsterman after
Rubens, 1638, CC0). New transitions: wedge_break (the frame breaks along the loaf's eight cuts), wax_drip (the page melts
down like a gift candle), cloth_sweep (a sheet of coarse cloth wipes across), crumble (the page falls apart in crumbs) and
steam (bread steam rises and clears onto the paper). Font effects: the date is stamped; a bite is taken out of the gold word; the last question
crumbles away. Pattern: one more wedge torn off the loaf on every beat. Key: F-sharp minor."""
import vox as V
from vox import *

DUR = 18.75
TB, TC, TD, TE, TF = 3.25, 5.1, 9.15, 12.3, 15.6         # calendar, gifts, Seneca, dark quote, loop
LX, LY, LR, EY = 540, 1060, 370, .84                      # the loaf (ellipse in perspective)
GRV = [22.5 + 45 * i for i in range(8)]                    # its eight cuts
TORN = [(.12, 0), (.85, 4), (1.55, 2), (2.25, 6)]         # one more wedge torn off on every beat (the pattern): (time, wedge)
TH = TD + 1.2                                              # the bite out of the gold word


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


def fit(tf, size, s, maxw=930):
    f = F(tf, size)
    while f.measureText(s) > maxw: size -= 2; f = F(tf, size)
    return f


def dirv(a): r = math.radians(a); return math.cos(r), math.sin(r) * EY


# ---------------------------------------------------------------- the loaf, drawn once in ink and cached
def loaf_arr():
    if 'loaf' in V._C: return V._C['loaf']
    S = 1000; cx, cy = 500, 450; sf = skia.Surface(S, S); c = sf.getCanvas(); c.clear(skia.Color(0, 0, 0, 0)); r = LR; ry = r * EY; R_ = np.random.default_rng(18)
    c.drawOval(skia.Rect(cx - r + 10, cy - ry + 70, cx + r + 40, cy + ry + 90), P((30, 18, 6), .45, MaskFilter=blur(30)))
    c.drawOval(skia.Rect(cx - r, cy - ry + 46, cx + r, cy + ry + 46), P((22, 16, 10)))                       # the side of the loaf
    c.save(); sp = skia.Path(); sp.addOval(skia.Rect(cx - r, cy - ry + 46, cx + r, cy + ry + 46)); c.clipPath(sp, skia.ClipOp.kIntersect, True)
    for i in range(40): x = cx - r + 2 * r * i / 40; c.drawLine(x, cy, x + 8, cy + ry + 60, stroke((70, 52, 30), .25, 2))
    c.restore()
    top = skia.Rect(cx - r, cy - ry, cx + r, cy + ry); g = skia.GradientShader.MakeRadial(skia.Point(cx - 70, cy - 80), r * 1.15, [C((104, 76, 42)).toColor(), C((62, 44, 26)).toColor(), C((30, 22, 13)).toColor()], [0, .55, 1])
    c.drawOval(top, skia.Paint(Shader=g, AntiAlias=True)); c.save(); p = skia.Path(); p.addOval(top); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for i in range(1500):                                     # engraved crumb texture
        x, y = R_.uniform(cx - r, cx + r), R_.uniform(cy - ry, cy + ry); an = R_.uniform(0, 6.28); l = R_.uniform(4, 13)
        c.drawLine(x, y, x + l * math.cos(an), y + l * math.sin(an) * .8, stroke((240, 226, 196) if R_.random() < .6 else INK, R_.uniform(.06, .2), R_.uniform(1.2, 2.4)))
    for i in range(60):                                       # hatching on the shadow side
        u = i / 60; x0 = cx - r + 2 * r * u; c.drawLine(x0, cy + ry, x0 + 260, cy - ry * .2, stroke(INK, .18 * u, 2))
    c.restore()
    for a in GRV:                                             # the eight cuts
        dx, dy = dirv(a); x0, y0, x1, y1 = cx + dx * r * .26, cy + dy * r * .26, cx + dx * r * .98, cy + dy * r * .98
        c.drawLine(x0, y0, x1, y1, stroke((14, 10, 6), 1, 17)); c.drawLine(x0 - 3, y0 - 4, x1 - 3, y1 - 4, stroke((236, 214, 170), .32, 3))
    b = skia.Rect(cx - r * .24, cy - r * .24 * EY, cx + r * .24, cy + r * .24 * EY); c.drawOval(b, P((88, 64, 36))); c.drawOval(b, stroke((14, 10, 6), 1, 9)); c.drawOval(b.makeInset(14, 12), stroke((236, 214, 170), .25, 3))
    arc = skia.Path(); arc.addArc(top.makeInset(8, 8), 200, 110); c.drawPath(arc, stroke((240, 226, 196), .35, 6))
    a = sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType); V._C['loaf'] = a; return a


def loaf_img():
    if 'loafi' not in V._C: a = loaf_arr(); V._C['loafi'] = skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return V._C['loafi']


def loaf(c, x, y, s=1., rot=0., a=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.drawImage(loaf_img(), -500, -450, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=a)); c.restore()


def crumbs(c, t, t0, pts, n=22, seed=0, gold=.3):
    tau = t - t0
    if tau <= 0 or tau > 1.1: return
    r = np.random.default_rng(seed)
    for i in range(n):
        x0, y0 = pts[r.integers(1, len(pts))]; an = r.uniform(-math.pi, 0); v = r.uniform(250, 900); s = r.uniform(4, 11); g = r.random() < gold; sp = r.uniform(-9, 9)
        x, y = x0 + math.cos(an) * v * tau * .7, y0 + math.sin(an) * v * tau + 1500 * tau * tau; a = clamp(1.6 - tau * 1.5)
        c.save(); c.translate(x, y); c.rotate(sp * tau * 60); c.drawRect(skia.Rect(-s, -s * .7, s, s * .7), P((246, 196, 80) if g else (40, 28, 16), a)); c.restore()


# ---------------------------------------------------------------- the hook
def hook_text(c, a=1.):
    f = fit(nr(560), 100, 'Rome took days off'); line(c, 'Rome took days off', f, 540, 250, INK, a); line(c, 'for December.', f, 540, 362, INK, a)
    s1, s2 = 'Seneca: eat ', 'hard bread.'; z = 108
    while F(nr(560), z).measureText(s1) + F(nr(800), z).measureText(s2) > 930: z -= 2
    fb = F(nr(800), z); f1 = F(nr(560), z); w1, w2 = f1.measureText(s1), fb.measureText(s2); x = 540 - (w1 + w2) / 2
    marker(c, x + w1 - 14, x + w1 + w2 + 12, 466, 98, 1., 27, NEON, .85 * a); left(c, s1, f1, x, 504, INK, a); left(c, s2, fb, x + w1, 504, INK, a)


def scene_hook(c, t, st=None, text=True):
    """st=0 is the exact frame-0 state (loaf whole, no camera move)."""
    c.drawImage(paper(3), 0, 0); live = st is None
    if live: push(c, t, 0, TB, .03, LY)
    pz = 1 + sum((.07 if q < .5 else .04) * math.exp(-(t - q) * 9) for q, _ in TORN if live and t > q)          # the loaf jumps on every tear
    tr = 3 * math.sin(t * 60) * prog(t, 2.8, .4) if live else 0; gone = {i: q for q, i in TORN if live and t > q}
    if not gone: loaf(c, LX + tr, LY, pz)
    else:
        R_ = np.random.default_rng(7)
        for i in range(8):
            a0 = GRV[i]; p = skia.Path(); p.moveTo(LX, LY)
            for q in np.linspace(a0, a0 + 45, 6): dx, dy = dirv(q); p.lineTo(LX + dx * 700, LY + dy * 700)
            p.close(); c.save()
            if i in gone:
                u = t - gone[i]; mx, my = dirv(a0 + 22.5); n = math.hypot(mx, my); mx, my = mx / n, my / n; al = 1 - prog(u, .35, .25)
                if al <= 0: c.restore(); continue
                c.translate(mx * 1300 * eo(prog(u, 0, .6)), my * 500 * eo(prog(u, 0, .6)) - 700 * u + 1900 * u * u); cxw, cyw = LX + mx * 200, LY + my * 170; c.translate(cxw, cyw); c.rotate(R_.uniform(-1, 1) * 260 * u); c.translate(-cxw, -cyw)
            c.clipPath(p, skia.ClipOp.kIntersect, True); loaf(c, LX + tr, LY, pz); c.restore()
        for i, q in gone.items():
            pts = [(LX + dirv(GRV[i] + d)[0] * LR * u, LY + dirv(GRV[i] + d)[1] * LR * u) for d in (0, 45) for u in np.linspace(.1, 1, 6)]; crumbs(c, t, q, pts, 24, 60 + i * 7, .15)
    if text: hook_text(c)


def wedge_break(a, b, k, cx=LX, cy=LY):
    """The frame breaks along the loaf's eight cuts and the wedges fly out."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); ia = to_img(a); e = eio(k); R_ = np.random.default_rng(5)
    for i in range(8):
        a0, a1 = GRV[i], GRV[(i + 1) % 8] + (360 if i == 7 else 0); mid = (a0 + a1) / 2; mx, my = dirv(mid); n = math.hypot(mx, my); mx, my = mx / n, my / n
        p = skia.Path(); p.moveTo(cx, cy)
        for q in np.linspace(a0, a1, 6): dx, dy = dirv(q); p.lineTo(cx + dx * 3200, cy + dy * 3200)
        p.close(); d = 1500 * e ** 1.6 * R_.uniform(.8, 1.2); rot = R_.uniform(-24, 24) * e
        c.save(); c.translate(mx * d, my * d + 500 * e * e); c.translate(cx, cy); c.rotate(rot); c.translate(-cx, -cy)
        c.save(); c.translate(10, 22); c.drawPath(p, P((20, 12, 4), .45 * clamp(e * 4), MaskFilter=blur(20))); c.restore()
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(ia, 0, 0); c.restore(); c.drawPath(p, stroke((255, 200, 90), .8 * (1 - e), 4)); c.restore()
    light(c, cx, cy, 700, .6 * math.sin(math.pi * k)); return arr(sf)


# ---------------------------------------------------------------- 17 December: the stamped date
def scene_date(c, t):
    c.drawImage(paper(12), 0, 0); push(c, t, TB, TC - TB, .04, 1080); ts = TB + .3; q = prog(t, ts, .12); x0, x1, y0, y1 = 270, 810, 700, 1480
    k = spring(t - TB - .05, 14, .7)
    c.save(); c.translate(0, (1 - k) * 900); c.drawRect(skia.Rect(x0 + 16, y0 + 30, x1 + 16, y1 + 30), P((40, 26, 10), .35, MaskFilter=blur(24))); c.drawRect(skia.Rect(x0, y0, x1, y1), P((252, 248, 238)))
    c.drawRect(skia.Rect(x0, y0, x1, y0 + 120), P(INK)); [c.drawCircle(x, y0 + 60, 22, P(CREAM)) for x in (420, 660)]; c.drawRect(skia.Rect(x0, y0, x1, y1), stroke(INK, .8, 4))
    if q > 0:
        s = 1 + .7 * (1 - eo(q)); c.save(); c.translate(540, 1110); c.scale(s, s); c.translate(-540, -1110); line(c, '17', F(nr(800), 380), 540, 1250, INK, clamp(q * 2)); c.restore()
        r = np.random.default_rng(9)
        for i in range(30):                                   # ink spattered by the stamp
            an, d = r.uniform(0, 6.28), r.uniform(150, 330); c.drawCircle(540 + math.cos(an) * d, 1120 + math.sin(an) * d * .9, r.uniform(2, 8) * clamp((t - ts - .1) * 8), P(INK, .75))
        line(c, 'DECEMBER', F(nr(650, 12), 52), 540, 1336, INK, clamp(q * 2), 9)
        fs = F(nr(760, 30), 66); w = fs.measureText('SATURNALIA') + 9 * 9; marker(c, 540 - w / 2 - 12, 540 + w / 2 + 12, 1408, 70, eio(prog(t, ts + .3, .25)), 29, NEON, .85)
        line(c, 'SATURNALIA', fs, 540, 1430, INK, eo(prog(t, ts + .2, .2)), 9)
    c.restore()


def wax_drip(a, b, k):
    """The page melts down like a gift candle: drips run first, the rest follows; the next page is behind it."""
    if 'drip' not in V._C:
        r = np.random.default_rng(14); x = np.arange(W, dtype=np.float32); d = .55 + .25 * np.interp(x, np.linspace(0, W, 9), r.random(9))
        for _ in range(16): cc, w, dp = r.uniform(0, W), r.uniform(9, 30), r.uniform(.2, .45); d -= dp * np.exp(-((x - cc) / w) ** 2)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); V._C['drip'] = (np.clip(d, 0, .9), yy, xx)
    d, yy, xx = V._C['drip']; u = np.clip((k - .6 * d) / (1 - .6 * d), 0, 1); o = (H + 80) * u ** 1.7
    my = (yy - o[None, :]).astype(np.float32); A2 = cv2.remap(a, xx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0).astype(np.float32)
    m = (my >= 0)[..., None].astype(np.float32); rim = np.clip(1 - my / 16, 0, 1) * (my >= 0); sh = np.clip(1 - (o[None, :] - yy) / 40, 0, 1) * (my < 0) * (o[None, :] > 2)
    B2 = b.astype(np.float32) * (1 - .45 * sh[..., None]); out = A2 * m + B2 * (1 - m); out = out * (1 - rim[..., None] * .6) + rim[..., None] * np.array((246, 210, 120), np.float32) * .6
    return np.clip(out, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- gifts and caps
def candle(c, x, y, h, lit, t):
    w = 34; c.drawRect(skia.Rect(x - w / 2 + 8, y - h + 14, x + w / 2 + 8, y + 10), P((40, 26, 10), .3, MaskFilter=blur(10)))
    c.drawRect(skia.Rect(x - w / 2, y - h, x + w / 2, y), P((250, 242, 222))); c.drawRect(skia.Rect(x + 4, y - h, x + w / 2, y), P(INK, .12))
    for i in range(8): yy = y - h + 18 + i * (h - 30) / 8; c.drawLine(x + 6, yy, x + w / 2 - 2, yy + 10, stroke(INK, .3, 1.6))
    c.drawRect(skia.Rect(x - w / 2, y - h, x + w / 2, y), stroke(INK, .9, 3.5)); c.drawLine(x, y - h, x + 2, y - h - 18, stroke(INK, 1, 3))
    if lit > 0:
        fl = 1 + .1 * math.sin(t * 19 + x) + .06 * math.sin(t * 31); fy = y - h - 16; light(c, x, fy - 30, 160, .3 * lit)
        for s, col, al in ((1.2, (255, 170, 50), .5), (1., (246, 196, 70), .95), (.55, (255, 248, 220), 1)):
            hh, ww = 64 * s * fl * lit, 15 * s * lit; p = skia.Path(); p.moveTo(x, fy); p.cubicTo(x - ww, fy - hh * .2, x - ww * .6, fy - hh * .6, x + 2 * math.sin(t * 7), fy - hh); p.cubicTo(x + ww * .6, fy - hh * .6, x + ww, fy - hh * .2, x, fy); c.drawPath(p, P(col, al, MaskFilter=blur(2 + 4 * (s > 1))))


def figurine(c, x, y, h, rot=0.):
    """A little clay figure, hatched in ink: head, draped body, base."""
    c.save(); c.translate(x, y); c.rotate(rot); s = h / 330; c.drawOval(skia.Rect(-80 * s, -14 * s, 96 * s, 22 * s), P((40, 26, 10), .3, MaskFilter=blur(10)))
    body = skia.Path(); body.moveTo(-36 * s, -250 * s); body.cubicTo(-70 * s, -150 * s, -86 * s, -60 * s, -70 * s, -24 * s); body.lineTo(70 * s, -24 * s); body.cubicTo(84 * s, -70 * s, 66 * s, -160 * s, 36 * s, -250 * s); body.close()
    fill = (226, 206, 170); c.drawPath(body, P(fill)); c.drawRect(skia.Rect(-80 * s, -26 * s, 80 * s, 0), P(fill)); c.drawCircle(0, -282 * s, 40 * s, P(fill))
    c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
    for i in range(9): c.drawLine((-40 + i * 12) * s, -230 * s, (-60 + i * 16) * s, -26 * s, stroke(INK, .45, 2.4))
    c.restore(); c.drawPath(body, stroke(INK, .95, 4)); c.drawRect(skia.Rect(-80 * s, -26 * s, 80 * s, 0), stroke(INK, .95, 4)); c.drawCircle(0, -282 * s, 40 * s, stroke(INK, .95, 4))
    c.drawLine(-12 * s, -290 * s, -4 * s, -290 * s, stroke(INK, .8, 3)); c.drawLine(8 * s, -290 * s, 16 * s, -290 * s, stroke(INK, .8, 3)); c.restore()


HEADS = [(130, 1640), (270, 1600), (410, 1650), (545, 1605), (680, 1652), (815, 1600), (955, 1645)]


def head(c, x, y):
    sh = skia.Path(); sh.moveTo(x - 78, y + 190); sh.cubicTo(x - 76, y + 90, x - 40, y + 66, x, y + 66); sh.cubicTo(x + 40, y + 66, x + 76, y + 90, x + 78, y + 190); sh.close()
    c.drawPath(sh, P(INK, .88)); c.drawCircle(x, y, 50, P(INK, .92)); c.drawCircle(x - 14, y - 16, 30, P((90, 70, 50), .25, MaskFilter=blur(10)))


def cap(c, x, y, rot=0., a=1.):
    """The pileus, the felt cap of a freed slave: a rounded cone."""
    c.save(); c.translate(x, y); c.rotate(rot); p = skia.Path(); p.moveTo(-58, 0); p.cubicTo(-58, -60, -34, -118, 0, -124); p.cubicTo(34, -118, 58, -60, 58, 0); p.close()
    c.drawPath(p, P((214, 196, 160), a)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for i in range(14): c.drawLine(-60 + i * 9, 0, -30 + i * 6, -124, stroke(INK, .35 * a, 2))
    c.restore(); c.drawPath(p, stroke(INK, a, 4)); c.drawOval(skia.Rect(-60, -10, 60, 10), P((200, 180, 140), a)); c.drawOval(skia.Rect(-60, -10, 60, 10), stroke(INK, a, 3.5)); c.restore()


def scene_gifts(c, t):
    c.drawImage(paper(14), 0, 0); push(c, t, TC, TD - TC, .035, 1100)
    f = F(nr(560), 92); rise(c, 'Gifts: candles,', f, 540, 270, t, TC + .2); rise(c, 'clay figurines.', f, 540, 376, t, TC + .3)
    for i, (x, h) in enumerate(((180, 380), (290, 330), (400, 420))):          # three wax candles land, then light on the beat
        k = spring(t - TC - .35 - i * .18, 13, .6)
        if k > 0: c.save(); c.translate(0, (1 - k) * -900); candle(c, x, 1040, h, eo(prog(t, TC + 1.0 + i * .22, .15)), t); c.restore()
    for i, (x, h, r) in enumerate(((690, 330, -3), (860, 290, 4))):
        k = spring(t - TC - .9 - i * .2, 13, .55)
        if k > 0: figurine(c, x, 1040 - (1 - k) * 900, h, r * (1 - k) * 4 + r)
    rise(c, 'Everyone in a', f, 540, 1200, t, TC + 1.85); rise(c, 'freedman’s cap.', F(nr(760), 96), 540, 1306, t, TC + 1.95)
    for i, (x, y) in enumerate(HEADS):                         # a crowd, and a cap drops on every head
        k = spring(t - TC - 2.05 - i * .04, 12, .7)
        if k > 0: c.save(); c.translate(0, (1 - k) * 420); head(c, x, y); c.restore()
        tc = TC + 2.35 + i * .16; q = spring(t - tc, 16, .5)
        if q > 0: cap(c, x, y - 30 - (1 - q) * 900, (1 - clamp(q)) * 30 + (i % 3 - 1) * 6)


def cloth_tex():
    if 'cloth' not in V._C:
        r = np.random.default_rng(6); w, h = 1700, H + 200; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        base = np.array(mix(CREAM, (120, 92, 52), .32), np.float32); weave = .5 + .5 * np.sin(xx * 2 * math.pi / 6) * np.sin(yy * 2 * math.pi / 6 + 1.3)
        fold = np.cos(xx / 150 + 1.3 * np.sin(yy / 400)) * .5 + .5; n = noise(h, w, 200, r)
        thr = noise(h, 1, 3, r)[:, :1] * np.ones((1, w), np.float32); v = 1 - .26 * weave - .34 * fold ** 2 - .12 * thr - .05 * n; img = base[None, None, :] * v[..., None]
        V._C['cloth'] = to_img(np.clip(img, 0, 255))
    return V._C['cloth']


def cloth_sweep(a, b, k):
    """A sheet of coarse cloth is dragged across the frame; behind it, the next scene."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); e = eio(k); xl = lerp(-160, W + 1750, e); xt = xl - 1650
    edge = lambda x0: [(x0 + .3 * (y - 960) + 40 * math.sin(y / 170 + k * 6), y) for y in range(-100, H + 101, 40)]
    L, T = edge(xl), edge(xt)
    pb = skia.Path(); pb.moveTo(-3000, -100); [pb.lineTo(*q) for q in T]; pb.lineTo(-3000, H + 100); pb.close()
    c.save(); c.clipPath(pb, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); c.restore()
    pc = skia.Path(); pc.moveTo(*T[0]); [pc.lineTo(*q) for q in T[1:]]; [pc.lineTo(*q) for q in L[::-1]]; pc.close()
    sh = skia.Path(); sh.moveTo(*L[0]); [sh.lineTo(*q) for q in L[1:]]; c.drawPath(sh, P((20, 12, 4), .5, Style=skia.Paint.kStroke_Style, StrokeWidth=60, MaskFilter=blur(26)))
    c.save(); c.clipPath(pc, skia.ClipOp.kIntersect, True); c.drawImage(cloth_tex(), xt - 300, -100); c.restore(); c.drawPath(sh, stroke(INK, .6, 3))
    return arr(sf)


# ---------------------------------------------------------------- Seneca's order, and the gold word that cracks
def senK(): return cut(A / 'seneca_cut_raw.webp', hatch=.25, contrast=.9, gamma=1.)


def bitten_word(c, s, f, cx, y, t, tb):
    """A gold word with a bite taken out of it, like a crust that fights back."""
    p = text_path(s, f, cx, y); b = p.getBounds(); hot = math.exp(-max(0, t - tb) * 4) if t > tb else 0; q = eo(prog(t, tb, .09))
    if q > 0:
        bx, by, r = b.left() + b.width() * .5, b.top() + b.height() * .3, b.height() * .24 * q; bite = skia.Path()
        for i in range(37): an = i / 36 * 2 * math.pi; rr = r * (1 + .1 * math.sin(an * 9)); (bite.moveTo if i == 0 else bite.lineTo)(bx + rr * math.cos(an), by + rr * math.sin(an))
        bite.close(); z = skia.Op(p, bite, skia.PathOp.kDifference_PathOp); p = z if z is not None else p
    s_ = 1 + .12 * math.sin(math.pi * prog(t, tb, .18)); c.save(); c.translate(cx, b.centerY()); c.scale(s_, s_); c.translate(-cx, -b.centerY()); molten(c, p, .45 + .5 * hot); c.restore()
    if q > 0: crumbs(c, t, tb, [(bx + r * math.cos(a), by + r * math.sin(a)) for a in np.linspace(3.4, 6, 8)], 14, 88, .6)


def wedge(c, x, y, s, rot):
    """One wedge of the broken loaf."""
    c.save(); c.translate(x, y); c.rotate(rot); p = skia.Path(); p.moveTo(0, 0); p.lineTo(-120 * s, -250 * s); p.quadTo(0, -300 * s, 120 * s, -250 * s); p.close()
    c.drawPath(p, P((30, 18, 6), .4, MaskFilter=blur(14))); c.drawPath(p, P((70, 50, 28))); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); r = np.random.default_rng(2)
    for i in range(200): xx, yy = r.uniform(-120, 120) * s, r.uniform(-300, 0) * s; c.drawCircle(xx, yy, r.uniform(1.5, 4) * s, P((232, 214, 176) if r.random() < .5 else INK, r.uniform(.15, .45)))
    c.restore(); c.drawPath(p, stroke((14, 10, 6), 1, 6)); c.restore()


def scene_seneca(c, t):
    c.drawImage(paper(16), 0, 0); push(c, t, TD, TE - TD, .035, 1100)
    k = spring(t - TD - .15, 10, .7); put_cut(c, senK(), 540, 1330 + (1 - k) * 700, 1040, 1.5 * math.sin(t * .9))
    drop_note(c, 'SENECA', 540, 760, -3, F(nr(700, 12), 56), t, TD + .3, seed=41, h=96)
    f = F(nr(600), 116); fb = F(nr(800), 132); ws = [('Eat', f), ('hard', fb), ('bread.', f)]; sp = f.measureText(' '); tot = sum(q.measureText(w) for w, q in ws) + 2 * sp; x = 540 - tot / 2
    for i, (w, q) in enumerate(ws):
        a = eo(prog(t, TD + .45 + i * .07, .26)); l = q.measureText(w)
        if a > 0:
            if w == 'hard': bitten_word(c, w, q, x + l / 2, 340 + (1 - a) * 30, t, TH)
            else: left(c, w, q, x, 340 + (1 - a) * 30, INK, a)
        x += l + sp
    words(c, 'Wear rough clothes.', F(nr(560), 100), 540, 480, t, TD + .66, .07, INK)
    q = spring(t - TD - 1.7, 13, .6)
    if q > 0: wedge(c, 860, 1700 - (1 - q) * 1200, 1.1, 18 + (1 - q) * 40)


def crumble(a, b, k, n=40):
    """The page breaks into crumbs that fall away, from the middle out; the dark is behind."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); ia = to_img(a); r = np.random.default_rng(12); so = skia.SamplingOptions()
    for y in range(0, H, n):
        for x in range(0, W, n):
            d = .5 * math.hypot((x - 540) / 540, (y - 900) / 960) / 1.4 + r.uniform(0, .25); u = clamp((k - d) / .45); sp = r.uniform(-1, 1); vx = r.uniform(-60, 60)
            if u >= 1: continue
            if u <= 0: c.drawImageRect(ia, skia.Rect(x, y, x + n, y + n), skia.Rect(x, y, x + n, y + n), so, skia.Paint()); continue
            c.save(); c.translate(x + n / 2 + vx * u, y + n / 2 + 1700 * u * u); c.rotate(sp * 140 * u); s = 1 - .4 * u
            c.drawImageRect(ia, skia.Rect(x, y, x + n, y + n), skia.Rect(-n / 2 * s, -n / 2 * s, n / 2 * s, n / 2 * s), so, skia.Paint(Alphaf=1 - u * u)); c.restore()
    return arr(sf)


# ---------------------------------------------------------------- the dark: the question Seneca asked himself
def goldloaf():
    if 'gloaf' not in V._C:
        q = loaf_arr().astype(np.float32); g = q[..., :3] @ np.array((.3, .59, .11), np.float32); v = np.clip(g / 120, 0, 1)
        rgb = np.array((20, 12, 4)) + (np.array((250, 196, 90)) - np.array((20, 12, 4))) * v[..., None] ** 1.2; V._C['gloaf'] = to_img(np.dstack([rgb, q[..., 3]]))
    return V._C['gloaf']


def scene_dark(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 60, 31); s = 1.5 * (1 + .04 * prog(t, TE, 4))
    c.save(); c.translate(540, 1280); c.scale(s, s); c.drawImage(goldloaf(), -500, -450, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=.16 * prog(t, TE + .1, .7))); c.restore()
    f = F(fell(), 116); cl = (250, 244, 232); words(c, '“Is this the', f, 540, 600, t, TE + .2, .07, cl); words(c, 'condition that I', fit(fell(), 116, 'condition that I'), 540, 745, t, TE + .4, .07, cl)
    ta = TE + .75; q = prog(t, ta, .16)
    if q > 0:
        hot = math.exp(-(t - ta) * 3.2); sc = 1 + 1.1 * (1 - eo(q)); c.save(); c.translate(540, 900); c.scale(sc, sc); c.translate(-540, -900)
        light(c, 540, 900, 800, .5 * hot); neon(c, text_path('feared?”', F(fell(), 196), 540, 960), clamp(q * 2), hot, 1 + hot); c.restore()
    tc = ta + .55; sparkle(c, 540, 1060, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'SENECA, LETTER 18', F(nr(600, 12), 33), 540, 1140, (226, 186, 92), a, 5); line(c, 'tr. Richard M. Gummere', F(fell(True), 40), 540, 1194, (190, 168, 128), a)


def steam(a, b, k):
    """Steam off fresh bread rises from the bottom and clears onto the paper."""
    if 'steam' not in V._C:
        r = np.random.default_rng(23); h, w = H // 2, W // 2; V._C['steam'] = (noise(h * 2, w, 150, r) + .35 * noise(h * 2, w, 55, r), np.linspace(0, 1, h, dtype=np.float32)[:, None])
    n2, yy = V._C['steam']; h = H // 2; off = int(k * h * .8); n = n2[h - off:2 * h - off] if off else n2[h:]
    v = k * 2.3 - 1.25 * (1 - yy) - .45 * n; m = np.clip(v / .3, 0, 1); band = np.exp(-((v - .12) / .22) ** 2) * .75
    o = a.astype(np.float32) * (1 - up2(m)) + b.astype(np.float32) * up2(m) + up2(band) * np.array((252, 244, 226), np.float32) * .85 * (1 - .5 * k)
    return np.clip(o, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- the loop: the loaf is whole again, the question crumbles into the hook
def scene_loop(c, t):
    scene_hook(c, 0., 0, text=False); tq = DUR - .5; f = F(nr(800), 124); f2 = F(nr(560), 124)
    w = f.measureText('you'); s1, s2 = 'Is this what ', 'you feared?'; a = eo(prog(t, TF + .35, .25))
    if t < tq + .4:
        x0 = 540 - f2.measureText('Is this what') / 2; marker(c, 540 - f.measureText(s2) / 2 - 14, 540 - f.measureText(s2) / 2 + w + 12, 404, 104, eio(prog(t, TF + .8, .25)) * (1 - prog(t, tq, .12)), 33, NEON, .85)
        r = np.random.default_rng(3)
        for s, ff, y in (('Is this what', f2, 300), ('you feared?', f, 442)):
            x = 540 - ff.measureText(s) / 2
            for ch in s:
                l = ff.measureText(ch); u = prog(t, tq + r.uniform(0, .16), .26); c.save(); c.translate(x + l / 2 + r.uniform(-40, 40) * u, y + 900 * u * u + (1 - a) * 30); c.rotate(r.uniform(-70, 70) * u)
                c.drawString(ch, -l / 2, 0, ff, P(INK, a * (1 - u))); c.restore(); x += l
    if t > tq: hook_text(c, eio(prog(t, tq + .05, .38)))


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .5: a = wedge_break(im(scene_hook, TB - .01), im(scene_date, t), (t - TB) / .5)
    elif t < TC: a = im(scene_date, t)
    elif t < TC + .5: a = wax_drip(im(scene_date, TC), im(scene_gifts, t), (t - TC) / .5)
    elif t < TD: a = im(scene_gifts, t)
    elif t < TD + .45: a = cloth_sweep(im(scene_gifts, TD), im(scene_seneca, t), (t - TD) / .45)
    elif t < TE: a = im(scene_seneca, t)
    elif t < TE + .5: a = crumble(im(scene_seneca, TE), im(scene_dark, t), (t - TE) / .5)
    elif t < TF: a = im(scene_dark, t)
    elif t < TF + .5: a = steam(im(scene_dark, t), im(scene_loop, t), (t - TF) / .5)
    else: a = im(scene_loop, t)
    return shake(a, t, [*[(q, 10 if i == 0 else 6) for i, (q, _) in enumerate(TORN)], (TB + .05, 12), (TB + .42, 10), *[(TC + 1.0 + i * .22, 2) for i in range(3)], (TC + 1.1, 4), (TC + 1.3, 4),
                        (TD + .3, 5), (TH, 14), (TD + 1.95, 5), (TE + .1, 8), (TE + .75, 18), (TF + .3, 8)])


Fsm, Dmaj, Bm, Csmaj = (46.25, 92.5, 110., 138.59, 185.), (73.42, 110., 146.83, 185., 220.), (61.74, 92.5, 123.47, 146.83, 185.), (69.3, 103.83, 138.59, 174.61, 207.65)
BED = [(0, TB, Fsm, .9), (TB, TC, Dmaj, 1.), (TC, TD, Bm, 1.), (TD, TE, Fsm, 1.), (TE + .75, TF, Dmaj, 1.05), (TF, DUR, Csmaj, .95)]
PULSE = [(0, TB, 4, .7), (TB, TC, 2, .7), (TC, TD, 6, .7), (TD, TE, 4, .75), (TE + .75, TF, 2, .4), (TF, DUR, 4, .6)]
CUES = [(0., 'hit_soft', 1.1), (0., 'boom', .6), (0., 'bell', .2, 1.25),
        *[(q + d, s, g, p) for i, (q, _) in enumerate(TORN) for d, s, g, p in ((0., 'punch', .8 if i == 0 else .55, .55 + .04 * i), (.01, 'crackle', .4, .6), (.03, 'dive', .25, 1.4), (.02, 'paper', .25, .6))],
        (2.75, 'riser2', .3), (TB - .02, 'punch', .9, .45), (TB, 'crackle', .45, .6), (TB, 'boom', .8), (TB + .05, 'whoosh', .4, .8),
        (TB + .42, 'hit_soft', 1.1, .8), (TB + .42, 'punch', .7, .8), (TB + .44, 'tap', .5), (TB + .6, 'marker', .3), (TB + 1.0, 'bell', .3, 1.0),
        (TC, 'whoosh_low', .3, .6), *[(TC + .05 + j * .08, 'drop', .3, .6 + .08 * j) for j in range(5)],
        *[(TC + .38 + i * .18, 'paper_land', .35, .9 + .1 * i) for i in range(3)], *[(TC + 1.0 + i * .22, 'shimmer', .12, 1.3 + .15 * i) for i in range(3)], (TC + .95, 'drop', .4, .5), (TC + 1.15, 'drop', .4, .45), (TC + 1.0, 'tap', .3, .7),
        (TC + 2.05, 'whoosh_low', .2, .7), *[(TC + 2.4 + i * .16, 'paper_land', .25, 1.2 + .06 * i) for i in range(7)],
        (TD - .02, 'whoosh', .5, .7), (TD + .05, 'paper', .45, .5), (TD + .3, 'paper_land', .45), (TD + .6, 'tap', .3),
        (TH - .01, 'punch', .9, .8), (TH, 'boom', .7), (TH + .01, 'tap', .5, .6), (TH + .02, 'crackle', .35, .6), (TH + .05, 'shimmer', .12), (TD + 1.95, 'drop', .45, .5), (TD + 1.97, 'tap', .35, .6),
        (TE, 'crackle', .5, .6), (TE + .02, 'sub', .8), (TE + .05, 'whoosh_low', .3, .7),
        (TE + .74, 'boom', 1.2), (TE + .75, 'hit_big', 1.2, .85), (TE + .76, 'bell', .45, .8), (TE + .85, 'shimmer', .16), (TE + 1.35, 'tap', .35),
        (TF - .02, 'whoosh_low', .45, .55), (TF + .05, 'sub', .5), (TF + .2, 'shimmer', .2, 1.1), (TF + .35, 'punch', .6), (TF + .8, 'marker', .3),
        (DUR - .5, 'crackle', .3, .6), (DUR - .45, 'whoosh', .25, .9), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s08_hard_bread', frame, DUR, 's08_hard_bread')
