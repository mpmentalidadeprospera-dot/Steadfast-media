"""Short 2: 'Day 9 of a grudge. He forgot on day 1.' (Marcus Aurelius and the letters of Avidius Cassius, AD 175)."""
import vox as V
from vox import *

DUR = 18.9
TB, TC, TD, TE, TF = 3.3, 7.0, 9.9, 12.4, 16.9     # Marcus, letters, fire, quote, loop


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def script_bg():
    """The back of an old letter: lines of unreadable handwriting showing through the paper."""
    if 'script' in V._C: return V._C['script']
    sf = surf(); c = sf.getCanvas(); c.drawImage(paper(5), 0, 0); r = np.random.default_rng(4)
    for y in range(150, 1900, 74):
        x = r.uniform(70, 120); end = r.uniform(820, 1010)
        while x < end:
            p = skia.Path(); p.moveTo(x, y); L = r.uniform(50, 170); n = int(L / 13)
            for i in range(n):
                h = r.choice([10, 12, 14, 34, -20], p=[.3, .3, .24, .1, .06]); p.cubicTo(x + 3, y - h, x + 9, y - h * r.uniform(.6, 1.1), x + 8, y - 2); p.cubicTo(x + 8, y + 4, x + 11, y + 3, x + 14, y - 1); x += 13
            c.drawPath(p, stroke(INK, .13, 2.2)); x += r.uniform(18, 34)
    V._C['script'] = snap(sf); return V._C['script']


def num(c, s, size, x, y, a=1., rgb=INK):
    f = F(nr(780), size); c.drawString(s, x - f.measureText(s) / 2, y, f, P(rgb, a))


SL = (742, 610, 250, 330)                               # number slot: cx, cy, half width, half height


def roll(c, cur, nxt, k):
    """Odometer: the number rolls up inside its slot."""
    cx, cy, hw, hh = SL; c.save(); c.clipRect(skia.Rect(cx - hw - 70, cy - hh, cx + hw + 70, cy + hh)); e = eio(k)
    for s, off in ((cur, -e * 640), (nxt, (1 - e) * 640)):
        if s: num(c, s, 720 if len(s) == 1 else 392, cx + (0 if len(s) == 1 else 6), cy + (242 if len(s) == 1 else 132) + off)
    c.restore()


def tally(c, t, n=9, t9=.2, x0=150, y0=1290, a=1.):
    r = np.random.default_rng(6)
    for i in range(n):
        g, j = divmod(i, 5); x = x0 + g * 420; k = eo(prog(t, .12 + i * .1 + (.12 if i == 8 else 0), .09))
        j4 = j == 4
        if j4: p0, p1 = (x - 36, y0 + 168), (x + 290, y0 + 24)
        else: p0, p1 = (x + j * 78 + r.uniform(-6, 6), y0 + r.uniform(-8, 8)), (x + j * 78 + r.uniform(-12, 12), y0 + 200 + r.uniform(-10, 10))
        n_ = 16
        for q in range(int(n_ * k)):
            u, v = q / n_, (q + 1) / n_; w = 17 * (.7 + .4 * math.sin(math.pi * u) ** .5)
            c.drawLine(lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u), lerp(p0[0], p1[0], v), lerp(p0[1], p1[1], v), stroke(INK, .95 * a, w))


def scene_hook2(c, t, cur='9', nxt=None, k=0., rest=1.):
    z = 1 + .04 * eio(prog(t, 0, TB)) + .022 * math.sin(math.pi * prog(t, .02, .2)) if t <= TB else 1; c.translate(540, 700); c.scale(z, z); c.translate(-540, -700)
    c.drawImage(script_bg(), 0, 0)
    marker(c, 548, 996, 704, 180, 1., 11, NEON, .88)
    f = F(nr(620), 190); left(c, 'Day', f, 84, 560); roll(c, cur, nxt, k)
    f1 = F(nr(540), 98); left(c, 'of a grudge.', F(nr(540), 74), 88, 660)
    if rest > 0:
        left(c, 'He forgot on', f1, 88, 1060, INK, rest); f2 = F(nr(740), 98); x = 88 + f1.measureText('He forgot on '); left(c, 'day 1.', f2, x, 1060, INK, rest)
        ku = eio(prog(t, 1.42, .3)) if t < 3.4 else 0
        if ku > 0: strike(c, x - 4, x + f2.measureText('day 1.') + 4, 1094, ku, 13, (196, 138, 22), 5)
    if rest > 0: tally(c, t, 9, .2, a=rest)


def sunburst(c, cx, cy, t):
    for i in range(72):
        an = i * math.pi / 36 + t * .02; r0, r1 = 470, 1500; c.drawLine(cx + r0 * math.cos(an), cy + r0 * math.sin(an), cx + r1 * math.cos(an), cy + r1 * math.sin(an), stroke(INK, .10 if i % 2 else .18, 2 if i % 2 else 3.4))


def marcus(): return cut(A / 'marcus_cut_raw.webp', hatch=.55, contrast=1.1, gamma=.8)


def scene_marcus(c, t):
    c.drawImage(paper(3), 0, 0); sunburst(c, 540, 1130, t); kd = spring(t - TB - .1, 13, .7)
    if kd > .01: disc(c, 540, 1130, 420 * kd)
    ks = spring(t - TB - .2, 10.5, .68)
    if t > TB + .2: put_cut(c, marcus(), 540, 1250 + (1 - ks) * 1200, 1130 * (1 + .03 * prog(t, TB, 3)), (1 - ks) * -7 + .6 * math.sin((t - TB) * 1.6))
    g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 780)], [C(CREAM, .95).toColor(), C(CREAM, .86).toColor(), C(CREAM, 0).toColor()], [0, .68, 1]); c.drawRect(skia.Rect(0, 0, W, 780), skia.Paint(Shader=g))
    f = F(nr(540), 80); rise(c, 'His own general', f, 540, 420, t, TB + .62); fb = F(nr(760), 80)
    w1, w2 = f.measureText('called himself '), fb.measureText('emperor.'); x = 540 - (w1 + w2) / 2; k = eo(prog(t, TB + .85, .28)); tm = TB + 1.15
    marker(c, x + w1 - 12, x + w1 + w2 + 12, 508, 70, eio(prog(t, tm, .28)), 4, NEON, .88)
    if k > 0: left(c, 'called himself ', f, x, 534 + (1 - k) * 46, INK, k); left(c, 'emperor.', fb, x + w1, 534 + (1 - k) * 46, INK, k)
    f3 = F(nr(760), 98); tn = TB + .55; drop_note(c, 'Marcus Aurelius', 540, 1640, -2, f3, t, tn, pad=40, h=150, seed=61)
    kk = eo(prog(t, tn + .2, .2))
    if kk > 0: c.save(); c.translate(552, 1742); c.rotate(-2); wl = 560; c.clipRect(skia.Rect(-wl / 2, -40, -wl / 2 + wl * kk, 30)); c.drawRect(skia.Rect(-wl / 2, -32, wl / 2, 22), P(INK)); line(c, 'EMPEROR OF ROME, AD 175', F(nr(600, 12), 32), 0, 8, (240, 204, 110), 1, 2.6); c.restore()


def seal(c, x, y, r, s=1.):
    rr = np.random.default_rng(int(abs(x * 3 + y)) % 997); p = skia.Path()
    for i in range(40):
        an = i * math.pi / 20; q = r * (1 + rr.uniform(-.05, .09)); (p.moveTo if i == 0 else p.lineTo)(x + q * math.cos(an), y + q * math.sin(an))
    p.close(); c.save(); c.translate(3, 7); c.drawPath(p, P((40, 24, 6), .45, MaskFilter=blur(7))); c.restore()
    g = skia.GradientShader.MakeRadial(skia.Point(x - r * .35, y - r * .4), r * 1.7, [C((250, 214, 116)).toColor(), C((214, 156, 40)).toColor(), C((140, 88, 14)).toColor()], [0, .5, 1]); c.drawPath(p, skia.Paint(Shader=g, AntiAlias=True))
    c.drawCircle(x, y, r * .72, stroke((120, 74, 10), .55, 3)); c.drawCircle(x + 1, y + 2, r * .72, stroke((255, 236, 170), .5, 1.6)); sparkle(c, x, y, r * .56, .9, 0, (132, 82, 12), False); sparkle(c, x + 1.5, y + 2, r * .5, .55, 0, (255, 238, 176), False)


def letter(c, w, h, seed):
    """A folded and sealed letter, drawn around the origin."""
    r = np.random.default_rng(seed); tone = r.uniform(-9, 5); col = (246 + tone, 238 + tone, 219 + tone)
    R_ = skia.Rect(-w / 2, -h / 2, w / 2, h / 2); c.save(); c.translate(8, 18); c.drawRect(R_, P((34, 20, 6), .5, MaskFilter=blur(20))); c.restore(); c.drawRect(R_, P(col))
    g = skia.GradientShader.MakeLinear([skia.Point(0, -h / 2), skia.Point(0, h / 2)], [C((120, 92, 50), .0).toColor(), C((120, 92, 50), .2).toColor()]); c.drawRect(R_, skia.Paint(Shader=g))
    fl = skia.Path(); fl.moveTo(-w / 2, -h / 2); fl.lineTo(0, h * .10); fl.lineTo(w / 2, -h / 2); fl.close(); c.save(); c.translate(0, 6); c.drawPath(fl, P((60, 40, 14), .28, MaskFilter=blur(8))); c.restore(); c.drawPath(fl, P(tuple(min(255, v + 6) for v in col))); c.drawPath(fl, stroke((150, 122, 78), .7, 2))
    for s in (-1, 1): c.drawLine(s * w / 2, h / 2, s * w * .06, h * .06, stroke((150, 122, 78), .55, 2))
    c.drawRect(R_, stroke((172, 146, 100), .6, 1.6)); seal(c, 0, h * .10, h * .17)


def pile():
    if 'pile' not in V._C:
        r = np.random.default_rng(23); L = []
        base = [(140, 500), (930, 520), (250, 300), (820, 260), (540, 520), (170, 760), (900, 720), (300, 1800), (840, 1760), (120, 1420), (960, 1330), (560, 1650), (330, 1060), (780, 1060), (540, 1330), (200, 1620), (900, 1560)]
        for i, (x, y) in enumerate(base): L.append((x + r.uniform(-30, 30), y + r.uniform(-30, 30), r.uniform(-26, 26), r.uniform(520, 640), i))
        V._C['pile'] = L
    return V._C['pile']


def sprite(i, w):
    k = ('let', i)
    if k not in V._C:
        s = skia.Surface(760, 560); c = s.getCanvas(); c.clear(skia.Color(0, 0, 0, 0)); c.translate(380, 270); letter(c, w, w * .64, 70 + i); V._C[k] = s.makeImageSnapshot()
    return V._C[k]


def letters(c, t, t0, upto=17):
    for i, (x, y, ro, w, j) in enumerate(pile()[:upto]):
        ti = t0 + (i / 16) ** .85 * .85; u = prog(t, ti, .2)
        if u <= 0: continue
        s = 1 + 1.1 * (1 - eo(u)) - .03 * math.sin(math.pi * prog(t, ti + .2, .14)); c.save(); c.translate(x, y - 260 * (1 - eo(u))); c.rotate(ro + (1 - eo(u)) * 26); c.scale(s, s); put(c, sprite(j, w), -380, -270, 760, 560, clamp(u * 3)); c.restore()


def scene_letters(c, t):
    scene_marcus(c, min(t, TC + .2)); letters(c, t, TC - .25)
    k = spring(t - TC - .55, 14, .7)
    if t > TC + .55:                                      # the open letter on top carries the text
        c.save(); c.translate(540, 850 + (1 - k) * -900); c.rotate(-1.6 + (1 - k) * 9); z = 1 + .03 * prog(t, TC + .55, 2.4); c.scale(z, z); R_ = skia.Rect(-455, -340, 455, 340)
        c.save(); c.translate(10, 26); c.drawRect(R_, P((34, 20, 6), .55, MaskFilter=blur(34))); c.restore(); c.drawRect(R_, P((252, 248, 238)))
        for y in (-115, 112): c.drawLine(-455, y, 455, y, stroke((206, 190, 160), .7, 2));
        f = F(nr(540), 86); rise(c, 'They brought him', f, 0, -186, t, TC + .62, dy=20, d=.2); rise(c, 'the traitor’s letters.', F(nr(740), 84), 0, -80, t, TC + .7, dy=20, d=.2)
        a = prog(t, TC + 1.2, .05)
        if a > 0:
            f2 = F(nr(540), 90); q = prog(t, TC + 1.2, .14); s = 1 + .7 * (1 - eo(q)); s_ = 'Every name inside.'; w = f2.measureText(s_); marker(c, -w / 2 - 14, w / 2 + 14, 156, 74, eio(prog(t, TC + 1.36, .26)), 8, NEON, .88); c.save(); c.scale(s, s); line(c, s_, f2, 0, 188 / s, INK, a); c.restore()
        c.drawRect(R_, stroke((196, 174, 132), .5, 2)); c.restore()


def scene_fire(c, t):
    """The dark world behind the burning pile: 'He destroyed them. Unread.'"""
    c.drawImage(void(), 0, 0); light(c, 540, 1700, 1100, .34 + .06 * math.sin(t * 13) + .04 * math.sin(t * 29), (255, 150, 50)); embers(c, t, TD, 190, 8, 1700, 2.4)
    tu = TD + .95; f = F(nr(540), 108); rise(c, 'He destroyed them.', f, 540, 560, t, TD + .42, LIGHT)
    q = prog(t, tu, .16)
    if q > 0:
        hot = math.exp(-(t - tu) * 3.6); s = 1 + 1.3 * (1 - eo(q)); fb = F(nr(760), 236); light(c, 540, 730, 900, .5 * hot); c.save(); c.translate(540, 730); c.scale(s, s); c.translate(-540, -730); neon(c, text_path('Unread.', fb, 540, 800), clamp(q * 2), hot, 1 + hot + .05 * math.sin(t * 11)); c.restore()


def scene_quote2(c, t):
    c.drawImage(void(), 0, 0)
    if 'mface' not in V._C:
        v = marcus()[4]; h, w = v.shape; cr = v[int(h * .0):int(h * .50), int(w * .24):int(w * .82)]; g = np.array((20, 12, 4)) + (np.array((236, 182, 80)) - np.array((20, 12, 4))) * cr[..., None] ** 1.2; yy, xx = np.mgrid[0:cr.shape[0], 0:cr.shape[1]]
        V._C['mface'] = (to_img(np.dstack([g, np.clip(1.1 - 2.2 * np.sqrt((xx / cr.shape[1] - .5) ** 2 + (yy / cr.shape[0] - .5) ** 2), 0, 1) * 255])), cr.shape[1] / cr.shape[0])
    im_, ar = V._C['mface']; hh = 1500 * (1 + .05 * prog(t, TE, 5)); ww = hh * ar; put(c, im_, 540 - ww / 2, 900 - hh / 2, ww, hh, .34 * prog(t, TE + .1, .8)); embers(c, t, TD, 190, 8, 1700, 2.4); dust(c, t, 60, 12)
    f = F(fell(), 100); t0 = TE + .3
    L = (('“…how much more', ()), ('pain is brought', ()), ('on us by', ()))
    for i, (s, g) in enumerate(L): words(c, s, f, 540, 560 + i * 122, t, t0 + i * .16, .05, (250, 244, 232), g)
    ta = t0 + .68; q = prog(t, ta, .16); fb = F(nr(760), 190)
    if q > 0:
        hot = math.exp(-(t - ta) * 3.6); s = 1 + 1.2 * (1 - eo(q)); c.save(); c.translate(540, 960); c.scale(s, s); c.translate(-540, -960); neon(c, text_path('the anger…”', F(fell(), 178), 540, 1010), clamp(q * 2), hot, 1 + hot); c.restore()
    tc = ta + .45; sparkle(c, 540, 1120, 30 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .35)); line(c, 'MARCUS AURELIUS, MEDITATIONS 11.18', F(nr(600, 12), 31), 540, 1212, (226, 186, 92), a, 4); line(c, 'tr. George Long', F(fell(True), 40), 540, 1266, (190, 168, 128), a)


def scene_day10(c, t):
    """A new sheet lands: Day 10? Then the number rolls back to 9 and the hook is whole again."""
    tr = DUR - .62; k = prog(t, tr, .42); rest = eio(prog(t, DUR - .34, .26))
    scene_hook2(c, 0., '10', '9', k, rest)
    if rest < 1:
        a = 1 - prog(t, tr - .05, .2); q = eo(prog(t, TF + .38, .22)) * a; f = F(nr(540), 98); left(c, 'Still counting?', f, 88, 1060 + 30 * (1 - q), INK, q)


def fold(a, b, k):
    """The letter is folded: the bottom half comes up over the top half, then the packet flips away over the top edge."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); A = to_img(a); p, q = eio(prog(k, 0, .56)), ei(prog(k, .5, .5)); mid = 960
    c.drawRect(skia.Rect(0, 0, W, H), P((20, 12, 4), .38 * (1 - q)))
    def quad(src, dst, img, shade, back=False):
        m = skia.Matrix(); m.setPolyToPoly([skia.Point(*z) for z in src], [skia.Point(*z) for z in dst]); c.save(); c.concat(m)
        if back: c.save(); c.clipRect(skia.Rect(src[0][0], src[0][1], src[2][0], src[2][1])); c.drawImage(paper(6), 0, 0); [c.drawLine(0, y, W, y, stroke((150, 122, 78), .10, 2)) for y in range(60, 1900, 74)]; c.restore()
        else: c.save(); c.clipRect(skia.Rect(src[0][0], src[0][1], src[2][0], src[2][1])); c.drawImage(img, 0, 0); c.restore()
        c.drawRect(skia.Rect(src[0][0], src[0][1], src[2][0], src[2][1]), P((20, 12, 4), shade)); c.restore()
    top = mid * (1 - q); wb = 1 + .5 * math.sin(math.pi * min(1, q)) if q > 0 else 1
    if q < 1:
        e = W * wb / 2; quad([(0, 0), (W, 0), (W, mid), (0, mid)], [(0, 0), (W, 0), (540 + e, top + .01), (540 - e, top + .01)], A, .22 * q, back=p >= 1 and q > 0)
    if p < 1:
        an = p * math.pi; y = mid + 960 * math.cos(an); s = 1 + .34 * math.sin(an); e = W * s / 2
        if math.cos(an) > 0: quad([(0, mid), (W, mid), (W, H), (0, H)], [(0, mid), (W, mid), (540 + e, y), (540 - e, y)], A, .30 * math.sin(an))
        else: quad([(0, mid), (W, mid), (W, H), (0, H)], [(0, mid), (W, mid), (540 + e, y), (540 - e, y)], A, .18 * math.sin(an), back=True)
    elif q <= 0: quad([(0, 0), (W, 0), (W, mid), (0, mid)], [(0, 0), (W, 0), (W, mid), (0, mid)], A, 0, back=True)
    return arr(sf)


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook2, t)
    elif t < TB + .5: a = fold(im(scene_hook2, TB), im(scene_marcus, t), (t - TB) / .5)
    elif t < TC - .25: a = im(scene_marcus, t)
    elif t < TD: a = im(scene_letters, t)
    elif t < TD + .75: a = burn_mix(im(scene_letters, TD), im(scene_fire, t), (t - TD) / .75, 540, 1560, 77, 1 - prog(t, TD + .62, .13))
    elif t < TE: a = im(scene_fire, t)
    elif t < TE + .4:
        k = eio((t - TE) / .4); a = np.clip(im(scene_fire, t).astype(np.float32) * (1 - k) + im(scene_quote2, t).astype(np.float32) * k, 0, 255).astype(np.uint8)
    elif t < TF: a = im(scene_quote2, t)
    elif t < TF + .34: a = sheet_drop(im(scene_quote2, t), im(scene_day10, t), (t - TF) / .34, -6)
    else: a = im(scene_day10, t)
    return shake(a, t, [(.04, 10), *[(.18 + i * .1, 3.5) for i in range(8)], (1.1, 11), (TC + .66, 12), (TC + 1.28, 8), (TD + .02, 9), (TD + 1.03, 22), (TE + 1.06, 12), (TF + .25, 14)])


Em, C_, Am, B_, G_ = (82.41, 123.47, 164.81, 196., 246.94), (65.41, 130.81, 164.81, 196., 261.63), (55., 110., 164.81, 220., 261.63), (61.74, 123.47, 155.56, 185., 246.94), (49., 98., 146.83, 196., 246.94)
BED = [(0, TB, Em, .95), (TB, TC, C_, 1.), (TC, TD, Am, 1.), (TD + .4, TE, B_, 1.), (TE, TF, Em, 1.1), (TF, DUR, B_, .95)]
PULSE = [(0, TB, 4, .7), (TB, TC, 4, .8), (TC + .66, TD, 3, .7), (TD + 1.03, TE, 2, .6), (TE + 1.06, TF + .25, 3, .4), (TF + .25, DUR, 2, .7)]
CUES = [(0., 'hit_soft', 1.2), (0., 'boom', .8), (.02, 'paper_land', .6), *[(.17 + i * .1, 'tap', .42 + .02 * i, .92 + .035 * i) for i in range(8)], *[(.15 + i * .1, 'ink', .13, 1 + .05 * i) for i in range(8)], (1.06, 'ink', .4, .85), (1.1, 'punch', .95, .9), (1.45, 'ink', .34, 1.15), (1.7, 'tap', .4),
        (TB + .1, 'paper', .5, .8), (TB + .28, 'paper_land', .9, .9), (TB + .42, 'whoosh', .3), (TB + .55, 'whoosh_low', .3), (TB + .75, 'tap', .8, .8), (TB + .9, 'tap', .45, 1.2), (TB + 1.25, 'marker', .28), (TB + 1.43, 'hit_soft', .75),
        *[(TC - .25 + (i / 16) ** .85 * .85 + .17, 'paper_land', .40 + .03 * (i % 4), .85 + .05 * ((i * 5) % 7)) for i in range(17)], (TC + .66, 'hit_soft', 1.05, .85), (TC + .66, 'boom', .6), (TC + 1.28, 'punch', .8), (TC + 1.46, 'marker', .28, 1.1),
        (TD + .25, 'flame', .55), (TD + .05, 'boom', .8, .8), (TD, 'crackle', .75, TE - TD + 2.2), (TD + .92, 'riser2', .25), (TD + 1.0, 'hit_big', 1.5, .9), (TD + .97, 'boom', 1.2), (TD + 1., 'bell', .5), (TD + 1.1, 'shimmer', .16, .8),
        (TE + .2, 'whoosh_low', .22, .7), (TE + 1.05, 'boom', 1.), (TE + 1.05, 'hit_soft', 1.), (TE + 1.05, 'bell', .4, .75), (TE + 1.6, 'shimmer', .12, 1.1),
        (TF + .14, 'whoosh', .34), (TF + .25, 'paper_land', .9), (TF + .25, 'hit_soft', .8), (TF + .42, 'tap', .4), *[(DUR - .6 + i * .07, 'tick2', .3, .8 + .06 * i) for i in range(6)], (DUR - .18, 'punch', .6), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s02_day_nine', frame, DUR, 's02_day_nine')
