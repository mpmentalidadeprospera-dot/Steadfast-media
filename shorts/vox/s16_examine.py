"""Short 16: 'Before you start: "examine your loins."' (Epictetus, Enchiridion 29, tr. George Long). Bridge Short for f13_price.
Object: a pair of Greek stone jumping weights (halteres), drawn in ink (no CC0 photo found; the label says so). New transitions,
all built on weight and measure: stone_drop (a stone falls on the page, squashes it, and the next scene springs back up),
cord_push (a taut measuring cord with tick marks pushes one scene out and pulls the next in), rope_snap (the scene hangs by two
ropes, they snap, it falls away) and thread_lift (a gold thread lifts the dark scene up and off). Font effect: every line of the quote
HANGS on threads from the top edge and sways; 'sustain' sags under a stone weight, trembles, and a gold thread holds it still.
Hook: a halter swings on a rope from a nail. Key: A major, D major, C-sharp minor (dark), C-sharp major (gold word), F major (loop)."""
import vox as V
from vox import *

DUR = 18.6
TB, TC, TD, TE = 3.3, 7.5, 11.0, 16.0                      # scene 2, scene 3, dark, loop
TA = TD + 2.7                                              # 'sustain' is held
D1, D2, D3, D4 = .70, .50, .55, .55                        # transition lengths
NAIL, ROPE, TH0 = (540, 800), 440, 20.                     # the nail, the rope length, the swing angle at frame 0


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


def fit(tf, size, s, maxw=930):
    f = F(tf, size)
    while f.measureText(s) > maxw: size -= 2; f = F(tf, size)
    return f


# ---------------------------------------------------------------- the halter, drawn in ink (a stone arch with a hand slot)
def halter_img(w, tone):
    k = ('halter', w, tone)
    if k in V._C: return V._C[k]
    h = w * .34; pad = 50; sf = skia.Surface(int(w + 2 * pad), int(h + 2 * pad)); c = sf.getCanvas(); c.translate(w / 2 + pad, h * .6 + pad)
    b = skia.Path(); b.moveTo(-w / 2, h * .34); b.cubicTo(-w / 2 - 6, -h * .05, -w * .44, -h * .50, -w * .22, -h * .56); b.cubicTo(-w * .08, -h * .60, w * .08, -h * .60, w * .22, -h * .56); b.cubicTo(w * .44, -h * .50, w / 2 + 6, -h * .05, w / 2, h * .34)
    b.quadTo(w * .25, h * .44, 0, h * .40); b.quadTo(-w * .25, h * .44, -w / 2, h * .34); b.close()
    gold = tone == 'gold'; lo, hi = ((70, 48, 16), (252, 204, 96)) if gold else ((150, 134, 104), (240, 228, 200)); line_rgb = HI if gold else INK
    g = skia.GradientShader.MakeLinear([skia.Point(-w / 2, -h * .5), skia.Point(w / 2, h * .4)], [C(hi).toColor(), C(lo).toColor()])
    c.drawPath(b, skia.Paint(Shader=g, AntiAlias=True)); c.save(); c.clipPath(b, skia.ClipOp.kIntersect, True)
    for i in range(-int(h), int(w * 1.4), 11): c.drawLine(-w / 2 + i, h * .5, -w / 2 + i + h * .95, -h * .7, stroke((30, 20, 8) if gold else INK, .30, 2))
    for i in range(-int(h), int(w * 1.4), 22): c.drawLine(-w / 2 + i + 6, h * .5, -w / 2 + i + h * .95 + 6, -h * .7, stroke((30, 20, 8) if gold else INK, .22, 2.4))
    hl = skia.Path(); hl.moveTo(-w * .46, h * .1); hl.cubicTo(-w * .44, -h * .3, -w * .28, -h * .52, -w * .05, -h * .55); c.drawPath(hl, stroke((255, 255, 246) if not gold else HI, .75, 9)); c.restore()
    s = skia.Path(); s.addRoundRect(skia.Rect(-w * .17, -h * .04, w * .17, h * .20), h * .12, h * .12)
    c.drawPath(s, P((20, 12, 4), .92)); c.drawPath(s, stroke(line_rgb, .9, 4)); c.drawLine(-w * .14, h * .0, w * .14, h * .0, stroke((255, 255, 246) if not gold else HI, .35, 3))
    c.drawPath(b, stroke(line_rgb, 1, 6.5)); V._C[k] = (sf.makeImageSnapshot(), w + 2 * pad, h + 2 * pad, w * .5 + pad, h * .6 + pad); return V._C[k]


def halter(c, x, y, w, rot=0., tone='ink', a=1., flip=False):
    img, iw, ih, ox, oy = halter_img(w, tone); c.save(); c.translate(x, y); c.rotate(rot)
    if flip: c.scale(-1, 1)
    if tone == 'ink': c.drawOval(skia.Rect(-w * .5, oy - ih * .5 + 18, w * .5, oy - ih * .5 + 70), P((40, 26, 10), .22 * a, MaskFilter=blur(16)))
    c.drawImage(img, -ox, -oy, skia.SamplingOptions(skia.FilterMode.kLinear), P(INK, a)); c.restore()


def pair(c, x, y, w, t=0., a=1.):
    halter(c, x - w * .56, y + 16, w, -3, 'ink', a); halter(c, x + w * .56, y, w, 3, 'ink', a, True)


# ---------------------------------------------------------------- hook: a halter swings from a nail
def swing(c, t, th):
    """The nail, the rope and the halter at angle th (degrees). Rope ends in a V that holds the halter."""
    c.save(); c.translate(*NAIL); c.rotate(th)
    c.drawLine(0, 0, 0, ROPE, stroke(INK, 1, 10))
    for i in range(0, ROPE, 22): c.drawLine(-6, i, 6, i + 9, stroke((236, 224, 196), .8, 2.4))   # twist
    c.drawCircle(0, ROPE + 12, 24, stroke(INK, 1, 9))                                           # the iron ring
    halter(c, 0, ROPE + 24 + 520 * .34 * .56, 560, 0, 'ink'); c.restore()
    c.drawCircle(NAIL[0], NAIL[1], 15, P((60, 44, 20))); c.drawCircle(NAIL[0] - 4, NAIL[1] - 4, 5, P((246, 232, 190)))


def hook_text(c, a=1., dy=0.):
    f1 = fit(nr(700), 100, 'Before you start:'); line(c, 'Before you start:', f1, 540, 270 + dy, INK, a)
    fb = fit(nr(800), 200, 'your loins.”', 840); line(c, '“examine', fb, 540, 455 + dy, INK, a); w = fb.measureText('your loins.”')
    marker(c, 540 - w / 2 - 14, 540 + w / 2 + 14, 600 + dy, 130, 1., 13, NEON, .86 * a); line(c, 'your loins.”', fb, 540, 650 + dy, INK, a)


def scene_hook(c, t, st=None, text=True):
    """st=0 draws the exact frame-0 state: the halter held at 24 degrees, still."""
    c.drawImage(paper(13), 0, 0); live = st is None
    th = TH0 * math.exp(-.55 * t) * math.cos(4.2 * t) if live else TH0
    if live: c.save(); push(c, t, 0, TB, .03, 1100)
    if live and t > .06: light(c, 540, 1300, 700, .45 * math.exp(-(t - .06) * 6))
    swing(c, t, th)
    if live: c.restore()
    if text: hook_text(c)


# ---------------------------------------------------------------- transition 1: a stone falls on the page and the next scene springs back
def stone_drop(a, b, k):
    sf = surf(); c = sf.getCanvas(); u1 = prog(k, 0, .38)
    if k < .55: s = .17 * eo(prog(k, .38, .17)); img = a
    else: q = (k - .55); s = .17 * math.exp(-q * 11) * math.cos(q * 34); img = b
    c.drawRect(skia.Rect(0, 0, W, H), P((20, 12, 4))); c.save(); c.translate(0, H); c.scale(1, 1 - s); c.translate(0, -H); c.drawImage(to_img(img), 0, 0); c.restore()
    top = H * s; c.drawRect(skia.Rect(0, top, W, top + 90), P((20, 12, 4), .30 * (1 if k < .55 else max(0, 1 - (k - .55) * 5)), MaskFilter=blur(30)))
    ys = lerp(-420, top - 20, ei(u1)) if k < .55 else top - 20 - 1900 * ei(prog(k, .6, .35))
    if ys > -440: halter(c, 540, ys - 110, 980, 0, 'ink')
    return arr(sf)


# ---------------------------------------------------------------- transition 2: a measuring cord pushes one scene out and pulls the next in
def cord_push(a, b, k):
    sf = surf(); c = sf.getCanvas(); e = eio(k); ys = lerp(H + 50, -50, e); sag = 90 * math.cos(math.pi * k) ** 2
    c.drawImage(to_img(a), 0, ys - H); c.drawImage(to_img(b), 0, ys)
    xs = np.linspace(-20, W + 20, 40); ysg = [ys + sag * math.sin(math.pi * (x + 20) / (W + 40)) for x in xs]
    c.drawRect(skia.Rect(0, ys + sag * .2, W, ys + sag * .2 + 80), P((20, 12, 4), .22, MaskFilter=blur(24)))
    p = skia.Path(); p.moveTo(float(xs[0]), ysg[0])
    for x, y in zip(xs[1:], ysg[1:]): p.lineTo(float(x), float(y))
    c.drawPath(p, stroke(INK, 1, 18)); c.drawPath(p, stroke((236, 224, 196), .85, 5, PathEffect=skia.DashPathEffect.Make([6, 12], 0)))
    for i in range(0, 40):                                                              # the marks on the cord
        x = -20 + i * (W + 40) / 39; y = ysg[i]; c.drawLine(x, y + 10, x, y + (44 if i % 5 == 0 else 26), stroke(INK, 1, 5 if i % 5 == 0 else 3.5))
    return arr(sf)


# ---------------------------------------------------------------- transition 3: the scene hangs by two ropes, they snap, it falls
def rope_snap(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); T = .2; q = prog(k, T, 1 - T)
    c.drawRect(skia.Rect(0, 0, W, H), P((0, 0, 0), .5 * (1 - q)))
    dy = -38 * eo(prog(k, 0, T)) + (H + 340) * ei(q) + (5 * math.sin(k * 150) if k < T else 0); rot = 8 * ei(q) + (.6 * math.sin(k * 120) if k < T else 0)
    c.save(); c.translate(540 + 90 * q, 960 + dy); c.rotate(rot); c.translate(-540, -960); c.drawRect(skia.Rect(-30, 30, W + 30, H + 70), P((10, 6, 2), .55, MaskFilter=blur(36))); c.drawImage(to_img(a), 0, 0)
    c.restore()
    for sx in (-1, 1):
        x0 = 70 if sx < 0 else W - 70
        if k < T: c.drawLine(x0, dy, x0 + sx * -240, -220, stroke(INK, 1, 14)); c.drawLine(x0, dy, x0 + sx * -240, -220, stroke((236, 224, 196), .8, 4, PathEffect=skia.DashPathEffect.Make([5, 10], 0)))
        else:
            r = (k - T) * 6; c.drawLine(x0 + sx * -240 * (1 + .3 * r), -220 + 260 * ei(min(r, 1)) * .4, x0 + sx * -240, -220, stroke(INK, max(0, 1 - r * .6), 14))
    return arr(sf)


# ---------------------------------------------------------------- transition 4: a gold thread lifts the dark scene up and away
def thread_lift(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); e = eio(k); dy = -(H + 260) * e; sw = 7 * math.sin(k * 7) * (1 - k)
    c.save(); c.translate(540, 0 + dy); c.rotate(sw); c.translate(-540, 0); c.drawRect(skia.Rect(-20, 30, W + 20, H + 40), P((10, 6, 2), .5, MaskFilter=blur(34))); c.drawImage(to_img(a), 0, 0); c.restore()
    top = dy; c.drawLine(540, top, 540, -300, stroke((255, 214, 120), .9, 7)); c.drawLine(540, top, 540, -300, P(NEON, .5, Style=skia.Paint.kStroke_Style, StrokeWidth=30, MaskFilter=blur(14), BlendMode=skia.BlendMode.kPlus))
    c.drawCircle(540, max(top, 0) if top > -100 else -100, 20, P(HI, .8 * (1 - k)))
    return arr(sf)


# ---------------------------------------------------------------- scene 2: the man who heard a philosopher
def scene_two(c, t):
    c.drawImage(paper(15), 0, 0); push(c, t, TB, TC - TB, .035, 1100)
    rise(c, 'Epictetus:', F(nr(800), 150), 540, 320, t, TB + .3); rise(c, 'Some hear a philosopher speak', fit(nr(600), 92, 'Some hear a philosopher speak'), 540, 450, t, TB + .5)
    drop_note(c, 'They want to be one.', 540, 640, -2, F(nr(600, 40), 78), t, TB + 1.4, seed=61, h=124)
    k = spring(t - TB - .2, 9, .66)
    if t > TB + .15: pair(c, 540, 1180 + (1 - k) * 900, 450, t)
    line(c, 'HALTERES (JUMPING WEIGHTS), DRAWN IN INK', F(nr(600, 12), 27), 540, 1470, INK, .75 * prog(t, TB + 1.3, .3), 4)


# ---------------------------------------------------------------- scene 3: the test, measured on a tape
def scene_three(c, t):
    c.drawImage(paper(17), 0, 0); push(c, t, TC, TD - TC, .035, 1000)
    rise(c, 'His test:', F(nr(800), 112), 540, 300, t, TC + .25)
    fn = F(nr(600, 40), 80); drop_note(c, 'Pentathlete or wrestler?', 540, 480, -2, fit(nr(600, 40), 80, 'Pentathlete or wrestler?', 820), t, TC + .95, seed=71, h=124)
    drop_note(c, 'Look at your arms, your thighs.', 540, 665, 2, fit(nr(600, 40), 70, 'Look at your arms, your thighs.', 840), t, TC + 1.8, seed=73, h=124)
    y = 1250; kk = eo(prog(t, TC + .5, .8)); x1 = 60 + 960 * kk
    c.drawRect(skia.Rect(60 + 8, y - 30 + 12, x1 + 8, y + 40 + 12), P((40, 26, 10), .25, MaskFilter=blur(10))); c.drawRect(skia.Rect(60, y - 30, x1, y + 40), P((250, 244, 228))); c.drawRect(skia.Rect(60, y - 30, x1, y + 40), stroke(INK, 1, 4))
    for i in range(0, 41):
        x = 60 + i * 24
        if x <= x1: c.drawLine(x, y - 30, x, y - 30 + (36 if i % 5 == 0 else 20), stroke(INK, .9, 3.4 if i % 5 == 0 else 2.6))
    kg = spring(t - TC - 1.2, 12, .6)
    if kg > 0: halter(c, 540, y - 88 - 520 * (1 - kg), 640, 0, 'ink')
    mk = eio(prog(t, TC + 2.0, .35))
    if mk > 0:
        for x in (540 - 320, 540 + 320): c.drawLine(x, y - 190, x, y + 48 * mk, P(NEON, .8, Style=skia.Paint.kStroke_Style, StrokeWidth=14, BlendMode=skia.BlendMode.kMultiply, StrokeCap=skia.Paint.kRound_Cap))


# ---------------------------------------------------------------- the dark: the words hang on threads; 'sustain' sags, shakes and is held
def goldhalter(c, x, y, w, a=1.): halter(c, x, y, w, 0, 'gold', a)


def hang(c, s, f, cx, y, t, t0, rgb, sw, amp=1.):
    k = spring(t - t0, 11, .55)
    if k <= 0: return
    yy = y - (1 - k) * 150; ang = amp * 1.5 * math.sin(t * 1.5 + sw) * (.4 + .6 * clamp(k)); w = f.measureText(s); top = yy - f.getSize() * .8
    c.save(); c.translate(540, -80); c.rotate(ang); c.translate(-540, 80)
    for x in (cx - w * .42, cx + w * .42): c.drawLine(x, -100, x, top, stroke(rgb, .26, 2.2))
    c.drawString(s, cx - w / 2, yy, f, P(rgb, clamp(k * 1.6)))
    c.restore()


def scene_dark(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 50, 31)
    f = F(fell(), 100); cl = (250, 244, 232)
    hang(c, '“…examine your', f, 540, 450, t, TD + .5, cl, 0.); hang(c, 'own nature, if you', f, 540, 575, t, TD + .9, cl, 1.7); hang(c, 'are able to', f, 540, 700, t, TD + 1.3, cl, 3.1)
    tr = prog(t, TA - 1.3, 1.25); held = t >= TA; fs = fit(fell(), 236, 'sustain', 900)
    drop = 70 * tr * (1 - (1 if held else 0)) + (12 * math.exp(-(t - TA) * 8) * math.cos((t - TA) * 40) if held else 0)
    jx = 0 if held else 9 * tr * math.sin(t * 97); jy = 0 if held else 7 * tr * math.sin(t * 83 + 1)
    yw = 985 + drop + jy; ent = eo(prog(t, TD + 1.75, .3))
    if ent > 0:
        for x in (350, 730): c.drawLine(x, -100, x + jx * .2, yw - 170, stroke(NEON, (.35 + .55 * tr + (.4 if held else 0)) * ent, 4 + 3 * held))
        goldhalter(c, 540 + jx, yw + 150 + 20 * tr, 250, ent * (.55 + .45 * held))
        if not held: c.drawString('sustain', 540 - fs.measureText('sustain') / 2 + jx, yw, fs, P(cl, ent))
    q = prog(t, TA, .16)
    if q > 0:
        hot = math.exp(-(t - TA) * 3.2); s = 1 + .5 * (1 - eo(q)); c.save(); c.translate(540, 940); c.scale(s, s); c.translate(-540, -940)
        light(c, 540, 940, 760, .5 * hot); neon(c, text_path('sustain', fs, 540, yw), clamp(q * 2), hot, 1 + hot); c.restore()
    hang(c, 'the character.”', f, 540, 1330, t, TA + .3, cl, 4.2, .6 if held else 0.); tc = TA + .6; sparkle(c, 540, 1420, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'EPICTETUS, ENCHIRIDION 29', F(nr(600, 12), 33), 540, 1510, (226, 186, 92), a, 5); line(c, 'tr. George Long', F(fell(True), 40), 540, 1564, (190, 168, 128), a)
    sw = prog(t, TA + 1.1, .9)
    if 0 < sw < 1:
        c.save(); c.rotate(-18); g = skia.GradientShader.MakeLinear([skia.Point(-300 + 1700 * sw, 0), skia.Point(-60 + 1700 * sw, 0)], [C((255, 220, 140), 0).toColor(), C((255, 220, 140), .2).toColor(), C((255, 220, 140), 0).toColor()]); c.drawRect(skia.Rect(-600, -200, 2400, 2400), skia.Paint(Shader=g)); c.restore()


# ---------------------------------------------------------------- the loop: the question sits where the hook text was, then rolls back into it
def scene_loop(c, t):
    roll = eio(prog(t, DUR - .5, .42)); scene_hook(c, 0., 0, text=False)
    c.save(); c.clipRect(skia.Rect(0, 150, W, 760))
    if roll < 1:
        a = eo(prog(t, TE + .4, .25)); dy = -560 * roll; fb = fit(nr(800), 150, 'Can you sustain', 920); s = 1 + .5 * (1 - eo(prog(t, TE + .4, .16)))
        c.save(); c.translate(540, 330 + dy); c.scale(s, s); c.translate(-540, -330 - dy); line(c, 'Can you sustain', fb, 540, 350 + dy, INK, a); c.restore()
        f2 = fit(nr(800), 150, 'the character?', 920); w = f2.measureText('the character?'); marker(c, 540 - w / 2 - 18, 540 + w / 2 + 18, 535 + dy, 128, eio(prog(t, TE + 1.1, .3)), 23, NEON, .85)
        line(c, 'the character?', f2, 540, 575 + dy + 30 * (1 - eo(prog(t, TE + .9, .25))), INK, eo(prog(t, TE + .9, .25)))
    if roll > 0: hook_text(c, 1., 560 * (1 - roll))
    c.restore()


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + D1: a = stone_drop(im(scene_hook, TB - .01), im(scene_two, t), (t - TB) / D1)
    elif t < TC: a = im(scene_two, t)
    elif t < TC + D2: a = cord_push(im(scene_two, TC), im(scene_three, t), (t - TC) / D2)
    elif t < TD: a = im(scene_three, t)
    elif t < TD + D3: a = rope_snap(im(scene_three, TD), im(scene_dark, t), (t - TD) / D3)
    elif t < TE: a = im(scene_dark, t)
    elif t < TE + D4: a = thread_lift(im(scene_dark, t), im(scene_loop, t), (t - TE) / D4)
    else: a = im(scene_loop, t)
    return shake(a, t, [(.08, 12), (TB + .27, 10), (TB + .4, 7), (TC + .22, 5), (TC + .95, 5), (TC + 1.8, 5), (TC + 2.0, 4), (TD + .1, 8), (TD + .5, 8), (TA, 18), (TE + .35, 6), (TE + .5, 5)])


def _load(): import mixer as M; return M


def _thud():
    M = _load(); return M.mixn((M.filt(M.pitch(M.load('impact/kenney-impact-impactsoft-heavy-001.ogg'), .45), None, 520), 1., 0), (M.filt(M.load('impact/kenney-impact-impactpunch-heavy-001.ogg'), 180, 2600), .55, .01))


def _creak():
    M = _load(); return M.fade(M.filt(M.pitch(M.load('transition/kenney-interface-scroll-002.ogg'), .5), 250, 2300), .03, .12)


def _snap():
    M = _load(); return M.mixn((M.pitch(M.load('click/kenney-interface-toggle-002.ogg'), 1.5), 1., 0), (M.filt(M.load('impact/kenney-impact-impactpunch-heavy-000.ogg'), 900, None), .5, 0))


def _air():
    M = _load(); return M.fade(M.filt(M.pitch(M.load('whoosh/fs-264777-swoosh.ogg'), .62), 450, 3400), .05, .2)


BANK_EXTRA = {'thud': _thud, 'creak': _creak, 'snap': _snap, 'air': _air}
Amaj, Dmaj, Csm, CSM, Fmaj = (55., 110., 164.81, 220., 277.18), (73.42, 110., 146.83, 185., 220.), (69.30, 103.83, 138.59, 164.81, 207.65), (69.30, 103.83, 138.59, 174.61, 207.65), (43.65, 87.31, 130.81, 174.61, 220.)
BED = [(0, TB, Amaj, .9), (TB, TC, Dmaj, 1.), (TC, TD, Amaj, .95), (TD + .9, TA, Csm, 1.05), (TA, TE, CSM, 1.1), (TE, DUR, Fmaj, .9)]
PULSE = [(0, TB, 4, .7), (TB, TC, 6, .7), (TC, TD, 4, .75), (TA, TE, 2, .4), (TE, DUR, 4, .6)]
CUES = [(0., 'thud', 1.0), (0., 'hit_soft', .8), (.02, 'air', .45), (.1, 'creak', .3, .7), (.5, 'creak', .2, .62), (1.4, 'air', .22, .8),
        (TB - .1, 'air', .5), (TB + .02, 'whoosh_low', .45, .7), (TB + .27, 'thud', 1.1), (TB + .27, 'stone', .8), (TB + .3, 'creak', .3, .6), (TB + .39, 'hit_soft', .7), (TB + .42, 'tap', .35, .8),
        (TB + 1.4, 'paper_land', .55), (TB + 1.7, 'stone', .5, .8),
        (TC - .1, 'creak', .5, .75), (TC - .05, 'whoosh_low', .35, .8), (TC + .2, 'tick', .4, .8), (TC + .25, 'hit_soft', .6), (TC + .5, 'marker', .3), (TC + .95, 'paper_land', .5), (TC + 1.8, 'paper_land', .5, 1.1),
        (TC + 1.2, 'thud', .8, 1.1), (TC + 2.0, 'tick', .4, .9), (TC + 2.04, 'tick', .4, 1.1),
        (TD - .35, 'creak', .45, .62), (TD - .2, 'creak', .4, .7), (TD + .1, 'snap', 1.0), (TD + .13, 'whoosh', .5, .7), (TD + .48, 'thud', 1.0, .8), (TD + .5, 'sub', .8),
        (TD + .55, 'tap', .3, .7), (TD + 1.3, 'tap', .25, .8),
        *[(TA - 1.25 + i * .3, 'creak', .26 + .03 * i, .55 + .07 * i) for i in range(4)], (TA - .6, 'buzz', .16),
        (TA - .01, 'boom', 1.2), (TA, 'hit_big', 1.2, .85), (TA + .01, 'bell', .45, .9), (TA + .1, 'shimmer', .16), (TA + .6, 'tap', .35), (TA + 1.2, 'shimmer', .12),
        (TE - .3, 'riser2', .3), (TE, 'air', .5, .8), (TE + .4, 'punch', .6), (TE + .55, 'hit_soft', .7), (TE + .9, 'tap', .4), (TE + 1.1, 'marker', .3),
        (DUR - .5, 'whoosh', .3, .9), (DUR - .4, 'click', .3, .5), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s16_examine', frame, DUR, 's16_examine')
