"""Short 3: '$534 on a new you. 0 reps.' (the man who paid 3,000 drachmas for Epictetus' lamp; Lucian, c. AD 170)."""
import vox as V
from vox import *

DUR = 19.2
TB, TC, TD, TE, TF = 3.4, 7.0, 10.5, 12.3, 16.7
TN = 1.2                                               # the price counter lands on 3,000    # lamp, Epictetus, "It didn't.", quote, loop


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


ITEMS = [('running shoes', '140.00'), ('planner', '35.00'), ('protein', '60.00'), ('online course', '299.00')]
PRN = [-1, .18, .52, .86, 1.24]                        # when each line of the receipt is printed


def receipt(c, t, x=540, top=1120, a=1.):
    """A shop receipt that keeps printing: it feeds down out of a slot, one line per tick."""
    f = F(nr(520, 20), 52); fb = F(nr(760, 30), 60); fs = F(nr(600, 12), 30); w = 660; lh = 84
    feed = sum(eo(prog(t, p, .12)) for p in PRN[1:]); H_ = 190 + feed * lh + (70 if t > PRN[4] else 0) * eo(prog(t, PRN[4], .12))
    p = skia.Path(); p.moveTo(x - w / 2, top); p.lineTo(x + w / 2, top); p.lineTo(x + w / 2, top + H_); n = 22
    for i in range(n + 1): p.lineTo(x + w / 2 - w * i / n, top + H_ + (14 if i % 2 else 0))
    p.close(); c.save(); c.clipRect(skia.Rect(0, top, W, H)); c.save(); c.translate(8, 18); c.drawPath(p, P((34, 20, 6), .42 * a, MaskFilter=blur(20))); c.restore(); c.drawPath(p, P((253, 250, 243), a))
    off = H_ - (190 + 4 * lh + 70) if t < PRN[4] + .12 else 0
    y0 = top + 66; line(c, 'RECEIPT FOR A NEW YOU', fs, x, y0, (110, 94, 70), a, 5); c.drawLine(x - w / 2 + 40, y0 + 26, x + w / 2 - 40, y0 + 26, stroke((150, 132, 100), .8 * a, 2, PathEffect=skia.DashPathEffect.Make([10, 9], 0)))
    for i, (s, v) in enumerate(ITEMS):
        k = 1. if i == 0 and t < PRN[1] else (1. if i == 0 else prog(t, PRN[i], .06)); y = y0 + 92 + i * lh
        if k > 0: left(c, s, f, x - w / 2 + 44, y, INK, k * a); c.drawString(v, x + w / 2 - 44 - f.measureText(v), y, f, P(INK, k * a))
    k = prog(t, PRN[4], .08)
    if k > 0: y = y0 + 92 + 4 * lh - 4; c.drawLine(x - w / 2 + 40, y - 56, x + w / 2 - 40, y - 56, stroke(INK, .9 * k * a, 3)); left(c, 'total', fb, x - w / 2 + 44, y + 12, INK, k * a); c.drawString('534.00', x + w / 2 - 44 - fb.measureText('534.00'), y + 12, fb, P(INK, k * a))
    c.restore()
    g = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, top + 26)], [C((30, 18, 6), .45 * a).toColor(), C((30, 18, 6), 0).toColor()]); c.drawRect(skia.Rect(x - w / 2, top, x + w / 2, top + 26), skia.Paint(Shader=g)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - w / 2 - 34, top - 20, x + w / 2 + 34, top + 8), 14, 14), P(INK, a))


def grid_bg():
    """Ledger paper: fine account-book ruling."""
    if 'ledger' not in V._C:
        sf = surf(); c = sf.getCanvas(); c.drawImage(paper(8), 0, 0)
        for y in range(100, 1920, 64): c.drawLine(0, y, W, y, stroke((150, 116, 56), .22, 1.6))
        for x in (64, 820, 930): c.drawLine(x, 0, x, H, stroke((176, 124, 30), .34, 2.2))
        V._C['ledger'] = snap(sf)
    return V._C['ledger']


REP = (262, 905, 96, 120)


def scene_hook3(c, t, cur='0', nxt=None, k=0., a=1., rep=1.):
    c.drawImage(grid_bg(), 0, 0); z = 1 + .016 * math.exp(-t * 9) if t < 3.4 else 1
    fb = F(nr(780), 330); w = fb.measureText('$534'); marker(c, 540 - w / 2 - 26, 540 + w / 2 + 26, 426, 170, 1., 13, NEON, .88 * a)
    c.save(); c.translate(540, 420); c.scale(z, z); c.translate(-540, -420); line(c, '$534', fb, 540, 520, INK, a); c.restore(); line(c, 'on a new you.', F(nr(540), 120), 540, 690, INK, a)
    f0 = F(nr(780), 250); f1 = F(nr(540), 150); w0, w1 = f0.measureText('0'), f1.measureText(' reps.'); x = 540 - (w0 + w1) / 2; cx = x + w0 / 2
    if rep > 0:
        one = (k if nxt == '1' else 1 - k) if '1' in (cur, nxt) else 0; left(c, ' rep', f1, x + w0, 980, INK, rep); xs = x + w0 + f1.measureText(' rep'); ws = f1.measureText('s'); left(c, 's', f1, xs, 980, INK, rep * (1 - one)); left(c, '.', f1, xs + ws * (1 - eio(one)), 980, INK, rep); c.save(); c.clipRect(skia.Rect(cx - 130, 780, cx + 130, 1010)); e = eio(k)
        for s, off in ((cur, -e * 250), (nxt, (1 - e) * 250)):
            if s: c.drawString(s, cx - f0.measureText(s) / 2, 980 + off, f0, P(INK, rep))
        c.restore(); kc = eio(prog(t, 1.75, .5)) if t < 3.6 else 0
        if kc > 0:                                         # a gold pen circles the zero
            pts = [(cx + 112 * math.cos(-2 + 7 * u) * (1 + .05 * u), 900 + 128 * math.sin(-2 + 7 * u) * (1 + .04 * u)) for u in np.linspace(0, kc, int(60 * kc) + 2)]; p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, stroke((196, 138, 22), 1, 10)); c.drawPath(p, stroke((255, 226, 130), .7, 3))


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


def scene_hookR(c, t): push(c, t, 0, TB, .045, 800); scene_hook3(c, t); receipt(c, t)


def lampK(): return cut(A / 'lamp_cut_raw.webp', hatch=.5, contrast=1.1, gamma=.8)


def plate(c, seed, fig, cap):
    """A page from an old museum catalogue: double ink frame, plate number."""
    c.drawImage(paper(seed), 0, 0); c.drawRect(skia.Rect(46, 60, W - 46, H - 60), stroke(INK, .8, 5)); c.drawRect(skia.Rect(62, 76, W - 62, H - 76), stroke(INK, .55, 2))
    for x, y in ((62, 76), (W - 62, 76), (62, H - 76), (W - 62, H - 76)): sparkle(c, x, y, 34, 1, 0, INK, False)
    line(c, fig, F(nr(600, 12), 34), 540, 150, INK, .8, 8); line(c, cap, F(fell(True), 48), 540, 1800, INK, .8)


def flame(c, x, y, s, t, a=1.):
    fl = 1 + .08 * math.sin(t * 17) + .05 * math.sin(t * 29 + 1); sw = 10 * math.sin(t * 7) + 5 * math.sin(t * 13)
    for k, col, al, sg in ((1.12, (255, 120, 24), .55, 13), (1., (255, 176, 60), .85, 5), (.74, (255, 214, 120), .9, 5), (.5, (255, 246, 214), 1., 4)):
        h, w = 150 * s * k * fl, 46 * s * k; p = skia.Path(); p.moveTo(x, y); p.cubicTo(x - w, y - h * .2, x - w * .7, y - h * .55, x + sw * k * .8, y - h); p.cubicTo(x + w * .75, y - h * .5, x + w, y - h * .2, x, y); pt = P(col, al * a); pt.setMaskFilter(blur(sg * s))
        c.drawPath(p, pt)


def scene_lamp(c, t):
    push(c, t, TB + .5, TC - TB - .5, .035, 900)
    plate(c, 9, 'PLATE I', 'Roman oil lamp, 1st to 2nd century')
    ks = spring(t - TB - .22, 11, .6); ly = 1200
    c.drawOval(skia.Rect(200, ly + 230, 900, ly + 300), P((40, 26, 10), .22 * clamp(ks), MaskFilter=blur(26)))
    if t > TB + .22: put_cut(c, lampK(), 540, ly - (1 - ks) * 1500, 640, (1 - ks) * -16 + .8 * math.sin(t * 1.4))
    f = F(nr(540), 100); rise(c, 'A man once paid', f, 540, 350, t, TB + .36); k = eo(prog(t, TB + .5, TN - .5)); v = int(round(3000 * k / 10) * 10) if k < 1 else 3000; s = f'{v:,}'; fb = F(nr(780), 270); a = prog(t, TB + .46, .12)
    if a > 0: wm = fb.measureText('3,000'); marker(c, 540 - wm / 2 - 22, 540 + wm / 2 + 22, 520, 138, eio(prog(t, TB + TN, .28)), 14, NEON, .88); z = 1 + .07 * math.sin(math.pi * prog(t, TB + TN, .2)); c.save(); c.translate(540, 520); c.scale(z, z); c.translate(-540, -520); line(c, s, fb, 540, 600, INK, a); c.restore()
    rise(c, 'drachmas for a lamp.', F(nr(540), 92), 540, 736, t, TB + .66)
    g = prog(t, TB + .6, .15)                              # price tag tied to the handle
    if g > 0:
        sw = 9 * math.exp(-(t - TB - .6) * 1.3) * math.sin((t - TB) * 6); c.save(); c.translate(634, ly - 84); c.rotate(-9 + sw); c.drawLine(0, 0, 0, 150 * g, stroke(INK, .9, 4)); c.translate(0, 150 * g); p = skia.Path(); p.moveTo(-34, 0); p.lineTo(34, 0); p.lineTo(80, 46); p.lineTo(80, 210); p.lineTo(-80, 210); p.lineTo(-80, 46); p.close()
        c.save(); c.translate(6, 12); c.drawPath(p, P((34, 20, 6), .4, MaskFilter=blur(10))); c.restore(); c.drawPath(p, P((226, 178, 52))); c.drawPath(p, stroke(INK, .5, 2)); c.drawCircle(0, 30, 10, P(CREAM)); c.drawCircle(0, 30, 10, stroke(INK, .6, 2)); line(c, 'SOLD', F(nr(760, 20), 52), 0, 124, INK, 1, 2); line(c, 'c. AD 170', F(fell(True), 34), 0, 170, INK, .9); c.restore()


def epi():
    if 'epi' not in V._C:
        from PIL import Image
        a = np.asarray(Image.open(A / 'epi_line.webp').convert('RGBA')); V._C['epi'] = (to_img(a.astype(np.float32)), a.shape[1], a.shape[0])
    return V._C['epi']


def scene_epi(c, t):
    push(c, t, TC + .4, TD - TC, .035, 900)
    plate(c, 10, 'PLATE II', 'Epictetus, from an 1889 edition'); cx, cy = 545, 1290; k = spring(t - TC - .12, 13, .72)
    if k > .01: disc(c, 470, 1190, 400 * k)
    img, w, h = epi(); hh = 770; ww = hh * w / h; z = 1 + .035 * prog(t, TC, 3.4); u = eio(prog(t, TC + .15, .75))
    c.save(); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy); c.save(); c.clipRect(skia.Rect(cx - ww / 2, cy - hh / 2, cx - ww / 2 + ww * u, cy + hh / 2)); put(c, img, cx - ww / 2, cy - hh / 2, ww, hh); c.restore()
    if 0 < u < 1: sparkle(c, cx - ww / 2 + ww * u, cy + 250 * math.sin(t * 26), 46, 1, t * 4, (255, 250, 226))   # the pen of light draws him
    c.restore()
    f = F(nr(540), 88); rise(c, 'It had belonged to', f, 540, 320, t, TC + .3); fb = F(nr(770), 150); q = prog(t, TC + .62, .15)
    if q > 0:
        s = 1 + .8 * (1 - eo(q)); w_ = fb.measureText('Epictetus.'); marker(c, 540 - w_ / 2 - 18, 540 + w_ / 2 + 18, 428, 96, eio(prog(t, TC + .78, .26)), 5, NEON, .88); c.save(); c.translate(540, 430); c.scale(s, s); c.translate(-540, -430); line(c, 'Epictetus.', fb, 540, 476, INK, clamp(q * 2)); c.restore()
    rise(c, 'He hoped the wisdom', F(nr(540), 84), 540, 630, t, TC + .95); rise(c, 'came with it.', F(nr(540), 84), 540, 728, t, TC + 1.05)


def scene_dark(c, t):
    """The lamp in the dark. The flame dies on the word."""
    c.drawImage(void(), 0, 0); ts = TD + .62; on = 1 - eio(prog(t, ts, .14)); lx, ly = 540, 1330
    fl_ = .5 + .05 * math.sin(t * 15); light(c, 932, ly + 90, 1050, fl_ * on, (255, 170, 70)); light(c, 932, ly + 90, 300, .7 * fl_ * on, (255, 190, 90)); b, s, w, h = lampK()[:4]
    if 'lampdark' not in V._C:
        v = lampK()[4]; g = np.array((14, 9, 4)) + (np.array((250, 190, 90)) - np.array((14, 9, 4))) * v[..., None] ** 1.5; xx = np.linspace(0, 1, v.shape[1])[None, :, None]; g = g * (.25 + .95 * xx ** 1.4)
        from PIL import Image
        al = np.asarray(Image.open(A / 'lamp_cut_raw.webp'))[..., 3]; ys, xs = np.nonzero(al > 110); al = al[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; V._C['lampdark'] = (to_img(np.dstack([g, al.astype(np.float32)])), v.shape[1] / v.shape[0])
    L, ar = V._C['lampdark']; hh = 600; ww = hh * ar; put(c, L, lx - ww / 2, ly - hh / 2, ww, hh, .12 + .88 * on); fx, fy = 932, ly + 222
    if on > 0: flame(c, fx, fy, 1.25 * on + .1, t, on)
    for i in range(26):                                    # smoke when it goes out
        q = t - ts - i * .03
        if 0 < q < 1.6: c.drawCircle(fx + 26 * math.sin(q * 3 + i * .5) * q, fy - 40 - 330 * q, 12 + 46 * q, P((190, 170, 140), .07 * (1 - q / 1.6), MaskFilter=blur(14)))
    tq = ts + .1; q = prog(t, tq, .16)
    if q > 0:
        hot = math.exp(-(t - tq) * 3.6); s_ = 1 + 1.2 * (1 - eo(q)); fb = F(nr(770), 205); light(c, 540, 620, 900, .55 * hot); c.save(); c.translate(540, 620); c.scale(s_, s_); c.translate(-540, -620); neon(c, text_path('It didn’t.', fb, 540, 690), clamp(q * 2), hot, 1 + hot); c.restore()
    dust(c, t, 60, 21)


def scene_quote3(c, t):
    c.drawImage(void(), 0, 0); img, w, h = epi()
    if 'epigold' not in V._C:
        from PIL import Image
        a = np.asarray(Image.open(A / 'epi_line.webp').convert('RGBA')).astype(np.float32).copy(); a[..., :3] = (232, 178, 74); V._C['epigold'] = to_img(a)
    z = 1 + .05 * prog(t, TE, 5); hh = 1180 * z; ww = hh * w / h; put(c, V._C['epigold'], 560 - ww / 2, 1060 - hh / 2, ww, hh, .17 * prog(t, TE + .1, .8)); dust(c, t, 70, 22)
    rise(c, 'To an athlete, he’d say:', F(nr(540), 78), 540, 430, t, TE + .25, (226, 214, 190)); f = F(fell(), 142); t0 = TE + .5; words(c, '“Show me', f, 540, 660, t, t0, .09, (250, 244, 232)); words(c, 'your', f, 540, 815, t, t0 + .2, .08, (250, 244, 232)); ta = t0 + .42; q = prog(t, ta, .16)
    if q > 0:
        hot = math.exp(-(t - ta) * 3.4); s = 1 + 1.1 * (1 - eo(q)); c.save(); c.translate(540, 950); c.scale(s, s); c.translate(-540, -950); neon(c, text_path('shoulders.”', F(fell(), 186), 540, 996), clamp(q * 2), hot, 1 + hot); c.restore()
    rise(c, 'Not the weights.', F(nr(540), 78), 540, 1150, t, ta + .3, (226, 214, 190)); tc = ta + .55; sparkle(c, 540, 1232, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3)); line(c, 'EPICTETUS, DISCOURSES 1.4', F(nr(600, 12), 33), 540, 1316, (226, 186, 92), a, 5); line(c, 'tr. George Long', F(fell(True), 40), 540, 1370, (190, 168, 128), a)


def scene_rep1(c, t):
    """'Make it 1.' The counter rolls to 1, waits, and falls back to 0: the hook again."""
    t1 = TF + .5; t2 = DUR - .6; b = eio(prog(t, DUR - .34, .27)); up = prog(t, t1, .34); dn = prog(t, t2, .34)
    if dn > 0: scene_hook3(c, 9., '1', '0', dn, b, 1.)
    else: scene_hook3(c, 9., '0', '1', up, 0., 1.)
    if b < 1:
        a = (1 - prog(t, t2 - .02, .2)) * eo(prog(t, TF + .2, .25)); line(c, 'Today,', F(nr(540), 150), 540, 560 + 30 * (1 - a), INK, a); line(c, 'make it', F(nr(540), 150), 540, 716 + 30 * (1 - a), INK, a); g = math.exp(-max(0, t - t1 - .34) * 3) if t > t1 + .34 else 0
        if g > 0: light(c, 250, 900, 420, .4 * g * (1 - b))
    if b > 0:
        sf = surf(); cc = sf.getCanvas(); cc.clear(skia.Color(0, 0, 0, 0)); receipt(cc, 0.); c.save(); c.translate(0, 0); c.drawImage(snap(sf), 0, (1 - b) * -60, skia.SamplingOptions(), skia.Paint(Alphaf=b)); c.restore()
    if t >= DUR - .035: scene_hookR(c, 99.) if False else None


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hookR, t)
    elif t < TB + .5: a = tear_open(im(scene_hookR, TB - .01), im(scene_lamp, t), (t - TB) / .5, 1060)
    elif t < TC: a = im(scene_lamp, t)
    elif t < TC + .42: a = flip_up(im(scene_lamp, TC), im(scene_epi, t), (t - TC) / .42)
    elif t < TD: a = im(scene_epi, t)
    elif t < TD + .34:                                       # the page goes dark except for the flame
        k = (t - TD) / .34; yy, xx = np.mgrid[0:H // 2, 0:W // 2].astype(np.float32); d = np.sqrt((xx - 432) ** 2 + (yy - 690) ** 2); r = 1300 * (1 - eio(k)); m = up2(np.clip((r - d) / 60, 0, 1)); rim = up2(np.exp(-((d - r) / 34) ** 2)) * .7
        a = np.clip(im(scene_epi, t).astype(np.float32) * m + im(scene_dark, t).astype(np.float32) * (1 - m) + rim * np.array((255, 176, 70), np.float32), 0, 255).astype(np.uint8)
    elif t < TE: a = im(scene_dark, t)
    elif t < TE + .3:
        k = eio((t - TE) / .3); a = np.clip(im(scene_dark, t).astype(np.float32) * (1 - k) + im(scene_quote3, t).astype(np.float32) * k, 0, 255).astype(np.uint8)
    elif t < TF: a = im(scene_quote3, t)
    elif t < TF + .4: a = bloom(im(scene_quote3, t), im(scene_rep1, t), (t - TF) / .4, 540, 950)
    else: a = im(scene_rep1, t)
    return shake(a, t, [(.02, 5), *[(p, 4) for p in PRN[1:4]], (PRN[4], 8), (TB + .42, 9), (TB + TN, 9), (TC + .7, 10), (TD + .8, 20), (TE + 1.0, 18), (TF + .84, 7)])


Cm, Ab, Fm, G7, Eb = (65.41, 98., 130.81, 155.56, 196.), (51.91, 103.83, 130.81, 155.56, 207.65), (43.65, 87.31, 130.81, 174.61, 207.65), (49., 98., 123.47, 146.83, 196.), (77.78, 116.54, 155.56, 196., 233.08)
BED = [(0, TB, Cm, .9), (TB, TC, Eb, 1.), (TC, TD, Ab, 1.), (TD + .7, TE, Fm, .8), (TE, TF, Cm, 1.1), (TF, DUR, G7, .95)]
PULSE = [(0, TB, 4, .7), (TB, TC, 4, .75), (TC, TD, 4, .75), (TE + 1.0, TF + .2, 4, .4), (TF + .2, DUR, 2, .7)]
CUES = [(0., 'hit_soft', 1.2), (0., 'boom', .8), (.01, 'toggle', .5, .7), *[(p + d, s, g, q) for i, p in enumerate(PRN[1:4]) for d, s, g, q in ((0., 'tick2', .5, .8), (.035, 'tick', .34, .7), (.07, 'tick', .3, .75), (.105, 'tick2', .4, .9), (.01, 'paper', .2, 1.2))],
        *[(PRN[4] + j * .03, 'tick', .34, .7 + .02 * j) for j in range(6)], (PRN[4] + .06, 'punch', .9), (PRN[4] + .08, 'coin', .34, .8), (2., 'ink', .34, .85), (2.28, 'tap', .45),
        (TB + .12, 'tear', .7), (TB + .02, 'paper', .3, 1.3), (TB + .46, 'hit_soft', 1., .9), (TB + .48, 'paper_land', .6, .8), (TB + .62, 'drop', .4), *[(TB + .5 + (TN - .5) * (1 - (1 - i / 22) ** .42), 'tick2', .16 + .006 * i, 1.0 + .03 * i) for i in range(22)], (TB + TN, 'punch', .85), (TB + TN, 'coin', .42), (TB + TN + .06, 'coin', .3, 1.25), (TB + TN + .12, 'marker', .26),
        (TC + .18, 'paper', .5, .75), (TC + .2, 'whoosh', .3, .8), (TC + .4, 'paper_land', .5), (TC + .5, 'route', .22, 1.1), (TC + .7, 'hit_soft', 1.), (TC + .7, 'punch', .5), (TC + .9, 'marker', .26, 1.1), (TC + 1.05, 'tap', .4),
        (TD + .2, 'flame', .4), (TD + .12, 'whoosh_low', .3, .7), (TD + .1, 'crackle', .4, .6), (TD + .66, 'snuff', .5), (TD + .73, 'boom', 1.2), (TD + .75, 'hit_big', 1.3, .85), (TD + .74, 'bell', .46, .8),
        (TE + .35, 'whoosh_low', .22, .7), (TE + .93, 'boom', 1.1), (TE + .94, 'hit_soft', 1.1), (TE + .94, 'bell', .42, .9), (TE + 1.0, 'shimmer', .14), (TE + 1.25, 'tap', .4),
        (TF + .2, 'whoosh', .32, .8), (TF + .4, 'paper_land', .5), *[(TF + .5 + j * .055, 'tick2', .3, .8 + .05 * j) for j in range(6)], (TF + .84, 'punch', .9), (TF + .84, 'coin', .4, .9), *[(DUR - .58 + j * .06, 'tick2', .28, 1.1 - .05 * j) for j in range(6)], (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s03_the_lamp', frame, DUR, 's03_the_lamp')
