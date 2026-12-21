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
    em(c, 'locked in a room', 96, 1150, 200, t, tl - .05, rgb=LIGHT, w_=640); em(c, 'with the man you', 76, 1150, 600, t, w(2, 'man') - .1, rgb=LIGHT, w_='fell', it=True); em(c, 'already are', 112, 1150, 780, t, ta - .05, gold=True, w_=780); dust(c, t, 40, 3, .6); return out(sf)


def s2d(t):
    sf, c = sheet_bg(2); tt, th = w(2, 'test'), w(2, 'three'); letter_sheet(c, 600, 560 + (1 - eo(prog(t, 45.7, .4))) * 900, 760, -2 + .5 * math.sin(t * .6), 1, 1, lines=8)
    em(c, 'in a letter', 92, 1430, 250, t, w(2, 'letter') - .1, w_='fell', it=True); k = eo(prog(t, tt - .08, .14))
    if k > 0: z = 1.5 - .5 * k; c.save(); c.translate(1430, 450); c.rotate(-5); c.scale(z, z); r = skia.Rect(-250, -86, 250, 72); c.drawRect(r, P((250, 245, 232), .9 * k)); c.drawRect(r, stroke(INK, k, 11)); line(c, 'a test', N(800, 120), 0, 30, INK, k); c.restore()
    for i, s in enumerate(('I', 'II', 'III')): kk = spring(t - th - .05 - i * .14, 11, .7); (token(c, 1180 + i * 250, 790 - (1 - kk) * 700, 100, s, 1, 1) if kk > 0 else None)
    em(c, 'three questions', 70, 1430, 1000, t, w(2, 'questions'), w_=640); return out(sf)


def s2e(t):
    sf, c = sheet_bg(3); ts, tq = w(2, 'stronger'), w(2, 'worse'); mirror(c, 520, 540, 320, 0.); x = 1040; f = N(800, 128)
    ku = eio(prog(t, ts - .3, .6)); c.drawLine(x, 560, x, lerp(560, 230, ku), stroke(INK, 1, 9)); (c.drawPath(skia.Path().moveTo(x - 40, 270).lineTo(x, 200).lineTo(x + 40, 270).close(), P(INK)) if ku > .95 else None)
    kd = eio(prog(t, tq - .4, .6)); c.drawLine(x, 600, x, lerp(600, 880, kd), stroke(INK, .5, 9)); (c.drawPath(skia.Path().moveTo(x - 40, 860).lineTo(x, 930).lineTo(x + 40, 860).close(), P(INK, .5)) if kd > .95 else None)
    marker(c, x + 60, x + 80 + f.measureText('stronger'), 330 - 50, 120, eio(prog(t, ts + .1, .3)), 5); em(c, 'stronger', 128, x + 70, 330, t, ts - .05, w_=790, anchor='l'); em(c, 'or quietly', 74, x + 74, 760, t, w(2, 'quietly'), w_='fell', it=True, anchor='l')
    a = eo(prog(t, tq - .05, .3)); (left(c, 'worse', F(fell(True), 150), x + 70, 900 + 30 * eio(prog(t, tq + .3, 1.)), INK, a * (1 - .45 * prog(t, tq + .4, 1.))) if a > 0 else None); em(c, 'your time alone', 80, 520, 980, t, w(2, 'time'), w_='fell', it=True); return out(sf)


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


# =============================================================== 3 · the first question
def s3a(t):
    sf, c = sheet_bg(2); u = t - 75.9; c.save(); cam(c, 1.0 + .03 * u, 640, 520); letter_sheet(c, 640, 560, 800, -2, 1, 1, lines=8); c.restore()
    em(c, 'the letter opens', 86, 1440, 300, t, w(3, 'letter') - .1, w_='fell', it=True); em(c, 'with advice', 96, 1440, 440, t, w(3, 'advice'), w_=640); drop_note(c, 'extreme', 1440, 680, 3, N(800, 140), t, w(3, 'extreme') - .12, pad=60, h=210, seed=31); return out(sf)


def crowd(c, x, y, n, s, k, seed=1, cols=6):
    r = np.random.default_rng(seed)
    for i in range(n):
        kk = clamp(k * 1.6 - .6 * i / max(1, n)); (figure(c, x + (i % cols) * 120 * s * 1.6 + r.uniform(-10, 10) * s, y - (i // cols) * 60 * s, s, 0, 0, eo(kk), flip=bool(r.integers(2))) if kk > 0 else None)


def s3b(t):
    sf, c = sheet_bg(3); a1, a2, a3 = w(3, 'avoid'), w(3, 'avoid', 2), w(3, 'avoid', 3); letter_sheet(c, 470, 560, 700, -1.5, 1, 1, (eio(prog(t, a1 + .05, .3)), eio(prog(t, a2 + .05, .3)), eio(prog(t, a3 + .05, .3))), lines=7)
    for i, (s, ta, tn, n, y) in enumerate((('the many', a1, w(3, 'many'), 12, 330), ('the few', a2, w(3, 'few'), 3, 620), ('even one', a3, w(3, 'individual'), 1, 900))):
        crowd(c, 1080, y, n, .30, prog(t, ta - .2, .5), 7 + i); em(c, 'avoid', 70, 1000, y - 150, t, ta, w_='fell', it=True, anchor='l'); em(c, s, 84, 1200, y - 150, t, tn - .1, w_=760, anchor='l'); strike(c, 1040, 1080 + min(n, 6) * 58 + 60, y - 60, eio(prog(t, tn + .25, .3)), 14, INK, 9 + i)
    cite(c, 'SENECA, LETTER 10.1 · “FUGE” = AVOID', t, a1, 470, 1035, size=20); return out(sf)


def s3c(t):
    sf, c = sheet_bg(4); q = seq(3, 'i', 9); em(c, 'Why?', 200, 420, 330, t, w(3, 'why') - .05, w_='fell', it=True, out_=q[0] - .4); em(c, 'he tells his friend', 76, 420, 520, t, w(3, 'tells'), w_='fell', it=True, out_=q[0] - .4); mirror(c, 1580, 560, 260, 0.)
    k = eo(prog(t, q[0] - .35, .3))
    if k > 0: sheet(c, 660, 520, 1100, 470, -1.2, k); quote(c, ('“I dare to trust you', 'with your own self.”'), 0, -50, 100, t, q, INK, ('self',)); c.restore()
    cite(c, 'SENECA, LETTER 10.1 · TR. GUMMERE', t, q[2], 660, 900, size=24); return out(sf)


def s3d(t):
    sf, c = sheet_bg(5); t1 = w(3, 'one'); k = spring(t - t1 + .25, 10, .72); token(c, 330, 300 - (1 - k) * 700, 150, 'I', 1, 1) if k > 0 else None; em(c, 'question one', 84, 330, 530, t, w(3, 'question') - .1, w_=640)
    cl = .22 * eio(prog(t, t1 + .1, 1.4)); mirror(c, 1430, 520, 360, cl, glint=prog(t, t1 + .2, 1.2) if t < t1 + 1.4 else -1)
    em(c, 'what do you', 70, 620, 720, t, w(3, 'what') - .05, w_='fell', it=True); em(c, 'reach for?', 150, 620, 880, t, w(3, 'reach') - .05, w_=790); tt = w(3, 'ten'); ka = eo(prog(t, w(3, 'first') - .2, .3))
    if ka > 0: hourglass(c, 830, 300, 280, prog(t, tt, 6.) * .2, 180 * (1 - eio(prog(t, tt - .3, .5))), ka); em(c, 'first 10 minutes', 60, 830, 500, t, tt - .1, w_=640)
    return out(sf)


def s3e(t):
    sf, c = sheet_bg(6); tk, tp, tj = w(3, 'keys'), w(3, 'phone'), w(3, 'jacket'); u = clamp((t - tk + .3) / .3); y = lerp(-300, 400, u ** 2); keys(c, 520, y, 1.15, -18 + 30 * (1 - u) + (4 * math.exp(-max(0, t - tk) * 4) * math.sin(t * 20) if t > tk else 0), 1, swing=math.exp(-max(0, t - tk) * 3) * math.sin((t - tk) * 12) if t > tk else 0)
    em(c, 'keys on the table', 76, 560, 170, t, tk - .1, w_='fell', it=True); kp = eo(prog(t, tp - .5, .4)); on = eio(prog(t, tp, .25))
    if kp > 0:
        phone(c, 1350 + 600 * (1 - kp), 560, 800, 6 - 4 * kp, on); f = F(nr(560, 14), 40); c.drawString('9:47', 34, 50, F(nr(650, 12), 30), P(INK, on)); [c.drawRoundRect(skia.Rect(30, 110 + i * 120, 370, 210 + i * 120), 20, 20, P(INK, .12 * on)) for i in range(5)]; [c.drawRoundRect(skia.Rect(30, 110 + i * 120, 30 + 340 * eo(prog(t, tp + .3 + i * .12, .2)), 210 + i * 120), 20, 20, P(GOLD2, .5 * on)) for i in range(5)]; c.restore()
    em(c, 'the phone', 120, 1350, 120, t, tp - .05, w_=780); em(c, 'before your jacket is off', 66, 620, 1035, t, tj - .2, w_='fell', it=True); return out(sf)


def s3f(t):
    sf, c = sheet_bg(1); k = .9 * eio(prog(t, 103.9, 5.8)); hourglass(c, 560, 540, 820, k, 0, 1, False, t); em(c, '10 minutes', 76, 560, 1040, t, w(3, 'ten', 2) - .1, w_='fell', it=True)
    td = w(3, 'default'); kk = eo(prog(t, td - .08, .14))
    if kk > 0: z = 1.5 - .5 * kk; c.save(); c.translate(1340, 330); c.rotate(-4); c.scale(z, z); r = skia.Rect(-330, -100, 330, 82); c.drawRect(r, P((250, 245, 232), .9 * kk)); c.drawRect(r, stroke(INK, kk, 11)); line(c, 'your default', N(800, 110), 0, 30, INK, kk); c.restore()
    em(c, 'what you grab', 110, 1340, 640, t, w(3, 'grab') - .1, w_=760); em(c, 'when nobody is asking', 72, 1340, 790, t, w(3, 'nobody') - .1, w_='fell', it=True); return out(sf)


def s3g(t):
    sf, c = sheet_bg(2); tn = w(3, 'noise'); r = np.random.default_rng(int(t * 12)); phone(c, 560, 560, 620, -4, 1.); c.restore(); kn = eo(prog(t, tn - .1, .3))
    for i in range(int(30 * kn)):
        an = r.uniform(0, 6.28); d0 = r.uniform(260, 330); d1 = d0 + r.uniform(60, 260); p = skia.Path(); p.moveTo(560 + d0 * math.cos(an), 560 + d0 * math.sin(an) * .8)
        for j in range(1, 7): u = j / 6; p.lineTo(560 + lerp(d0, d1, u) * math.cos(an) + r.normal(0, 14), 560 + lerp(d0, d1, u) * math.sin(an) * .8 + r.normal(0, 14))
        c.drawPath(p, stroke(INK, .8, 4))
    a = eo(prog(t, tn - .06, .2)); (line(c, 'noise', N(800, 190), 1380 + r.normal(0, 3) * a, 420 + r.normal(0, 3) * a, INK, a) if a > 0 else None)
    em(c, 'not time', 96, 1380, 640, t, w(3, 'not') - .05, w_=640); em(c, 'with yourself', 110, 1380, 790, t, w(3, 'yourself') - .1, w_='fell', it=True); return out(sf)


def s3h(t):
    sf, c = dark_bg(CX, 520, .9); floor_dark(c, 900); ts, tm = w(3, 'skipping'), w(3, 'meeting'); mirror(c, 1600, 420, 220, .22, True); chair(c, 1290, 900, .58, 1, True); q = t - ts
    for s, t1, y, sz in (('SKIPPING', ts, 430, 160), ('THE MEETING', tm, 640, 124)):
        k = eo(prog(t, t1 - .06, .14))
        if k > 0: z = 1.3 - .3 * k; c.save(); c.translate(600, y); c.scale(z, z); neon(c, text_path(s, N(800, sz), 0, 0), k, math.exp(-max(0, t - t1) * 4) * .8, .9 + .7 * math.exp(-max(0, t - t1) * 5)); c.restore()
    em(c, "you're", 70, 600, 220, t, ts - .25, rgb=LIGHT, w_='fell', it=True); dust(c, t, 50, 3, .7); return out(sf)


# =============================================================== 4 · the second question
def s4a(t):
    sf, c = sheet_bg(3); t2 = w(4, 'two'); k = spring(t - t2 + .25, 10, .72); token(c, 330, 300 - (1 - k) * 700, 150, 'II', 1, 1) if k > 0 else None; em(c, 'question two', 84, 330, 530, t, w(4, 'question') - .1, w_=640)
    cl = .22 + .18 * eio(prog(t, t2 + .2, 1.4)); mirror(c, 1430, 520, 360, cl, glint=prog(t, t2 + .3, 1.2) if t < t2 + 1.5 else -1)
    em(c, 'would you say', 70, 640, 700, t, w(4, 'would') - .05, w_='fell', it=True); em(c, 'out loud?', 160, 640, 870, t, w(4, 'out') - .05, w_=790); em(c, 'what you think alone', 60, 640, 990, t, w(4, 'think') - .1, w_='fell', it=True); return out(sf)


def s4b(t):
    sf, c = sheet_bg(4); hx, hy = 400, 760; you_path(c, hx, hy, .92, lambda p: (c.drawPath(p, P((40, 26, 10), .35, MaskFilter=blur(18))), c.drawPath(p, P(INK)))); em(c, 'the mind rehearses', 80, 420, 200, t, w(4, 'mind') - .1, w_='fell', it=True)
    ta, tg, ts, tw = w(4, 'argument'), w(4, 'grudge'), w(4, 'story'), w(4, 'wronged')
    thought(c, 900, 330, 430, 180, 'the argument', N(700, 54), eo(prog(t, ta - .15, .35)), (500, 520), seed=1)
    kg = eo(prog(t, tg - .15, .35)); thought(c, 1490, 300, 540, 230, 'the grudge', N(760, 76), kg, (1000, 470), seed=2)
    if t > w(4, 'replay') - .1: a = clamp((t - w(4, 'replay') + .1) * 4) * (1 - prog(t, ts - .3, .3)); p = skia.Path(); p.addArc(skia.Rect(1650, 170, 1770, 290), -60 - 400 * (t - 126), 290); c.drawPath(p, stroke(INK, a, 9))
    kss = eo(prog(t, ts - .15, .4)); thought(c, 1160, 760, 900, 320, 'only you were wronged', N(780, 80), kss, (560, 560), seed=3)
    return out(sf)


def s4c(t):
    sf, c = sheet_bg(5); q = seq(4, 'no', 3) + seq(4, 'ought', 5); put_cut(c, sticker('head', hatch=.3), 1560, 560, 820, -1.5); em(c, 'Seneca saw where that goes', 64, 720, 200, t, w(4, 'saw') - .2, w_='fell', it=True)
    k = eo(prog(t, q[0] - .35, .3))
    if k > 0: sheet(c, 670, 560, 1060, 460, -1, k); quote(c, ('“No thoughtless person', 'ought to be left alone.”'), 0, -50, 96, t, q, INK, ('thoughtless',)); c.restore()
    cite(c, 'SENECA, LETTER 10.2 · TR. GUMMERE   ·   PSEUDO-SENECA, BRITISH MUSEUM', t, q[0], 900, 1012, size=20); return out(sf)


def s4d(t):
    sf, c = dark_bg(CX, 520, .9); q = seq(4, 'the', 10, 6); mirror(c, CX, 520, 470, .4, True, a=.25); f = F(fell(True), 120)
    quote(c, ('the mind displays', 'what fear or shame', 'used to repress.'), CX, 330, 124, t, q, LIGHT, ('fear', 'shame', 'repress'), dark=True)
    cite(c, 'SENECA, LETTER 10.2', t, q[1], CX, 1000, True, 26); dust(c, t, 50, 3, .7); return out(sf)


def s4e(t):
    sf, c = sheet_bg(6); tp, tl, ta, tg, td = w(4, 'people'), w(4, 'line'), w(4, 'alone', 5), w(4, 'guardrails'), w(4, 'driving'); y = 860; floor_ink(c, y, 100, 1820)
    rail(c, 300, 1740, y, 230, eio(prog(t, tg - .1, 1.1)))
    gone = eio(prog(t, ta - .3, .6))
    for i in range(6): kx = eo(prog(t, tp - .3 + i * .08, .4)); x = 330 + i * 250 + 40 * math.sin(t + i) * (1 - eo(prog(t, tl - .4, .5))); figure(c, x, y - 4, .62, 0, 0, kx * (1 - gone), flip=i % 2 == 1)
    figure(c, 1520, y - 4, .62, 0, 0, eo(prog(t, ta - .1, .4)))
    em(c, 'with people around', 72, 520, 190, t, tp - .2, w_='fell', it=True, out_=ta - .3); em(c, 'you stay in line', 110, 520, 330, t, w(4, 'stay') - .1, w_=760, out_=ta - .3); em(c, 'alone,', 72, 520, 190, t, ta - .05, w_='fell', it=True); em(c, 'the guardrails come off', 96, 620, 330, t, tg - .1, w_=760)
    k = eo(prog(t, td - .5, .3)); (line(c, "who's driving?", F(fell(True), 120), 1300, 520, INK, k) if k > 0 else None); return out(sf)


def s4f(t):
    sf, c = dark_bg(CX, 520, .9); q = seq(4, 'live', 16); drop_note(c, 'a rule', CX, 170, -2, N(760, 70), t, w(4, 'rule') - .12, pad=40, h=118, seed=41)
    a = 1 - .55 * eio(prog(t, q[8] - .4, .4)); quote(c, ('“Live among men', 'as if God beheld you;'), CX, 360, 104, t, q[:8], LIGHT, ('god',), dark=True, dim=a)
    quote(c, ('speak with God', 'as if men were listening.”'), CX, 680, 104, t, q[8:], LIGHT, ('god', 'listening'), dark=True)
    cite(c, 'SENECA, LETTER 10.5 · TR. GUMMERE', t, q[0], CX, 1000, True, 26); dust(c, t, 50, 3, .7); return out(sf)


# =============================================================== 5 · the third question
def s5a(t):
    sf, c = sheet_bg(6); t3 = w(5, 'third'); cl = .4 + .2 * eio(prog(t, w(5, 'question') + .1, 1.4)); mirror(c, 540, 540, 380, cl, glint=prog(t, w(5, 'question') + .2, 1.3) if t < w(5, 'question') + 1.6 else -1)
    k = spring(t - t3 + .25, 10, .72); token(c, 1560, 250 - (1 - k) * 600, 140, 'III', 1, 1) if k > 0 else None; em(c, 'the third question', 72, 1150, 250, t, t3 - .1, w_='fell', it=True)
    em(c, 'a lonely year', 92, 1240, 460, t, w(5, 'lonely') - .1, w_='fell', it=True); tm, tb = w(5, 'makes'), w(5, 'breaks'); f = N(800, 150); a = eo(prog(t, tm - .08, .2)); (left(c, 'makes you', f, 1000, 680 - 20 * eio(prog(t, tm, .5)), INK, a) if a > 0 else None)
    a = eo(prog(t, tb - .08, .2))
    if a > 0: sp = 40 * eio(prog(t, tb + .25, .3)); s1, s2 = 'bre', 'aks you'; left(c, s1, f, 1000 - sp, 880 + sp * .3, INK, a); left(c, s2, f, 1000 + f.measureText(s1) + sp, 880 - sp * .2, INK, a)
    return out(sf)


def s5b(t):
    sf, c = dark_bg(CX, 520, .8); tr, th = w(5, 'resting'), w(5, 'hiding'); floor_dark(c, 900); mirror(c, CX, 300, 150, .6, True)
    ka = eo(prog(t, tr - .4, .4)); window(c, 470, 600, 300, 380, ka, True, ka); door(c, 1450, 900, 300, 560, 0., True, ka * eo(prog(t, th - .4, .4)), heavy=.35); bolt(c, 1450, 600, .55, prog(t, th, .25), True, eo(prog(t, th - .4, .4)))
    em(c, "when you're alone", 66, CX, 120, t, w(5, 'when') - .1, rgb=LIGHT, w_='fell', it=True); em(c, 'resting?', 120, 470, 1000, t, tr - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'hiding?', 120, 1450, 1000, t, th - .05, gold=True, w_=780); dust(c, t, 40, 3, .6); return out(sf)


def two_windows(c, t, lit=1., hl=1., shut=0.):
    insula(c, CX, 1060, 1240, 1000, 4, 3, lambda i, j: lit if (i in (1, 2) and j == 1) else .0)
    if hl > 0: [c.drawOval(skia.Rect(x - 120, 470, x + 120, 700), stroke(NEON, hl, 10)) for x in (CX - 155, CX + 155)]


def s5c(t):
    sf, c = sheet_bg(1); c.save(); cam(c, 1.0 + .02 * (t - 172.5), CX, 560); two_windows(c, t, eio(prog(t, w(5, 'night') - .3, .6)), eio(prog(t, w(5, 'two') - .1, .4))); c.restore()
    em(c, 'two men', 100, 230, 200, t, w(5, 'two') - .1, w_=640); drop_note(c, 'same apartment', 230, 420, -3, N(760, 52), t, w(5, 'apartment') - .2, pad=30, h=96, seed=51); drop_note(c, 'same Friday night', 1690, 420, 3, N(760, 52), t, w(5, 'friday') - .2, pad=30, h=96, seed=52); drop_note(c, 'same closed door', 1690, 680, -2, N(760, 52), t, w(5, 'closed') - .2, pad=30, h=96, seed=53)
    return out(sf)


def s5d(t):
    sf, c = sheet_bg(2); tr, tt, th, tm = w(5, 'reads'), w(5, 'trains'), w(5, 'thinks'), w(5, 'more'); em(c, 'the first one is resting', 80, CX, 140, t, w(5, 'first') - .1, w_='fell', it=True)
    for i, (s, t1) in enumerate((('he reads', tr), ('he trains', tt), ('he thinks it through', th))):
        x = 420 + i * 540; k = spring(t - t1 + .3, 10, .75)
        if k <= 0: continue
        c.save(); c.translate(0, (1 - min(1, k)) * 700); sheet(c, x, 470, 430, 430, (-2, 1.5, -1)[i], 1)
        if i == 0: G = engraving('lamplight.jpg', gamma=.9, clahe=1.6, crop=(60, 240, 800, 1000)); c.drawImageRect(G[0], skia.Rect(-190, -190, 190, 190), LIN, skia.Paint()); c.drawRect(skia.Rect(-190, -190, 190, 190), P((240, 222, 180), 1, BlendMode=skia.BlendMode.kMultiply)); c.drawRect(skia.Rect(-190, -190, 190, 190), stroke(INK, 1, 3))
        elif i == 1:
            for g in (-1, 1): c.drawRoundRect(skia.Rect(g * 150 - 34, -110, g * 150 + 34, 110), 20, 20, P(GOLD2)); c.drawRoundRect(skia.Rect(g * 150 - 34, -110, g * 150 + 34, 110), 20, 20, stroke(INK, 1, 6))
            c.drawRect(skia.Rect(-116, -16, 116, 16), P(INK)); c.save(); c.translate(0, 0); c.restore()
        else: thought(c, 0, -10, 300, 170, '…', N(800, 90), 1, None, seed=5)
        c.restore(); line(c, s, F(fell(True), 54), x, 760, INK, clamp(k))
    marker(c, CX - 310, CX + 310, 925 - 52, 120, eio(prog(t, tm + .05, .3)), 8); em(c, 'more to give', 130, CX, 925, t, tm - .1, w_=790); cite(c, 'WHISTLER, READING BY LAMPLIGHT, 1859 · AIC', t, tr, 420, 1040, size=18); return out(sf)


def s5e(t):
    sf, c = dark_bg(700, 520, .9); door(c, 620, 980, 460, 860, 0., True, heavy=.3); em(c, 'the second one is hiding', 72, 1330, 150, t, w(5, 'second') - .1, rgb=LIGHT, w_='fell', it=True)
    for i, (s, t1) in enumerate((('a conversation he owes', w(5, 'conversation')), ("a risk he won't take", w(5, 'risk')), ('being told no', w(5, 'told')))):
        y = 360 + i * 230; k = eo(prog(t, t1 - .3, .3)); bolt(c, 620, y, .9, prog(t, t1 - .05, .18), True, k); em(c, 'from', 50, 1000, y - 40, t, t1 - .3, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, s, 76, 1000, y + 40, t, t1 - .1, rgb=LITE, w_=640, anchor='l')
    dust(c, t, 40, 3, .6); return out(sf)


def s5f(t):
    sf, c = sheet_bg(3); c.save(); cam(c, 1.06 - .03 * (t - 193.8), CX, 560); two_windows(c, t, .55, 0); c.restore()
    em(c, 'from the outside', 80, 300, 180, t, w(5, 'outside') - .3, w_='fell', it=True); em(c, "you can't tell", 96, 1620, 180, t, w(5, "can't") - .1, w_=640); em(c, 'them apart', 96, 1620, 300, t, w(5, 'apart') - .1, w_=640); return out(sf)


def rcard(c, x, y, s, rot=0., a=1., dark=False):
    sheet(c, x, y, 560, 300, rot, a, (250, 245, 232)); line(c, s, N(800, 120), 0, 42, INK, a); c.restore()


def s5g(t):
    sf, c = sheet_bg(4); te, tx = w(5, 'end'), w(5, 'excuse'); k1 = spring(t - w(5, 'rest') + .3, 10, .75); k2 = spring(t - w(5, 'hiding', 3) + .3, 10, .75)
    if k1 > 0: rcard(c, 520, 380 + (1 - min(1, k1)) * 800, 'REST', -2); hourglass(c, 520, 760, 280, eio(prog(t, w(5, 'rest') + .2, te - w(5, 'rest') + .1)), 0, clamp(k1), False, t); em(c, 'has an end', 70, 520, 980, t, te - .1, w_='fell', it=True)
    if k2 > 0:
        rcard(c, 1400, 380 + (1 - min(1, k2)) * 800, 'HIDING', 2); kx = eo(prog(t, tx - .08, .14))
        if kx > 0: z = 1.5 - .5 * kx; c.save(); c.translate(1400, 760); c.rotate(-6); c.scale(z, z); tagcard(c, 0, 0, 420, 200, 0, kx); line(c, 'an excuse', F(fell(True), 70), 0, 40, INK, kx); c.restore(); c.restore()
    return out(sf)


def s5h(t):
    sf, c = sheet_bg(4); u = eio(prog(t, w(5, 'exactly') - .3, 1.0)); same = eo(prog(t, w(5, 'rest', 2) - .1, .3))
    for g, s in ((-1, 'REST'), (1, 'HIDING')):
        x = CX + g * 440 * math.cos(math.pi * u); y = 520 + g * 200 * math.sin(math.pi * u); sheet(c, x, y, 560, 300, g * 2 * (1 - u), 1, (250, 245, 232)); ln = s if same < .5 else 'REST'; line(c, ln, N(800, 120), 0, 42, INK, abs(1 - 2 * same) if s == 'HIDING' else 1); c.restore()
    em(c, 'hiding feels exactly like rest', 72, CX, 150, t, w(5, 'hiding', 4) - .1, w_='fell', it=True); em(c, 'you never notice', 90, CX, 960, t, w(5, 'never') - .1, w_=640); return out(sf)


def s5i(t):
    sf, c = dark_bg(CX, 520, .8); td, th = w(5, 'door', 2), w(5, 'heavier'); hv = eio(prog(t, td - .1, th - td + .1)); q = t - th; sh = 6 * math.exp(-max(0, q) * 7) * math.sin(q * 70) if q > 0 else 0
    c.save(); c.translate(sh, 0); door(c, CX, 990, 420, 820, 0., True, heavy=hv); c.restore(); floor_dark(c, 990)
    em(c, 'the door', 90, 340, 400, t, td - .1, rgb=LIGHT, w_='fell', it=True); em(c, 'getting', 70, 1580, 330, t, w(5, 'getting') - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'heavier', 130, 1580, 500, t, th - .04, gold=True, w_=790, d=.12); dust(c, t, 40, 3, .6); return out(sf)


# =============================================================== 6 · who wrote this letter
def s6a(t):
    sf, c = sheet_bg(5); u = t - 208.5; print_on(c, 'concordia.jpg', 560, 540, 680 + 10 * u, -1.5, gamma=.85, clahe=1.8, size=1.3)
    em(c, 'the man who wrote this', 76, 1380, 260, t, w(6, 'man') - .1, w_='fell', it=True); drop_note(c, 'Rome', 1380, 470, -3, N(800, 130), t, w(6, 'rome') - .12, pad=56, h=200, seed=61); ty = w(6, 'sixty'); k = eo(prog(t, ty - .08, .15))
    if k > 0: z = 1.4 - .4 * k; c.save(); c.translate(1380, 780); c.scale(z, z); marker(c, -260, 260, -60, 150, eio(prog(t, ty + .3, .3)), 5); line(c, 'AD 62', N(800, 170), 0, 0, INK, k); c.restore()
    cite(c, 'TEMPLE OF CONCORDIA AND THE ROMAN FORUM, ETCHING, 1654 · AIC', t, 209.2, 560, 1040, size=18); return out(sf)


def s6b(t):
    sf, c = sheet_bg(6); k = spring(t - 213.85, 9, .78); put_cut(c, SEN(), 1430, 560 + (1 - min(1, k)) * 900, 960, .5 * math.sin(t * .9)); tr = w(6, 'richest'); f = N(800, 130)
    em(c, 'one of the', 70, 150, 300, t, w(6, 'one') - .1, w_='fell', it=True, anchor='l'); marker(c, 130, 170 + f.measureText('richest'), 470 - 46, 110, eio(prog(t, tr + .05, .3)), 6); em(c, 'richest', 130, 150, 470, t, tr - .05, w_=790, anchor='l'); em(c, 'men in the empire', 70, 154, 590, t, w(6, 'men') - .1, w_=640, anchor='l')
    em(c, "the emperor's", 70, 154, 790, t, w(6, "emperor's") - .1, w_='fell', it=True, anchor='l'); em(c, 'old teacher', 110, 150, 920, t, w(6, 'teacher') - .2, w_=760, anchor='l'); return out(sf)


def s6c(t):
    sf, c = dark_bg(CX, 470); tn = w(6, 'nero'); q = t - tn; G = goldcut('nero_sest', hatch=.12, clahe=2.); k = eo(prog(t, tn - .5, .4)); sp = math.cos(math.pi * 2 * (1 - eo(prog(t, tn - .55, .75)))); light(c, CX, 440, 1000, .2 * k + .45 * math.exp(-max(0, q) * 4)); lay(c, G, CX, 430, 640 * (1 + .03 * max(0, q)), 0, k, max(.04, abs(sp)))
    kk = eo(prog(t, tn - .04, .12))
    if kk > 0: z = 1.4 - .4 * kk; c.save(); c.translate(CX, 930); c.scale(z, z); c.drawRect(skia.Rect(-560, -200, 560, 100), P((6, 4, 2), .7 * kk, MaskFilter=blur(60))); neon(c, text_path('NERO', N(800, 260), 0, 50), kk, math.exp(-max(0, q) * 4) * .8, .9 + .7 * math.exp(-max(0, q) * 5)); c.restore()
    cite(c, 'SESTERTIUS OF NERO, AD 54–68 · ART INSTITUTE OF CHICAGO', t, tn + .3, CX, 1050, True, 18); dust(c, t, 50, 3, .8); return out(sf)


def s6d(t):
    sf, c = sheet_bg(1); ta, tb, tn = w(6, 'take'), w(6, 'back'), w(6, 'no'); put_cut(c, SEN(), 380, 600, 700, 1); disc(c, 1560, 520, 250); put_cut(c, sticker('nero_sest', hatch=.1, border=15), 1560, 520, 470, 0)
    go = eio(prog(t, ta - .2, tb - ta + .5)); bk = eio(prog(t, tn + .15, .5)); x = lerp(760, 1150, go) - 380 * bk; y = 620 - 160 * math.sin(math.pi * go) * (1 - bk)
    sheet(c, x, y, 280, 200, -4 + 8 * go, eo(prog(t, ta - .4, .3))); line(c, 'everything', F(fell(True), 50), 0, 16, INK, eo(prog(t, ta - .4, .3))); c.restore(); em(c, 'take it all back', 76, CX, 200, t, ta - .1, w_='fell', it=True)
    k = eo(prog(t, tn - .06, .12))
    if k > 0: z = 1.6 - .6 * k; c.save(); c.translate(1150, 860); c.rotate(-7); c.scale(z, z); r = skia.Rect(-210, -120, 210, 100); c.drawRect(r, P((250, 245, 232), .9 * k)); c.drawRect(r, stroke(INK, k, 14)); line(c, 'NO', N(800, 180), 0, 62, INK, k); c.restore()
    return out(sf)


def s6e(t):
    sf, c = sheet_bg(2); td = w(6, 'disappears'); u = eio(prog(t, td - .2, 1.3)); K = SEN(); b, _, wd, h = K[:4]; hh = 900; ww = hh * wd / h; r = skia.Rect(CX + 300 - ww / 2, 560 - hh / 2, CX + 300 + ww / 2, 560 + hh / 2)
    tint(c, b, skia.Rect(r.left() + 5, r.top() + 9, r.right() + 5, r.bottom() + 9), (180, 166, 140), .55 * u); tint(c, b, r, (252, 248, 238), u); (put_cut(c, K, CX + 300, 560, hh, 0) if u < 1 else None) if False else None
    if u < 1: c.saveLayer(None, skia.Paint(Alphaf=1 - u)); put_cut(c, K, CX + 300, 560, hh, 0); c.restore()
    em(c, 'disappears', 130, 520, 460, t, td - .05, w_='fell', it=True); em(c, 'in plain sight', 96, 520, 640, t, w(6, 'plain') - .1, w_=640); return out(sf)


def strip(c, s, x, y, rot, f, k, seed=1):
    if k <= 0: return
    wd = f.measureText(s) + 80; r = np.random.default_rng(seed); c.save(); c.translate(x, y - (1 - eo(k)) * 600); c.rotate(rot * (1 + 2 * (1 - k))); p = skia.Path(); p.moveTo(-wd / 2, -50)
    for xx in np.linspace(-wd / 2, wd / 2, 30): p.lineTo(xx, -50 + r.uniform(-3, 3))
    for xx in np.linspace(wd / 2, -wd / 2, 30): p.lineTo(xx, 50 + r.uniform(-3, 3))
    p.close(); sh = skia.Path(p); sh.offset(8, 14); c.drawPath(sh, P((40, 26, 10), .4, MaskFilter=blur(12))); c.drawPath(p, P((252, 248, 238))); c.drawPath(p, stroke((206, 190, 160), .7, 1.6)); line(c, s, f, 0, f.getSize() * .32, INK, 1); c.restore()


def s6f(t):
    sf, c = sheet_bg(3); drop_note(c, 'Tacitus', CX, 150, -2, N(800, 80), t, w(6, 'tacitus') - .12, pad=44, h=130, seed=62); f = F(fell(), 60)
    for i, (s, t1, y, ro) in enumerate((('“he kept the crowds of his visitors at a distance,', w(6, 'kept'), 380, -1.2), ('avoided trains of followers,', w(6, 'avoided'), 580, 1.4), ('seldom appeared in Rome…”', w(6, 'seldom'), 780, -.8))):
        strip(c, s, CX + (i - 1) * 60, y, ro, f, prog(t, t1 - .3, .35), 70 + i)
    cite(c, 'TACITUS, ANNALS 14.56 · TR. CHURCH & BRODRIBB', t, w(6, 'tacitus'), CX, 1000, size=24); return out(sf)


def s6g(t):
    sf, c = dark_bg(CX, 600, .8); tw, tb, tk = w(6, 'weak'), w(6, 'books'), w(6, 'kept', 2); n = 6 * prog(t, tw - .3, tk + .4 - tw); insula(c, CX, 1060, 760, 760, 3, 2, lambda i, j: 0. if (i + 3 * j) < n else 1., True)
    drop_note(c, 'weak health?', 360, 420, -3, N(760, 64), t, tw - .1, pad=36, h=110, seed=63); drop_note(c, 'his books?', 1560, 420, 3, N(760, 64), t, tb - .1, pad=36, h=110, seed=64); em(c, 'kept him at home', 96, CX, 160, t, tk - .1, rgb=LIGHT, w_='fell', it=True); dust(c, t, 40, 3, .6); return out(sf)


def s6h(t):
    sf, c = sheet_bg(4); tc, td = w(6, 'closed'), w(6, 'door'); op = .6 * (1 - eio(prog(t, tc - .2, td - tc + .2))); q = t - td; sh = 5 * math.exp(-max(0, q) * 7) * math.sin(q * 70) if q > 0 else 0; floor_ink(c, 960, 900, 1840)
    c.save(); c.translate(sh, 0); door(c, 1400, 960, 380, 760, op); c.restore(); r = np.random.default_rng(4)
    for i in range(int(14 * eo(prog(t, w(6, 'letters') - .5, 1.2)))): x = 1120 + r.uniform(-60, 60); y = 950 - i * 22; sheet(c, x - 380, y, 300, 60, r.uniform(-4, 4), 1, (250, 244, 228)); c.restore(); (seal(c, x - 380 + 110, y, 18, 1) if i % 3 == 0 else None)
    em(c, 'where these letters', 76, 520, 230, t, w(6, 'letters') - .5, w_='fell', it=True); em(c, 'come from', 110, 520, 360, t, w(6, 'come') - .1, w_=640); em(c, 'a closed door', 120, 520, 560, t, tc - .2, w_=780); return out(sf)


def s6i(t):
    sf, c = dark_bg(CX, 520, .9); tr, th = w(6, 'resting'), w(6, 'hiding'); mirror(c, CX, 520, 330, .6, True, glint=prog(t, 247.8, 1.5) if t < 249.3 else -1)
    em(c, 'was Seneca', 70, CX, 130, t, w(6, 'seneca', 3) - .2, rgb=LIGHT, w_='fell', it=True); em(c, 'resting?', 130, 360, 560, t, tr - .05, rgb=LIGHT, w_='fell', it=True); k = eo(prog(t, th - .06, .14))
    if k > 0: z = 1.4 - .4 * k; c.save(); c.translate(1580, 560); c.scale(z, z); neon(c, text_path('HIDING?', N(800, 130), 0, 40), k, math.exp(-max(0, t - th) * 4) * .8, .9 + .7 * math.exp(-max(0, t - th) * 5)); c.restore()
    dust(c, t, 40, 3, .6); return out(sf)


#@@SCENES@@


# =============================================================== the edit
def edit():
    return [(0, s1a, 1, None, 0, {}), (5.55, s1b, 0, mirror_wipe, .6, dict(cx=1475, cy=520)), (9.40, s1c, 1, lamp_out, .7, dict(cx=880, cy=560)), (13.20, s1d, 1, hourglass_drain, .7, {}), (18.40, s1e, 1, None, 0, {}), (23.30, s1f, 0, keyhole, .7, dict(cx=640, cy=500)), (27.60, s1g, 1, window_split, .6, {}), (31.15, s1h, 0, None, 0, {}),
            (34.90, s2a, 1, mirror_wipe, .55, dict(cx=CX, cy=520)), (38.30, s2b, 1, None, 0, {}), (41.25, s2c, 0, door_swing, .9, {}), (45.55, s2d, 1, lamp_out, .7, dict(cx=1150, cy=560)), (51.55, s2e, 1, window_split, .6, dict(seed=5)), (57.70, s2f, 1, mirror_wipe, .55, dict(cx=560, cy=540)), (61.90, s2g, 0, keyhole, .7, dict(cx=640, cy=520)), (68.55, s2h, 0, None, 0, {}),
            (75.90, s3a, 1, hourglass_drain, .7, {}), (79.25, s3b, 1, None, 0, {}), (84.70, s3c, 1, window_split, .6, dict(cols=3, seed=8)), (91.05, s3d, 1, mirror_wipe, .55, dict(cx=1500, cy=560)), (97.10, s3e, 1, door_swing, .9, {}), (103.70, s3f, 1, lamp_out, .7, dict(cx=560, cy=560)), (109.70, s3g, 1, None, 0, {}), (112.90, s3h, 0, keyhole, .6, dict(cx=620, cy=560)),
            (115.40, s4a, 1, window_split, .6, dict(cols=4, rows=1, seed=2)), (120.70, s4b, 1, mirror_wipe, .55, dict(cx=1430, cy=520)), (130.75, s4c, 1, hourglass_drain, .7, {}), (137.50, s4d, 0, lamp_out, .7, dict(cx=1500, cy=560)), (142.30, s4e, 1, ink_mix, .5, dict(cx=1300, cy=520)), (149.90, s4f, 0, door_swing, .9, dict(dark=True)),
            (159.50, s5a, 1, keyhole, .7, dict(cx=CX, cy=560)), (166.60, s5b, 0, lamp_out, .7, dict(cx=470, cy=600)), (172.50, s5c, 1, window_split, .7, dict(cols=4, rows=3, seed=11)), (178.25, s5d, 1, mirror_wipe, .55, dict(cx=CX - 155, cy=585)), (186.00, s5e, 0, door_swing, .9, dict(dark=True)), (193.75, s5f, 1, None, 0, {}), (196.40, s5g, 1, hourglass_drain, .7, {}), (200.90, s5h, 1, None, 0, {}), (205.65, s5i, 0, lamp_out, .6, dict(cx=CX, cy=600)),
            (208.55, s6a, 1, keyhole, .75, dict(cx=1103, cy=631)), (213.70, s6b, 1, window_split, .6, dict(cols=3, rows=2, seed=4)), (219.05, s6c, 0, None, 0, {}), (221.80, s6d, 1, mirror_wipe, .55, dict(cx=1560, cy=520)), (226.90, s6e, 1, None, 0, {}), (230.40, s6f, 1, hourglass_drain, .7, {}), (238.65, s6g, 0, lamp_out, .7, dict(cx=CX, cy=600)), (242.90, s6h, 1, window_split, .6, dict(cols=3, rows=1, seed=6)), (247.55, s6i, 0, keyhole, .7, dict(cx=1400 - 190 + 319, cy=960 - 760 + 437)),
            #@@EDIT@@
            ]


X.start(edit(), still=(s1a, s2g)); ED = X.ED
q = X.cues()
#@@CUES@@
CUES, HITS = q.done()
frame, DUR, OFF, T0 = X.frame, X.DUR, 0., X.T0
if 'mixer' in sys.modules: more_sounds(sys.modules['mixer'])
if __name__ == '__main__': X.main(globals())
