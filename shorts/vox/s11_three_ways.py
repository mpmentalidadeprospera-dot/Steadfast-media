"""Short 11: 'Your year left you in 3 ways. Which one?' (Seneca, Letter 1.1: forced from you / filched away / slipped from your hands).
Bridge Short 1 for the long f11_audit. Object: a counting frame (abacus) DRAWN IN INK with three rods = three columns, no museum
photo exists in the open catalogue, so the caption says it is a drawing. New transitions: bead_sweep (rods of gold beads push the
old page away row by row), ledger_rule (ruled lines draw and each ledger row opens onto the new scene), slat_flip (nine slats turn
over like beads on a rod) and sum_line (a gold double line is drawn under the sum and the page splits along it). Font effect: the
words FORCED / FILCHED / SLIPPED fall as gold bead-pills onto the rods and the beads under each one are counted off; the one gold
word 'slipped' slides down a gold rod. Pattern: three '?' on the frame, then three words in the same three places.
Key: G minor, going through C minor and D7, resolving upward to G major on the gold word."""
import vox as V
from vox import *

DUR = 19.0
TB, TC, TD, TE = 3.2, 7.4, 11.0, 16.0                      # the ledger, Seneca, dark quote, loop
TA = TD + 2.45                                             # the gold word lands
RODX = (-330, 0, 330)                                      # three rods = three columns (frame local coordinates)
ABX, ABY = 540, 1190                                       # frame centre on the hook and on the ledger scene
WORDS = ('FORCED', 'FILCHED', 'SLIPPED')
BEAD_R = 50
BT0, BDT = .06, .1                                         # the hook cascade: first bead, seconds between beads
PILL = [TB + .85 + .55 * j for j in range(3)]              # the three words land on their rods
CNT = [p + .45 for p in PILL]                              # the beads under each word are counted off after it lands


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


def fit(tf, size, s, maxw=930):
    f = F(tf, size)
    while f.measureText(s) > maxw: size -= 2; f = F(tf, size)
    return f


# ---------------------------------------------------------------- the counting frame, drawn in ink
def ytop(k): return -180 + 100 * (4 - k)                   # the k-th counted bead rests here at the top ...
def ybot(k): return 330 - 100 * k                          # ... and here at the bottom


def bead(c, x, y, r=BEAD_R, a=1.):
    c.drawOval(skia.Rect(x - r * .9 + 6, y + r * .72, x + r * .9 + 6, y + r * 1.02), P((40, 26, 10), .26 * a, MaskFilter=blur(7)))
    g = skia.GradientShader.MakeRadial(skia.Point(x - r * .3, y - r * .38), r * 1.5, [C((255, 240, 186), a).toColor(), C((232, 184, 48), a).toColor(), C((140, 92, 16), a).toColor()], [0, .5, 1])
    c.drawCircle(x, y, r, skia.Paint(Shader=g, AntiAlias=True)); c.drawCircle(x, y, r, stroke(INK, .95 * a, 6))
    hl = skia.Path(); hl.addArc(skia.Rect(x - r * .62, y - r * .62, x + r * .62, y + r * .62), 200, 70); c.drawPath(hl, stroke((255, 252, 236), .85 * a, 5))


def abacus(c, cx, cy, s, pos, a=1., qmarks=0., pills=()):
    """pos[j][k] = how far the k-th counted bead of rod j has slid down (0 top .. 1 bottom). pills: (j, text, dy, alpha)."""
    c.save(); c.translate(cx, cy); c.scale(s, s)
    c.drawRoundRect(skia.Rect(-466, -374, 494, 426), 30, 30, P((40, 26, 10), .30 * a, MaskFilter=blur(24)))
    fr = skia.Rect(-480, -400, 480, 400); c.drawRoundRect(fr, 26, 26, P((252, 248, 238), a)); c.drawRoundRect(fr, 26, 26, stroke(INK, .96 * a, 13))
    c.drawRoundRect(skia.Rect(-456, -376, 456, 376), 16, 16, stroke(INK, .5 * a, 3.5)); c.drawLine(-480, -250, 480, -250, stroke(INK, .96 * a, 13))
    for i in range(14): x0 = -440 + i * 68; c.drawLine(x0, -400 + 14, x0 + 22, -250 - 14, stroke(INK, .16 * a, 3))       # engraver's hatching in the head
    for x in RODX: c.drawLine(x, -250, x, 396, stroke(INK, .96 * a, 10))
    if qmarks > 0:
        for x in RODX: line(c, '?', F(nr(800), 100), x, -296 + (1 - eo(qmarks)) * 40, INK, .9 * a * qmarks)
    for j, x in enumerate(RODX):
        for k in range(5):
            p = pos[j][k]; bead(c, x, lerp(ytop(k), ybot(k), clamp(p, 0, 1.04)), BEAD_R, a)
    for j, txt, dy, al in pills:
        if al <= 0: continue
        x = RODX[j]; f = F(nr(800), 42); w = f.measureText(txt) + 4 * len(txt) + 44; r = skia.Rect(x - w / 2, -372 + dy, x + w / 2, -278 + dy)
        c.drawRoundRect(skia.Rect(r.left() + 8, r.top() + 14, r.right() + 8, r.bottom() + 14), 46, 46, P((40, 26, 10), .35 * al, MaskFilter=blur(10)))
        g = skia.GradientShader.MakeLinear([skia.Point(0, r.top()), skia.Point(0, r.bottom())], [C((255, 240, 186), al).toColor(), C((232, 184, 48), al).toColor(), C((170, 112, 20), al).toColor()], [0, .45, 1])
        c.drawRoundRect(r, 46, 46, skia.Paint(Shader=g, AntiAlias=True)); c.drawRoundRect(r, 46, 46, stroke(INK, .96 * al, 6))
        line(c, txt, f, x, r.top() + 62, INK, al, 4)
    c.restore()


def zero(): return [[0.] * 5 for _ in range(3)]


# ---------------------------------------------------------------- hook: the frame drops its fifteen beads
def hook_pos(t): return [[clamp(spring(t - BT0 - k * BDT - j * .035, 24, .6), 0, 1.04) for k in range(5)] for j in range(3)]


def hook_text(c, a=1., dy=0.):
    f1 = fit(nr(700), 116, 'Your year left you'); line(c, 'Your year left you', f1, 540, 300 + dy, INK, a)
    fb = F(nr(800), 176); w = fb.measureText('in 3 ways.'); marker(c, 540 - w / 2 - 14, 540 + w / 2 + 14, 462 + dy, 128, 1., 11, NEON, .86 * a); line(c, 'in 3 ways.', fb, 540, 515 + dy, INK, a)
    line(c, 'Which one?', F(nr(800), 124), 540, 670 + dy, INK, a)


def scene_hook(c, t, st=None, text=True):
    """st=0 draws the exact frame-0 state: frame small, beads all up, no flash, no camera move."""
    c.drawImage(paper(12), 0, 0); live = st is None
    k = min(1.1, spring(t - .02, 22, .5)) if live else 0.
    s = .84 + .16 * k
    if live and t > .05: light(c, ABX, ABY, 780, .5 * math.exp(-(t - .05) * 6))
    if live: c.save(); push(c, t, 0, TB, .03, 1200)
    abacus(c, ABX, ABY, s, hook_pos(t) if live else zero(), 1., 1.)
    if live: c.restore()
    if text: hook_text(c)


# ---------------------------------------------------------------- transition 1: rods of beads sweep the old page away
def bead_sweep(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); rows = 12; rh = H / rows
    for r in range(rows):
        kr = eio(clamp((k - r * .022) / .7)); xe = lerp(-460, W + 640, kr); y0 = r * rh
        c.save(); c.clipRect(skia.Rect(0, y0, xe, y0 + rh)); c.drawImage(to_img(b), 0, 0); c.restore()
        c.drawLine(0, y0 + rh / 2, xe, y0 + rh / 2, stroke(INK, .9, 6))
        for i in range(5):
            x = xe - 60 - i * 112
            if -80 < x < W + 80: bead(c, x, y0 + rh / 2, 54)
    return arr(sf)


# ---------------------------------------------------------------- transition 2: ledger rows open under ruled lines
def ledger_rule(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); n = 15; rh = H / n
    for i in range(n):
        kk = eo(clamp((k * 1.45 - i * .05) / .38)); y0 = i * rh
        if kk <= 0: continue
        c.save(); c.clipRect(skia.Rect(0, y0, W * kk, y0 + rh)); c.drawImage(to_img(b), 0, 0); c.restore()
        heavy = i % 5 == 4; c.drawLine(0, y0 + rh, W * kk, y0 + rh, stroke(INK, .85, 9 if heavy else 4))
        if heavy: c.drawLine(0, y0 + rh - 14, W * kk, y0 + rh - 14, stroke(INK, .85, 3))
    for x in (120, 960): c.drawLine(x, 0, x, H * eo(clamp(k * 1.6)), stroke(NEON, .85 * (1 - k * .6), 6))
    return arr(sf)


# ---------------------------------------------------------------- transition 3: nine slats turn over like beads on a rod
def slat_flip(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.clear(C((14, 10, 7)).toColor()); n = 9; w = W / n; A_, B_ = to_img(a), to_img(b)
    for i in range(n):
        th = math.pi * eio(clamp((k * 1.55 - i * .06) / .6)); cx = i * w + w / 2; cs = abs(math.cos(th))
        c.save(); c.translate(cx, 960); c.scale(max(cs, .002), 1 + .04 * math.sin(th)); c.translate(-cx, -960); c.clipRect(skia.Rect(i * w, 0, (i + 1) * w, H))
        c.drawImage(A_ if th < math.pi / 2 else B_, 0, 0); c.drawRect(skia.Rect(i * w, 0, (i + 1) * w, H), P((10, 6, 2), .55 * (1 - cs))); c.restore()
        if 0 < th < math.pi: c.drawLine(cx, 0, cx, H, P(NEON, .5 * math.sin(th), Style=skia.Paint.kStroke_Style, StrokeWidth=6))
    return arr(sf)


# ---------------------------------------------------------------- transition 4: the sum is underlined and the page opens along the line
def sum_line(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); u = eo(clamp(k / .32)); e = eio(clamp((k - .3) / .7)); dy = 990 * e; A_ = to_img(a)
    for sgn in (-1, 1):
        c.save(); c.translate(0, sgn * dy); c.clipRect(skia.Rect(0, 0, W, 960) if sgn < 0 else skia.Rect(0, 960, W, H)); c.drawImage(A_, 0, 0)
        c.drawRect(skia.Rect(0, 0, W, H), P((10, 6, 2), .5 * e)); c.restore()
        yy = 960 + sgn * dy
        c.drawLine(0, yy, W, yy, P(NEON, .9 * (1 - e * .4), Style=skia.Paint.kStroke_Style, StrokeWidth=26, MaskFilter=blur(10))); c.drawLine(0, yy - sgn * 5, W, yy - sgn * 5, stroke(HI, .95, 6))
    if k < .3:                                                # the double line drawn under the sum
        for off in (-12, 12): c.drawLine(0, 960 + off, W * u, 960 + off, P(NEON, .7, Style=skia.Paint.kStroke_Style, StrokeWidth=22, MaskFilter=blur(9))); c.drawLine(0, 960 + off, W * u, 960 + off, stroke(HI, 1, 7))
    return arr(sf)


# ---------------------------------------------------------------- the ledger: the three words fall onto the rods and the beads are counted
def ledger_pos(t):
    pos = zero()
    for j in range(3):
        for k in range(5): pos[j][k] = clamp(spring(t - CNT[j] - k * .2, 20, .62), 0, 1.04)
    return pos


def scene_ledger(c, t):
    c.drawImage(paper(13), 0, 0); push(c, t, TB, TC - TB, .03, 1200)
    rise(c, 'Seneca, Letter 1:', F(nr(700), 112), 540, 470, t, TB + .25); rise(c, 'the first letter of his collection', F(fell(True), 58), 540, 565, t, TB + .5, (90, 70, 40))
    pills = []
    for j in range(3):
        k = spring(t - PILL[j], 11, .66)
        if t > PILL[j] - .35: pills.append((j, WORDS[j], -(1 - clamp(k, 0, 1.2)) * 900, 1.))
    abacus(c, ABX, ABY, 1., ledger_pos(t), 1., 0., pills)
    line(c, 'COUNTING FRAME, DRAWN IN INK', F(nr(600, 12), 28), 540, 1648, INK, .75 * prog(t, TB + 1.0, .3), 4)


# ---------------------------------------------------------------- Seneca
def scene_seneca(c, t):
    c.drawImage(paper(14), 0, 0); push(c, t, TC, TD - TC, .035, 1000)
    b, s, w, h, _ = V.seneca(); k = spring(t - TC - .1, 11, .7); hh = 1060; ww = hh * w / h; x, y = 540 - ww / 2 + (1 - k) * 500, 820
    disc(c, 560 + (1 - k) * 500, 1330, 380 * clamp(k)); put(c, s, x + 18, y + 26, ww, hh); put(c, b, x, y, ww, hh)
    rise(c, 'In the same paragraph,', F(nr(560), 80), 540, 280, t, TC + .2); rise(c, 'Seneca names the worst:', fit(nr(560), 88, 'Seneca names the worst:'), 540, 390, t, TC + .65)
    drop_note(c, 'Carelessness.', 540, 590, -2.5, F(nr(700, 40), 96), t, TC + 1.55, seed=61, h=150)


# ---------------------------------------------------------------- the dark: the quote, and the word that slips down a gold rod
def dark_rods(c, t):
    for x in (210, 540, 870):
        c.drawLine(x, 250, x, 1700, stroke((226, 186, 92), .10 + .08 * eio(prog(t, TA, .6)), 8))
        for k in range(5): bead(c, x, 1600 - k * 100, 42, .13 + .07 * eio(prog(t, TA, .6)))


def scene_dark(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 60, 31); dark_rods(c, t)
    f = F(fell(), 100); cl = (250, 244, 232)
    rise(c, '“…has been forced from you,', fit(fell(), 100, '“…has been forced from you,', 920), 540, 520, t, TD + .5, cl)
    rise(c, 'or filched away,', f, 540, 650, t, TD + .95, cl); rise(c, 'or has merely', f, 540, 780, t, TD + 1.4, cl)
    fall = prog(t, TA - .3, .3)
    if 0 < fall < 1: c.drawLine(540, 0, 540, lerp(0, 1000, ei(fall)), stroke((226, 186, 92), .8, 6)); c.drawCircle(540, lerp(0, 1000, ei(fall)), 22, P(HI, .95))
    q = prog(t, TA, .16)
    if q > 0:
        hot = math.exp(-(t - TA) * 3.2); sq = 1 + 1.0 * (1 - eo(q)); c.save(); c.translate(540, 1000); c.scale(1 / sq, sq); c.translate(-540, -1000)
        light(c, 540, 960, 800, .5 * hot); neon(c, text_path('slipped', fit(fell(), 230, 'slipped', 900), 540, 1030), clamp(q * 2), hot, 1 + hot); c.restore()
    rise(c, 'from your hands.”', f, 540, 1210, t, TA + .25, cl); tc = TA + .5; sparkle(c, 540, 1300, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'SENECA, LETTER 1', F(nr(600, 12), 33), 540, 1395, (226, 186, 92), a, 5); line(c, 'tr. Richard M. Gummere', F(fell(True), 40), 540, 1449, (190, 168, 128), a)
    sw = prog(t, TA + 1.1, .9)
    if 0 < sw < 1:
        c.save(); c.rotate(-18); g = skia.GradientShader.MakeLinear([skia.Point(-300 + 1700 * sw, 0), skia.Point(-60 + 1700 * sw, 0)], [C((255, 220, 140), 0).toColor(), C((255, 220, 140), .2).toColor(), C((255, 220, 140), 0).toColor()]); c.drawRect(skia.Rect(-600, -200, 2400, 2400), skia.Paint(Shader=g)); c.restore()


# ---------------------------------------------------------------- the loop: the question sits where the hook was, then rolls back into it
def scene_loop(c, t):
    roll = eio(prog(t, DUR - .5, .42)); scene_hook(c, 0., 0, text=False)
    c.save(); c.clipRect(skia.Rect(0, 150, W, 760))
    if roll < 1:
        a = eo(prog(t, TE + .35, .25)); dy = -560 * roll; fb = fit(nr(800), 132, 'Which column', 900); s = 1 + .5 * (1 - eo(prog(t, TE + .35, .16)))
        c.save(); c.translate(540, 300 + dy); c.scale(s, s); c.translate(-540, -300 - dy); line(c, 'Which column', fb, 540, 340 + dy, INK, a); c.restore()
        f2 = F(nr(800), 150); w = f2.measureText('was yours?'); marker(c, 540 - w / 2 - 18, 540 + w / 2 + 18, 520 + dy, 128, eio(prog(t, TE + 1.05, .3)), 23, NEON, .85)
        line(c, 'was yours?', f2, 540, 565 + dy + 30 * (1 - eo(prog(t, TE + .85, .25))), INK, eo(prog(t, TE + .85, .25)))
    if roll > 0: hook_text(c, 1., 560 * (1 - roll))
    c.restore()


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .6: a = bead_sweep(im(scene_hook, TB - .01), im(scene_ledger, t), (t - TB) / .6)
    elif t < TC: a = im(scene_ledger, t)
    elif t < TC + .55: a = ledger_rule(im(scene_ledger, TC), im(scene_seneca, t), (t - TC) / .55)
    elif t < TD: a = im(scene_seneca, t)
    elif t < TD + .6: a = slat_flip(im(scene_seneca, TD), im(scene_dark, t), (t - TD) / .6)
    elif t < TE: a = im(scene_dark, t)
    elif t < TE + .55: a = sum_line(im(scene_dark, t), im(scene_loop, t), (t - TE) / .55)
    else: a = im(scene_loop, t)
    return shake(a, t, [(.1, 11), (TB + .6, 8), (PILL[0], 6), (PILL[1], 6), (PILL[2], 6), (TC + .55, 6), (TC + 1.55, 6), (TD + .6, 10), (TA, 18), (TE + .55, 7), (TE + .35, 5)])


def _clack():
    import mixer as M
    return M.mixn((M.filt(M.pitch(M.load('tick/fs528561.ogg'), .62), 300, 4800), 1., 0), (M.filt(M.pitch(M.load('impact/kenney-impact-impactsoft-heavy-000.ogg'), .95), 200, 1600), .4, .004))


def _rodzip():
    import mixer as M
    return M.filt(M.pitch(M.load('transition/kenney-interface-scroll-002.ogg'), .8), 800, 6500)


def _ruler():
    import mixer as M
    return M.mixn((M.filt(M.load('transition/fs-702773-swipe-wav.ogg')[:int(.35 * M.SR)], 500, 6500), .8, 0), (M.filt(M.pitch(M.load('tick/fs721514.ogg'), 1.2), 900, 5000), .5, .02))


BANK_EXTRA = {'clack': _clack, 'rodzip': _rodzip, 'ruler': _ruler}
Gm, Cm, D7, G_ = (49., 98., 146.83, 196., 233.08), (65.41, 98., 130.81, 155.56, 196.), (73.42, 110., 146.83, 185., 220.), (49., 98., 146.83, 196., 246.94)
BED = [(0, TB, Gm, .9), (TB, TC, Cm, 1.), (TC, TD, D7, 1.), (TD + .9, TA, Gm, 1.05), (TA, TE, G_, 1.1), (TE, DUR, D7, .9)]
PULSE = [(0, TB, 4, .7), (TB, TC, 6, .7), (TC, TD, 4, .75), (TA, TE, 2, .4), (TE, DUR, 4, .6)]
CUES = [(0., 'hit_soft', 1.1), (0., 'boom', .6), (.02, 'clack', .8, .8),
        *[(BT0 + k * BDT + j * .035 + .13, 'clack', .32 + .04 * (j % 2), .9 + .08 * ((j + k) % 3)) for j in range(3) for k in range(5)],
        (TB - .08, 'rodzip', .5), (TB, 'whoosh_low', .45, .7), *[(TB + .05 + .045 * r, 'clack', .18, 1. + .05 * (r % 3)) for r in range(8)], (TB + .6, 'hit_soft', .8),
        *[(PILL[j], 'clack', .9, .7) for j in range(3)], *[(PILL[j] + .02, 'hit_soft', .35) for j in range(3)],
        *[(CNT[j] + k * .2 + .1, 'clack', .34, .9 + .05 * k) for j in range(3) for k in range(5)],
        (TC - .1, 'ruler', .7), *[(TC + .04 + .05 * i, 'tick', .14, .9 + .05 * (i % 4)) for i in range(8)], (TC + .55, 'hit_soft', .7),
        (TC + 1.55, 'paper_land', .6), (TC + 1.58, 'punch', .35, .8),
        (TD - .1, 'rodzip', .5, .8), *[(TD + .03 + .06 * i, 'clack', .22, .8 + .04 * i) for i in range(6)], (TD + .6, 'sub', .8), (TD + .6, 'tap', .5, .6),
        (TA - .3, 'dive', .35, 1.1), (TA - .01, 'boom', 1.2), (TA, 'hit_big', 1.2, .85), (TA + .005, 'clack', .8, .6), (TA + .01, 'bell', .45, .9), (TA + .1, 'shimmer', .16), (TA + .6, 'tap', .35), (TA + 1.2, 'shimmer', .12),
        (TE - .3, 'riser2', .3), (TE + .02, 'ruler', .6, 1.1), (TE + .3, 'sub', .6), (TE + .55, 'hit_soft', .7), (TE + .35, 'punch', .5), (TE + .85, 'tap', .4), (TE + 1.05, 'marker', .3),
        (DUR - .5, 'whoosh', .3, .9), (DUR - .4, 'click', .3, .5), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s11_three_ways', frame, DUR, 's11_three_ways')
