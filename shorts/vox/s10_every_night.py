"""Short 10: 'He held his own funeral. Every night.' (Pacuvius, governor of Syria; Seneca, Letter 12.8-9).
Stand-alone control Short of the week (no long film behind it). Object: a gilded funerary mask, Egypt, 1st century BC
(Art Institute of Chicago 136740, CC0), cut out with cutout.py. New transitions: procession (litter bearers cross the frame
and the new scene is behind them), curtain (black theatre curtains close and part), eyelid (a slow blink into the dark)
and dawn (a gold sun rises over the paper). Font effect: tally gates scratched in at the sides of the hook; the gold word
'lived' is first five scratched strokes and then bursts into the word. Pattern: a gate of tally marks every 0.03 s.
Key: A minor, falling to D minor and E7, lifting to A major on the gold word."""
import vox as V
from vox import *

DUR = 19.0
TB, TC, TD, TE = 3.2, 7.4, 11.0, 16.0                      # Pacuvius, Seneca, dark quote, loop
TA = TD + 2.5                                              # the gold word lands
MX, MY, MH = 540, 1250, 800                                # the mask on the hook
ROWS = [790 + 100 * i for i in range(9)]
GATES = [(x0, y) for y in ROWS for x0 in (36, 934)]        # 18 gates of 5 strokes: the nights
S0, SD = .12, .03                                          # first scratch, seconds per stroke


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


def fit(tf, size, s, maxw=930):
    f = F(tf, size)
    while f.measureText(s) > maxw: size -= 2; f = F(tf, size)
    return f


def maskK(): return cut(A / 's10_mask_cut_raw.webp', hatch=.5, contrast=1.05, gamma=.9)


# ---------------------------------------------------------------- tally gates
def gate(c, x, y, tt, rgb=INK, a=1., w=7.):
    """One gate of five tally strokes; tt = time since this gate began (each stroke SD apart); the 5th crosses the four."""
    for i in range(5):
        k = prog(tt, i * SD, SD * 1.1)
        if k <= 0: continue
        if i < 4: x0 = x + i * 25; c.drawLine(x0 + 3 * (i % 2), y, x0 + 3 * (i % 2) - 2, y + 90 * k, stroke(rgb, a, w))
        else: c.drawLine(x - 16, y + 76, x - 16 + 140 * k, y + 76 - 62 * k, stroke(rgb, a, w))


def tallies(c, t, st=None):
    for j, (x0, y) in enumerate(GATES):
        gate(c, x0, y, t - (S0 + j * 5 * SD) if st is None else -1, INK, .88)


# ---------------------------------------------------------------- hook: the mask and the nights
def hook_text(c, a=1., dy=0.):
    f1 = fit(nr(700), 126, 'He held his own'); line(c, 'He held his own', f1, 540, 290 + dy, INK, a)
    fb = F(nr(800), 196); w = fb.measureText('funeral.'); marker(c, 540 - w / 2 - 14, 540 + w / 2 + 14, 452 + dy, 120, 1., 9, NEON, .86 * a); line(c, 'funeral.', fb, 540, 500 + dy, INK, a)
    f3 = F(nr(800), 138); line(c, 'Every night.', f3, 540, 660 + dy, INK, a)


def scene_hook(c, t, st=None, text=True):
    """st=0 draws the exact frame-0 state: the mask small, no tally, no camera move."""
    c.drawImage(paper(7), 0, 0); live = st is None
    k = min(1.1, spring(t - .02, 22, .5)) if live else 0.
    s = .78 + .22 * k
    if live and t > .06: light(c, MX, MY, 760, .5 * math.exp(-(t - .06) * 6))
    if live: c.save(); push(c, t, 0, TB, .035, 1100)
    put_cut(c, maskK(), MX, MY, MH * s, 2.2 * math.sin(t * 1.7) * (1 if live else 0))
    if live: tallies(c, t)
    if live: c.restore()
    if text: hook_text(c)


# ---------------------------------------------------------------- transition 1: the procession
def bearer(c, x, ph, a=1.):
    bob = 9 * abs(math.sin(ph)); y = 1420
    c.drawOval(skia.Rect(x - 70, y - 8, x + 70, y + 22), P((20, 12, 4), .28 * a, MaskFilter=blur(8)))
    p = skia.Path(); p.moveTo(x - 38, y - 250 - bob); p.quadTo(x - 66, y - 120, x - 74, y); p.lineTo(x + 74, y); p.quadTo(x + 66, y - 120, x + 38, y - 250 - bob); p.close()
    c.drawPath(p, P(INK, a)); c.drawCircle(x, y - 292 - bob, 36, P(INK, a))
    for dx in (-26, 26): c.drawLine(x + dx, y, x + dx + 14 * math.sin(ph + dx), y + 28, stroke(INK, a, 20))


def procession(a, b, k):
    sf = surf(); c = sf.getCanvas(); e = eio(k); xe = lerp(W + 330, -640, e)
    c.drawImage(to_img(a), 0, 0); c.save(); c.clipRect(skia.Rect(xe, 0, W + 10, H)); c.drawImage(to_img(b), 0, 0); c.restore()
    c.drawRect(skia.Rect(xe - 40, 0, xe + 40, H), P(INK, .30, MaskFilter=blur(34)))
    xs = [xe + 70 + i * 170 for i in range(4)]; ph = k * 40
    c.drawLine(xs[0] - 90, 1180, xs[-1] + 90, 1180, stroke(INK, 1, 14))                  # the two poles of the litter
    bed = skia.Path(); bed.addRoundRect(skia.Rect(xs[0] - 40, 1086, xs[-1] + 40, 1166), 30, 30); c.drawPath(bed, P((250, 244, 228)))
    c.drawPath(bed, stroke(INK, 1, 7)); c.drawOval(skia.Rect(xs[0] - 20, 1050, xs[0] + 60, 1110), P((250, 244, 228))); c.drawOval(skia.Rect(xs[0] - 20, 1050, xs[0] + 60, 1110), stroke(INK, 1, 6))
    for i, x in enumerate(xs): bearer(c, x, ph + i * 1.3)
    return arr(sf)


# ---------------------------------------------------------------- transition 2: the curtain
def curtain(a, b, k):
    sf = surf(); c = sf.getCanvas(); u = 1 - abs(2 * k - 1); c.drawImage(to_img(a if k < .5 else b), 0, 0); wd = 560 * eo(u)
    for side in (-1, 1):
        x0 = 0 if side < 0 else W - wd; x1 = wd if side < 0 else W
        c.save(); c.clipRect(skia.Rect(x0, 0, x1, H)); c.drawRect(skia.Rect(x0, 0, x1, H), P((26, 17, 11)))
        for i in range(int(wd / 20) + 2):                                          # folds
            xx = x0 + i * 20 + 8 * math.sin(k * 9 + i); c.drawRect(skia.Rect(xx, 0, xx + 9, H), P((92, 66, 30), .16 + .1 * math.sin(i * 1.7)))
        c.restore(); xe = x1 if side < 0 else x0
        c.drawLine(xe, 0, xe, H, stroke(NEON, .9, 7)); c.drawLine(xe, 0, xe, H, P(NEON, .5, Style=skia.Paint.kStroke_Style, StrokeWidth=26, MaskFilter=blur(12)))
    return arr(sf)


# ---------------------------------------------------------------- transition 3: the eyelid
def eyelid(a, b, k):
    sf = surf(); c = sf.getCanvas(); u = eo(1 - abs(2 * k - 1)); c.drawImage(to_img(a if k < .5 else b), 0, 0)
    for side in (-1, 1):
        edge = lerp(-120, 960 - side * 4, u) if side < 0 else lerp(H + 120, 960 + 4, u); sag = 200 * (1 - u) + 40
        p = skia.Path(); xs = np.linspace(-20, W + 20, 40); ys = [edge + side * sag * (1 - ((x - 540) / 560) ** 2) for x in xs]
        p.moveTo(-20, -40 if side < 0 else H + 40)
        for x, y in zip(xs, ys): p.lineTo(float(x), float(y))
        p.lineTo(W + 20, -40 if side < 0 else H + 40); p.close(); c.drawPath(p, P((16, 11, 7)))
        c.drawPath(p, P(NEON, .35 * (1 - u * .5), Style=skia.Paint.kStroke_Style, StrokeWidth=14, MaskFilter=blur(9)))
        for x, y in list(zip(xs, ys))[2:-2:2]: c.drawLine(float(x), float(y), float(x) + (x - 540) * .035, float(y) - side * 46, stroke((16, 11, 7), 1, 6))
    return arr(sf)


# ---------------------------------------------------------------- transition 4: the dawn
def dawn(a, b, k, cx=540, cy=1500):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); e = eio(k); r = lerp(30, 2600, e ** 1.3)
    ray = skia.Path()
    for i in range(22):
        an = math.radians(-180 + i * 180 / 21 + 6 * k); w = .035
        ray.moveTo(cx, cy); ray.lineTo(cx + 3000 * math.cos(an - w), cy + 3000 * math.sin(an - w)); ray.lineTo(cx + 3000 * math.cos(an + w), cy + 3000 * math.sin(an + w)); ray.close()
    c.drawPath(ray, P((255, 206, 100), .22 * (1 - k), BlendMode=skia.BlendMode.kPlus))
    c.save(); c.clipPath(skia.Path.Circle(cx, cy, r), skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); c.restore()
    c.drawCircle(cx, cy, r, P(NEON, .9 * (1 - k), Style=skia.Paint.kStroke_Style, StrokeWidth=44, MaskFilter=blur(20), BlendMode=skia.BlendMode.kPlus)); c.drawCircle(cx, cy, r, stroke(HI, .95 * (1 - k * .8), 8))
    return arr(sf)


# ---------------------------------------------------------------- Pacuvius
def scene_pac(c, t):
    c.drawImage(paper(9), 0, 0); push(c, t, TB, TC - TB, .035, 1100)
    rise(c, 'Pacuvius,', F(nr(800), 132), 540, 300, t, TB + .3); rise(c, 'governor of Syria.', fit(nr(560), 96, 'governor of Syria.'), 540, 420, t, TB + .5)
    fn = F(nr(600, 40), 78); drop_note(c, 'Carried to bed.', 520, 600, -2.5, fn, t, TB + 1.35, seed=41, h=124)
    drop_note(c, '“He has lived his life…”', 560, 790, 2.5, fit(nr(600, 40), 70, '“He has lived his life…”', 800), t, TB + 2.25, seed=43, h=130)
    k = spring(t - TB - .15, 10, .68)
    if t > TB + .1: put_cut(c, maskK(), 540, 1355 + (1 - k) * 900, 720, 3 * math.sin(t * 1.5) * prog(t, TB + 1.4, .6))
    line(c, 'FUNERARY MASK, EGYPT, 1ST CENTURY BC', F(nr(600, 12), 28), 540, 1752, INK, .75 * prog(t, TB + 1.1, .3), 4)


# ---------------------------------------------------------------- Seneca
def scene_seneca(c, t):
    c.drawImage(paper(11), 0, 0); push(c, t, TC, TD - TC, .035, 1000)
    b, s, w, h, _ = V.seneca(); k = spring(t - TC - .1, 11, .7); hh = 1060; ww = hh * w / h; x, y = 540 - ww / 2 - (1 - k) * 500, 820
    disc(c, 520 - (1 - k) * 500, 1330, 380 * clamp(k)); put(c, s, x + 18, y + 26, ww, hh); put(c, b, x, y, ww, hh)
    rise(c, 'Seneca, Letter 12:', F(nr(560), 92), 540, 290, t, TC + .2)
    fn = F(nr(600, 40), 80); drop_note(c, 'Same ritual.', 520, 470, -2.5, fn, t, TC + 1.0, seed=51, h=124); drop_note(c, 'Better motive.', 560, 650, 3, fn, t, TC + 1.9, seed=53, h=124)


# ---------------------------------------------------------------- the dark: the quote, and the tally that turns into a word
def goldmask():
    if 'gmask' not in V._C:
        from PIL import Image
        q = np.asarray(Image.open(A / 's10_mask_cut_raw.webp').convert('RGBA')).astype(np.float32); g = q[..., :3] @ np.array((.3, .59, .11), np.float32); v = np.clip((g - np.percentile(g, 3)) / (np.percentile(g, 99) - np.percentile(g, 3)), 0, 1)
        rgb = np.array((20, 12, 4)) + (np.array((250, 196, 90)) - np.array((20, 12, 4))) * v[..., None] ** 1.5; V._C['gmask'] = (to_img(np.dstack([rgb, q[..., 3]])), q.shape[1] / q.shape[0])
    return V._C['gmask']


def scene_dark(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 60, 29)
    L, ar = goldmask(); hh = 1100 * (1 + .04 * prog(t, TD, 5)); ww = hh * ar; put(c, L, 540 - ww / 2, 1000 - hh / 2, ww, hh, .12 * prog(t, TD + .5, .8) + .12 * eio(prog(t, TA, .6)))
    f = F(fell(), 104); cl = (250, 244, 232)
    rise(c, '“…let us say:', f, 540, 560, t, TD + .55, cl); rise(c, 'I have', f, 540, 700, t, TD + 1.0, cl)
    if t < TA:                                                # the tally: five strokes scratched in gold where the word will stand
        for i in range(5):
            kk = prog(t, TA - .62 + i * .1, .09)
            if kk > 0:
                x0 = 300 + i * 120; c.drawLine(x0 + 6 * (i % 2), 880, x0 - 4, 880 + 250 * kk, P(NEON, .5, Style=skia.Paint.kStroke_Style, StrokeWidth=22, MaskFilter=blur(9))); c.drawLine(x0 + 6 * (i % 2), 880, x0 - 4, 880 + 250 * kk, stroke(HI, .95, 8))
    q = prog(t, TA, .16)
    if q > 0:
        hot = math.exp(-(t - TA) * 3.2); s = 1 + 1.1 * (1 - eo(q)); c.save(); c.translate(540, 1030); c.scale(s, s); c.translate(-540, -1030)
        light(c, 540, 1030, 800, .5 * hot); neon(c, text_path('lived', fit(fell(), 230, 'lived', 900), 540, 1100), clamp(q * 2), hot, 1 + hot); c.restore()
    rise(c, '…”', f, 540, 1230, t, TA + .25, cl); tc = TA + .5; sparkle(c, 540, 1315, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'SENECA, LETTER 12', F(nr(600, 12), 33), 540, 1400, (226, 186, 92), a, 5); line(c, 'tr. Richard M. Gummere', F(fell(True), 40), 540, 1454, (190, 168, 128), a)
    sw = prog(t, TA + 1.1, .9)
    if 0 < sw < 1:
        c.save(); c.rotate(-18); g = skia.GradientShader.MakeLinear([skia.Point(-300 + 1700 * sw, 0), skia.Point(-60 + 1700 * sw, 0)], [C((255, 220, 140), 0).toColor(), C((255, 220, 140), .2).toColor(), C((255, 220, 140), 0).toColor()]); c.drawRect(skia.Rect(-600, -200, 2400, 2400), skia.Paint(Shader=g)); c.restore()


# ---------------------------------------------------------------- the loop: the question sits where the hook was, then rolls back into it
def scene_loop(c, t):
    roll = eio(prog(t, DUR - .5, .42)); scene_hook(c, 0., 0, text=False)
    c.save(); c.clipRect(skia.Rect(0, 150, W, 760))
    if roll < 1:
        a = eo(prog(t, TE + .35, .25)); dy = -560 * roll; fb = fit(nr(800), 128, 'What would you', 900); s = 1 + .5 * (1 - eo(prog(t, TE + .35, .16)))
        c.save(); c.translate(540, 300 + dy); c.scale(s, s); c.translate(-540, -300 - dy); line(c, 'What would you', fb, 540, 330 + dy, INK, a); c.restore()
        f2 = F(nr(800), 126); w = f2.measureText('say tonight?'); marker(c, 540 - w / 2 - 18, 540 + w / 2 + 18, 505 + dy, 118, eio(prog(t, TE + 1.05, .3)), 23, NEON, .85)
        line(c, 'say tonight?', f2, 540, 540 + dy + 30 * (1 - eo(prog(t, TE + .85, .25))), INK, eo(prog(t, TE + .85, .25)))
    if roll > 0: hook_text(c, 1., 560 * (1 - roll))
    c.restore()


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .62: a = procession(im(scene_hook, TB - .01), im(scene_pac, t), (t - TB) / .62)
    elif t < TC: a = im(scene_pac, t)
    elif t < TC + .5: a = curtain(im(scene_pac, TC), im(scene_seneca, t), (t - TC) / .5)
    elif t < TD: a = im(scene_seneca, t)
    elif t < TD + .6: a = eyelid(im(scene_seneca, TD), im(scene_dark, t), (t - TD) / .6)
    elif t < TE: a = im(scene_dark, t)
    elif t < TE + .5: a = dawn(im(scene_dark, t), im(scene_loop, t), (t - TE) / .5)
    else: a = im(scene_loop, t)
    return shake(a, t, [(.1, 11), (TB + .62, 8), (TB + 1.35, 5), (TB + 2.25, 5), (TC + .5, 6), (TC + 1.0, 5), (TC + 1.9, 5), (TD + .3, 10), (TA, 18), (TE + .5, 7), (TE + .35, 5)])


def _gong(): import mixer as M; return M.mixn((M.pitch(M.load('ding/kenney-interface-bong-001.ogg'), .32), 1., 0), (M.filt(M.pitch(M.load('impact/kenney-impact-impactsoft-heavy-000.ogg'), .5), None, 400), .8, 0))


def _cloth(): import mixer as M; return M.mixn((M.filt(M.load('transition/kenney-interface-scroll-001.ogg'), 300, 5000), .9, 0), (M.filt(M.pitch(M.load('kit/whoosh.ogg'), .7), 120, 1800), .6, .05))


BANK_EXTRA = {'gong': _gong, 'cloth': _cloth}
Am, Dm, E7, AM = (55., 110., 164.81, 220., 261.63), (73.42, 110., 146.83, 174.61, 220.), (82.41, 123.47, 164.81, 207.65, 246.94), (55., 110., 164.81, 220., 277.18)
BED = [(0, TB, Am, .9), (TB, TC, Dm, 1.), (TC, TD, E7, 1.), (TD + .9, TA, Am, 1.05), (TA, TE, AM, 1.1), (TE, DUR, E7, .9)]
PULSE = [(0, TB, 4, .7), (TB, TC, 6, .7), (TC, TD, 4, .75), (TA, TE, 2, .4), (TE, DUR, 4, .6)]
CUES = [(0., 'gong', 1.0), (0., 'hit_soft', .9), (.02, 'boom', .5),
        *[(S0 + j * SD + .005, 'tick', .09 + .05 * (j % 3), .9 + .12 * (j % 4)) for j in range(len(GATES) * 5)],
        (TB - .06, 'cloth', .55), (TB + .03, 'whoosh_low', .35, .7), *[(TB + .04 + j * .07, 'step', .3, .9 + .05 * (j % 2)) for j in range(8)], (TB + .6, 'hit_soft', .8),
        (TB + .3, 'tap', .2), (TB + 1.35, 'paper_land', .55), (TB + 2.25, 'paper_land', .5, 1.1), (TB + 2.5, 'bell', .25, 1.2),
        (TC - .1, 'cloth', .6, .9), (TC + .5, 'hit_soft', .7), (TC + 1.0, 'paper_land', .5), (TC + 1.9, 'paper_land', .5, 1.1),
        (TD - .15, 'pop', .4, .6), (TD + .28, 'sub', .8), (TD + .3, 'tap', .5, .6), (TD + .4, 'whoosh_low', .2, .5),
        *[(TA - .62 + i * .1, 'chisel', .22, .8 + .1 * i) for i in range(5)],
        (TA - .01, 'boom', 1.2), (TA, 'hit_big', 1.2, .85), (TA + .01, 'bell', .45, .9), (TA + .1, 'shimmer', .16), (TA + .6, 'tap', .35), (TA + 1.2, 'shimmer', .12),
        (TE - .35, 'riser2', .3), (TE + .05, 'shimmer', .35, 1.2), (TE + .3, 'punch', .6), (TE + .5, 'hit_soft', .7), (TE + .85, 'tap', .4), (TE + 1.05, 'marker', .3),
        (DUR - .5, 'whoosh', .3, .9), (DUR - .4, 'click', .3, .5), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s10_every_night', frame, DUR, 's10_every_night')
