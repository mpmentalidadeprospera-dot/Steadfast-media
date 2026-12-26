"""Short 12: '“The major portion of death has already passed.”' (Seneca, Letter 1.2). Bridge Short for the long f11_audit.
Object: a belly-amphora, 550-540 BC (Art Institute of Chicago 52198, CC0), cut out by threshold. New transitions: sand_fall
(a curtain of falling sand grains clears the old scene column by column), shard_wipe (the frame breaks like pottery and the
pieces drop away), dune (a dark dune of sand grows from the floor and covers the frame) and drain (the dark scene swirls
down a drain in the paper). Font effect: the hook's last words fall letter by letter like grains of sand and pile up; in the
dark scene the gold word 'behind' is filled bottom-up by a pour of gold sand. Pattern: three hairline cracks on the amphora,
one per beat, leaking sand. Key: E-flat minor, lifting to E-flat major on the gold word."""
import vox as V
from vox import *

DUR = 18.8
TB, TC, TD, TE = 3.4, 7.4, 11.0, 16.2                     # hook, Seneca + amphora, 'dying daily', dark quote, loop
TA = TD + 2.7                                             # the gold word lands
AX, AY, AH = 650, 920, 700                                # the tipped amphora on the hook
GY = 1650                                                 # the floor
SAND, SAND2 = (244, 208, 120), (198, 146, 48)


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


def fit(tf, size, s, maxw=930):
    f = F(tf, size)
    while f.measureText(s) > maxw: size -= 2; f = F(tf, size)
    return f


def ambK(): return cut(A / 's12_amphora_cut_raw.webp', hatch=.5, contrast=1.05, gamma=.9)


# ---------------------------------------------------------------- sand
def heap(c, cx, gy, h, hw=None, a=1., seed=1):
    """A mound of gold sand with engraver's hatching."""
    if h < 4: return
    hw = hw or h * 2.0; xs = np.linspace(-hw, hw, 40); r = np.random.default_rng(seed)
    ys = [gy - h * max(0., 1 - abs(x) / hw) ** 1.4 + r.normal(0, 1.3) for x in xs]
    p = skia.Path(); p.moveTo(cx - hw, gy + 2)
    for x, y in zip(xs, ys): p.lineTo(float(cx + x), float(y))
    p.lineTo(cx + hw, gy + 2); p.close()
    g = skia.GradientShader.MakeLinear([skia.Point(0, gy - h), skia.Point(0, gy)], [C(SAND, a).toColor(), C(SAND2, a).toColor()])
    c.drawPath(p, skia.Paint(Shader=g, AntiAlias=True)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for j in range(1, 10): yy = gy - h * j / 10; c.drawLine(cx - hw, yy, cx + hw, yy + 7, stroke(INK, .16 * a, 2.2))
    for i in range(int(h / 6)): c.drawCircle(cx + r.uniform(-hw, hw), gy - r.uniform(0, h), r.uniform(1.2, 2.6), P(INK, .3 * a))
    c.restore(); c.drawPath(p, stroke(INK, .92 * a, 4.5))


def stream(c, x0, y0, x1, y1, t, a=1., w=15., seed=0):
    """A thin fall of gold sand with moving grains."""
    if y1 <= y0 + 4: return
    c.drawLine(x0, y0, x1, y1, stroke((226, 160, 40), .85 * a, w)); c.drawLine(x0, y0, x1, y1, stroke(HI, .8 * a, w * .35))
    r = np.random.default_rng(seed)
    for i in range(34):
        u = (r.uniform(0, 1) + t * (1.6 + r.uniform(0, .8))) % 1; x = lerp(x0, x1, u) + r.normal(0, w * .9); y = lerp(y0, y1, u)
        c.drawCircle(x, y, r.uniform(1.8, 4.4), P(mix(SAND, (255, 238, 180), r.uniform(0, 1)), .9 * a))


def grains(c, x, y, t, t0, n=26, seed=5, spread=60, a=1.):
    """A short burst of sand thrown up where the stream lands."""
    q = t - t0; r = np.random.default_rng(seed)
    if q < 0 or q > .6: return
    for i in range(n):
        vx, vy = r.normal(0, spread * 2.2), -r.uniform(120, 380); c.drawCircle(x + vx * q, y + vy * q + 900 * q * q, 3.5 * (1 - q / .6) + .8, P(SAND, a * (1 - q / .6)))


# ---------------------------------------------------------------- the hook: a tipped amphora pours the time that has gone
def hook_text(c, t=None, a=1., dy=0.):
    f1 = fit(nr(780), 120, '“The major portion', 900); f2 = fit(nr(780), 120, 'of death has', 900); f3 = fit(nr(800), 132, 'already passed.”', 930)
    line(c, '“The major portion', f1, 540, 300 + dy, INK, a); line(c, 'of death has', f2, 540, 440 + dy, INK, a)
    s = 'already passed.”'; w = f3.measureText(s); x0 = 540 - w / 2; y = 590 + dy; fall = 0. if t is None else prog(t, 1.85, 1.0)
    marker(c, x0 - 10, x0 + w + 10, y - 44, 112, 1., 12, NEON, .86 * a * (1 - eo(clamp((fall - .1) * 1.6))))
    for i, ch in enumerate(s):
        xx = x0 + f3.measureText(s[:i]); q = clamp((t - 1.85 - i * .055) / .9) if t is not None else 0.
        if q <= 0: c.drawString(ch, xx, y, f3, P(INK, a)); continue
        yy = y + 1250 * q * q; al = a * (1 - clamp((q - .35) / .6))
        if al > 0: c.save(); c.translate(xx, yy); c.rotate(70 * q * (1 if i % 2 else -1)); c.drawString(ch, 0, 0, f3, P(INK, al)); c.restore()


def scene_hook(c, t, st=None, text=True):
    """st=0 draws the exact frame-0 state: the amphora almost upright, a little heap, no stream, no camera move."""
    c.drawImage(paper(4), 0, 0); live = st is None
    k = spring(t - .03, 17, .5) if live else 0.; ang = lerp(-72, -114, k)
    h = 36 + (300 * eo(prog(t, .18, 3.0)) if live else 0.); hx = 392
    if live: c.save(); push(c, t, 0, TB, .03, 1100)
    heap(c, hx, GY, h, seed=3)
    rr = math.radians(ang); mx, my = AX + .40 * AH * math.sin(rr) * 1.0, AY - .40 * AH * math.cos(rr)
    if live and k > .45: stream(c, mx, my + 6, hx + 4, GY - h + 8, t, 1., 15, 4); grains(c, hx, GY - h, t, .3, 26, 5, 70); grains(c, hx, GY - h, t, .62, 20, 6, 60); grains(c, hx, GY - h, t, 1.0, 18, 7, 60)
    put_cut(c, ambK(), AX, AY + (8 * math.sin(t * 3) * (1 - prog(t, .2, 1.5)) if live else 0), AH, ang)
    if live: c.restore()
    if text: hook_text(c, t if live else None)


# ---------------------------------------------------------------- transition 1: sand_fall
def sand_fall(a, b, k):
    if 'sf' not in V._C:
        r = np.random.default_rng(12); nc = W // 18 + 2; V._C['sf'] = (r.uniform(0, .38, nc), r.random((H, W)).astype(np.float32), np.repeat(np.arange(W) // 18, 1))
    dl, nz, col = V._C['sf']; yc = np.clip((k - dl) / .62, 0, 1) ** 1.25 * (H + 220) - 110; yf = yc[col][None, :]                 # front of each column
    yy = np.arange(H, dtype=np.float32)[:, None]; m = (yy < yf)[..., None]; o = np.where(m, b, a).astype(np.float32)
    d = yy - yf; band = ((d >= 0) & (d < 110)) & (nz < np.clip(1 - d / 110, 0, 1) ** 1.6 * .9)                          # grains falling in front of the cleared part
    o[band] = o[band] * .15 + np.array(SAND2, np.float32) * .85; o[(d >= 0) & (d < 14)] *= .6
    o[(d < 0) & (d > -26)] += np.array((60, 44, 12), np.float32) * (1 + d[(d < 0) & (d > -26)] / 26)[:, None] * .5
    return np.clip(o, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- transition 2: shard_wipe
def _tris():
    if 'tri' in V._C: return V._C['tri']
    r = np.random.default_rng(21); cx, cy = 6, 11; P_ = [[(i * W / cx + (r.uniform(-60, 60) if 0 < i < cx else 0), j * H / cy + (r.uniform(-70, 70) if 0 < j < cy else 0)) for i in range(cx + 1)] for j in range(cy + 1)]
    T = []
    for j in range(cy):
        for i in range(cx):
            q = (P_[j][i], P_[j][i + 1], P_[j + 1][i + 1], P_[j + 1][i]); T += [(q[0], q[1], q[2]), (q[0], q[2], q[3])] if r.random() < .5 else [(q[0], q[1], q[3]), (q[1], q[2], q[3])]
    V._C['tri'] = [(t, r.uniform(.8, 1.3), r.uniform(-1, 1)) for t in T]; return V._C['tri']


def shard_wipe(a, b, k, hx=540, hy=1000):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); ia = to_img(a); c.drawRect(skia.Rect(0, 0, W, H), P((10, 6, 2), .45 * (1 - eo(k))))
    for (p0, p1, p2), sp, rot in _tris():
        cx, cy = (p0[0] + p1[0] + p2[0]) / 3, (p0[1] + p1[1] + p2[1]) / 3; dl = math.hypot(cx - hx, cy - hy) / 1500 * .42; q = clamp((k - dl) / .5)
        if q >= 1: continue
        path = skia.Path(); path.moveTo(*p0); path.lineTo(*p1); path.lineTo(*p2); path.close()
        c.save(); c.translate(cx + 140 * rot * q, cy + 1500 * q * q * sp); c.rotate(60 * rot * q); c.translate(-cx, -cy); c.clipPath(path, skia.ClipOp.kIntersect, True)
        c.drawImage(ia, 0, 0); c.restore()
        c.save(); c.translate(cx + 140 * rot * q, cy + 1500 * q * q * sp); c.rotate(60 * rot * q); c.translate(-cx, -cy); c.drawPath(path, stroke((176, 124, 40), .9 * (1 - q), 4)); c.restore()
    return arr(sf)


# ---------------------------------------------------------------- transition 3: dune
def dune(a, b, k):
    if 'dn' not in V._C: V._C['dn'] = np.random.default_rng(31).normal(0, 1, W // 6 + 2).cumsum() * 3
    nz = V._C['dn']; xs = np.arange(0, W + 6, 6); apex = lerp(H + 160, -760, eio(k)); sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0)
    ys = [apex + 1.18 * abs(x - 540) + nz[i] - nz[len(nz) // 2] for i, x in enumerate(xs)]; p = skia.Path(); p.moveTo(-10, H + 20)
    for x, y in zip(xs, ys): p.lineTo(float(x), float(y))
    p.lineTo(W + 10, H + 20); p.close(); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); c.restore()
    q = skia.Path(); q.moveTo(float(xs[0]), float(ys[0]))
    for x, y in zip(xs[1:], ys[1:]): q.lineTo(float(x), float(y))
    c.drawPath(q, P(NEON, .8, Style=skia.Paint.kStroke_Style, StrokeWidth=26, MaskFilter=blur(12), BlendMode=skia.BlendMode.kPlus)); c.drawPath(q, stroke(HI, .9, 5))
    stream(c, 540, -20, 540, apex + 4, k * 4, 1., 12, 9)
    return arr(sf)


# ---------------------------------------------------------------- transition 4: drain
def drain(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); e = eio(k); R = 1500 * (1 - e) + 6; ang = 330 * e
    c.drawCircle(540, 960, R + 40, P(INK, .3 * (1 - k * .6), MaskFilter=blur(30)))
    c.save(); c.clipPath(skia.Path.Circle(540, 960, R), skia.ClipOp.kIntersect, True); c.translate(540, 960); c.rotate(ang); c.scale(R / 1500 + .25 * (1 - e), R / 1500 + .25 * (1 - e)); c.translate(-540, -960)
    c.drawImage(to_img(a), 0, 0); c.restore()
    for j in range(3):
        sp = skia.Path()
        for i in range(60):
            u = i / 59; rr = R * (.15 + .85 * u); an = math.radians(ang * 1.4 + j * 120 + u * 260)
            x, y = 540 + rr * math.cos(an), 960 + rr * math.sin(an); sp.moveTo(x, y) if i == 0 else sp.lineTo(x, y)
        c.drawPath(sp, stroke(HI, .35 * (1 - k), 5))
    c.drawCircle(540, 960, R, P(NEON, .8 * (1 - k), Style=skia.Paint.kStroke_Style, StrokeWidth=30, MaskFilter=blur(14), BlendMode=skia.BlendMode.kPlus)); c.drawCircle(540, 960, R, stroke(HI, .95 * (1 - k * .7), 6))
    return arr(sf)


# ---------------------------------------------------------------- Seneca: the amphora, three cracks
CRACKS = [[(-215, -120), (-170, -60), (-205, 0), (-150, 70), (-175, 150)], [(40, 250), (10, 300), (55, 345), (20, 395), (45, 450)], [(190, -20), (150, 40), (195, 95), (160, 160), (200, 220)]]


def scene_a(c, t):
    c.drawImage(paper(6), 0, 0); push(c, t, TB, TC - TB, .03, 1100); k = spring(t - TB - .1, 10, .7); ay = 1300 + (1 - k) * 800; s = AH / 1173.
    heap(c, 255, 1655, 150 * eo(prog(t, TB + 1.3, 2.6)), 330 * eo(prog(t, TB + 1.3, 2.6)) + 10, 1., 7)
    put_cut(c, ambK(), 560, ay, AH, 0.)
    c.save(); c.translate(560, ay); c.scale(s, s)
    for i, cr in enumerate(CRACKS):
        q = prog(t, TB + 1.15 + .85 * i, .3); n = int(len(cr) * q)
        if q <= 0: continue
        pts = cr[:max(2, n)]; p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*u) for u in pts[1:]]
        c.drawPath(p, P(NEON, .6, Style=skia.Paint.kStroke_Style, StrokeWidth=18, MaskFilter=blur(8), BlendMode=skia.BlendMode.kPlus)); c.drawPath(p, stroke(HI, .98, 5))
    c.restore()
    rise(c, 'Seneca, Letter 1:', F(nr(560), 92), 540, 290, t, TB + .25)
    fn = F(nr(600, 40), 72); drop_note(c, 'We look ahead to death.', 540, 470, -2.2, fit(nr(600, 40), 72, 'We look ahead to death.', 800), t, TB + 1.0, strike_at=TB + 1.95, seed=61, h=122)
    drop_note(c, 'Look behind you.', 570, 655, 2.8, F(nr(600, 40), 84), t, TB + 2.35, seed=63, h=126)
    line(c, 'BELLY-AMPHORA, 550–540 BC', F(nr(600, 12), 28), 560, 1712, INK, .75 * prog(t, TB + .9, .3), 4)


# ---------------------------------------------------------------- 'dying daily'
def scene_b(c, t):
    c.drawImage(paper(9), 0, 0); push(c, t, TC, TD - TC, .035, 1000)
    rise(c, 'Seneca has a name for it:', fit(nr(560), 76, 'Seneca has a name for it:'), 540, 400, t, TC + .35)
    fb = F(nr(800), 236); line(c, 'dying', fb, 540, 700, INK, eo(prog(t, TC + 1.0, .25))); w = fb.measureText('daily.'); x0 = 540 - w / 2; y = 960; q = eo(prog(t, TC + 1.5, .25))
    marker(c, x0 - 14, x0 + w + 14, y - 80, 150, eio(prog(t, TC + 1.85, .35)), 15, NEON, .86 * q)
    line(c, 'daily.', fb, 540, y, INK, q)
    if t > TC + 1.9:                                           # the word leaks: grains fall from each letter and pile up
        r = np.random.default_rng(3); s = 'daily.'
        for i, ch in enumerate(s):
            xm = x0 + fb.measureText(s[:i]) + fb.measureText(ch) / 2
            for g in range(5):
                ph = ((t - TC - 1.9) * .85 + g / 5 + i * .17) % 1; c.drawCircle(xm + 14 * math.sin(g * 5 + i * 2), y + 30 + 520 * ph * ph, 4.8 * (1 - ph * .5), P(INK if g % 2 else SAND2, .85 * (1 - ph) * clamp((t - TC - 1.9) * 3)))
    heap(c, 540, 1650, 230 * eo(prog(t, TC + 1.9, 1.7)), 520 * eo(prog(t, TC + 1.9, 1.7)) + 10, 1., 11)


# ---------------------------------------------------------------- the dark: the second half of the sentence and the word that is poured in
def goldamph():
    if 'gamph' not in V._C:
        from PIL import Image
        q = np.asarray(Image.open(A / 's12_amphora_cut_raw.webp').convert('RGBA')).astype(np.float32); g = q[..., :3] @ np.array((.3, .59, .11), np.float32); v = np.clip((g - np.percentile(g, 3)) / (np.percentile(g, 99) - np.percentile(g, 3)), 0, 1)
        rgb = np.array((20, 12, 4)) + (np.array((250, 196, 90)) - np.array((20, 12, 4))) * v[..., None] ** 1.3; V._C['gamph'] = (to_img(np.dstack([rgb, q[..., 3]])), q.shape[1] / q.shape[0])
    return V._C['gamph']


def scene_dark(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 60, 33)
    L, ar = goldamph(); hh = 1150 * (1 + .04 * prog(t, TD, 5)); ww = hh * ar; put(c, L, 540 - ww / 2, 1000 - hh / 2, ww, hh, .13 * prog(t, TD + .5, .8) + .1 * eio(prog(t, TA, .6)))
    f = fit(fell(), 100, '“Whatever years lie', 900); cl = (250, 244, 232)
    rise(c, '“Whatever years lie', f, 540, 520, t, TD + .55, cl)
    gw = fit(fell(), 250, 'behind', 900); path = text_path('behind', gw, 540, 900); u = prog(t, TA - .85, .85)
    if prog(t, TA, .16) <= 0 and u > 0:                                       # the word fills bottom-up as gold sand is poured in
        lvl = 900 - 205 * eo(u); stream(c, 540, -20, 540, lvl, t, 1., 16, 12); c.save(); c.clipRect(skia.Rect(0, lvl, W, 960)); neon(c, path, .75, 0., .7); c.restore()
        c.drawLine(300, lvl + 2, 780, lvl + 2, stroke(HI, .8, 3))
    q = prog(t, TA, .16)
    if q > 0:
        hot = math.exp(-(t - TA) * 3.2); s = 1 + .9 * (1 - eo(q)); c.save(); c.translate(540, 810); c.scale(s, s); c.translate(-540, -810)
        light(c, 540, 810, 800, .5 * hot); neon(c, path, clamp(q * 2), hot, 1 + hot); c.restore()
    rise(c, 'us are in death’s hands.”', fit(fell(), 96, 'us are in death’s hands.”', 920), 540, 1040, t, TA + .2, cl); tc = TA + .5; sparkle(c, 540, 1130, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'SENECA, LETTER 1', F(nr(600, 12), 33), 540, 1215, (226, 186, 92), a, 5); line(c, 'tr. Richard M. Gummere', F(fell(True), 40), 540, 1269, (190, 168, 128), a)
    sw = prog(t, TA + 1.1, .9)
    if 0 < sw < 1:
        c.save(); c.rotate(-18); g = skia.GradientShader.MakeLinear([skia.Point(-300 + 1700 * sw, 0), skia.Point(-60 + 1700 * sw, 0)], [C((255, 220, 140), 0).toColor(), C((255, 220, 140), .2).toColor(), C((255, 220, 140), 0).toColor()]); c.drawRect(skia.Rect(-600, -200, 2400, 2400), skia.Paint(Shader=g)); c.restore()


# ---------------------------------------------------------------- the loop: the question sits where the hook text was, then rolls back into it
def scene_loop(c, t):
    roll = eio(prog(t, DUR - .5, .42)); scene_hook(c, 0., 0, text=False)
    c.save(); c.clipRect(skia.Rect(0, 150, W, 700))
    if roll < 1:
        a = eo(prog(t, TE + .45, .25)); dy = -540 * roll; fb = fit(nr(800), 130, 'What are you doing', 900); s = 1 + .5 * (1 - eo(prog(t, TE + .45, .16)))
        c.save(); c.translate(540, 300 + dy); c.scale(s, s); c.translate(-540, -300 - dy); line(c, 'What are you doing', fb, 540, 330 + dy, INK, a); c.restore()
        f2 = fit(nr(800), 126, 'with what’s left?', 900); w = f2.measureText('with what’s left?'); marker(c, 540 - w / 2 - 18, 540 + w / 2 + 18, 505 + dy, 118, eio(prog(t, TE + 1.15, .3)), 23, NEON, .85)
        line(c, 'with what’s left?', f2, 540, 540 + dy + 30 * (1 - eo(prog(t, TE + .95, .25))), INK, eo(prog(t, TE + .95, .25)))
    if roll > 0: hook_text(c, None, 1., 540 * (1 - roll))
    c.restore()


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .6: a = sand_fall(im(scene_hook, TB - .01), im(scene_a, t), (t - TB) / .6)
    elif t < TC: a = im(scene_a, t)
    elif t < TC + .62: a = shard_wipe(im(scene_a, TC), im(scene_b, t), (t - TC) / .62)
    elif t < TD: a = im(scene_b, t)
    elif t < TD + .6: a = dune(im(scene_b, TD), im(scene_dark, t), (t - TD) / .6)
    elif t < TE: a = im(scene_dark, t)
    elif t < TE + .55: a = drain(im(scene_dark, t), im(scene_loop, t), (t - TE) / .55)
    else: a = im(scene_loop, t)
    return shake(a, t, [(.1, 11), (.3, 5), (TB + .55, 7), (TB + 1.15, 5), (TB + 2.0, 5), (TB + 2.85, 6), (TC + .3, 8), (TC + 1.5, 5), (TD + .55, 9), (TA, 18), (TE + .5, 7), (TE + .45, 5)])


def _mx(): import mixer as M; return M


def _sandpour():
    M = _mx(); SR = M.SR; n = int(2.4 * SR); base = M.filt(M.pitch(M.load('whoosh/fs-264777-swoosh.ogg'), .85)[:n], 2200, 11000); y = np.zeros((n, 2)); y[:len(base)] += base * .5
    for _ in range(90):
        x = M.pitch(M.load('tick/fs721514.ogg'), M.R.uniform(1.5, 2.6)); i = int(M.R.uniform(0, n - len(x))); y[i:i + len(x)] += x * M.R.uniform(.05, .5)
    return M.fade(y, .05, .3)


def _shard():
    M = _mx(); SR = M.SR; y = np.zeros((int(1.1 * SR), 2))
    for j in range(16):
        x = M.pitch(M.load('ding/kenney-interface-glass-002.ogg') if j % 3 == 0 else M.load('tick/fs528561.ogg'), M.R.uniform(1.1, 2.4)); i = int((j * .045 + M.R.uniform(0, .02)) * SR); y[i:i + len(x)] += M.filt(x, 500) * M.R.uniform(.15, .6) * (1 - j / 22)
    return M.mixn((M.filt(M.load('impact/kenney-impact-impactpunch-heavy-001.ogg'), 200, 4000), .9, 0), (y, 1., .02))


def _clay(): M = _mx(); return M.mixn((M.filt(M.pitch(M.load('impact/kenney-impact-impactsoft-heavy-000.ogg'), 1.4), 300, 3500), 1., 0), (M.pitch(M.load('ding/kenney-interface-glass-002.ogg'), 1.1), .3, 0))


def _dune(): M = _mx(); return M.mixn((M.filt(M.pitch(M.load('whoosh/fs-169867-swoosh.ogg'), .55), 80, 3000), .9, 0), (_sandpour()[:int(.8 * M.SR)], .35, .05))


BANK_EXTRA = {'sandpour': _sandpour, 'shard': _shard, 'clay': _clay, 'dune': _dune}
Ebm, Abm, Bb7, EbM = (77.78, 116.54, 155.56, 185.0, 233.08), (103.83, 155.56, 207.65, 246.94, 311.13), (58.27, 116.54, 174.61, 207.65, 293.66), (77.78, 116.54, 155.56, 196.0, 233.08)
BED = [(0, TB, Ebm, .9), (TB, TC, Abm, 1.), (TC, TD, Bb7, 1.), (TD + .9, TA, Ebm, 1.05), (TA, TE, EbM, 1.1), (TE, DUR, Bb7, .9)]
PULSE = [(0, TB, 4, .7), (TB, TC, 6, .7), (TC, TD, 4, .75), (TA, TE, 2, .4), (TE, DUR, 4, .6)]
CUES = [(0., 'hit_soft', 1.0), (0., 'boom', .5), (.05, 'clay', .6, .8), (.12, 'sandpour', .7), (.3, 'tap', .2), (.62, 'tap', .15), (1.0, 'tap', .12),
        *[(1.85 + i * .055, 'tick', .1, 1.4 + .08 * (i % 3)) for i in range(0, 16, 2)], (2.0, 'whoosh_low', .2, 1.3),
        (TB - .06, 'dune', .4, 1.5), (TB + .02, 'sandpour', .55), (TB + .6, 'hit_soft', .6),
        (TB + 1.0, 'paper_land', .55), (TB + 1.15, 'chisel', .45, .9), (TB + 1.95, 'ink', .4), (TB + 2.0, 'chisel', .45, 1.0), (TB + 2.35, 'paper_land', .55, 1.05), (TB + 2.85, 'chisel', .5, 1.1), (TB + 2.9, 'clay', .4, .9),
        (TC - .06, 'riser2', .2), (TC + .02, 'shard', .9), (TC + .5, 'hit_soft', .6),
        (TC + 1.0, 'tap', .35, .8), (TC + 1.5, 'paper_land', .5), (TC + 1.85, 'marker', .35), (TC + 2.0, 'sandpour', .35),
        (TD - .06, 'dune', .6), (TD + .5, 'sub', .9), (TD + .52, 'tap', .5, .6),
        (TA - .85, 'sandpour', .55), (TA - .01, 'boom', 1.2), (TA, 'hit_big', 1.2, .85), (TA + .01, 'bell', .45, .9), (TA + .1, 'shimmer', .16), (TA + .6, 'tap', .35), (TA + 1.2, 'shimmer', .12),
        (TE - .05, 'dive', .5, 1.1), (TE + .05, 'shimmer', .3, 1.2), (TE + .45, 'punch', .6), (TE + .5, 'hit_soft', .7), (TE + .95, 'tap', .4), (TE + 1.15, 'marker', .3),
        (DUR - .5, 'whoosh', .3, .9), (DUR - .4, 'click', .3, .5), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s12_already_passed', frame, DUR, 's12_already_passed')
