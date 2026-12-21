"""'Seneca's Warning to Every Man Who Likes Being Alone' · f08, Steadfast Letters (Letter 10), 16:9, narrated by Jett (22/12/2026).
The symbol: a bronze hand mirror (Art Institute of Chicago 103304). Dull patina that shows nothing; it clears a little at each
question, breaks open in gold on "a sound mind", and at the very end shows the man with the door open behind him.
python3 sheet.py f08_alone folha.png 1,3,5 4 .25   ·   python3 tools/audit.py f08_alone   ·   VSCO=... tools/finish.sh f08_alone <dir>"""
import json, math, sys
from film import *
import exile as E
X = Film('f08_alone', {1: .40, 2: 34.95, 3: 75.95, 4: 115.45, 5: 159.55, 6: 208.85, 7: 252.05, 8: 294.65, 9: 335.95}, 365.0); w, em = X.w, X.em
N = lambda q, s: F(nr(q), s)
FL = lambda s, it=True: F(fell(it), s)
SEN = lambda: E.seneca()
LITE = (250, 214, 130)


def seq(k, word, n, occ=1):
    """Times of n words said one after another, starting with the occ-th `word` of block k."""
    ws = X._w[k]; i = [j for j, q in enumerate(ws) if q[0] == word][occ - 1]; return [X.T0[k] + q[1] for q in ws[i:i + n]]


# =============================================================== people, roads and paper of this film
def you_path(c, x, y, s, fill):
    """Head and shoulders of anybody."""
    p = skia.Path(); p.addOval(skia.Rect(-105, -330, 105, -70)); q = skia.Path(); q.moveTo(-60, -110); q.lineTo(60, -110); q.cubicTo(60, -30, 110, -14, 190, 12); q.cubicTo(290, 46, 320, 140, 330, 330); q.lineTo(-330, 330); q.cubicTo(-320, 140, -290, 46, -190, 12); q.cubicTo(-110, -14, -60, -30, -60, -110); q.close(); r = skia.Op(p, q, skia.PathOp.kUnion_PathOp); c.save(); c.translate(x, y); c.scale(s, s); fill(r); c.restore()


def figure(c, x, y, s=1., walk=0., ph=0., a=1., dark=False, staff=False, flip=False, beard=False, sit=False):
    """A man in a cloak seen from the side, (x, y) = his feet. walk 0..1 swings the legs (ph = step phase)."""
    if a <= 0: return
    ln = LITE if dark else INK; body = (14, 10, 6) if dark else INK; c.save(); c.translate(x, y - 6 * walk * abs(math.sin(ph))); c.scale(-s if flip else s, s)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    if not dark and not sit: c.drawOval(skia.Rect(-70, -10, 90, 12), P((40, 26, 10), .35, MaskFilter=blur(8)))
    sw = walk * 24 * math.sin(ph); p = skia.Path()
    for g in (-1, 1):
        if sit: q = skia.Path(); q.addRoundRect(skia.Rect(-14, -164 + 4 * g, 120, -136 + 4 * g), 12, 12); q.addRoundRect(skia.Rect(96, -160, 122, 0), 10, 10); q.addRoundRect(skia.Rect(96, -18, 150, 2), 8, 8); p.addPath(q); continue
        q = skia.Path(); q.addRoundRect(skia.Rect(-12, 0, 12, 150), 10, 10); q.addRoundRect(skia.Rect(-12, 132, 34, 152), 8, 8); m = skia.Matrix(); m.setRotate(g * sw); m.postTranslate(0, -150); q.transform(m); p.addPath(q)
    k = skia.Path(); k.moveTo(-36, -330); k.cubicTo(-62, -250, -74, -190, -66, -122); k.lineTo(60, -118); k.cubicTo(66, -190, 54, -270, 36, -330); k.close(); p.addPath(k); p.addCircle(4, -368, 30); p.addRect(skia.Rect(-10, -346, 16, -322))
    if beard: b = skia.Path(); b.moveTo(10, -352); b.quadTo(44, -340, 30, -306); b.quadTo(14, -318, 6, -336); b.close(); p.addPath(b)
    r = skia.Op(p, skia.Path(), skia.PathOp.kUnion_PathOp) or p
    if dark: c.drawPath(r, P((255, 180, 60), .45, Style=skia.Paint.kStroke_Style, StrokeWidth=12, MaskFilter=blur(8), BlendMode=skia.BlendMode.kPlus)); c.drawPath(r, P(body)); c.drawPath(r, stroke(ln, 1, 3.4))
    else: c.drawPath(r, P(body)); c.drawLine(-30, -300, 40, -150, stroke((250, 245, 232), .22, 3))
    if staff: c.drawLine(52, -262, 92, 0, stroke(ln if dark else INK, 1, 8)); c.drawLine(52, -262, 92, 0, stroke(GOLD2, 1, 3))
    if a < 1: c.restore()
    c.restore()


def road(c, t, vx=CX, vy=430, a=1., stone=1.):
    """A Roman road running to the horizon, cypresses on both sides, a milestone near us."""
    c.drawLine(0, vy, W, vy, stroke(INK, .7 * a, 3))
    for i in range(1, 16): u = (i / 16) ** 1.8; yy = vy + (H - vy) * u; c.drawLine(0, yy, W, yy, stroke(INK, .10 * a, 2))
    p = skia.Path(); p.moveTo(vx - 10, vy); p.lineTo(vx + 10, vy); p.lineTo(vx + 980, H + 20); p.lineTo(vx - 980, H + 20); p.close(); c.drawPath(p, P((238, 228, 204), a)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for i in range(1, 30):
        u = (i / 30) ** 2.1; yy = vy + (H - vy) * u; hw = 10 + 970 * u; c.drawLine(vx - hw, yy, vx + hw, yy, stroke(INK, .28 * a * stone, 1 + 3 * u))
        for j in range(-4, 5): xx = vx + (j + .5 * (i % 2)) * hw / 4.5; c.drawLine(xx, yy, xx, yy + (H - vy) * ((i + 1) / 30) ** 2.1 - (H - vy) * u, stroke(INK, .16 * a * stone, 1 + 2 * u))
    c.restore(); c.drawPath(p, stroke(INK, a, 4))
    for g in (-1, 1):
        for i in range(8):
            u = ((i + 1) / 8.6) ** 1.7; yb = vy + (H - vy) * u; x = vx + g * (10 + 970 * u + 70 + 260 * u); hh = 30 + 560 * u; ww = hh * .13; q = skia.Path(); q.moveTo(x, yb - hh); q.cubicTo(x + ww, yb - hh * .72, x + ww * .9, yb - hh * .22, x + ww * .2, yb - hh * .08); q.lineTo(x - ww * .2, yb - hh * .08); q.cubicTo(x - ww * .9, yb - hh * .22, x - ww, yb - hh * .72, x, yb - hh); q.close()
            c.drawLine(x, yb - hh * .1, x, yb, stroke(INK, a, 2 + 5 * u)); c.drawOval(skia.Rect(x - ww, yb - 6 * u, x + ww * 1.6, yb + 8 * u), P((40, 26, 10), .25 * a, MaskFilter=blur(6))); c.drawPath(q, P((236, 226, 202), a)); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
            for j in range(int(8 + 30 * u)): yy = yb - hh * (j + .5) / int(8 + 30 * u); c.drawLine(x - ww, yy + ww * .3, x + ww, yy - ww * .2, stroke(INK, .55 * a, 1 + 2 * u))
            c.restore(); c.drawPath(q, stroke(INK, a, 1.5 + 3 * u))




def milestone(c, x, y, h, a=1.):
    """A Roman milestone: a short round column with its mile number."""
    wd = h * .34; c.drawOval(skia.Rect(x - wd * .9, y - 14, x + wd * 1.1, y + 16), P((40, 26, 10), .4 * a, MaskFilter=blur(10))); c.drawRect(skia.Rect(x - wd / 2, y - h, x + wd / 2, y), P((236, 226, 202), a)); c.drawOval(skia.Rect(x - wd / 2, y - h - 18, x + wd / 2, y - h + 18), P((246, 238, 220), a)); c.drawOval(skia.Rect(x - wd / 2, y - h - 18, x + wd / 2, y - h + 18), stroke(INK, a, 4))
    for i in range(9): u = i / 8; c.drawLine(x + wd * (.1 + .38 * u), y - h, x + wd * (.1 + .38 * u), y, stroke(INK, (.06 + .3 * u) * a, 2))
    c.drawLine(x - wd / 2, y - h, x - wd / 2, y, stroke(INK, a, 4)); c.drawLine(x + wd / 2, y - h, x + wd / 2, y, stroke(INK, a, 4)); line(c, 'M·P', N(700, h * .13), x - wd * .05, y - h * .62, INK, a); line(c, 'III', N(700, h * .16), x - wd * .05, y - h * .40, INK, a)


def letter_sheet(c, x, y, w_, rot=0., a=1., k=1., strike_k=(0, 0, 0), lines=14):
    """Seneca's letter: the greeting every letter opens with, the first words of Letter 10 in Latin, then the rest."""
    h_ = w_ * 1.3; sheet(c, x, y, w_, h_, rot, a, (250, 244, 228)); s = w_ / 1000; f1 = F(fell(), 46 * s)
    line(c, 'SENECA LUCILIO SUO SALUTEM', F(fell(), 42 * s), 0, -h_ / 2 + 120 * s, INK, a * k, 3)
    line(c, 'Ita est, non muto sententiam:', f1, 0, -h_ / 2 + 230 * s, INK, a * k)
    for i, q in enumerate(('fuge multitudinem,', 'fuge paucitatem,', 'fuge etiam unum.')):
        yy = -h_ / 2 + (310 + 70 * i) * s; line(c, q, f1, 0, yy, INK, a * k); fw = f1.measureText('fuge'); x0 = -f1.measureText(q) / 2; strike(c, x0 - 8, x0 + fw + 8, yy - 14 * s, strike_k[i], 9 * s, INK, 4 + i)
    r = np.random.default_rng(6)
    for i in range(lines):
        yy = -h_ / 2 + (560 + 50 * i) * s; xe = r.uniform(300, 400) * s if i < lines - 1 else 120 * s; p = skia.Path(); p.moveTo(-400 * s, yy)
        for j in range(60): xx = lerp(-400 * s, xe, j / 59); p.lineTo(xx, yy + 6 * s * math.sin(j * 1.9 + i) * r.uniform(.4, 1))
        c.drawPath(p, stroke(INK, .55 * a * k, 3 * s))
    c.restore()


def floor_ink(c, y=860, x0=140, x1=W - 140): c.drawLine(x0, y, x1, y, stroke(INK, .9, 5)); [c.drawLine(x, y + 6, x - 46, y + 38, stroke(INK, .22, 2.4)) for x in range(int(x0) + 50, int(x1), 30)]
def floor_dark(c, y=860): c.drawLine(120, y, W - 120, y, stroke((226, 178, 70), .45, 3)); [c.drawLine(x, y + 8, x - 60, y + 44, stroke((226, 178, 70), .10, 2)) for x in range(160, W - 60, 34)]


def thumb_a(c, a=1.):
    """Thumbnail A, also the first frame: the dull mirror and BAD COMPANY."""
    mirror(c, 1475, 520, 385, 0.); f = N(800, 250); marker(c, 110, 140 + f.measureText('BAD') + 30, 480 - 80, 190, a, 4, NEON, .9); left(c, 'BAD', f, 130, 480, INK, a); left(c, 'COMPANY.', N(800, 128), 136, 690, INK, a)


# =============================================================== 1 · the young man on the road
def s1a(t):
    sf, c = sheet_bg(1); hit = .20
    if t < hit: thumb_a(c); return out(sf)
    gl = prog(t, hit, 1.6); mirror(c, 1475, 520, 385, 0., glint=gl if gl < 1 else -1); k = eo(prog(t, hit, .1)); z = 1.3 - .3 * k; f = N(800, 212); c.save(); c.translate(130, 660); c.scale(z, z); ta = w(1, 'alone')
    marker(c, -20, f.measureText('ALONE') + 20, -68, 146, eio(prog(t, ta, .3)), 6, NEON, .9); left(c, 'ALONE', f, 0, 0, INK, k); c.restore()
    em(c, 'who likes being', 92, 140, 430, t, w(1, 'likes') - .1, w_='fell', it=True, anchor='l'); drop_note(c, "Seneca's warning", 470, 190, -2.5, N(760, 72), t, w(1, 'warning') - .15, pad=40, h=118, seed=11)
    cite(c, 'BRONZE HAND MIRROR, 470–450 BC · ART INSTITUTE OF CHICAGO', t, 1.0, 1475, 1012, size=19); return out(sf)


def s1b(t):
    sf, c = dark_bg(700, 540, .9); G = goldpic('candle_rembrandt.jpg', gamma=1.05, clahe=2., vignette=.78, crop=(.04, .04, .96, .96)); u = t - 5.6; lay(c, G, 620, 560, 1000 * (1 + .012 * u), 0, eo(prog(t, 5.6, .5)))
    em(c, 'from a house', 110, 1430, 420, t, w(1, 'house') - .25, rgb=LIGHT, w_=640); em(c, 'he almost', 96, 1430, 590, t, w(1, 'almost'), rgb=LIGHT, w_='fell', it=True); em(c, 'never left', 170, 1430, 790, t, w(1, 'never'), gold=True, w_=780)
    cite(c, 'REMBRANDT, STUDENT AT A TABLE BY CANDLELIGHT · ART INSTITUTE OF CHICAGO', t, 6.3, 620, 1040, True, 19); dust(c, t, 50, 3, .8); return out(sf)


def s1c(t):
    sf, c = sheet_bg(2); u = t - 9.4; print_on(c, 'ponte_lugano.jpg', 690, 520, 1080 + 12 * u, -1.4, gamma=.85, clahe=1.8, size=1.6)
    em(c, 'a philosopher', 84, 1530, 330, t, w(1, 'philosopher'), w_='fell', it=True); drop_note(c, 'Crates', 1530, 520, 2.5, N(800, 140), t, w(1, 'crates') - .12, pad=56, h=210, seed=13); em(c, 'outside the city', 86, 1530, 760, t, w(1, 'outside'), w_=640)
    cite(c, 'PIRANESI, PONTE LUCANO ON THE ANIO, 1763 · ART INSTITUTE OF CHICAGO', t, 10.2, 690, 1030, size=19); return out(sf)


def s1d(t):
    sf, c = sheet_bg(3); c.save(); cam(c, 1 + .02 * (t - 13.2), CX, 600); road(c, t, vy=480); milestone(c, 1640, 960, 320); ty = w(1, 'young'); u = prog(t, ty - .3, 4.0); figure(c, CX + 30, lerp(520, 660, u), lerp(.10, .40, u), 1, t * 6, eo(prog(t, ty - .3, .4)))
    c.restore(); em(c, 'empty', 190, 330, 250, t, w(1, 'empty') - .1, w_='fell', it=True, out_=ty - .3); em(c, 'a young man', 120, 400, 240, t, ty - .1, w_=760); em(c, 'by himself', 100, 1500, 240, t, w(1, 'himself') - .15, w_='fell', it=True); return out(sf)


def s1e(t):
    sf, c = sheet_bg(4); floor_ink(c, 900, 200, 1720); figure(c, 640, 900, 1.25, 0, 0, 1, staff=True, beard=True); figure(c, 1300, 900, 1.2, 0, 0, 1, flip=True)
    k = eo(prog(t, w(1, 'what') - .1, .3)); (thought(c, 620, 230, 560, 230, 'all alone?', FL(84), k, (650, 420)) if k > 0 else None)
    q = seq(1, 'i', 4); k2 = eo(prog(t, q[0] - .1, .3))
    if k2 > 0: sheet(c, 1340, 250, 760, 200, 1.5, k2); quote(c, ('“I am communing', 'with myself.”'), 0, -20, 66, t, q, INK, ('myself',)); c.restore()
    cite(c, 'CRATES AND THE YOUNG MAN · SENECA, LETTER 10.1', t, w(1, 'what'), CX, 1010, size=22); return out(sf)


def s1f(t):
    sf, c = dark_bg(CX, 520, .9); floor_dark(c, 900); mirror(c, CX + 260, 470, 330, 0., True, rot=-2); figure(c, CX - 330, 900, 1.15, 0, 0, 1, True)
    em(c, 'Crates looks at him', 76, 520, 170, t, w(1, 'crates', 2) - .1, rgb=LIGHT, w_=560); em(c, 'a long moment', 120, 520, 300, t, w(1, 'long') - .1, rgb=LIGHT, w_='fell', it=True); dust(c, t, 40, 3, .7); return out(sf)


def s1g(t):
    sf, c = sheet_bg(5); q1 = seq(1, 'pray', 4); st = q1 + [q1[-1] + .3, q1[-1] + .5] + seq(1, 'and', 4, 3)
    sheet(c, CX, 520, 1380, 640, -1, eo(prog(t, 27.6, .3))); quote(c, ('“Pray be careful, then,”', 'said Crates, “and take', 'good heed;”'), 0, -150, 104, t, st, INK, ('careful', 'heed')); c.restore()
    cite(c, 'SENECA, LETTER 10.1 · TR. RICHARD M. GUMMERE', t, w(1, 'careful'), CX, 950, size=26); return out(sf)


def s1h(t):
    sf, c = dark_bg(CX, 560, 1.); tb = w(1, 'bad'); q = t - tb - .1; mirror(c, CX, 520, 470, 0., True, a=.22 + .2 * math.exp(-max(0, q) * 3) * (q > 0))
    em(c, 'you are communing with a', 76, CX, 250, t, w(1, 'communing', 2) - .2, rgb=LIGHT, w_='fell', it=True); k = eo(prog(t, tb + .06, .1))
    if k > 0: z = 1.45 - .45 * k; c.save(); c.translate(CX, 640); c.scale(z, z); c.drawRect(skia.Rect(-860, -230, 860, 120), P((6, 4, 2), .6 * k, MaskFilter=blur(70))); neon(c, text_path('BAD MAN.', N(800, 250), 0, 70), k, math.exp(-max(0, q) * 4) * .8, .9 + .7 * math.exp(-max(0, q) * 5)); c.restore()
    dust(c, t, 60, 3, .8); return out(sf)


# =============================================================== 2 · the promise and the signature
def s2a(t):
    sf, c = sheet_bg(6); ti, tw = w(2, 'insulting'), w(2, 'warning'); f = N(790, 170); s = 'insulting'; a = eo(prog(t, ti - .1, .2)); left(c, s, f, 150, 420, INK, a); strike(c, 130, 170 + f.measureText(s), 370, eio(prog(t, ti + .55, .25)), 22, INK, 3)
    marker(c, 130, 170 + f.measureText('warning'), 690 - 60, 150, eio(prog(t, tw, .3)), 7); em(c, 'warning', 170, 150, 690, t, tw, w_=790, anchor='l'); em(c, "he wasn't", 80, 156, 240, t, w(2, "wasn't") - .1, w_='fell', it=True, anchor='l')
    figure(c, 1350, 900, 1.0, 0, 0, 1, staff=True, beard=True); figure(c, 1640, 900, .95, 0, 0, 1, flip=True); floor_ink(c, 900, 1100, 1840); return out(sf)


def s2b(t):
    sf, c = sheet_bg(1); tc = w(2, 'company'); floor_ink(c, 880, 1000, 1840); chair(c, 1560, 880, .95); figure(c, 1290, 880, 1.05, 0, 0, 1)
    em(c, 'being alone', 100, 150, 300, t, w(2, 'being') - .1, w_='fell', it=True, anchor='l'); em(c, "doesn't give you", 84, 156, 450, t, w(2, "doesn't"), w_=640, anchor='l'); f = N(800, 128); a = eo(prog(t, w(2, 'new') - .1, .25)); left(c, 'new company', f, 150, 650, INK, a); strike(c, 130, 170 + f.measureText('new company'), 608, eio(prog(t, tc + .45, .3)), 20, INK, 5)
    k = eo(prog(t, tc + .45, .3)); (line(c, '?', N(800, 260), 1720, 560, INK, k) if k > 0 else None); return out(sf)


def s2c(t):
    sf, c = dark_bg(CX, 520, .8); tl, ta = w(2, 'locks'), w(2, 'already'); floor_dark(c, 900)
    door(c, 1730, 900, 300, 620, 0., True); bolt(c, 1730, 560, .6, prog(t, tl + .05, .2), True); mirror(c, 480, 420, 220, 0., True); figure(c, 780, 900, 1.05, 0, 0, 1, True, flip=True)
    em(c, 'locked in a room', 96, 1190, 200, t, tl - .05, rgb=LIGHT, w_=640); em(c, 'with the man you', 76, 1190, 600, t, w(2, 'man') - .1, rgb=LIGHT, w_='fell', it=True); em(c, 'already are', 128, 1190, 780, t, ta - .05, gold=True, w_=780); dust(c, t, 40, 3, .6); return out(sf)


def s2d(t):
    sf, c = sheet_bg(2); tt, th = w(2, 'test'), w(2, 'three'); letter_sheet(c, 600, 560 + (1 - eo(prog(t, 45.7, .4))) * 900, 760, -2 + .5 * math.sin(t * .6), 1, 1, lines=8)
    em(c, 'in a letter', 92, 1430, 250, t, w(2, 'letter') - .1, w_='fell', it=True); k = eo(prog(t, tt - .08, .14))
    if k > 0: z = 1.5 - .5 * k; c.save(); c.translate(1430, 450); c.rotate(-5); c.scale(z, z); r = skia.Rect(-250, -86, 250, 72); c.drawRect(r, P((250, 245, 232), .9 * k)); c.drawRect(r, stroke(INK, k, 11)); line(c, 'a test', N(800, 120), 0, 30, INK, k); c.restore()
    for i, s in enumerate(('I', 'II', 'III')): kk = spring(t - th - .05 - i * .14, 11, .7); (token(c, 1180 + i * 250, 790 - (1 - kk) * 700, 100, s, 1, 1) if kk > 0 else None)
    em(c, 'three questions', 70, 1430, 1000, t, w(2, 'questions'), w_=640); return out(sf)


def s2e(t):
    sf, c = sheet_bg(3); ts, tq = w(2, 'stronger'), w(2, 'worse'); mirror(c, 540, 540, 330, 0.); x = 1150; f = N(800, 140)
    ku = eio(prog(t, ts - .3, .6)); c.drawLine(x, 560, x, lerp(560, 230, ku), stroke(INK, 1, 9)); (c.drawPath(skia.Path().moveTo(x - 40, 270).lineTo(x, 200).lineTo(x + 40, 270).close(), P(INK)) if ku > .95 else None)
    kd = eio(prog(t, tq - .4, .6)); c.drawLine(x, 600, x, lerp(600, 880, kd), stroke(INK, .5, 9)); (c.drawPath(skia.Path().moveTo(x - 40, 860).lineTo(x, 930).lineTo(x + 40, 860).close(), P(INK, .5)) if kd > .95 else None)
    marker(c, x + 60, x + 80 + f.measureText('stronger'), 330 - 50, 120, eio(prog(t, ts + .1, .3)), 5); em(c, 'stronger', 140, x + 70, 330, t, ts - .05, w_=790, anchor='l'); em(c, 'or quietly', 74, x + 74, 760, t, w(2, 'quietly'), w_='fell', it=True, anchor='l')
    a = eo(prog(t, tq - .05, .3)); (left(c, 'worse', F(fell(True), 150), x + 70, 900 + 30 * eio(prog(t, tq + .3, 1.)), INK, a * (1 - .45 * prog(t, tq + .4, 1.))) if a > 0 else None); em(c, 'your time alone', 80, 540, 980, t, w(2, 'time'), w_='fell', it=True); return out(sf)


def s2f(t):
    sf, c = sheet_bg(4); tt, th = w(2, 'third'), w(2, 'himself'); sp = math.cos(math.pi * eio(prog(t, w(2, 'answer') - .5, .7))); y = 520 - (1 - spring(t - tt + .3, 10, .72)) * 900
    if sp >= 0: token(c, 640, y, 330, 'III', 1, sp)
    else: c.save(); c.translate(640, y); c.scale(-sp, 1); disc(c, 0, 0, 330); put_cut(c, SEN(), 0, 40, 640, 0); c.restore()
    em(c, 'the third one', 110, 1360, 360, t, tt - .05, w_=780); em(c, 'Seneca had to answer', 72, 1360, 560, t, w(2, 'seneca', 2), w_=640); em(c, 'about himself', 130, 1360, 740, t, th - .1, w_='fell', it=True)
    cite(c, 'SENECA · LUCAS VORSTERMAN AFTER RUBENS, 1638 · AIC', t, w(2, 'answer'), 640, 1010, size=20); return out(sf)


def s2g(t):
    """Our signature for this series: the gold seal with the star, Steadfast Letters."""
    sf, c = dark_bg(CX, 420); q = t - 61.95; k = spring(q - .1, 9, .7); light(c, CX, 400, 900, .3 + .4 * math.exp(-max(0, q - .45) * 3)); seal(c, CX, 400, 170 * min(1.15, k), 1, .05 * math.sin(t))
    ts = w(2, 'steadfast'); f = F(fell(True), 150); kk = eo(prog(t, ts - .15, .4))
    if kk > 0: neon(c, text_path('Steadfast Letters', f, CX, 760 + 20 * (1 - kk)), kk, .6 * math.exp(-max(0, t - ts) * 3), .8)
    line(c, 'one Stoic letter, for the life you’re living now', F(fell(True), 54), CX, 870, (226, 186, 92), eo(prog(t, w(2, 'stoic') - .1, .4))); line(c, 'THE STEADFAST', N(560, 40), CX, 990, (226, 186, 92), eo(prog(q, .8, .5)), 14); dust(c, t, 70, 3, .9); return out(sf)


def s2h(t):
    sf, c = dark_bg(1350, 560, .8); ta, ts, tc = w(2, 'alone', 3), w(2, 'subscribe'), w(2, 'company', 2); off = eio(prog(t, ta - .3, .8))
    insula(c, 1380, 1000, 840, 860, 3, 3, lambda i, j: 1. if (i, j) == (1, 1) else (1 - off) * (.4 + .6 * ((i * 3 + j) % 2)), True)
    em(c, 'most of your nights', 76, 470, 230, t, w(2, 'most'), rgb=LIGHT, w_='fell', it=True, out_=ts - .3); em(c, 'end alone', 120, 470, 380, t, w(2, 'end'), rgb=LIGHT, w_=640, out_=ts - .3); k = eo(prog(t, ts - .06, .14))
    if k > 0: z = 1.4 - .4 * k; c.save(); c.translate(470, 330); c.scale(z, z); neon(c, text_path('subscribe', N(800, 150), 0, 50), k, math.exp(-max(0, t - ts) * 4) * .8, .9 + .7 * math.exp(-max(0, t - ts) * 5)); c.restore()
    em(c, 'every Monday', 84, 470, 560, t, w(2, 'every') - .05, rgb=LIGHT, w_=640); line(c, 'a letter to keep you', F(fell(True), 70), 470, 720, LIGHT, eo(prog(t, w(2, 'letter', 3) - .1, .25))); kc = eo(prog(t, tc - .1, .25))
    if kc > 0: fc = N(800, 140); cw = fc.measureText('company'); c.drawLine(470 - cw / 2 - 20, 900, lerp(470 - cw / 2 - 20, 470 + cw / 2 + 20, eio(prog(t, tc + .15, .35))), 900, stroke(NEON, 1, 14)); line(c, 'company', fc, 470, 870, LITE, kc)
    dust(c, t, 50, 3, .7); return out(sf)


#@@SCENES@@


# =============================================================== the edit
def edit():
    return [(0, s1a, 1, None, 0, {}), (5.55, s1b, 0, mirror_wipe, .6, dict(cx=1475, cy=520)), (9.40, s1c, 1, lamp_out, .7, dict(cx=880, cy=560)), (13.20, s1d, 1, hourglass_drain, .7, {}), (18.40, s1e, 1, None, 0, {}), (23.30, s1f, 0, keyhole, .7, dict(cx=640, cy=500)), (27.60, s1g, 1, window_split, .6, {}), (31.15, s1h, 0, None, 0, {}),
            (34.90, s2a, 1, mirror_wipe, .55, dict(cx=CX, cy=520)), (38.30, s2b, 1, None, 0, {}), (41.25, s2c, 0, door_swing, .9, {}), (45.55, s2d, 1, lamp_out, .7, dict(cx=1150, cy=560)), (51.55, s2e, 1, window_split, .6, dict(seed=5)), (57.70, s2f, 1, mirror_wipe, .55, dict(cx=560, cy=540)), (61.90, s2g, 0, keyhole, .7, dict(cx=640, cy=520)), (68.55, s2h, 0, None, 0, {}),
            #@@EDIT@@
            ]


X.start(edit(), still=(s1a, s2g)); ED = X.ED
q = X.cues()
#@@CUES@@
CUES, HITS = q.done()
frame, DUR, OFF, T0 = X.frame, X.DUR, 0., X.T0
if 'mixer' in sys.modules: more_sounds(sys.modules['mixer'])
if __name__ == '__main__': X.main(globals())
