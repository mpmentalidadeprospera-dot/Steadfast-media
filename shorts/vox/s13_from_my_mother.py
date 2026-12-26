"""Short 13: 'An emperor thanked his mother for this.' (Marcus Aurelius, Meditations I.3, tr. George Long).
Bridge Short for the long f12_thanks. Object: Portrait Bust of a Woman, Rome, mid-2nd century, marble (Art Institute of
Chicago 159136, CC0), cut out with cutout.py; it is only a Roman woman of Marcus's age, never claimed to be anyone.
New transitions: stitch (a seam of gold cross-stitches sweeps across and the new scene sits behind it), wax_scrape (a
stylus blade scrapes the old scene away like wax and piles the curls), veil_rise (a sheer cream gauze rises and the new
scene appears under it) and unravel (the picture comes apart in woven threads, strip by strip). Font effect: the word FROM
stacked down the margin like an item list, each line written by a pen-tip (soft left-to-right reveal with a gold nib);
the gold word 'simplicity' is written by the same pen, then lights up. Key: D major, warm; the dark turn in B minor."""
import vox as V
from vox import *

DUR = 18.6
TB, TC, TD, TE = 3.2, 7.0, 10.6, 15.3                      # emperor + bust, the wax tablet, dark quote, loop
TA = TD + 1.0                                              # the gold word is written and lights up
WAX = (240, 232, 214)


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


def fit(tf, size, s, maxw=930):
    f = F(tf, size)
    while f.measureText(s) > maxw: size -= 2; f = F(tf, size)
    return f


def bustK(): return cut(A / 's13_bust_cut_raw.webp', hatch=.5, contrast=1.05, gamma=.9)


# ---------------------------------------------------------------- the pen: writing that appears left to right under a gold nib
def pen(c, s, f, x, y, k, rgb=INK, a=1., nib=True, glow=1.):
    """Handwriting reveal: the line is written from the left, the last 70 px still fading in, a small gold nib at the edge."""
    if k <= 0: return
    w = f.measureText(s); xe = x - 20 + (w + 90) * k
    c.saveLayer(None, skia.Paint()); c.drawString(s, x, y, f, P(rgb, a))
    g = skia.GradientShader.MakeLinear([skia.Point(xe - 80, 0), skia.Point(xe, 0)], [C((0, 0, 0), 1).toColor(), C((0, 0, 0), 0).toColor()])
    c.drawRect(skia.Rect(x - 60, y - 220, x + w + 160, y + 120), skia.Paint(Shader=g, BlendMode=skia.BlendMode.kDstIn)); c.restore()
    if nib and k < 1:
        ny = y - f.getSize() * .22 + 6 * math.sin(k * 40); c.drawCircle(xe - 34, ny, 18 * glow, P(NEON, .5, MaskFilter=blur(11), BlendMode=skia.BlendMode.kPlus)); c.drawCircle(xe - 34, ny, 5.5, P(HI, .95))


def from_word(c, x, y, a=1., rgb=INK, size=54):
    f = F(nr(800), size); xx = x
    for ch in 'FROM': c.drawString(ch, xx, y, f, P(rgb, a)); xx += f.measureText(ch) + 5


# ---------------------------------------------------------------- hook: the list of thanks
ROWS = [(960, 'my grandfather Verus,', 0), (1105, None, 1), (1250, 'my mother,', 2), (1395, 'my great-grandfather,', 3), (1535, None, 4)]


def hook_text(c, a=1., dy=0.):
    f1 = fit(nr(700), 112, 'An emperor thanked'); line(c, 'An emperor thanked', f1, 540, 285 + dy, INK, a)
    fb = fit(nr(800), 204, 'his mother', 860); w = fb.measureText('his mother'); marker(c, 540 - w / 2 - 14, 540 + w / 2 + 14, 458 + dy, 128, 1., 11, NEON, .86 * a); line(c, 'his mother', fb, 540, 510 + dy, INK, a)
    line(c, 'for this.', F(nr(800), 142), 540, 668 + dy, INK, a)


def scene_hook(c, t, st=None, text=True):
    """st=0 draws the exact frame-0 state: the whole page a little smaller, the marker not yet drawn."""
    c.drawImage(paper(13), 0, 0); live = st is None
    k = min(1.1, spring(t - .02, 22, .5)) if live else 0.; s = .93 + .07 * k
    if live and t > .05: light(c, 540, 1150, 820, .55 * math.exp(-(t - .05) * 5.5))
    c.save(); c.translate(540, 960); c.scale(s, s); c.translate(-540, -960)
    if live: push(c, t, 0, TB, .03, 1100)
    fi = fit(fell(True), 96, 'my great-grandfather,', 660)
    for y, txt, i in ROWS:
        c.drawLine(70, y + 30, 1010, y + 30, stroke(INK, .22, 3))
        if txt is None: line(c, '…', fi, 540, y, INK, .35); continue
        if i == 2 and live: marker(c, 316, 316 + fi.measureText(txt) + 24, y - 26, 104, prog(t, .06, .3), 17, NEON, .85)
        elif i == 2: pass
        from_word(c, 60, y, .95, INK, 58); left(c, txt, fi, 330, y, INK, .95)
    if live: sparkle(c, 330 + fi.measureText('my mother,') + 70, 1215, 34 * spring(t - .3), clamp((t - .3) * 6), (t - .3) * .3)
    c.restore()
    if text: hook_text(c)


# ---------------------------------------------------------------- transition 1: the stitch
def stitch(a, b, k):
    sf = surf(); c = sf.getCanvas(); e = eio(k); xe = lerp(W + 80, -80, e); c.drawImage(to_img(a), 0, 0)
    sm = lambda y: xe + 28 * math.sin(y / 120 + k * 7)
    p = skia.Path(); p.moveTo(sm(0), 0)
    for y in range(0, H + 17, 16): p.lineTo(sm(y), y)
    p.lineTo(W + 120, H); p.lineTo(W + 120, 0); p.close(); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); c.restore()
    q = skia.Path(); q.moveTo(sm(0), 0)
    for y in range(0, H + 17, 16): q.lineTo(sm(y), y)
    c.drawPath(q, P((20, 12, 4), .30, Style=skia.Paint.kStroke_Style, StrokeWidth=30, MaskFilter=blur(14)))
    for y in range(14, H, 38):
        x = sm(y); c.drawLine(x - 22, y - 11, x + 22, y + 11, stroke((150, 96, 16), .55, 9)); c.drawLine(x - 22, y + 11, x + 22, y - 11, stroke((150, 96, 16), .55, 9))
        c.drawLine(x - 22, y - 11, x + 22, y + 11, stroke((238, 188, 62), 1, 6)); c.drawLine(x - 22, y + 11, x + 22, y - 11, stroke((238, 188, 62), 1, 6)); c.drawLine(x - 20, y - 9, x + 6, y + 3, stroke(HI, .8, 2.2))
    yn = H * clamp(k * 1.25 - .1); xn = sm(yn)
    c.save(); c.translate(xn, yn); c.rotate(32); n = skia.Path(); n.moveTo(0, -120); n.lineTo(7, 0); n.lineTo(0, 22); n.lineTo(-7, 0); n.close(); c.drawPath(n, P((210, 200, 180))); c.drawPath(n, stroke(INK, 1, 3)); c.restore()
    return arr(sf)


# ---------------------------------------------------------------- transition 2: the wax scrape
def wax_scrape(a, b, k):
    sf = surf(); c = sf.getCanvas(); e = eio(k); y0 = lerp(-120, H + 120, e); yb = lambda x: y0 + (x - 540) * .10
    c.drawImage(to_img(b), 0, 0); p = skia.Path(); p.moveTo(-20, yb(-20))
    for x in range(-20, W + 41, 20): p.lineTo(x, yb(x))
    p.lineTo(W + 40, H + 300); p.lineTo(-20, H + 300); p.close(); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(a), 0, 0); c.restore()
    r = np.random.default_rng(13)
    g = skia.GradientShader.MakeLinear([skia.Point(0, -40), skia.Point(0, 40)], [C((255, 253, 246)).toColor(), C((226, 210, 176)).toColor(), C((150, 120, 70)).toColor()], [0, .45, 1])
    c.save(); c.translate(0, 0); c.rotate(0)
    for x in range(-40, W + 60, 6):                                                                    # the roll of wax curls the blade pushes
        h = 38 + 16 * math.sin(x / 31 + k * 9) + 10 * r.random(); y = yb(x); c.drawOval(skia.Rect(x - 8, y - h * .5, x + 14, y + h * .55), P((250, 244, 228), 1)); c.drawOval(skia.Rect(x - 8, y - h * .5, x + 14, y + h * .55), stroke((176, 150, 104), .55, 2))
    c.restore()
    c.drawLine(-20, yb(-20) + 24, W + 20, yb(W + 20) + 24, stroke(INK, 1, 20)); c.drawLine(-20, yb(-20) + 15, W + 20, yb(W + 20) + 15, stroke((226, 176, 60), .9, 3))   # the stylus blade
    for i in range(34):
        x = r.uniform(0, W); v = r.uniform(120, 420); tt = clamp(k * 1.2 - .08 - i * .004); y = yb(x) - 20 + (-1) ** i * v * tt * .4 - 160 * tt * (1 - tt); c.drawCircle(x, y, r.uniform(4, 11) * (1 - tt * .5), P((250, 244, 228), 1 - tt))
    return arr(sf)


# ---------------------------------------------------------------- transition 3: the veil rises
def veil_rise(a, b, k):
    sf = surf(); c = sf.getCanvas(); e = eio(k); ye = lerp(H + 160, -300, e); ed = lambda x: ye + 34 * math.sin(x / 120 + k * 7) + 14 * math.sin(x / 37 - k * 12)
    c.drawImage(to_img(a), 0, 0); p = skia.Path(); p.moveTo(-20, ed(-20))
    for x in range(-20, W + 41, 20): p.lineTo(x, ed(x))
    p.lineTo(W + 40, H + 400); p.lineTo(-20, H + 400); p.close(); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0)
    g = skia.GradientShader.MakeLinear([skia.Point(0, ye), skia.Point(0, ye + 760)], [C((250, 244, 228), .92).toColor(), C((250, 244, 228), .4).toColor(), C((250, 244, 228), 0).toColor()], [0, .5, 1])
    c.drawRect(skia.Rect(0, ye - 80, W, ye + 780), skia.Paint(Shader=g))
    for i in range(0, 760, 9): c.drawLine(0, ye + i + 30 * math.sin(i / 40), W, ye + i + 14 * math.sin(i / 25 + 2), stroke((176, 150, 104), .10 * (1 - i / 760), 1.5))   # the weave
    for i in range(0, W, 14): c.drawLine(i, ye - 40, i + 10 * math.sin(i / 50), ye + 740, stroke((176, 150, 104), .06, 1.2))
    c.restore()
    q = skia.Path(); q.moveTo(-20, ed(-20))
    for x in range(-20, W + 41, 20): q.lineTo(x, ed(x))
    c.drawPath(q, stroke((255, 252, 242), 1, 14)); c.drawPath(q, P(NEON, .5, Style=skia.Paint.kStroke_Style, StrokeWidth=34, MaskFilter=blur(14), BlendMode=skia.BlendMode.kPlus))
    return arr(sf)


# ---------------------------------------------------------------- transition 4: the unravel
def unravel(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); ia = to_img(a); n = 66; hh = H / n + 1; r = np.random.default_rng(31); sp = r.uniform(.75, 1.15, n)
    for i in range(n):
        u = eio(clamp((k - i * .0045) / (.58 * sp[i]))); dx = (1 if i % 2 else -1) * (W + 120) * u; y = i * H / n
        if abs(dx) >= W + 20: continue
        c.save(); c.clipRect(skia.Rect(0, y, W, y + hh)); c.drawImage(ia, dx, 0); c.restore()
        if 0 < u < 1: xe = (W + dx) if dx < 0 else dx; c.drawLine(xe, y + hh / 2, xe + (1 if dx < 0 else -1) * (30 + 50 * u), y + hh / 2 + 5 * math.sin(i), stroke((238, 188, 62), .9, 2.4))
    return arr(sf)


# ---------------------------------------------------------------- scene 2: the emperor, the bust
def scene_bust(c, t):
    c.drawImage(paper(15), 0, 0); push(c, t, TB, TC - TB, .035, 1100)
    rise(c, 'Marcus Aurelius,', fit(nr(800), 118, 'Marcus Aurelius,'), 540, 300, t, TB + .3); rise(c, 'emperor of Rome.', fit(nr(560), 92, 'emperor of Rome.'), 540, 410, t, TB + .5)
    drop_note(c, 'Book I: a list of thanks.', 540, 590, -2.2, F(nr(600, 40), 72), t, TB + 1.3, seed=61, h=124)
    k = spring(t - TB - .15, 10, .68)
    if t > TB + .1: put_cut(c, bustK(), 540, 1260 + (1 - k) * 950, 850, 2.2 * math.sin(t * 1.4) * prog(t, TB + 1.4, .6))
    line(c, 'PORTRAIT BUST OF A WOMAN, ROME, MID–2ND CENTURY', F(nr(600, 12), 26), 540, 1722, INK, .75 * prog(t, TB + 1.0, .3), 4)


# ---------------------------------------------------------------- scene 3: the wax tablet and the list
def tablet(c, t):
    fr = skia.Rect(80, 330, 1000, 1560); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(94, 346, 1014, 1576), 40, 40), P((30, 18, 6), .30, MaskFilter=blur(26)))
    c.drawRRect(skia.RRect.MakeRectXY(fr, 36, 36), P((226, 208, 170))); c.drawRRect(skia.RRect.MakeRectXY(fr, 36, 36), stroke(INK, 1, 8))
    wx = skia.Rect(128, 378, 952, 1512); g = skia.GradientShader.MakeLinear([skia.Point(0, 378), skia.Point(0, 1512)], [C((44, 32, 20)).toColor(), C((22, 16, 11)).toColor()])
    c.drawRRect(skia.RRect.MakeRectXY(wx, 18, 18), skia.Paint(Shader=g, AntiAlias=True)); c.drawRRect(skia.RRect.MakeRectXY(wx, 18, 18), stroke((150, 120, 70), .8, 4))
    for y in (520, 1370): c.drawCircle(80, y, 22, P((226, 176, 60))); c.drawCircle(80, y, 22, stroke(INK, 1, 5)); c.drawCircle(80, y, 7, P(INK))


def scene_tablet(c, t):
    c.drawImage(paper(17), 0, 0); push(c, t, TC, TD - TC, .03, 1000); tablet(c, t)
    fi = F(fell(True), 96); fs = F(fell(True), 92)
    ka = eo(prog(t, TC + .3, .22)); from_word(c, 160, 560, ka, WAX, 54); pen(c, 'my mother:', fi, 400, 560, prog(t, TC + .35, .5), WAX)
    for j, w in enumerate(('piety,', 'beneficence,', 'abstinence')):
        t0 = TC + .95 + j * .42; y = 760 + j * 150; c.drawCircle(190, y - 26, 9 * eo(prog(t, t0, .1)), P(NEON, .9)); pen(c, w, fs, 240, y, prog(t, t0, .38), WAX)
    f3 = fit(fell(True), 74, '“…but even from evil thoughts…”', 760); t0 = TC + 2.3; y = 1290
    pen(c, '“…but even from evil thoughts…”', f3, 170, y, prog(t, t0, .8), WAX)
    ks = eio(prog(t, t0 + 1.0, .28)); xs0 = 170 + f3.measureText('“…but even from '); xs1 = 170 + f3.measureText('“…but even from evil thoughts')
    if ks > 0: c.drawLine(xs0, y - 24, xs0 + (xs1 - xs0) * ks, y - 28 + 7 * math.sin(ks * 5), stroke(HI, .9, 5))


# ---------------------------------------------------------------- the dark: the quote and the word the pen writes
def goldbust():
    if 'gbust' not in V._C:
        from PIL import Image
        q = np.asarray(Image.open(A / 's13_bust_cut_raw.webp').convert('RGBA')).astype(np.float32); g = q[..., :3] @ np.array((.3, .59, .11), np.float32); v = np.clip((g - np.percentile(g, 3)) / (np.percentile(g, 99) - np.percentile(g, 3)), 0, 1)
        rgb = np.array((20, 12, 4)) + (np.array((250, 196, 90)) - np.array((20, 12, 4))) * v[..., None] ** 1.5; V._C['gbust'] = (to_img(np.dstack([rgb, q[..., 3]])), q.shape[1] / q.shape[0])
    return V._C['gbust']


def scene_dark(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 60, 33)
    L, ar = goldbust(); hh = 1250 * (1 + .04 * prog(t, TD, 5)); ww = hh * ar; put(c, L, 540 - ww / 2, 1050 - hh / 2, ww, hh, .10 * prog(t, TD + .5, .8) + .13 * eio(prog(t, TA + .5, .6)))
    cl = (250, 244, 232); f = fit(fell(), 100, 'the habits of the rich.”', 900)
    rise(c, '“…', F(fell(), 120), 300, 560, t, TD + .4, cl)
    fg = fit(fell(), 250, 'simplicity', 900); path = text_path('simplicity', fg, 540, 760); k = prog(t, TA - .55, .55)
    if k > 0:
        hot = math.exp(-max(0, t - TA) * 3.2) if t >= TA else 0.; b = path.getBounds(); xe = b.left() - 30 + (b.width() + 80) * k
        c.save(); c.clipRect(skia.Rect(0, 0, xe, H)); light(c, 540, 740, 760, .4 * hot); neon(c, path, clamp(k * 3), hot, 1 + hot); c.restore()
        if k < 1: ny = 760 - fg.getSize() * .3 + 12 * math.sin(k * 30); c.drawCircle(xe, ny, 26, P(NEON, .6, MaskFilter=blur(13), BlendMode=skia.BlendMode.kPlus)); c.drawCircle(xe, ny, 7, P(HI, 1))
    rise(c, 'in my way of living,', f, 540, 910, t, TA + .35, cl); rise(c, 'far removed from', f, 540, 1030, t, TA + .85, cl); rise(c, 'the habits of the rich.”', f, 540, 1150, t, TA + 1.25, cl)
    tc = TA + 2.0; sparkle(c, 540, 1270, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'MARCUS AURELIUS, MEDITATIONS I.3', F(nr(600, 12), 31), 540, 1360, (226, 186, 92), a, 4); line(c, 'tr. George Long', F(fell(True), 40), 540, 1414, (190, 168, 128), a)
    sw = prog(t, TA + 2.0, .9)
    if 0 < sw < 1:
        c.save(); c.rotate(-18); g = skia.GradientShader.MakeLinear([skia.Point(-300 + 1700 * sw, 0), skia.Point(-60 + 1700 * sw, 0)], [C((255, 220, 140), 0).toColor(), C((255, 220, 140), .2).toColor(), C((255, 220, 140), 0).toColor()]); c.drawRect(skia.Rect(-600, -200, 2400, 2400), skia.Paint(Shader=g)); c.restore()


# ---------------------------------------------------------------- the loop: the question sits where the hook was, then rolls back into it
def scene_loop(c, t):
    roll = eio(prog(t, DUR - .5, .42)); scene_hook(c, 0., 0, text=False)
    c.save(); c.clipRect(skia.Rect(0, 150, W, 780))
    if roll < 1:
        a = eo(prog(t, TE + .35, .25)); dy = -600 * roll; s = 1 + .5 * (1 - eo(prog(t, TE + .35, .16)))
        c.save(); c.translate(540, 310 + dy); c.scale(s, s); c.translate(-540, -310 - dy); line(c, 'Who taught you', fit(nr(800), 130, 'Who taught you', 900), 540, 340 + dy, INK, a); c.restore()
        f2 = fit(nr(800), 128, 'to live on less?', 900); w = f2.measureText('to live on less?'); marker(c, 540 - w / 2 - 18, 540 + w / 2 + 18, 505 + dy, 118, eio(prog(t, TE + 1.05, .3)), 23, NEON, .85)
        line(c, 'to live on less?', f2, 540, 540 + dy + 30 * (1 - eo(prog(t, TE + .85, .25))), INK, eo(prog(t, TE + .85, .25)))
    if roll > 0: hook_text(c, 1., 600 * (1 - roll))
    c.restore()


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .6: a = stitch(im(scene_hook, TB - .01), im(scene_bust, t), (t - TB) / .6)
    elif t < TC: a = im(scene_bust, t)
    elif t < TC + .5: a = wax_scrape(im(scene_bust, TC), im(scene_tablet, t), (t - TC) / .5)
    elif t < TD: a = im(scene_tablet, t)
    elif t < TD + .6: a = veil_rise(im(scene_tablet, TD), im(scene_dark, t), (t - TD) / .6)
    elif t < TE: a = im(scene_dark, t)
    elif t < TE + .5: a = unravel(im(scene_dark, t), im(scene_loop, t), (t - TE) / .5)
    else: a = im(scene_loop, t)
    return shake(a, t, [(.08, 8), (TB + .6, 6), (TB + 1.3, 5), (TC + .5, 6), (TC + 2.3, 4), (TD + .6, 5), (TA, 12), (TE + .5, 6), (TE + .35, 5)])


def _cloth(): import mixer as M; return M.mixn((M.filt(M.load('transition/kenney-interface-scroll-001.ogg'), 250, 3500), .9, 0), (M.filt(M.pitch(M.load('kit/whoosh.ogg'), .6), 100, 1200), .5, .04))


def _bell(): import mixer as M; return M.mixn((M.pitch(M.load('ding/fs-571513-soft-notifications-bell-ding-d.ogg'), .75), 1., 0), (M.pitch(M.load('ding/fs-349504-triangle-open-04.ogg'), .5), .5, .01))


def _thread(): import mixer as M; return M.filt(M.fade(M.pitch(M.load('transition/fs-850347-swipe-various.ogg'), 1.3)[int(.1 * M.SR):int(.9 * M.SR)], .02, .2), 2000, 9500)


def _scrape(): import mixer as M; return M.mixn((M.filt(M.pitch(M.load('transition/fs-816262-broomstick-whoosh-3-quiet-okm1.ogg'), 1.1), 900, 7000), 1., 0), (M.filt(M.load('transition/kenney-interface-scroll-002.ogg'), 1200, 8000), .5, .05))


def _scribble(): import mixer as M; return M.mixn(*[(M.filt(M.pitch(M.load('tick/fs528561.ogg'), 1.5 + .12 * (j % 4)), 1200, 9000), .55, j * .05) for j in range(10)])


BANK_EXTRA = {'cloth_soft': _cloth, 'bell_warm': _bell, 'thread': _thread, 'scrape': _scrape, 'scribble': _scribble}
Dmaj, Gmaj, A7, Bmin = (73.42, 110., 146.83, 185., 220.), (49., 98., 146.83, 196., 246.94), (55., 110., 138.59, 164.81, 196.), (61.74, 123.47, 146.83, 185., 246.94)
BED = [(0, TB, Dmaj, .9), (TB, TC, Gmaj, 1.), (TC, TD, A7, .95), (TD + .9, TA + .3, Bmin, 1.05), (TA + .3, TE, Dmaj, 1.1), (TE, DUR, A7, .9)]
PULSE = [(0, TB, 4, .7), (TB, TC, 6, .7), (TC, TD, 4, .7), (TA, TE, 2, .4), (TE, DUR, 4, .6)]
CUES = [(0., 'bell_warm', 1.0), (0., 'hit_soft', .85), (.02, 'boom', .45), (.07, 'marker', .35), (.15, 'shimmer', .2, 1.3), (.25, 'tick', .2, .8), (.5, 'riser2', .25),
        (TB - .06, 'cloth_soft', .5), (TB, 'thread', .55), (TB + .05, 'whoosh_low', .3, .8), *[(TB + .1 + j * .07, 'tick', .14, 1.3 + .1 * (j % 3)) for j in range(7)], (TB + .6, 'hit_soft', .7),
        (TB + .3, 'tap', .2), (TB + 1.3, 'paper_land', .55), (TB + 1.55, 'bell', .2, 1.3), (TB + 3.0, 'whoosh_low', .15, .7),
        (TC - .08, 'scrape', .7), (TC + .1, 'whoosh_low', .25, .6), (TC + .5, 'hit_soft', .6), (TC + .35, 'scribble', .25), (TC + .95, 'scribble', .22, 1.05), (TC + 1.37, 'scribble', .22, .95), (TC + 1.79, 'scribble', .22, 1.1), (TC + 2.3, 'scribble', .3, .9),
        (TC + 3.3, 'tap', .35, .7), (TD - .1, 'cloth_soft', .6, .9), (TD + .05, 'riser2', .25), (TD + .55, 'sub', .8), (TD + .56, 'hit_soft', .6, .7),
        (TA - .55, 'scribble', .32, .8), (TA - .01, 'boom', 1.2), (TA, 'hit_big', 1.2, .85), (TA + .01, 'bell_warm', .6, .9), (TA + .1, 'shimmer', .2), (TA + 1.0, 'tap', .35), (TA + 2.0, 'shimmer', .14),
        (TE - .1, 'thread', .5, .9), (TE + .05, 'cloth_soft', .5), (TE + .3, 'punch', .55), (TE + .5, 'hit_soft', .65), (TE + .85, 'tap', .4), (TE + 1.05, 'marker', .3),
        (DUR - .5, 'whoosh', .3, .9), (DUR - .4, 'click', .3, .5), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s13_from_my_mother', frame, DUR, 's13_from_my_mother')
