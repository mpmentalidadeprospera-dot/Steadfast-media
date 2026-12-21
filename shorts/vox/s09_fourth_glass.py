"""Short 9: '4th glass. 3 p.m. Everyone's watching.' (Seneca, Letter 18.4, written in the middle of the Saturnalia).
Second bridge Short for the long f10_december. Object: a terracotta wine cup (kantharos), 310-280 BC (Art Institute of
Chicago 183, CC0). New transitions: wine_rise (gold wine floods up and the next scene is under its surface), whip_tilt
(a drunk camera roll and whip pan), ripple (a drop falls and the dark opens in rings) and star_iris (the brand's star
opens back onto the paper). Font effect: the crowd's words sway like drunks; the one gold word stands still and steadies
them. Pattern: every eye at the table blinks on the beat. Key: B-flat major, festive, falling into B-flat minor for the quote."""
import vox as V
from vox import *

DUR = 18.5
TB, TC, TD, TE = 3.0, 7.0, 10.8, 15.6                      # Rome, Seneca, dark quote, loop
GX, GY, GS = 540, 1240, 1.05                               # the 4th glass (bowl bottom)
BLINK = [1.0, 1.7, 2.4]                                    # every eye blinks together on the beat (the pattern)
EYES = [(150, 640, -6), (930, 650, 8), (138, 1060, 3), (945, 1040, -5), (186, 1450, 7), (895, 1470, -8)]
CROWD = [(150, 900, -8), (930, 880, 9), (250, 1150, 6), (830, 1135, -7), (120, 1400, -5), (962, 1390, 6), (270, 1650, 8), (815, 1660, -9), (420, 1800, -4), (665, 1805, 5)]
TA = TD + 2.5                                             # the gold word lands


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


def fit(tf, size, s, maxw=930):
    f = F(tf, size)
    while f.measureText(s) > maxw: size -= 2; f = F(tf, size)
    return f


# ---------------------------------------------------------------- the glass and the eyes, drawn in ink
def bowl(s):
    p = skia.Path(); p.moveTo(-190 * s, -430 * s); p.cubicTo(-218 * s, -280 * s, -206 * s, -90 * s, -34 * s, -12 * s); p.quadTo(0, 0, 34 * s, -12 * s)
    p.cubicTo(206 * s, -90 * s, 218 * s, -280 * s, 190 * s, -430 * s); p.close(); return p


def wineglass(c, x, y, s, fill=0., rot=0., a=1., slosh=0., t=0.):
    """A modern wine glass in ink; `fill` 0..1 of gold wine that sloshes for a moment."""
    c.save(); c.translate(x, y); c.rotate(rot); b = bowl(s)
    c.drawOval(skia.Rect(-150 * s, 284 * s, 170 * s, 336 * s), P((40, 26, 10), .22 * a, MaskFilter=blur(14 * s + 2)))
    c.drawPath(b, P((255, 252, 244), .5 * a))
    if fill > 0:
        lv = -430 * s * fill * .86; w = slosh * 24 * s * math.sin(t * 11); c.save(); c.clipPath(b, skia.ClipOp.kIntersect, True)
        p = skia.Path(); p.moveTo(-260 * s, lv + w); p.quadTo(0, lv - w * .4, 260 * s, lv - w); p.lineTo(260 * s, 40 * s); p.lineTo(-260 * s, 40 * s); p.close()
        g = skia.GradientShader.MakeLinear([skia.Point(0, lv), skia.Point(0, 0)], [C((248, 206, 92), a).toColor(), C((218, 154, 36), a).toColor(), C((150, 92, 16), a).toColor()], [0, .5, 1])
        c.drawPath(p, skia.Paint(Shader=g, AntiAlias=True)); q = skia.Path(); q.moveTo(-260 * s, lv + w); q.quadTo(0, lv - w * .4, 260 * s, lv - w); c.drawPath(q, stroke((255, 240, 186), .9 * a, 5 * s)); c.restore()
    c.drawPath(b, stroke(INK, .95 * a, 6 * s)); c.drawOval(skia.Rect(-190 * s, -456 * s, 190 * s, -404 * s), stroke(INK, .95 * a, 5 * s))
    hl = skia.Path(); hl.moveTo(-150 * s, -372 * s); hl.cubicTo(-176 * s, -280 * s, -160 * s, -170 * s, -112 * s, -104 * s); c.drawPath(hl, stroke((255, 255, 250), .8 * a, 10 * s))
    for dx in (-7, 7): c.drawLine(dx * s, -6 * s, dx * s * .8, 296 * s, stroke(INK, .9 * a, 4 * s))
    c.drawOval(skia.Rect(-140 * s, 282 * s, 140 * s, 322 * s), P((255, 252, 244), .6 * a)); c.drawOval(skia.Rect(-140 * s, 282 * s, 140 * s, 322 * s), stroke(INK, .95 * a, 5 * s))
    c.restore()


def eye(c, x, y, rot, op, look, s=1.):
    """An engraved eye. op 0 = shut (a lid line with lashes down), 1 = open; look = (dx, dy) of the iris, -1..1."""
    c.save(); c.translate(x, y); c.rotate(rot); w = 84 * s; h = 46 * s * max(0., op)
    up = skia.Path(); up.moveTo(-w, 0); up.quadTo(0, -2 * h + 18 * s * (1 - min(1, op)), w, 0)
    if op > .04:
        p = skia.Path(); p.moveTo(-w, 0); p.quadTo(0, -2 * h, w, 0); p.quadTo(0, 1.6 * h, -w, 0); p.close()
        c.drawPath(p, P((253, 250, 240))); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); ix, iy = look[0] * w * .42, look[1] * h * .35
        c.drawCircle(ix, iy, 33 * s, P((150, 120, 80)));
        for i in range(18): an = i * math.pi / 9; c.drawLine(ix + 14 * s * math.cos(an), iy + 14 * s * math.sin(an), ix + 32 * s * math.cos(an), iy + 32 * s * math.sin(an), stroke(INK, .55, 2.2 * s))
        c.drawCircle(ix, iy, 33 * s, stroke(INK, 1, 4 * s)); c.drawCircle(ix, iy, 14 * s, P(INK)); c.drawCircle(ix + 9 * s, iy - 10 * s, 6 * s, P((255, 252, 240)))
        c.drawPath(p, P((40, 26, 10), .25, MaskFilter=blur(8)))
        c.restore(); lo = skia.Path(); lo.moveTo(-w, 0); lo.quadTo(0, 1.6 * h, w, 0); c.drawPath(lo, stroke(INK, .75, 3.5 * s))
    c.drawPath(up, stroke(INK, 1, 7 * s)); d = -1 if op > .35 else 1
    for i in range(6):                                        # lashes: up when open, down when shut
        u = -.75 + .3 * i; yy = (1 - u * u) * (-h + 9 * s * (1 - min(1, op))); c.drawLine(u * w, yy, u * w * 1.18, yy + d * 22 * s, stroke(INK, .9, 3.5 * s))
    c.restore()


def eyes(c, t, op, look):
    for x, y, r in EYES:
        if look is None: dx, dy = GX - x, GY - 330 - y; n = math.hypot(dx, dy); lk = (dx / n, dy / n)
        else: lk = look
        eye(c, x, y, r, op, lk, 1.38)


def hook_text(c, a=1., dy=0.):
    s1, s2 = '4th', ' glass. 3 p.m.'; fb = fit(nr(800), 128, s1 + s2); f = F(nr(560), fb.getSize()); w1, w2 = fb.measureText(s1), f.measureText(s2); x = 540 - (w1 + w2) / 2
    marker(c, x - 14, x + w1 + 12, 262 + dy, 104, 1., 17, NEON, .86 * a); left(c, s1, fb, x, 300 + dy, INK, a); left(c, s2, f, x + w1, 300 + dy, INK, a)
    line(c, 'Everyone’s watching.', fit(nr(560), 104, 'Everyone’s watching.'), 540, 440 + dy, INK, a)


def scene_hook(c, t, st=None, text=True, eyes_on=True):
    """st=0 draws the exact frame-0 state: eyes shut, glass empty, no camera move."""
    c.drawImage(paper(5), 0, 0); live = st is None
    if live: push(c, t, 0, TB, .035, 1000)
    for i, (x, r) in enumerate(((330, -7), (540, 3), (750, 8))): wineglass(c, x, 1765, .34, 0., r, .85)   # glasses 1 to 3, empty
    fl = .8 * eo(prog(t, .1, .42)) if live else 0.; sl = math.exp(-max(0, t - .3) * 3) if live and t > .2 else 0
    if live and .06 < t < .62:                                # the pour: a gold stream from above the frame
        k = prog(t, .06, .08); e = prog(t, .48, .14); y0 = -40 + (GY - 300) * e; y1 = lerp(-40, GY - 430 * GS * fl * .86 + 20, k)
        p = skia.Path(); p.moveTo(GX + 30, y0); p.cubicTo(GX + 36, lerp(y0, y1, .4), GX + 4, lerp(y0, y1, .7), GX + 8, y1)
        c.drawPath(p, P((255, 190, 70), .5, Style=skia.Paint.kStroke_Style, StrokeWidth=44, MaskFilter=blur(12))); c.drawPath(p, stroke((226, 160, 40), 1, 24)); c.drawPath(p, stroke((255, 236, 170), .9, 7))
    wineglass(c, GX, GY, GS, fl, 2 * sl * math.sin(t * 7), 1, sl, t)
    if live:
        for i in range(16):                                   # splash
            q = t - .16 - i * .012
            if 0 < q < .5: an = -math.pi / 2 + (i - 7.5) * .17; v = 520 + 140 * (i % 3); c.drawCircle(GX + math.cos(an) * v * q * .5, GY - 300 + math.sin(an) * v * q + 900 * q * q, 7 - 9 * q, P((246, 196, 70), 1 - q * 2))
        light(c, GX, GY - 260, 600, .35 * math.exp(-max(0, t - .14) * 5) * (t > .12))
    op = min(1.12, spring(t - .12, 26, .5)) if live else 0.
    for b in BLINK: op *= 1 - math.sin(math.pi * prog(t, b, .17)) if live else 1
    lk = (0., .15) if t > BLINK[1] + .09 else None
    if eyes_on: eyes(c, t, op, lk)
    if text: hook_text(c)


def wine_rise(a, b, k):
    """Gold wine floods up from the bottom of the frame; the next scene is under its surface."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); e = eio(k); ys = lerp(H + 90, -150, e)
    xs = list(range(-20, W + 41, 20)); yy = [ys + 38 * math.sin(x / 95 + k * 9) * math.sin(math.pi * k) + 14 * math.sin(x / 37 - k * 14) for x in xs]
    p = skia.Path(); p.moveTo(-20, H + 20); [p.lineTo(x, y) for x, y in zip(xs, yy)]; p.lineTo(W + 40, H + 20); p.close()
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0)
    c.drawRect(skia.Rect(0, 0, W, H), P((236, 170, 50), .62 * (1 - e) ** 1.4, BlendMode=skia.BlendMode.kMultiply))
    r = np.random.default_rng(4)
    for i in range(40):                                       # bubbles
        bx, by, v = r.uniform(30, W - 30), r.uniform(0, 1), r.uniform(300, 900); y = H + 60 - (by * H * .4 + v * k * 1.6)
        if y > ys + 30: c.drawCircle(bx + 8 * math.sin(k * 20 + i), y, r.uniform(4, 13), stroke((255, 236, 170), .6 * (1 - e), 2.5))
    c.restore(); q = skia.Path(); q.moveTo(xs[0], yy[0]); [q.lineTo(x, y) for x, y in zip(xs[1:], yy[1:])]
    c.drawPath(q, P((255, 190, 70), .6 * (1 - e * .6), Style=skia.Paint.kStroke_Style, StrokeWidth=34, MaskFilter=blur(14), BlendMode=skia.BlendMode.kPlus)); c.drawPath(q, stroke((255, 236, 170), 1, 6))
    return arr(sf)


# ---------------------------------------------------------------- Rome: the cup and the crowd
def cupK(): return cut(A / 'kantharos_cut_raw.webp', hatch=.5, contrast=1.05, gamma=.85)


def sway(c, s, f, cx, y, t, t0, rgb, amp=1., per=.08, seed=0, a=1.):
    """A line that comes in word by word, every word rocking and bobbing like a drunk (amp 0 = steady)."""
    ws = s.split(' '); sp = f.measureText(' '); wd = [f.measureText(w) for w in ws]; x = cx - (sum(wd) + sp * (len(ws) - 1)) / 2
    for i, (w, l) in enumerate(zip(ws, wd)):
        k = eo(prog(t, t0 + i * per, .26))
        if k > 0:
            ph = seed * 1.7 + i * 1.3; an = amp * 5 * math.sin(t * 2.4 + ph); dy = amp * 13 * math.sin(t * 1.9 + ph * .7) + (1 - k) * 34
            c.save(); c.translate(x + l / 2, y + dy); c.rotate(an); c.drawString(w, -l / 2, 0, f, P(rgb, k * a)); c.restore()
        x += l + sp


def scene_rome(c, t):
    c.drawImage(paper(15), 0, 0); push(c, t, TB, TC - TB, .04, 1000); c.save(); rr = 1.6 * math.sin(t * 2.1) * prog(t, TB + 1.9, 1.)
    c.translate(540, 1100); c.rotate(rr); c.translate(-540, -1100)
    for i, (x, y, r) in enumerate(CROWD):                     # the crowd raises its glasses, two on every beat
        tp = TB + .9 + (i // 2) * .26; k = spring(t - tp, 15, .55)
        if k > 0: wineglass(c, x, y + (1 - k) * 260, .22, .62, r + 7 * math.sin(t * 2.3 + i), clamp(k * 3), .3, t + i)
    k = spring(t - TB - .2, 10, .66); hh = 700
    if t > TB + .2: put_cut(c, cupK(), 540, 1070 + (1 - k) * 1100, hh, 4 * math.sin(t * 1.8) * prog(t, TB + 1.9, .6))
    line(c, 'TERRACOTTA WINE CUP, 310–280 BC', F(nr(600, 12), 30), 540, 1500, INK, .75 * prog(t, TB + 1.1, .3), 4)
    c.restore()
    rise(c, 'December in Rome:', F(nr(560), 92), 540, 290, t, TB + .3); fb = F(nr(800), 146); q = prog(t, TB + .75, .15)
    if q > 0:
        s = 1 + .7 * (1 - eo(q)); w = fb.measureText('Saturnalia.'); marker(c, 540 - w / 2 - 18, 540 + w / 2 + 18, 395, 100, eio(prog(t, TB + .88, .26)), 21, NEON, .85)
        c.save(); c.translate(540, 395); c.scale(s, s); c.translate(-540, -395); line(c, 'Saturnalia.', fb, 540, 445, INK, clamp(q * 2)); c.restore()
    sway(c, 'The mob is drunk.', F(nr(600), 96), 540, 600, t, TB + 1.75, INK, 1., .09, 1)


def whip_tilt(a, b, k):
    """A drunk camera: the frame rolls and whips sideways, smeared, into the next scene."""
    sf = surf(); c = sf.getCanvas(); c.clear(C(CREAM).toColor()); e = eio(k); sn = math.sin(math.pi * k); rot = 12 * sn; z = 1 + .3 * sn; n = 6
    for img, x0 in ((a, -W * e), (b, W * (1 - e))):
        ia = to_img(img)
        for i in range(n):
            dx = x0 + (i - n / 2) * 34 * sn; c.save(); c.translate(540 + dx, 960); c.rotate(rot); c.scale(z, z); c.translate(-540, -960)
            c.drawImage(ia, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=1. / (i + 1))); c.restore()
    return arr(sf)


# ---------------------------------------------------------------- Seneca's letter
def scene_seneca(c, t):
    c.drawImage(paper(17), 0, 0); push(c, t, TC, TD - TC, .035, 1000)
    b, s, w, h, _ = V.seneca(); k = spring(t - TC - .1, 11, .7); hh = 1060; ww = hh * w / h; x, y = 540 - ww / 2 + (1 - k) * 500, 820
    disc(c, 560 + (1 - k) * 500, 1330, 380 * clamp(k)); put(c, s, x + 18, y + 26, ww, hh); put(c, b, x, y, ww, hh)
    rise(c, 'Seneca, Letter 18:', F(nr(560), 92), 540, 290, t, TC + .2)
    fn = F(nr(600, 40), 76); drop_note(c, 'Stay sober: courage.', 540, 470, -2.5, fn, t, TC + 1.05, seed=31, h=120)
    drop_note(c, 'Walk out?', 560, 640, 3, fn, t, TC + 2.25, strike_at=TC + 2.95, seed=33, h=120)
    q = prog(t, TD - .26, .26)                                # a drop of wine falls toward the middle
    if q > 0: y = lerp(-60, 1000, ei(q)); c.drawCircle(540, y, 22, P((226, 160, 40))); c.drawCircle(534, y - 6, 7, P((255, 240, 190)))


def ripple(a, b, k, cx=540, cy=1000):
    """The drop lands: rings run out from it and the dark comes up inside them."""
    if 'rip' not in V._C:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2); V._C['rip'] = (xx, yy, d, (xx - cx) / (d + 1e-3), (yy - cy) / (d + 1e-3))
    xx, yy, d, ux, uy = V._C['rip']; r = 1500 * eio(k) ** 1.15; amp = 30 * (1 - k) + 6
    disp = amp * (np.sin((d - r) / 21) * np.exp(-np.abs(d - r) / 150) + .6 * np.sin((d - r * .6) / 17) * np.exp(-np.abs(d - r * .6) / 90) * (d < r))
    mx, my = (xx + ux * disp).astype(np.float32), (yy + uy * disp).astype(np.float32)
    A2 = cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32); B2 = cv2.remap(b, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    m = np.clip((r - d) / 50, 0, 1)[..., None]; ring = (np.exp(-((d - r) / 9) ** 2) + .5 * np.exp(-((d - r * .6) / 7) ** 2) * (r > 60))[..., None] * (1 - .6 * k)
    return np.clip(A2 * (1 - m) + B2 * m + ring * np.array((255, 214, 120), np.float32) * .9, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- the dark: the quote, and the gold word that stands still
def goldcup():
    if 'gcup' not in V._C:
        from PIL import Image
        q = np.asarray(Image.open(A / 'kantharos_cut_raw.webp').convert('RGBA')).astype(np.float32); g = q[..., :3] @ np.array((.3, .59, .11), np.float32); v = np.clip((g - np.percentile(g, 3)) / (np.percentile(g, 99) - np.percentile(g, 3)), 0, 1)
        rgb = np.array((20, 12, 4)) + (np.array((250, 196, 90)) - np.array((20, 12, 4))) * v[..., None] ** 1.6; V._C['gcup'] = (to_img(np.dstack([rgb, q[..., 3]])), q.shape[1] / q.shape[0])
    return V._C['gcup']


def scene_dark(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 60, 27)
    L, ar = goldcup(); hh = 1050 * (1 + .04 * prog(t, TD, 5)); ww = hh * ar; put(c, L, 540 - ww / 2, 1020 - hh / 2, ww, hh, .13 * prog(t, TD + .1, .8) + .1 * eio(prog(t, TA, .6)))
    amp = 1. if t < TA else math.exp(-(t - TA) * 6); f = F(fell(), 104); cl = (250, 244, 232)
    sway(c, '“…to do what', f, 540, 590, t, TD + .3, cl, amp, .08, 2); sway(c, 'the crowd does,', f, 540, 720, t, TD + .55, cl, amp, .08, 4)
    sway(c, 'but in a', f, 540, 900, t, TA - .4, cl, amp, .08, 6); q = prog(t, TA, .16)
    if q > 0:
        hot = math.exp(-(t - TA) * 3.2); s = 1 + 1.1 * (1 - eo(q)); c.save(); c.translate(540, 1030); c.scale(s, s); c.translate(-540, -1030)
        light(c, 540, 1030, 800, .5 * hot); neon(c, text_path('different', fit(fell(), 184, 'different', 900), 540, 1085), clamp(q * 2), hot, 1 + hot); c.restore()
    rise(c, 'way.”', f, 540, 1215, t, TA + .2, cl); tc = TA + .55; sparkle(c, 540, 1290, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'SENECA, LETTER 18', F(nr(600, 12), 33), 540, 1370, (226, 186, 92), a, 5); line(c, 'tr. Richard M. Gummere', F(fell(True), 40), 540, 1424, (190, 168, 128), a)
    sw = prog(t, TA + 1.2, .9)
    if 0 < sw < 1: c.save(); c.rotate(-18); g = skia.GradientShader.MakeLinear([skia.Point(-300 + 1700 * sw, 0), skia.Point(-60 + 1700 * sw, 0)], [C((255, 220, 140), 0).toColor(), C((255, 220, 140), .2).toColor(), C((255, 220, 140), 0).toColor()]); c.drawRect(skia.Rect(-600, -400, 1700, 2400), skia.Paint(Shader=g, BlendMode=skia.BlendMode.kPlus)); c.restore()


def star_path(cx, cy, r, rot):
    p = skia.Path()
    for i in range(8):
        an = math.radians(rot) + i * math.pi / 4; rr = r if i % 2 == 0 else r * .4; x, y = cx + rr * math.sin(an), cy - rr * math.cos(an)
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    p.close(); return p


def star_iris(a, b, k, cx=540, cy=1060):
    """The brand's four-pointed star opens from the gold word onto the paper."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); e = eio(k); r = lerp(20, 3400, e ** 1.5); p = star_path(cx, cy, r, 45 * e)
    c.drawPath(p, P(NEON, .9 * (1 - k), MaskFilter=blur(34), BlendMode=skia.BlendMode.kPlus)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); c.restore()
    c.drawPath(p, stroke(HI, .9 * (1 - k), 7)); return arr(sf)


# ---------------------------------------------------------------- the loop: the order sits where the hook was, then rolls back into it
def scene_loop(c, t):
    roll = eio(prog(t, DUR - .5, .42)); scene_hook(c, 0., 0, text=False, eyes_on=False)
    op = (1 - eio(prog(t, DUR - .42, .3))) * clamp(spring(t - TE - .1, 20, .6), 0, 1.1)
    for x, y, r in EYES: eye(c, x, y, r, op, (0., .15), 1.38)
    c.save(); c.clipRect(skia.Rect(0, 150, W, 500))
    if roll < 1:
        a = eo(prog(t, TE + .3, .25)); dy = -360 * roll; fb = F(nr(800), 150); s = 1 + .5 * (1 - eo(prog(t, TE + .3, .16)))
        c.save(); c.translate(540, 260 + dy); c.scale(s, s); c.translate(-540, -260 - dy); line(c, 'Stay.', fb, 540, 300 + dy, INK, a); c.restore()
        f2 = F(nr(800), 112); w = f2.measureText('Your way.'); marker(c, 540 - w / 2 - 18, 540 + w / 2 + 18, 402 + dy, 98, eio(prog(t, TE + 1.0, .3)), 23, NEON, .85)
        line(c, 'Your way.', f2, 540, 440 + dy + 30 * (1 - eo(prog(t, TE + .8, .25))), INK, eo(prog(t, TE + .8, .25)))
    if roll > 0: hook_text(c, 1., 360 * (1 - roll))
    c.restore()


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .5: a = wine_rise(im(scene_hook, TB - .01), im(scene_rome, t), (t - TB) / .5)
    elif t < TC: a = im(scene_rome, t)
    elif t < TC + .42: a = whip_tilt(im(scene_rome, TC), im(scene_seneca, t), (t - TC) / .42)
    elif t < TD: a = im(scene_seneca, t)
    elif t < TD + .55: a = ripple(im(scene_seneca, TD), im(scene_dark, t), (t - TD) / .55)
    elif t < TE: a = im(scene_dark, t)
    elif t < TE + .45: a = star_iris(im(scene_dark, t), im(scene_loop, t), (t - TE) / .45)
    else: a = im(scene_loop, t)
    return shake(a, t, [(.14, 9), *[(b, 3) for b in BLINK], (TB + .5, 8), (TB + .75, 7), (TC + .42, 9), (TC + 1.05, 5), (TC + 2.25, 5), (TC + 2.95, 5), (TD + .02, 12), (TA, 18), (TE + .42, 7), (TE + .3, 5)])


Bb, Eb, Fmaj, Bbm, F7 = (58.27, 116.54, 146.83, 174.61, 233.08), (77.78, 98., 155.56, 196., 233.08), (43.65, 87.31, 130.81, 174.61, 220.), (58.27, 116.54, 138.59, 174.61, 233.08), (43.65, 87.31, 130.81, 155.56, 220.)
BED = [(0, TB, Bb, .9), (TB, TC, Eb, 1.), (TC, TD, Fmaj, 1.), (TD + .9, TE, Bbm, 1.05), (TE, DUR, F7, .9)]
PULSE = [(0, TB, 4, .7), (TB, TC, 6, .7), (TC, TD, 4, .75), (TA, TE, 2, .4), (TE, DUR, 4, .6)]
CUES = [(0., 'hit_soft', 1.1), (0., 'boom', .6), (0., 'bell', .22, 1.6), (.07, 'flame', .45), (.1, 'dive', .3, 1.2), (.12, 'toggle', .55, .7), (.13, 'click', .45, .55), (.16, 'glass2', .4, 1.5), (.3, 'coin', .25, 1.1),
        *[(b, s, g, p) for b in BLINK for s, g, p in (('tap', .35, .7), ('click', .25, .5))], (2.75, 'riser2', .3),
        (TB, 'whoosh_low', .55, .7), (TB + .05, 'dive', .4, .8), (TB + .48, 'hit_soft', .9), (TB + .75, 'punch', .8), (TB + .88, 'marker', .3),
        *[(TB + .9 + j * .26, 'glass2', .2 + .02 * j, 1.25 + .1 * j) for j in range(5)], *[(TB + .92 + j * .26, 'coin', .12, 1.05 + .05 * j) for j in range(5)], (TB + 1.75, 'whoosh_low', .25, .6), (TB + 2.5, 'whoosh_low', .2, .55),
        (TC - .05, 'whoosh', .5, .85), (TC + .4, 'hit_soft', .9), (TC + .2, 'tap', .3), (TC + 1.05, 'paper_land', .55), (TC + 2.25, 'paper_land', .5, 1.1), (TC + 2.95, 'ink', .45), (TC + 3.0, 'punch', .5, .9),
        (TD - .25, 'drop', .45, .55), (TD + .01, 'sub', .9), (TD + .02, 'boom', .7), (TD + .05, 'glass', .3, .55), (TD + .3, 'whoosh_low', .2, .6),
        (TA - .01, 'boom', 1.2), (TA, 'hit_big', 1.2, .85), (TA + .01, 'bell', .45, .8), (TA + .1, 'shimmer', .16), (TA + .6, 'tap', .35), (TA + 1.2, 'shimmer', .12),
        (TE - .05, 'riser2', .25), (TE + .05, 'shimmer', .3, 1.2), (TE + .3, 'punch', .7), (TE + .42, 'hit_soft', .7), (TE + .8, 'tap', .4), (TE + 1.0, 'marker', .3),
        (DUR - .5, 'whoosh', .3, .9), (DUR - .4, 'click', .3, .5), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s09_fourth_glass', frame, DUR, 's09_fourth_glass')
