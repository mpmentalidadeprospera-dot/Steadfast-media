"""Short 14: 'An emperor thanked heaven for what he couldn't do.' (Marcus Aurelius, Meditations I.17, tr. George Long).
Bridge Short for the long f12_thanks. Object: a reed pen and a bronze inkwell DRAWN IN INK (no CC0/PD photo of a Roman
inkwell was in the acervo). New transitions: pen_lines (a pen fills the page with ruled passes and the new scene is inside
the ink), line_bands (ten ruled lines of the page slide out like crossed handwriting), scrawl (a furious cross-out turns
the page black) and blot (a splash opens a hole of paper in the dark). Font effect: the quote is WRITTEN by the pen, left to
right, with a gold star for a nib; the gold word 'not' lands like a stamp; 'more proficiency' (what he did not get) then fades
to a ghost while the thanks stays. Pattern: a page of handwriting fills row by row until he would have been 'completely
engaged'. Key: G major (warm hook) -> E minor -> F# seventh -> B minor, lifting to B major on the gold word."""
import vox as V
from vox import *

DUR = 18.8
TB, TC, TD, TE = 3.2, 7.4, 10.8, 15.6                      # thanks list, the page fills, dark quote, loop
TA = TD + 1.9                                              # the gold word lands
IX, IY, IS = 540, 1400, 1.5                                # the inkwell on the hook


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


def fit(tf, size, s, maxw=930):
    f = F(tf, size)
    while f.measureText(s) > maxw: size -= 2; f = F(tf, size)
    return f


# ---------------------------------------------------------------- the pen and the inkwell, drawn in ink
def inkwell(c, x, y, s=1., a=1.):
    """A squat bronze inkwell: hatched body, a gold band, the black ink in the mouth."""
    body = skia.Path(); body.moveTo(x - 118 * s, y - 130 * s); body.cubicTo(x - 118 * s, y - 70 * s, x - 190 * s, y - 80 * s, x - 190 * s, y - 10 * s); body.lineTo(x - 190 * s, y + 130 * s); body.cubicTo(x - 190 * s, y + 200 * s, x + 190 * s, y + 200 * s, x + 190 * s, y + 130 * s)
    body.lineTo(x + 190 * s, y - 10 * s); body.cubicTo(x + 190 * s, y - 80 * s, x + 118 * s, y - 70 * s, x + 118 * s, y - 130 * s); body.close()
    c.drawOval(skia.Rect(x - 230 * s, y + 150 * s, x + 250 * s, y + 230 * s), P((40, 26, 10), .26 * a, MaskFilter=blur(16 * s)))
    c.drawPath(body, P((250, 244, 228), a)); c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect(x - 200 * s, y - 20 * s, x + 200 * s, y + 50 * s), P((226, 178, 52), .92 * a))
    for i in range(18): xx = x + (40 + i * 9) * s; c.drawLine(xx, y - 140 * s, xx - 6 * s, y + 220 * s, stroke(INK, .42 * a, 2.6 * s))
    for i in range(14): xx = x - (150 - i * 8) * s; c.drawLine(xx, y + 60 * s, xx + 4 * s, y + 215 * s, stroke(INK, .22 * a, 2.2 * s))
    g = skia.GradientShader.MakeLinear([skia.Point(x - 190 * s, 0), skia.Point(x + 190 * s, 0)], [C((255, 255, 250), .55 * a).toColor(), C((255, 255, 250), 0).toColor(), C((20, 12, 4), .32 * a).toColor()], [0, .45, 1]); c.drawPaint(skia.Paint(Shader=g)); c.restore()
    for dy in (-20, 50): c.drawOval(skia.Rect(x - 190 * s, y + (dy - 12) * s, x + 190 * s, y + (dy + 12) * s), stroke(INK, .55 * a, 3 * s))
    c.drawPath(body, stroke(INK, .95 * a, 7 * s))
    c.drawOval(skia.Rect(x - 138 * s, y - 160 * s, x + 138 * s, y - 100 * s), P((250, 244, 228), a)); c.drawOval(skia.Rect(x - 138 * s, y - 160 * s, x + 138 * s, y - 100 * s), stroke(INK, .95 * a, 7 * s))
    c.drawOval(skia.Rect(x - 98 * s, y - 149 * s, x + 98 * s, y - 111 * s), P(INK, a)); c.drawOval(skia.Rect(x - 70 * s, y - 142 * s, x - 14 * s, y - 130 * s), P((255, 236, 170), .55 * a))


def pen(c, x, y, s=1., ang=68., L=300., a=1.):
    """A reed pen: tip at (x, y), leaning up and to the right; the tip is stained black."""
    r = math.radians(ang); dx, dy = math.cos(r), -math.sin(r); x1, y1 = x + L * s * dx, y + L * s * dy
    c.drawLine(x + 3 * s, y + 5 * s, x1 + 3 * s, y1 + 5 * s, stroke((40, 26, 10), .22 * a, 30 * s, MaskFilter=blur(8 * s)))
    c.drawLine(x, y, x1, y1, stroke(INK, a, 31 * s)); c.drawLine(x, y, x1, y1, stroke((226, 178, 52), a, 21 * s))
    for i in range(9): u = .18 + i * .09; px, py = x + L * s * dx * u, y + L * s * dy * u; c.drawLine(px - 11 * s, py + 5 * s, px + 11 * s, py - 5 * s, stroke(INK, .5 * a, 2.4 * s))
    c.drawLine(x, y, x + 120 * s * dx, y + 120 * s * dy, stroke(INK, a, 21 * s))


def splat(c, x, y, k, seed=5):
    """Ink flung out of the well: a spiked pool and drops that keep flying."""
    if k <= 0: return
    r = np.random.default_rng(seed); n = 30; R = 330 * eo(k); p = skia.Path()
    for i in range(n * 2):
        an = i * math.pi / n; rr = R * (1.0 if i % 2 == 0 else .55) * (.62 + .38 * r.random()); px, py = x + rr * math.cos(an), y + rr * .86 * math.sin(an) - 60
        p.moveTo(px, py) if i == 0 else p.lineTo(px, py)
    p.close(); c.drawPath(p, P(INK, .96, MaskFilter=blur(2))); c.drawCircle(x, y - 60, R * .62, P(INK, 1))
    for i in range(18):
        an = r.uniform(0, 2 * math.pi); d = R * r.uniform(1.0, 1.34) * eo(k); c.drawCircle(x + d * math.cos(an), y - 60 + d * .86 * math.sin(an), r.uniform(7, 24) * (1 - .4 * k), P(INK, .95))


# ---------------------------------------------------------------- hook: the inkwell jumps
def hook_text(c, a=1., dy=0.):
    f1 = fit(nr(700), 108, 'An emperor thanked'); line(c, 'An emperor thanked', f1, 540, 270 + dy, INK, a)
    f2 = fit(nr(700), 108, 'heaven for what he'); line(c, 'heaven for what he', f2, 540, 392 + dy, INK, a)
    fb = fit(nr(800), 188, "couldn't do.", 880); w = fb.measureText("couldn't do."); marker(c, 540 - w / 2 - 14, 540 + w / 2 + 14, 556 + dy, 128, 1., 14, NEON, .86 * a); line(c, "couldn't do.", fb, 540, 610 + dy, INK, a)


def scene_hook(c, t, st=None, text=True):
    """st=0 draws the exact frame-0 state: the pen lifted, no splash, no camera move."""
    c.drawImage(paper(13), 0, 0); live = st is None
    jab = spring(t - .03, 24, .45) if live else 0.
    if live: c.save(); push(c, t, 0, TB, .03, 1200)
    if live and jab > 0: splat(c, IX, IY - 40, clamp(jab * 1.05))
    inkwell(c, IX, IY, IS)
    lift = 150 * (1 - min(1., jab * 1.2)) * IS + (6 * math.sin(t * 2.5) if live else 0)
    pen(c, IX + 22 * IS, IY - 140 * IS - lift, IS, 68, 215)
    if live: light(c, IX, IY - 150, 600, .45 * math.exp(-max(0, t - .06) * 6) * (t > .05))
    if live: c.restore()
    if text: hook_text(c)


# ---------------------------------------------------------------- transition 1: a pen fills the page with ruled passes
def _pen_path():
    rows = [180, 480, 780, 1080, 1380, 1740]; pts = []
    for i, y in enumerate(rows):
        xs = np.linspace(-140, W + 140, 36); xs = xs if i % 2 == 0 else xs[::-1]
        pts += [(float(x), y + 34 * math.sin(x / 85 + i * 1.7)) for x in xs]
        if i < len(rows) - 1:
            ym = (y + rows[i + 1]) / 2; sg = 1 if i % 2 == 0 else -1; xe = xs[-1]; hh = (rows[i + 1] - y) / 2
            pts += [(float(xe + sg * 90 * math.sin(u)), float(ym - hh * math.cos(u))) for u in np.linspace(.15, math.pi - .15, 8)]
    return pts


def pen_lines(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); pts = _pen_path(); n = max(2, int(len(pts) * eio(k)))
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:n]]
    c.drawPath(p, stroke(INK, 1, 452)); sh = to_img(b).makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.FilterMode.kLinear))
    c.drawPath(p, skia.Paint(Shader=sh, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=412, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
    qx, qy = pts[n - 1]; c.save(); c.translate(qx, qy); pen(c, 0, 0, 1.1, 62, 300); c.restore()
    return arr(sf)


# ---------------------------------------------------------------- transition 2: ten ruled lines slide out
def line_bands(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); n = 10; hb = H / n; ia = to_img(a)
    for i in range(n):
        u = eio(clamp((k - i * .05) / .55)); off = (-1 if i % 2 == 0 else 1) * (W + 40) * u
        if u >= 1: continue
        c.save(); c.clipRect(skia.Rect(0, i * hb, W, (i + 1) * hb + 1)); c.translate(off, 0); c.drawRect(skia.Rect(-10, i * hb - 20, W + 10, (i + 1) * hb + 20), P((20, 12, 4), .30, MaskFilter=blur(14)))
        c.drawImage(ia, 0, 0); c.drawLine(0, (i + 1) * hb - 3, W, (i + 1) * hb - 3, stroke(INK, .85, 5)); c.drawLine(0, i * hb + 3, W, i * hb + 3, stroke(INK, .5, 3)); c.restore()
    return arr(sf)


# ---------------------------------------------------------------- transition 3: the cross-out
def scrawl(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); pts = []
    for i in range(15): pts.append((-70. if i % 2 == 0 else W + 70., -60. + i * (H + 120) / 14 + 18 * math.sin(i * 2.1)))
    n = 1 + k / .62 * (len(pts) - 1); full = int(n); p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:min(full, len(pts) - 1) + 1]: p.lineTo(*q)
    if full < len(pts) - 1: f = n - full; p0, p1 = pts[full], pts[full + 1]; p.lineTo(lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f))
    c.drawPath(p, stroke(INK, .98, 330, MaskFilter=blur(2))); c.drawPath(p, stroke((60, 44, 24), .4, 14))
    if k > .5: c.drawImage(to_img(b), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=clamp((k - .5) / .5)))
    return arr(sf)


# ---------------------------------------------------------------- transition 4: a splash opens a hole of paper in the dark
def blot(a, b, k, cx=540, cy=1010):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); R = lerp(30, 1900, eio(k) ** 1.1); p = skia.Path(); r = np.random.default_rng(9)
    for i in range(121):
        an = i * 2 * math.pi / 120; rr = R * (1 + .13 * math.sin(5 * an + 1) + .08 * math.sin(9 * an + 2) + .05 * math.sin(17 * an + k * 6))
        p.moveTo(cx + rr * math.cos(an), cy + rr * math.sin(an)) if i == 0 else p.lineTo(cx + rr * math.cos(an), cy + rr * math.sin(an))
    p.close(); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); c.restore()
    c.drawPath(p, stroke(INK, .95, 26 * (1 - k) + 5)); c.drawPath(p, P(NEON, .6 * (1 - k), Style=skia.Paint.kStroke_Style, StrokeWidth=38, MaskFilter=blur(16), BlendMode=skia.BlendMode.kPlus))
    for i in range(16):
        an = r.uniform(0, 2 * math.pi); d = R * r.uniform(1.12, 1.4); c.drawCircle(cx + d * math.cos(an), cy + d * math.sin(an), r.uniform(5, 20) * (1 - k * .5), P(INK, .9 * (1 - k)))
    return arr(sf)


# ---------------------------------------------------------------- the thanks list
def scene_thanks(c, t):
    c.drawImage(paper(15), 0, 0); push(c, t, TB, TC - TB, .03, 1100)
    rise(c, 'He thanks the gods for:', fit(nr(700), 92, 'He thanks the gods for:'), 540, 300, t, TB + .3)
    fn = F(nr(600, 40), 80); drop_note(c, 'Good teachers.', 520, 500, -2.5, fn, t, TB + 1.15, seed=61, h=124)
    drop_note(c, 'Not getting better at poetry.', 560, 690, 2.5, fit(nr(600, 40), 70, 'Not getting better at poetry.', 800), t, TB + 2.0, seed=63, h=128)
    k = spring(t - TB - .1, 10, .7); wob = 2.5 * math.sin(t * 1.6) * prog(t, TB + 1.2, .6)
    if t > TB + .05: c.save(); c.translate(0, (1 - k) * 800); inkwell(c, 540, 1400, 1.12); pen(c, 540 + 17, 1400 - 125 * 1.12 - 6 * math.sin(t * 2.2), 1.12, 68 + wob); c.restore()
    line(c, 'PEN AND INKWELL, DRAWN IN INK', F(nr(600, 12), 28), 540, 1680, INK, .75 * prog(t, TB + 1.1, .3), 4)


# ---------------------------------------------------------------- the page that fills
def scribble(c, x0, x1, y, k, seed, w=5.):
    """One row of handwriting: wavy words with gaps; k = how much of the row is written."""
    r = np.random.default_rng(seed); x = x0; pts = []; gap = False
    while x < x1:
        step = r.uniform(18, 46) if not gap else r.uniform(18, 34); n = max(2, int(step / 6))
        if not gap:
            for j in range(n): xx = x + step * j / n; pts.append((xx, y + 11 * math.sin(xx * .55 + seed) * r.uniform(.5, 1.2)))
        else: pts.append(None)
        x += step; gap = (r.random() < .22) if not gap else False
    lim = x0 + (x1 - x0) * k; seg = []
    for q in pts + [None]:
        if q is None or q[0] > lim:
            if len(seg) > 1:
                p = skia.Path(); p.moveTo(*seg[0]); [p.lineTo(*s) for s in seg[1:]]; c.drawPath(p, stroke(INK, .9, w))
            seg = []
            if q is not None and q[0] > lim: break
        else: seg.append(q)
    return lim


def scene_page(c, t):
    c.drawImage(paper(17), 0, 0); push(c, t, TC, TD - TC, .03, 1000)
    f = fit(nr(800), 124, 'Rhetoric. Poetry.'); rise(c, 'Rhetoric. Poetry.', f, 540, 300, t, TC + .3)
    rise(c, 'He might have been', fit(nr(560), 84, 'He might have been'), 540, 430, t, TC + .85)
    q = prog(t, TC + 1.2, .3); fq = fit(fell(), 96, '“completely engaged.”', 900)
    if q > 0:
        w = fq.measureText('“completely engaged.”'); marker(c, 540 - w / 2 - 12, 540 + w / 2 + 12, 560, 96, eio(prog(t, TC + 1.3, .35)), 17, NEON, .85); line(c, '“completely engaged.”', fq, 540, 590, INK, eo(q))
    c.save(); c.translate(540, 1130); c.rotate(-1.8); c.translate(-540, -1130); sh = skia.Rect(170, 720, 910, 1540)
    c.drawRect(skia.Rect(184, 740, 924, 1560), P((30, 18, 6), .34, MaskFilter=blur(24))); c.drawRect(sh, P((252, 248, 238))); c.drawRect(sh, stroke((206, 190, 160), .7, 2))
    nrow = 14; t0 = TC + .75; end = None
    for i in range(nrow):
        k = prog(t, t0 + i * .17, .17)
        if k > 0: lim = scribble(c, 214, 872, 790 + i * 54, k, 100 + i); end = (lim, 790 + i * 54) if k < 1 else end
    if end is not None and t < t0 + nrow * .17 + .05: pen(c, end[0], end[1], .62, 64, 240)
    c.restore()


# ---------------------------------------------------------------- the dark: the quote written by the pen
def penline(c, parts, f, cx, y, t, t0, dur, rgb, star=True):
    """A line written left to right by the pen; parts = [(text, alpha)]; a gold star rides on the nib."""
    k = eio(prog(t, t0, dur))
    if k <= 0: return
    sp = [f.measureText(s) for s, _ in parts]; tot = sum(sp); x0 = cx - tot / 2; xf = x0 + (tot + 24) * k
    c.save(); c.clipRect(skia.Rect(0, y - f.getSize() * 1.1, xf, y + f.getSize() * .5)); x = x0
    for (s, al), w in zip(parts, sp): c.drawString(s, x, y, f, P(rgb, al)); x += w
    c.restore()
    if star and k < 1: sparkle(c, xf, y - f.getSize() * .28, 24 + 8 * math.sin(t * 30), 1, t * 5)


def scene_dark(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 60, 31); f = F(fell(), 90); cl = (250, 244, 232)
    penline(c, [('“…that I did', 1.)], f, 540, 540, t, TD + .6, .75, cl)
    q = prog(t, TA, .16)
    if q > 0:
        hot = math.exp(-(t - TA) * 3.2); s = 1 + 1.1 * (1 - eo(q)); c.save(); c.translate(540, 760); c.scale(s, s); c.translate(-540, -760)
        light(c, 540, 760, 800, .5 * hot); neon(c, text_path('not', fit(fell(), 290, 'not', 760), 540, 840), clamp(q * 2), hot, 1 + hot); c.restore()
    g = clamp(1 - .72 * eio(prog(t, TA + 2.05, .8)))
    penline(c, [('make ', 1.), ('more proficiency', g)], f, 540, 985, t, TA + .2, .6, cl)
    penline(c, [('in rhetoric, poetry,', 1.)], f, 540, 1095, t, TA + .75, .6, cl)
    penline(c, [('and the other studies…”', 1.)], f, 540, 1205, t, TA + 1.3, .65, cl)
    tc = TA + 1.95; a = eo(prog(t, tc + .05, .3)); sparkle(c, 540, 1300, 26 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25)
    line(c, 'MARCUS AURELIUS, MEDITATIONS I.17', F(nr(600, 12), 31), 540, 1390, (226, 186, 92), a, 4); line(c, 'tr. George Long', F(fell(True), 40), 540, 1444, (190, 168, 128), a)
    sw = prog(t, TA + 1.4, .9)
    if 0 < sw < 1:
        c.save(); c.rotate(-18); g2 = skia.GradientShader.MakeLinear([skia.Point(-300 + 1700 * sw, 0), skia.Point(-60 + 1700 * sw, 0)], [C((255, 220, 140), 0).toColor(), C((255, 220, 140), .2).toColor(), C((255, 220, 140), 0).toColor()]); c.drawRect(skia.Rect(-600, -200, 2400, 2400), skia.Paint(Shader=g2)); c.restore()


# ---------------------------------------------------------------- the loop: the question sits where the hook was, then rolls back into it
def scene_loop(c, t):
    roll = eio(prog(t, DUR - .5, .42)); scene_hook(c, 0., 0, text=False)
    c.save(); c.clipRect(skia.Rect(0, 150, W, 760))
    if roll < 1:
        a = eo(prog(t, TE + .35, .25)); dy = -560 * roll; fb = fit(nr(800), 122, 'What are you glad', 900); s = 1 + .5 * (1 - eo(prog(t, TE + .35, .16)))
        c.save(); c.translate(540, 300 + dy); c.scale(s, s); c.translate(-540, -300 - dy); line(c, 'What are you glad', fb, 540, 330 + dy, INK, a); c.restore()
        f2 = fit(nr(800), 126, "you're NOT good at?", 900); w = f2.measureText("you're NOT good at?"); marker(c, 540 - w / 2 - 18, 540 + w / 2 + 18, 505 + dy, 118, eio(prog(t, TE + 1.05, .3)), 23, NEON, .85)
        line(c, "you're NOT good at?", f2, 540, 540 + dy + 30 * (1 - eo(prog(t, TE + .85, .25))), INK, eo(prog(t, TE + .85, .25)))
    if roll > 0: hook_text(c, 1., 560 * (1 - roll))
    c.restore()


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .62: a = pen_lines(im(scene_hook, TB - .01), im(scene_thanks, t), (t - TB) / .62)
    elif t < TC: a = im(scene_thanks, t)
    elif t < TC + .75: a = line_bands(im(scene_thanks, TC), im(scene_page, t), (t - TC) / .75)
    elif t < TD: a = im(scene_page, t)
    elif t < TD + .55: a = scrawl(im(scene_page, TD), im(scene_dark, t), (t - TD) / .55)
    elif t < TE: a = im(scene_dark, t)
    elif t < TE + .5: a = blot(im(scene_dark, t), im(scene_loop, t), (t - TE) / .5)
    else: a = im(scene_loop, t)
    return shake(a, t, [(.05, 12), (TB + .62, 7), (TB + 1.15, 5), (TB + 2.0, 5), (TC + .75, 6), (TD + .3, 9), (TA, 18), (TE + .5, 7), (TE + .35, 5)])


def _scratch():
    import mixer as M; x = M.pitch(M.load('transition/fs-702773-swipe-wav.ogg'), 1.5); return M.fade(M.filt(x[:int(.34 * M.SR)], 2000, 9500), .01, .08)


def _drip():
    import mixer as M; return M.mixn((M.pitch(M.load('pop/kenney-interface-drop-001.ogg'), .72), 1., 0), (M.pitch(M.load('ding/kenney-interface-glass-001.ogg'), 1.35), .22, .015))


def _splat():
    import mixer as M; return M.mixn((M.pitch(M.load('pop/fs-447910-plop.ogg'), .6), 1., 0), (M.filt(M.load('kit/whoosh.ogg'), 200, 3200), .5, 0), (M.filt(M.pitch(M.load('impact/kenney-impact-impactsoft-heavy-001.ogg'), .6), None, 700), .7, 0))


BANK_EXTRA = {'scratch': _scratch, 'drip': _drip, 'splat': _splat}
G7, Em, F7, Bm, BM, D7 = (49., 98., 146.83, 196., 246.94), (82.41, 123.47, 164.81, 196., 246.94), (92.5, 138.59, 185., 233.08, 277.18), (61.74, 123.47, 185., 246.94, 293.66), (61.74, 123.47, 185., 246.94, 311.13), (73.42, 146.83, 185., 220., 261.63)
BED = [(0, TB, G7, .9), (TB, TC, Em, 1.), (TC, TD, F7, 1.), (TD + .9, TA, Bm, 1.05), (TA, TE, BM, 1.1), (TE, DUR, D7, .9)]
PULSE = [(0, TB, 4, .7), (TB, TC, 6, .7), (TC, TD, 4, .75), (TA, TE, 2, .4), (TE, DUR, 4, .6)]
CUES = [(.03, 'splat', 1.0), (0., 'hit_soft', .9), (.02, 'boom', .5), (.1, 'drip', .3, 1.2), (.25, 'drip', .25, .9),
        (TB - .06, 'paper', .5), *[(TB + .02 + j * .09, 'scratch', .38, .9 + .08 * (j % 3)) for j in range(6)], (TB + .03, 'whoosh_low', .35, .7), (TB + .6, 'hit_soft', .8),
        (TB + 1.15, 'paper_land', .55), (TB + 2.0, 'paper_land', .5, 1.1), (TB + 2.25, 'drip', .3, 1.0), (TB + 2.5, 'bell', .2, 1.3),
        (TC - .08, 'paper', .55, .9), (TC + .03, 'whoosh', .3, .8), *[(TC + .1 + i * .05, 'tick', .14, .8 + .04 * i) for i in range(10)], (TC + .75, 'hit_soft', .6),
        *[(TC + .75 + i * .17, 'scratch', .2, .95 + .05 * (i % 3)) for i in range(14)], (TC + .85, 'paper_land', .3, 1.2), (TC + 1.3, 'marker', .3),
        (TD - .05, 'scratch', .6, .8), (TD + .08, 'scratch', .6, .9), (TD + .21, 'scratch', .6, 1.0), (TD + .3, 'sub', .8), (TD + .32, 'tap', .5, .6), (TD + .4, 'whoosh_low', .2, .5),
        (TD + .6, 'scratch', .3, 1.1), (TA - .01, 'boom', 1.2), (TA, 'hit_big', 1.2, .85), (TA + .01, 'bell', .45, .9), (TA + .1, 'shimmer', .16), (TA + .2, 'scratch', .3, 1.0), (TA + .75, 'scratch', .3, .95), (TA + 1.3, 'scratch', .3, 1.05),
        (TA + 2.05, 'drip', .3, .8), (TA + 2.7, 'shimmer', .12),
        (TE - .35, 'riser2', .3), (TE + .02, 'splat', .7, .9), (TE + .05, 'shimmer', .35, 1.2), (TE + .35, 'punch', .6), (TE + .5, 'hit_soft', .7), (TE + .85, 'tap', .4), (TE + 1.05, 'marker', .3),
        (DUR - .5, 'whoosh', .3, .9), (DUR - .4, 'click', .3, .5), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s14_his_limits', frame, DUR, 's14_his_limits')
