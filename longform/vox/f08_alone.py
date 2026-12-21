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
    mirror(c, 1530, 540, 400, 0., ring=GOLD2); f = N(800, 330); marker(c, 40, 70 + f.measureText('BAD') + 30, 470 - 105, 250, a, 4, (244, 186, 36), .95); left(c, 'BAD', f, 60, 470, INK, a); left(c, 'COMPANY.', N(800, 138), 66, 700, INK, a)


# =============================================================== 1 · the young man on the road
def s1a(t):
    sf, c = sheet_bg(1); hit = .20
    if t < hit: thumb_a(c); return out(sf)
    gl = prog(t, hit, 1.6); mirror(c, 1530, 540, 400, 0., glint=gl if gl < 1 else -1, ring=GOLD2 if t < 1.2 else None); k = eo(prog(t, hit - .034, .1)); z = 1.3 - .3 * k; f = N(800, 212); c.save(); c.translate(130, 660); c.scale(z, z); ta = w(1, 'alone')
    marker(c, -20, f.measureText('ALONE') + 20, -68, 146, eio(prog(t, ta, .3)), 6, NEON, .9); left(c, 'ALONE', f, 0, 0, INK, k); c.restore()
    em(c, 'who likes being', 92, 140, 430, t, w(1, 'likes') - .1, w_='fell', it=True, anchor='l'); drop_note(c, "Seneca's warning", 470, 190, -2.5, N(760, 72), t, w(1, 'warning') - .15, pad=40, h=118, seed=11)
    cite(c, 'BRONZE HAND MIRROR, 470–450 BC · ART INSTITUTE OF CHICAGO', t, 1.0, 1380, 1030, size=19); return out(sf)


def s1b(t):
    sf, c = dark_bg(700, 540, .9); G = goldpic('candle_rembrandt.jpg', gamma=1.05, clahe=2., vignette=.78, crop=(.04, .04, .96, .96)); u = t - 5.6; lay(c, G, 620, 560, 1000 * (1 + .012 * u), 0, eo(prog(t, 5.6, .5)))
    em(c, 'from a house', 110, 1430, 420, t, w(1, 'house') - .25, rgb=LIGHT, w_=640); em(c, 'he almost', 96, 1430, 590, t, w(1, 'almost'), rgb=LIGHT, w_='fell', it=True); em(c, 'never left', 170, 1430, 790, t, w(1, 'never'), gold=True, w_=780)
    cite(c, 'REMBRANDT, STUDENT AT A TABLE BY CANDLELIGHT · ART INSTITUTE OF CHICAGO', t, 6.3, 620, 1040, True, 19); dust(c, t, 50, 3, .8); return out(sf)


def s1c(t):
    sf, c = sheet_bg(2); u = t - 9.4; print_on(c, 'ponte_lugano.jpg', 690, 520, 1080 + 12 * u, -1.4, gamma=.85, clahe=1.8, size=1.6)
    em(c, 'a philosopher', 84, 1570, 330, t, w(1, 'philosopher'), w_='fell', it=True); drop_note(c, 'Crates', 1570, 520, 2.5, N(800, 140), t, w(1, 'crates') - .12, pad=56, h=210, seed=13); em(c, 'outside the city', 80, 1570, 760, t, w(1, 'outside'), w_=640)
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
    em(c, 'locked in a room', 96, 1200, 200, t, tl - .05, rgb=LIGHT, w_=640); em(c, 'with the man you', 76, 1200, 600, t, w(2, 'man') - .1, rgb=LIGHT, w_='fell', it=True); em(c, 'already are', 104, 1200, 780, t, ta - .05, gold=True, w_=780); dust(c, t, 40, 3, .6); return out(sf)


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
    if ka > 0: hourglass(c, 880, 290, 270, prog(t, tt, 6.) * .2, 180 * (1 - eio(prog(t, tt - .3, .5))), ka); em(c, 'first 10 minutes', 56, 880, 470, t, tt - .1, w_=640)
    return out(sf)


def s3e(t):
    sf, c = sheet_bg(6); tk, tp, tj = w(3, 'keys'), w(3, 'phone'), w(3, 'jacket'); u = clamp((t - tk + .3) / .3); y = lerp(-700, 400, u ** 2); keys(c, 520, y, 1.15, -18 + 30 * (1 - u) + (4 * math.exp(-max(0, t - tk) * 4) * math.sin(t * 20) if t > tk else 0), 1, swing=math.exp(-max(0, t - tk) * 3) * math.sin((t - tk) * 12) if t > tk else 0)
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
    insula(c, CX, 1080, 1000, 780, 4, 3, lambda i, j: lit if (i in (1, 2) and j == 1) else .0)
    if hl > 0: [c.drawOval(skia.Rect(x - 100, 624 - 100, x + 100, 624 + 100), stroke(NEON, hl, 10)) for x in (CX - 125, CX + 125)]


def s5c(t):
    sf, c = sheet_bg(1); c.save(); cam(c, 1.0 + .02 * (t - 172.5), CX, 560); two_windows(c, t, eio(prog(t, w(5, 'night') - .3, .6)), eio(prog(t, w(5, 'two') - .1, .4))); c.restore()
    em(c, 'two men', 100, CX, 170, t, w(5, 'two') - .1, w_=640); drop_note(c, 'same apartment', 240, 420, -3, N(760, 46), t, w(5, 'apartment') - .2, pad=26, h=88, seed=51); drop_note(c, 'same Friday night', 1690, 420, 3, N(760, 44), t, w(5, 'friday') - .2, pad=24, h=84, seed=52); drop_note(c, 'same closed door', 1690, 680, -2, N(760, 44), t, w(5, 'closed') - .2, pad=24, h=84, seed=53)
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
    sf, c = sheet_bg(3); c.save(); cam(c, 1.0 - .02 * (t - 193.8), CX, 440); two_windows(c, t, .55, 0); c.restore()
    em(c, 'from the outside', 64, CX, 86, t, w(5, 'outside') - .3, w_='fell', it=True); em(c, "you can't tell them apart", 80, CX, 186, t, w(5, "can't") - .1, w_=640); return out(sf)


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
    sheet(c, x, y, 400, 240, -4 + 8 * go, eo(prog(t, ta - .4, .3))); line(c, 'everything', F(fell(True), 70), 0, 22, INK, eo(prog(t, ta - .4, .3))); c.restore(); em(c, 'take it all back', 76, CX, 200, t, ta - .1, w_='fell', it=True)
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
    sf, c = dark_bg(CX, 520, .9); tr, th = w(6, 'resting'), w(6, 'hiding'); mirror(c, CX, 520, 290, .6, True, glint=prog(t, 247.8, 1.5) if t < 249.3 else -1)
    em(c, 'was Seneca', 70, CX, 130, t, w(6, 'seneca', 3) - .2, rgb=LIGHT, w_='fell', it=True); em(c, 'resting?', 130, 390, 560, t, tr - .05, rgb=LIGHT, w_='fell', it=True); k = eo(prog(t, th - .06, .14))
    if k > 0: z = 1.4 - .4 * k; c.save(); c.translate(1530, 560); c.scale(z, z); neon(c, text_path('HIDING?', N(800, 112), 0, 40), k, math.exp(-max(0, t - th) * 4) * .8, .9 + .7 * math.exp(-max(0, t - th) * 5)); c.restore()
    dust(c, t, 40, 3, .6); return out(sf)


# =============================================================== 7 · what he did behind the door
def s7a(t):
    sf, c = sheet_bg(5); tb, tn = w(7, 'both'), w(7, 'nero'); kb = eio(prog(t, tb - .05, .5))
    for g, s in ((-1, 'REST'), (1, 'HIDING')): x = CX + g * 330; sheet(c, x, 520, 540, 290, g * 1.5, 1, (250, 245, 232)); marker(c, -180, -180 + 360 * kb * .5, -20, 120, 1 if kb > 0 else 0, 4 + g, NEON, .85); line(c, s, N(800, 110), 0, 40, INK, 1); c.restore()
    em(c, 'honestly?', 90, CX, 170, t, w(7, 'honestly'), w_='fell', it=True, out_=w(7, 'little') - .4); em(c, 'a little of both', 100, CX, 170, t, w(7, 'little') - .1, w_=760)
    k = eo(prog(t, tn - .7, .6))
    if k > 0: c.drawOval(skia.Rect(-200, 640, 1500 * k, 1300), P((40, 26, 10), .35 * k, MaskFilter=blur(80))); disc(c, 1690, 960 - 180 * k, 190); put_cut(c, sticker('nero_sest', hatch=.1, border=15), 1690, 960 - 180 * k, 350, 0)
    em(c, 'every reason to be afraid', 76, 620, 900, t, w(7, 'every') - .1, w_='fell', it=True); return out(sf)


def s7b(t):
    sf, c = sheet_bg(6); t1, t2, to = w(7, 'more') - .2, w(7, 'letters') + .2, w(7, 'one'); n = int(round(124 * eio(prog(t, t1, t2 - t1)))); r = np.random.default_rng(9); door(c, 620, 1000, 420, 800, .8); em(c, 'behind that door', 76, 1400, 180, t, w(7, 'behind') - .1, w_='fell', it=True)
    for i in range(min(40, n // 3 + (n > 0))): x = 620 + r.uniform(-40, 40); y = 960 - i * 17; sheet(c, x, y, 560, 70, r.uniform(-3, 3), 1, (250, 244, 228)); c.drawLine(-200, 0, r.uniform(0, 200), 0, stroke(INK, .3, 3)); c.restore(); (seal(c, x + 190, y - 2, 22, 1) if i % 5 == 2 else None)
    f = N(800, 220); a = eo(prog(t, t1, .3)); (line(c, f'{n}', f, 1400, 560, INK, a) if a > 0 else None); em(c, 'letters', 100, 1400, 700, t, w(7, 'letters') - .1, w_='fell', it=True)
    drop_note(c, 'to one friend: Lucilius', 1400, 880, 2, N(760, 60), t, to - .15, pad=36, h=110, seed=71); return out(sf)


def s7c(t):
    sf, c = sheet_bg(1); ts, tu = w(7, 'smaller'), w(7, 'useful'); zs = 1 - .45 * eio(prog(t, ts - .1, .6)); zu = 1 + .2 * eio(prog(t, tu - .1, .6)); floor_ink(c, 930, 140, 1780)
    you_path(c, 520, 930 - 330 * .7 * zs, .7 * zs, lambda p: c.drawPath(p, P(INK, .85))); you_path(c, 1400, 930 - 330 * .7 * zu, .7 * zu, lambda p: (c.drawPath(p, P(INK)), pstar(c, 0, 90, 70 * eo(prog(t, tu, .3)), eo(prog(t, tu, .3)), 0, 1, False)))
    em(c, 'trying to make him better', 66, CX, 140, t, w(7, 'trying') - .1, w_='fell', it=True); em(c, 'hiding:', 64, 520, 280, t, w(7, 'hiding') - .1, w_='fell', it=True); em(c, 'smaller', 120 * (1 - .3 * eio(prog(t, ts, .6))), 520, 400, t, ts - .1, w_=760)
    f = N(800, 130); marker(c, 1400 - f.measureText('useful') / 2 - 20, 1400 + f.measureText('useful') / 2 + 20, 400 - 46, 110, eio(prog(t, tu + .05, .3)), 5); em(c, 'this:', 64, 1400, 280, t, w(7, 'this') - .1, w_='fell', it=True); em(c, 'useful', 130, 1400, 400, t, tu - .1, w_=790); return out(sf)


def s7d(t):
    sf, c = sheet_bg(2); ts, to = w(7, 'stop'), w(7, 'things'); u = eio(prog(t, 270.6, 2.2)); c.save(); cam(c, 1.25, 600, lerp(380, 820, u)); letter_sheet(c, 600, 560, 820, -1.5, 1, 1, lines=12); c.restore()
    em(c, 'near the end of this letter', 66, 1400, 230, t, w(7, 'near') - .1, w_='fell', it=True); em(c, 'stop praying', 120, 1400, 480, t, ts - .1, w_=780); f = F(fell(True), 96); a = eo(prog(t, w(7, 'old') - .3, .25))
    if a > 0: s = 'for the old things'; line(c, s, f, 1400, 680, INK, a); hw = f.measureText(s) / 2 + 20; strike(c, 1400 - hw, 1400 + hw, 650, eio(prog(t, to + .3, .3)), 16, INK, 7)
    return out(sf)


def mshards():
    def mk():
        r = np.random.default_rng(31); R = 1.; g = .16; o = []; disc_ = skia.Path(); disc_.addCircle(0, 0, R)
        for j in range(-8, 8):
            for i in range(-8, 8):
                for tri in (((0, 0), (1, 0), (0, 1)), ((1, 0), (1, 1), (0, 1))):
                    z = np.array([((i + a + .5 * (j % 2)) * g + r.uniform(-.03, .03), (j + b) * g + r.uniform(-.03, .03)) for a, b in tri]); m_ = z.mean(0)
                    if np.hypot(*m_) > R * 1.02: continue
                    cell = skia.Path(); cell.addPoly([skia.Point(*map(float, q)) for q in z], True); s_ = skia.Op(disc_, cell, skia.PathOp.kIntersect_PathOp)
                    if s_ is None or s_.isEmpty(): continue
                    d = m_ / (np.hypot(*m_) + .05) + r.normal(0, .3, 2); o.append((s_, m_, d, r.uniform(500, 1500), r.uniform(-500, 500), r.uniform(0, .12)))
        return o
    return cached('mshards', mk)


def gold_break(c, x, y, r, t, tb, dark=True):
    """The one Gold Break of the film: light cracks the patina, it bursts, and the mirror underneath is polished."""
    q = t - tb; R = r * .93
    if q < 0:
        mirror(c, x, y, r, 0., dark); cr = prog(t, tb - .75, .75); rr = np.random.default_rng(4); c.save(); p = skia.Path(); p.addCircle(x, y, R); c.clipPath(p, skia.ClipOp.kIntersect, True)
        for i in range(14):
            x0, y0 = x + rr.uniform(-.3, .3) * R, y + rr.uniform(-.3, .3) * R; an = rr.uniform(0, 6.28); pp = skia.Path(); pp.moveTo(x0, y0); n = int(10 * clamp(cr * 1.4 - i * .03))
            for k_ in range(10): an += rr.normal(0, .5); x0 += R * .09 * math.cos(an); y0 += R * .09 * math.sin(an); (pp.lineTo(x0, y0) if k_ < n else None)
            c.drawPath(pp, P((255, 190, 70), .7 * cr, Style=skia.Paint.kStroke_Style, StrokeWidth=12, MaskFilter=blur(9), BlendMode=skia.BlendMode.kPlus)); c.drawPath(pp, stroke((255, 246, 210), cr, 3.4))
        c.restore(); return
    light(c, x, y, r * 3, .9 * math.exp(-q * 3) + .25); mirror(c, x, y, r, 1., dark, glint=clamp(q / 1.6) if q < 1.6 else -1)
    if q < 2.4:
        e = 1 - math.exp(-2.4 * q); fa = 1 - prog(q, 1.0, 1.2)
        for s_, m_, d, v, wr, dl in mshards():
            qq = max(0, q - dl); ee = 1 - math.exp(-2.4 * qq); px, py = x + m_[0] * R + d[0] * v * ee, y + m_[1] * R + d[1] * v * ee * .8 + 500 * qq * qq
            if not (-300 < px < W + 300 and -300 < py < H + 300): continue
            c.save(); c.translate(px, py); c.rotate(wr * ee); c.scale(R, R); c.translate(-m_[0], -m_[1]); c.clipPath(s_, skia.ClipOp.kIntersect, True); c.drawImageRect(cached('patina', lambda: None) if 'patina' in H_._K else kit_patina(), skia.Rect(-1, -1, 1, 1), LIN, skia.Paint(Alphaf=fa)); c.restore()
        rr = np.random.default_rng(5)
        for _ in range(300):
            an, v, l, s, u = rr.uniform(0, 6.28), rr.gamma(2.2, 560), rr.uniform(.5, 1.8), rr.uniform(1.2, 4.2), rr.random()
            if q > l: continue
            g = lambda tt: (x + math.cos(an) * (R * .9 + v * (1 - math.exp(-3 * tt)) / 3), y + math.sin(an) * (R * .9 + v * .9 * (1 - math.exp(-3 * tt)) / 3) + 240 * tt * tt); a = (1 - q / l) ** .8; x1, y1 = g(q); x2, y2 = g(max(0, q - .035)); c.drawLine(x2, y2, x1, y1, stroke(mix((255, 250, 220), (240, 170, 50), q / l), a, s))


def kit_patina():
    import kit as _k; return _k._patina()


def s7e(t):
    sf, c = dark_bg(CX, 470, 1.); ts = w(7, 'sound'); tb = ts + .1; gold_break(c, 560, 500, 380, t, tb)
    em(c, 'pray for', 76, 1370, 250, t, w(7, 'pray') - .1, rgb=LIGHT, w_='fell', it=True); k = eo(prog(t, ts - .04, .12))
    if k > 0:
        q = t - tb
        for s, y in (('a sound', 450), ('mind', 640)): z = 1.4 - .4 * k; c.save(); c.translate(1370, y); c.scale(z, z); neon(c, text_path(s, N(800, 170), 0, 0), k, math.exp(-max(0, q) * 4) * .8, .9 + .7 * math.exp(-max(0, q) * 5)); c.restore()
    st = seq(7, 'first', 6); quote(c, ('first of soul,', 'and then of body.'), 1370, 820, 76, t, st, LIGHT, ('soul',), dark=True); cite(c, 'SENECA, LETTER 10.4 · TR. GUMMERE', t, st[0], 1370, 1020, True, 24); dust(c, t, 70, 3, .9); return out(sf)


def s7f(t):
    sf, c = sheet_bg(3); tf = w(7, 'for'); mirror(c, 1500, 520, 300, 1., glint=prog(t, 282.7, 1.6) if t < 284.3 else -1, show=lambda c_, R: c_.drawRect(skia.Rect(-R, -R, R, R), P((250, 232, 180))))
    em(c, "that's what", 70, 560, 260, t, w(7, "that's") - .1, w_='fell', it=True); em(c, 'being alone is', 96, 560, 420, t, w(7, 'being') - .1, w_=640); f = N(800, 300); k = eo(prog(t, tf - .06, .14))
    if k > 0: z = 1.4 - .4 * k; c.save(); c.translate(560, 760); c.scale(z, z); marker(c, -f.measureText('FOR') / 2 - 30, f.measureText('FOR') / 2 + 30, -100, 220, eio(prog(t, tf + .1, .3)), 5); line(c, 'FOR', f, 0, 0, INK, k); c.restore()
    return out(sf)


def man_in(c, R):
    """What the mirror shows: the man, and an open door behind him."""
    c.drawRect(skia.Rect(-R, -R, R, R), P((250, 232, 180))); door(c, R * .42, R * .62, R * .55, R * 1.25, .85, False, glow=1., frame=True)
    you_path(c, -R * .12, R * .45, R / 560, lambda p: c.drawPath(p, P(INK)))


def s7g(t):
    sf, c = sheet_bg(4); tn, tw, to, ty = w(7, 'not'), w(7, 'worth'), w(7, 'only'), w(7, 'you'); floor_ink(c, 940, 140, 1780); chair(c, 470, 940, .6); figure(c, 560, 940, 1.0, 0, 0, eo(prog(t, w(7, 'become') - .3, .4)), sit=True)
    chair(c, 1470, 940, .6, 1, False, True); ka = eo(prog(t, to - .4, .4)); (mirror(c, 1390, 560, 170 * ka + 1, 1., show=man_in) if ka > 0 else None)
    f = F(fell(True), 80); s = 'not to get away from people'; a = eo(prog(t, tn - .1, .25)) * (1 - prog(t, tw - .5, .3)); (line(c, s, f, CX, 180, INK, a), strike(c, CX - f.measureText(s) / 2, CX + f.measureText(s) / 2, 155, eio(prog(t, w(7, 'people') + .3, .3)) * (a > 0), 12, INK, 3)) if a > 0 else None
    em(c, 'a man worth sitting with', 96, CX, 180, t, tw - .1, w_=760, out_=to - .3); em(c, 'the only one in the room is', 70, CX, 160, t, to - .1, w_='fell', it=True); em(c, 'you', 150, CX, 330, t, ty - .05, w_=790); return out(sf)


# =============================================================== 8 · your letter
def s8a(t):
    sf, c = sheet_bg(5); tsr, tsh = w(8, 'screen'), w(8, 'sheet'); em(c, 'your letter', 140, 560, 260, t, w(8, 'letter') - .1, w_=790); em(c, 'one night this week, alone', 64, 560, 400, t, w(8, 'one') - .1, w_='fell', it=True)
    fl = eio(prog(t, tsr - .3, .4)); ph = abs(math.cos(math.pi * fl)); c.save(); c.translate(560, 720); c.scale(max(.04, ph), 1); c.translate(-560, -720); (phone(c, 560, 720, 520, -6, 1.), c.restore()) if fl < .5 else (c.drawRoundRect(skia.Rect(560 - 130, 720 - 260, 560 + 130, 720 + 260), 40, 40, P((24, 18, 11))), c.drawRoundRect(skia.Rect(560 - 130, 720 - 260, 560 + 130, 720 + 260), 40, 40, stroke((226, 184, 96), 1, 5))); c.restore()
    em(c, 'no screen', 70, 560, 1020, t, tsr - .1, w_=640); k = eo(prog(t, tsh - .35, .45)); (sheet(c, 1360 + 900 * (1 - k), 560, 760, 900, 2, 1, (252, 248, 238)), c.restore()) if k > 0 else None; em(c, 'one sheet of paper', 70, 1360, 1040, t, tsh - .1, w_='fell', it=True); return out(sf)


Q3 = (('What did I reach for first?', 'what', 1, 'first', 1), ("What did I think that I wouldn't say out loud?", 'what', 2, 'loud', 1), ('Was I resting, or hiding?', 'was', 1, 'hiding', 1))
def page(c, t, ans=0.):
    sheet(c, CX, 580, 1560, 980, -.8, 1, (252, 248, 238)); f = F(fell(True), 64); tip = None
    for i, (s, a, na, b, nb) in enumerate(Q3):
        t0, t1 = w(8, a, na) - .1, w(8, b, nb) + .5; k = eio(prog(t, t0, t1 - t0)); y = -260 + i * 250; tw_ = f.measureText(s); x0 = -680
        if k > 0: c.save(); c.clipRect(skia.Rect(x0 - 10, y - 80, x0 + tw_ * k, y + 30)); left(c, s, f, x0, y, INK, 1); c.restore(); (tip := (x0 + tw_ * k, y)) if k < 1 else None
        ka = eio(prog(t, w(8, 'one', 3) + i * .5, .5)) * ans
        if ka > 0: p = skia.Path(); p.moveTo(x0 + 30, y + 90); [p.lineTo(x0 + 30 + 900 * ka * j / 40, y + 90 + 7 * math.sin(j * 1.7 + i)) for j in range(41)]; c.drawPath(p, stroke(INK, .7, 4))
    c.restore(); return tip


def s8b(t):
    sf, c = sheet_bg(2); c.save(); cam(c, 1.0 + .015 * (t - 301.2)); tip = page(c, t); c.restore(); em(c, 'write three lines', 60, CX, 80, t, w(8, 'write') - .1, w_='fell', it=True)
    if tip: x, y = tip; z = 1.0 + .015 * (t - 301.2); E.reed(c, CX + (x + CX - CX) * z - (CX - CX), 560 + y * z + 0, .55, -40, 1, False) if False else E.reed(c, CX + x * z, 560 + (y - 20) * z, .55, -40, 1, False)
    return out(sf)


def s8c(t):
    sf, c = sheet_bg(2); page(c, t, 1.); tn = w(8, 'nobody'); k = eo(prog(t, tn - .08, .14))
    if k > 0 and t < w(8, 'first', 2) - .3: z = 1.5 - .5 * k; c.save(); c.translate(1500, 900); c.rotate(-6); c.scale(z, z); r = skia.Rect(-300, -90, 300, 76); c.drawRect(r, P((250, 245, 232), .92 * k)); c.drawRect(r, stroke(INK, k, 11)); line(c, 'nobody reads it', N(800, 64), 0, 22, INK, k); c.restore()
    em(c, 'one honest answer each', 60, CX, 80, t, w(8, 'honest') - .3, w_='fell', it=True, out_=w(8, 'first', 2) - .3); tf = w(8, 'first', 2); ka = eo(prog(t, tf - .2, .3))
    if ka > 0: hourglass(c, 1540, 330, 220, prog(t, w(8, 'ten'), 1.2), 0, ka * (1 - prog(t, w(8, 'third') - .3, .3)), False, t); em(c, '10 seconds', 50, 1540, 490, t, w(8, 'ten') - .1, w_='fell', it=True, out_=w(8, 'third') - .3)
    th = w(8, 'third'); kk = eio(prog(t, th - .1, .5)); (c.drawOval(skia.Rect(CX - 760, 560 + 240 - 110, CX - 760 + 1220 * kk + 40, 560 + 240 + 140), stroke(NEON, kk, 10)) if kk > 0 else None)
    if t > w(8, 'stare') - .2: [c.drawCircle(CX - 520 + i * 40, 560 + 330, 9, P(INK, .5 + .5 * math.sin(t * 6 - i))) for i in range(3)]; em(c, "you'll stare at it", 60, CX, 80, t, w(8, 'stare') - .2, w_='fell', it=True)
    return out(sf)


def s8e(t):
    sf, c = sheet_bg(3); tm = w(8, 'morning'); u = eio(prog(t, tm - 1., 2.)); x, y = 560, 520
    c.save(); p = skia.Path(); p.addRect(skia.Rect(x - 150, y - 220, x + 150, y + 180)); [p.addPoly([skia.Point(x - 150 + 300 * i / 6, y - 220), skia.Point(x - 150 + 300 * (i + .5) / 6, y - 220), skia.Point(1900 - 200 * (i % 3), 1080 + 80 * i), skia.Point(1500 - 200 * (i % 3), 1080 + 80 * i)], True) for i in range(6)]
    for i in range(6): pp = skia.Path(); pp.addPoly([skia.Point(x - 150 + 300 * i / 6, y + 180), skia.Point(x - 150 + 300 * (i + .5) / 6, y + 180), skia.Point(x + 300 + 260 * i, 1080), skia.Point(x + 140 + 260 * i, 1080)], True); c.drawPath(pp, P((240, 190, 80), .16 * u, MaskFilter=blur(14)))
    c.restore(); window(c, x, y - 20, 300, 400, u); light(c, x, y, 600, .25 * u)
    em(c, 'the next morning', 80, 1300, 260, t, w(8, 'next') - .1, w_='fell', it=True); em(c, 'more ready', 110, 1300, 480, t, w(8, 'more') - .1, w_=760); em(c, 'for people?', 110, 1300, 620, t, w(8, 'people') - .1, w_=760); em(c, 'or less?', 110, 1300, 840, t, w(8, 'less') - .1, w_='fell', it=True); return out(sf)


def s8f(t):
    sf, c = sheet_bg(4); t3, tw = w(8, 'three', 2), w(8, 'row'); tn, tr = w(8, 'not'), w(8, 'retreating'); k = prog(t, t3 - .2, tw - t3 + .6)
    for j in range(3):
        for i in range(7):
            x, y = 230 + i * 120, 330 + j * 150; c.drawRect(skia.Rect(x, y, x + 100, y + 120), stroke(INK, .7, 3)); n = j * 7 + i
            if n % 7 == 3 and k * 3 > j: kk = clamp(k * 3 - j); c.drawLine(x + 18, y + 20, x + 18 + 64 * kk, y + 100 * kk, stroke(INK, 1, 9)); c.drawLine(x + 82, y + 20, x + 82 - 64 * kk, y + 100 * kk, stroke(INK, 1, 9))
    em(c, 'three weeks in a row', 64, 650, 220, t, t3 - .1, w_='fell', it=True); f = N(780, 110); a = eo(prog(t, tn - .1, .25))
    if a > 0: s = 'recharging'; left(c, s, f, 1180, 400, INK, a); strike(c, 1160, 1200 + f.measureText(s), 364, eio(prog(t, w(8, 'recharging') + .5, .3)), 16, INK, 4)
    fr = N(800, 120); marker(c, 1160, 1200 + fr.measureText('retreating'), 640 - 46, 120, eio(prog(t, tr + .2, .3)), 6); em(c, 'retreating', 120, 1180, 640, t, tr - .05, w_=800, anchor='l')
    figure(c, lerp(1500, 1700, eio(prog(t, tr, 1.2))), 960, .55, 1, -t * 6 * (t > tr), eo(prog(t, tr - .3, .3)), flip=True); floor_ink(c, 962, 1100, 1820); return out(sf)


def s8g(t):
    sf, c = dark_bg(CX, 600, .9); to = w(8, 'open'); op = eio(prog(t, to - .1, 1.0)); door(c, CX, 1040, 360, 680, op, True); floor_dark(c, 1040); light(c, CX, 620, 1200, .5 * op)
    k = eo(prog(t, to - .06, .14))
    if k > 0: z = 1.3 - .3 * k; c.save(); c.translate(CX, 120); c.scale(z, z); neon(c, text_path('OPEN THE DOOR.', N(800, 110), 0, 40), k, math.exp(-max(0, t - to) * 4) * .8, .9 + .7 * math.exp(-max(0, t - to) * 5)); c.restore()
    dust(c, t, 60, 3, .8); return out(sf)


# =============================================================== 9 · send it, next, goodbye
def s9a(t):
    sf, c = dark_bg(1250, 520, .9); tf, tq, tm = w(9, 'fine'), w(9, 'quiet'), w(9, 'months'); k = eo(prog(t, 336.2, .5)); phone(c, 1400, 560 + 500 * (1 - k), 960, 4, 1.); f = F(nr(560, 14), 40); fs = F(nr(650, 12), 26)
    line(c, 'AUG 12', fs, 200, 110, INK, .6); E_b = lambda s, y, kk, gold=False: (c.drawRoundRect(skia.Rect(24, y, 24 + f.measureText(s) + 52, y + 76), 28, 28, P(GOLD2 if gold else (210, 200, 180), clamp(kk * 1.5))), c.drawString(s, 50, y + 50, f, P(INK, clamp(kk * 1.5)))) if kk > 0 else None
    E_b('all good man', 140, 1); line(c, 'OCT 3', fs, 200, 300, INK, eo(prog(t, tq - .2, .3)) * .6); E_b('busy, you?', 330, eo(prog(t, tq, .3))); line(c, 'DEC 20', fs, 200, 490, INK, eo(prog(t, tm, .3)) * .6); E_b("I'm fine.", 520, spring(t - tf + .1, 14, .62), True); c.restore()
    em(c, 'the friend', 110, 150, 300, t, w(9, 'friend') - .1, rgb=LIGHT, w_=760, anchor='l'); em(c, "who's gone quiet", 76, 156, 440, t, w(9, 'gone') - .1, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'for months', 76, 156, 560, t, tm - .1, rgb=LIGHT, w_=640, anchor='l'); em(c, '"I\'m fine."', 130, 150, 800, t, tf - .05, gold=True, w_=780, anchor='l'); dust(c, t, 40, 3, .6); return out(sf)


def s9b(t):
    sf, c = sheet_bg(4); ts, tl, tc = w(9, 'send'), w(9, 'lecture'), w(9, 'company'); q = along([(260, 860), (640, 460), (1120, 420), (1500, 600)]); k = eio(prog(t, ts - .1, 1.5)); dashes(c, q, k, INK, 9, 32, .9)
    you_path(c, 1560, 780, .6, lambda p: (c.drawPath(p, P((40, 26, 10), .35, MaskFilter=blur(18))), c.drawPath(p, P((14, 9, 5))))); x, y = at(q, k); (envelope(c, x, y - 20, 250, -12 + 14 * k, 1 - prog(t, ts + 1.4, .2)) if t < ts + 1.6 else None)
    em(c, 'send him this', 150, 130, 240, t, ts - .05, w_=790, anchor='l'); f = F(fell(True), 84); a = eo(prog(t, w(9, 'not') - .1, .25))
    if a > 0: s = 'not as a lecture'; left(c, s, f, 140, 420, INK, a); strike(c, 120, 160 + f.measureText(s), 390, eio(prog(t, tl + .4, .3)), 14, INK, 3)
    fc = N(800, 120); marker(c, 120, 160 + fc.measureText('as company'), 960 - 46, 110, eio(prog(t, tc + .1, .3)), 5); em(c, 'as company', 120, 140, 960, t, w(9, 'as', 2) - .1, w_=790, anchor='l'); return out(sf)


def s9c(t):
    """The end screen: the mirror shows him with the door open behind; on the right, room for Wednesday's video (YouTube end screen)."""
    sf, c = dark_bg(1280, 470); tw, tu, ts = w(9, 'wednesday'), w(9, 'until'), w(9, 'stay'); r = skia.Rect(920, 250, 1800, 745); a0 = eo(prog(t, 347.0, .6))
    mirror(c, 440, 470, 300, 1., True, a0, show=man_in, glint=prog(t, 347.4, 2.) if t < 349.4 else -1); k = eo(prog(t, tw - .5, .5))
    if k > 0: c.drawRect(r, P((255, 180, 60), .5 * k, Style=skia.Paint.kStroke_Style, StrokeWidth=22, MaskFilter=blur(16), BlendMode=skia.BlendMode.kPlus)); c.drawRect(r, P((18, 13, 8), k)); p = skia.Path(); p.addRect(r); m = skia.PathMeasure(p, False); d = skia.Path(); m.getSegment(0, m.getLength() * k, d, True); c.drawPath(d, stroke((250, 214, 130), 1, 6))
    em(c, 'Wednesday', 84, 1360, 190, t, tw - .1, rgb=LIGHT, w_='fell', it=True); em(c, 'Epictetus', 60, 1360, 820, t, w(9, 'epictetus') - .1, rgb=(226, 186, 92), w_=640)
    em(c, 'Until the next letter.', 64, 440, 900, t, tu - .1, rgb=LIGHT, w_='fell', it=True); u = eo(prog(t, ts - .06, .4)); (line(c, 'Stay steadfast.', F(fell(True), 96), 1360, 960, (246, 206, 110), u), line(c, 'THE STEADFAST', N(560, 44), 440, 1000, (246, 206, 110), u, 12)) if u > 0 else None
    dust(c, t, 60, 3, .8); e = prog(t, DUR - .8, .8); (c.drawRect(skia.Rect(0, 0, W, H), P((0, 0, 0), e)) if e > 0 else None); return out(sf)




# =============================================================== the edit
def edit():
    return [(0, s1a, 1, None, 0, {}), (5.55, s1b, 0, mirror_wipe, .6, dict(cx=1530, cy=540)), (9.40, s1c, 1, lamp_out, .7, dict(cx=880, cy=560)), (13.20, s1d, 1, hourglass_drain, .7, {}), (18.40, s1e, 1, None, 0, {}), (23.30, s1f, 0, keyhole, .7, dict(cx=640, cy=500)), (27.60, s1g, 1, window_split, .6, {}), (31.15, s1h, 0, None, 0, {}),
            (34.90, s2a, 1, mirror_wipe, .55, dict(cx=CX, cy=520)), (38.30, s2b, 1, None, 0, {}), (41.25, s2c, 0, door_swing, .9, {}), (45.55, s2d, 1, lamp_out, .7, dict(cx=1150, cy=560)), (51.55, s2e, 1, window_split, .6, dict(seed=5)), (57.70, s2f, 1, mirror_wipe, .55, dict(cx=560, cy=540)), (61.90, s2g, 0, keyhole, .7, dict(cx=640, cy=520)), (68.55, s2h, 0, None, 0, {}),
            (75.90, s3a, 1, hourglass_drain, .7, {}), (79.25, s3b, 1, None, 0, {}), (84.70, s3c, 1, window_split, .6, dict(cols=3, seed=8)), (91.05, s3d, 1, mirror_wipe, .55, dict(cx=1500, cy=560)), (97.10, s3e, 1, door_swing, .9, {}), (103.70, s3f, 1, lamp_out, .7, dict(cx=560, cy=560)), (109.70, s3g, 1, None, 0, {}), (112.90, s3h, 0, keyhole, .6, dict(cx=620, cy=560)),
            (115.40, s4a, 1, window_split, .6, dict(cols=4, rows=1, seed=2)), (120.70, s4b, 1, mirror_wipe, .55, dict(cx=1430, cy=520)), (130.75, s4c, 1, hourglass_drain, .7, {}), (137.50, s4d, 0, lamp_out, .7, dict(cx=1500, cy=560)), (142.30, s4e, 1, ink_mix, .5, dict(cx=1300, cy=520)), (149.90, s4f, 0, door_swing, .9, dict(dark=True)),
            (159.50, s5a, 1, keyhole, .7, dict(cx=CX, cy=560)), (166.60, s5b, 0, lamp_out, .7, dict(cx=470, cy=600)), (172.50, s5c, 1, window_split, .7, dict(cols=4, rows=3, seed=11)), (178.25, s5d, 1, mirror_wipe, .55, dict(cx=CX - 155, cy=585)), (186.00, s5e, 0, door_swing, .9, dict(dark=True)), (193.75, s5f, 1, None, 0, {}), (196.40, s5g, 1, hourglass_drain, .7, {}), (200.90, s5h, 1, None, 0, {}), (205.65, s5i, 0, lamp_out, .6, dict(cx=CX, cy=600)),
            (208.55, s6a, 1, keyhole, .75, dict(cx=1103, cy=631)), (213.70, s6b, 1, window_split, .6, dict(cols=3, rows=2, seed=4)), (219.05, s6c, 0, None, 0, {}), (221.80, s6d, 1, mirror_wipe, .55, dict(cx=1560, cy=520)), (226.90, s6e, 1, None, 0, {}), (230.40, s6f, 1, hourglass_drain, .7, {}), (238.65, s6g, 0, lamp_out, .7, dict(cx=CX, cy=600)), (242.90, s6h, 1, window_split, .6, dict(cols=3, rows=1, seed=6)), (247.55, s6i, 0, keyhole, .7, dict(cx=1400 - 190 + 319, cy=960 - 760 + 437)),
            (252.00, s7a, 1, mirror_wipe, .55, dict(cx=CX, cy=520)), (257.55, s7b, 1, door_swing, .9, {}), (263.85, s7c, 1, hourglass_drain, .7, {}), (270.45, s7d, 1, window_split, .6, dict(cols=2, rows=2, seed=3)), (275.65, s7e, 0, lamp_out, .5, dict(cx=560, cy=500)), (282.50, s7f, 1, mirror_wipe, .55, dict(cx=560, cy=500)), (285.80, s7g, 1, None, 0, {}),
            (294.55, s8a, 1, keyhole, .7, dict(cx=CX, cy=560)), (301.20, s8b, 1, hourglass_drain, .7, {}), (311.90, s8c, 1, None, 0, {}), (321.60, s8e, 1, lamp_out, .7, dict(cx=560, cy=500)), (327.80, s8f, 1, window_split, .6, dict(cols=7, rows=3, seed=9)), (333.80, s8g, 0, None, 0, {}),
            (336.10, s9a, 0, mirror_wipe, .55, dict(cx=CX, cy=560)), (342.10, s9b, 1, door_swing, .9, {}), (346.90, s9c, 0, keyhole, .7, dict(cx=440, cy=470)),
            ]


X.start(edit(), still=(s1a, s2g, s8c, s9c)); ED = X.ED
q = X.cues()
A = q.add
# 1 · the road
q.big(.20, .8, 14, .55); A(.25, 'glass', .3, .8); q.land(w(1, 'warning') + .05, .6); q.mark(w(1, 'alone')); A(w(1, 'never'), 'shimmer', .25); q.land(w(1, 'crates') + .08, .8); A(w(1, 'outside'), 'route', .25, .7)
q.tick(w(1, 'young') + .2, 6, .45, 'tap', .14, .7); A(w(1, 'what') - .3, 'pop', .25, .8); q.land(seq(1, 'i', 1)[0] - .1, .6, 1.1); A(w(1, 'long'), 'sub', .3); q.land(27.75, .6); q.ink(w(1, 'careful') + .05, .3); q.ink(w(1, 'heed') + .05, .5)
q.big(w(1, 'bad') + .1, 1.1, 22, 1.); A(w(1, 'bad') + .12, 'glass', .45, .7)
# 2 · the promise
q.ink(w(2, 'insulting') + .55, .9); q.mark(w(2, 'warning')); q.ink(w(2, 'company') + .45, .8); A(w(2, 'locks') + .05, 'latch', .9); q.hit(w(2, 'locks') + .05, 6); q.mark(w(2, 'already'), .5); q.land(45.75, .7)
A(w(2, 'test') - .05, 'punch', .7); q.hit(w(2, 'test'), 7); [A(w(2, 'three') + .1 + i * .14, 'coin', .45, .9 + .1 * i) for i in range(3)]; q.mark(w(2, 'stronger'), .5); A(w(2, 'worse') - .1, 'whoosh_low', .4, .7)
q.land(w(2, 'third') - .1, .8, .9); A(w(2, 'answer') - .3, 'whoosh', .4, .9); A(62.05, 'hit_soft', .7, .8); A(62.1, 'bell', .45); A(62.15, 'shimmer', .5); A(w(2, 'steadfast'), 'glass', .3); q.star(w(2, 'letters'), .3)
A(w(2, 'alone', 3) - .2, 'snuff', .35); q.star(w(2, 'subscribe'), .5); A(w(2, 'subscribe'), 'hit_soft', .5); q.mark(w(2, 'company', 2) + .1, .6)
# 3 · the first question
q.land(76.1, .6); q.land(w(3, 'extreme') - .02, .9); [q.ink(w(3, 'avoid', i + 1) + .08, .8, 1. + .05 * i) for i in range(3)]; [q.ink(w(3, q_) + .3, .5) for q_ in ('many', 'few', 'individual')]
A(w(3, 'why'), 'hit_soft', .45, 1.1); q.land(seq(3, 'i', 1)[0] - .3, .6); q.ink(w(3, 'self') + .05, .4); q.land(w(3, 'one') + .05, .8, .9); A(w(3, 'one') + .05, 'coin', .5, .8); A(w(3, 'one') + .3, 'glass', .3, .9); A(w(3, 'ten') - .2, 'tick', .4)
A(w(3, 'keys') + .02, 'jingle', 1.); q.hit(w(3, 'keys'), 5); A(w(3, 'phone') - .4, 'paper', .5, .8); A(w(3, 'phone'), 'pop', .6, .9); q.tick(w(3, 'phone') + .3, 5, .12, 'tap', .18, 1.2, .05)
A(103.9, 'sand', .5); A(w(3, 'default') - .05, 'punch', .7); q.hit(w(3, 'default'), 6); A(w(3, 'noise'), 'crack', .3, 1.4); q.tick(w(3, 'noise'), 8, .09, 'tick', .22, 1.3, .04); q.big(w(3, 'skipping'), .8, 12, .5); A(w(3, 'meeting'), 'hit_soft', .6)
# 4 · the second question
q.land(w(4, 'two') + .05, .8, .9); A(w(4, 'two') + .05, 'coin', .5, .85); A(w(4, 'two') + .3, 'glass', .3, .95); q.mark(w(4, 'out'), .4)
for i, q_ in enumerate(('argument', 'grudge', 'story')): A(w(4, q_) - .1, 'pop', .4 + .15 * i, .8 - .08 * i)
A(w(4, 'replay'), 'whoosh', .3, 1.2); q.land(seq(4, 'no', 1)[0] - .3, .6); q.ink(w(4, 'thoughtless') + .05, .4); A(w(4, 'repress'), 'shimmer', .35); A(w(4, 'fear'), 'glass', .2, .8)
q.tick(w(4, 'people') - .2, 6, .08, 'tap', .2, 1.); A(w(4, 'guardrails') + .2, 'crack', .6); q.tick(w(4, 'guardrails') + .1, 12, .08, 'paper_land', .3, 1., .02); q.hit(w(4, 'guardrails') + .3, 8); A(w(4, 'driving'), 'whoosh_low', .35)
q.land(w(4, 'rule') + .05, .7); A(w(4, 'god') + .4, 'shimmer', .25); A(w(4, 'listening') + .55, 'shimmer', .35, 1.1)
# 5 · the third question
q.land(w(5, 'third') + .05, .8, .85); A(w(5, 'third') + .05, 'coin', .5, .8); A(w(5, 'question') + .3, 'glass', .3, 1.); A(w(5, 'breaks') + .25, 'crack', .6); q.hit(w(5, 'breaks') + .25, 7)
A(w(5, 'resting'), 'shimmer', .25); A(w(5, 'hiding'), 'latch', .8); [q.land(w(5, q_) - .05, .6, 1. + .05 * i) for i, q_ in enumerate(('apartment', 'friday', 'closed'))]
for i, q_ in enumerate(('reads', 'trains', 'thinks')): q.land(w(5, q_) - .05, .7, 1. + .06 * i)
q.mark(w(5, 'more')); [A(w(5, q_), 'latch', .9, 1. - .06 * i) for i, q_ in enumerate(('conversation', 'risk', 'told'))]; [q.hit(w(5, q_), 6) for q_ in ('conversation', 'risk', 'told')]
q.land(w(5, 'rest') - .05, .7); A(w(5, 'end'), 'sand', .4); q.land(w(5, 'hiding', 3) - .05, .7); A(w(5, 'excuse') - .05, 'punch', .7); A(w(5, 'exactly') - .2, 'whoosh', .5, .8); A(w(5, 'rest', 2), 'glass', .25, .7)
A(w(5, 'door', 2) + .2, 'creak', .5); q.tick(w(5, 'door', 2) + .1, 3, .3, 'hit_soft', .4, .7); q.big(w(5, 'heavier') + .1, .5, 18, .4)
# 6 · who wrote the letter
q.land(w(6, 'rome') + .05, .8); A(w(6, 'sixty') - .05, 'punch', .6); q.mark(w(6, 'sixty') + .25, .5); q.land(213.9, .5); q.mark(w(6, 'richest'), .6); A(w(6, 'teacher'), 'ink', .3)
A(w(6, 'nero') - .5, 'whoosh_low', .5); q.big(w(6, 'nero'), 1., 18, .9); A(w(6, 'nero') - .1, 'coin', .5, .7); A(w(6, 'take') - .1, 'whoosh', .45, .8); q.big(w(6, 'no'), 1.1, 22, .9); A(w(6, 'no'), 'punch', .8)
A(w(6, 'disappears') - .2, 'suck', .5); q.land(w(6, 'tacitus') + .05, .7); [A(w(6, q_) - .1, 'paper', .7, .9 + .06 * i) for i, q_ in enumerate(('kept', 'avoided', 'seldom'))]; [q.land(w(6, q_) + .05, .45) for q_ in ('kept', 'avoided', 'seldom')]
[A(239.0 + i * .55, 'snuff', .22, 1.2) for i in range(6)]; q.land(w(6, 'weak') + .1, .6); q.land(w(6, 'books') + .1, .6); A(w(6, 'closed') + .2, 'creak', .45); A(w(6, 'door') + .02, 'hit_soft', .9, .65); q.hit(w(6, 'door'), 10); A(w(6, 'door') + .05, 'latch', .5)
A(247.8, 'glass', .25, .8); q.big(w(6, 'hiding'), .7, 10, .5)
# 7 · behind the door
q.mark(w(7, 'both'), .5); A(w(7, 'nero') - .5, 'sub', .5); A(w(7, 'nero') - .3, 'whoosh_low', .4, .7); q.tick(w(7, 'more') - .2, 24, .055, 'tap', .2, 1., .01); q.land(w(7, 'one') + .05, .7)
A(w(7, 'smaller'), 'whoosh_low', .4, .7); q.star(w(7, 'useful'), .4); q.mark(w(7, 'useful'), .5); A(w(7, 'stop') - .05, 'punch', .4); q.ink(w(7, 'things') + .3, .9)
tb = w(7, 'sound') + .1; A(tb - .8, 'riser', .5); q.tick(tb - .7, 6, .11, 'crack', .18, 1.3, .03); q.big(tb, 1.2, 30, 1.1); A(tb + .02, 'glass', .9); A(tb + .06, 'glass2', .85); A(tb + .2, 'shimmer', .8); A(tb + .12, 'glass', .6, 1.3); A(tb + 2.3, 'bell', .3)
q.ink(w(7, 'soul'), .35); A(w(7, 'for', 4) - .05, 'punch', .8); q.hit(w(7, 'for', 4), 9); q.mark(w(7, 'for', 4)); q.ink(w(7, 'people') + .3, .6); A(w(7, 'only') - .3, 'shimmer', .4); q.star(w(7, 'you'), .4)
# 8 · your letter
q.land(w(8, 'letter') + .02, .6); A(w(8, 'screen') - .2, 'tap', .6, .8); A(w(8, 'screen') - .05, 'paper_land', .7, .7); A(w(8, 'sheet') - .3, 'paper', .7)
for a_, na, b_, nb in (('what', 1, 'first', 1), ('what', 2, 'loud', 1), ('was', 1, 'hiding', 1)): t0_, t1_ = w(8, a_, na), w(8, b_, nb) + .4; q.tick(t0_, int((t1_ - t0_) / .3), .3, 'ink', .14, 1.1, .01)
[q.ink(w(8, 'one', 3) + i * .5, .25, 1.2) for i in range(3)]; A(w(8, 'nobody') - .05, 'punch', .7); A(w(8, 'ten'), 'sand', .3); q.mark(w(8, 'third') - .1, .5)
A(w(8, 'morning') - .5, 'shimmer', .45); A(w(8, 'less'), 'hit_soft', .4, 1.1); [q.ink(w(8, 'three', 2) + i * .3, .7, 1. + .05 * i) for i in range(3)]; q.ink(w(8, 'recharging') + .5, .8); q.mark(w(8, 'retreating') + .2)
A(w(8, 'open') - .05, 'creak', .7); q.big(w(8, 'open'), .9, 12, .7); A(w(8, 'door') + .1, 'shimmer', .6)
# 9 · send it, next, goodbye
for q_, p_ in (('gone', .9), ('months', .95), ('fine', 1.1)): A(w(9, q_), 'pop', .5, p_)
A(w(9, 'send'), 'route', .55); q.land(w(9, 'send') + 1.4, .5); q.ink(w(9, 'lecture') + .4, .8); q.mark(w(9, 'company') + .1); A(w(9, 'wednesday') - .4, 'whoosh', .35); A(w(9, 'epictetus'), 'tap', .3, 1.1); A(w(9, 'stay') + .45, 'bell', .45); A(w(9, 'stay') + .5, 'shimmer', .5)
CUES, HITS = q.done()
frame, DUR, OFF, T0 = X.frame, X.DUR, 0., X.T0
if 'mixer' in sys.modules: more_sounds(sys.modules['mixer'])

# =============================================================== the score: F minor, harp and strings, almost no pulse; no major chord until "a sound mind"
#        bass     harp (low to high)                          viola pair
CH = {'Fm': ('F1', ('F2', 'C3', 'F3', 'G#3', 'C4', 'F4'), ('C3', 'G#3')), 'Fm7': ('F1', ('F2', 'C3', 'D#3', 'G#3', 'C4', 'D#4'), ('D#3', 'G#3')), 'Bbm': ('A#1', ('A#1', 'F2', 'A#2', 'C#3', 'F3', 'A#3'), ('C#3', 'F3')),
      'Cm': ('C2', ('C2', 'G2', 'C3', 'D#3', 'G3', 'C4'), ('D#3', 'G3')), 'C5': ('C2', ('C2', 'G2', 'C3', 'G3', 'C4', 'G4'), ('C3', 'G3')), 'Db2': ('C#2', ('C#2', 'G#2', 'C#3', 'D#3', 'G#3', 'D#4'), ('D#3', 'G#3')),
      'Ab2': ('G#1', ('G#1', 'D#2', 'G#2', 'A#2', 'D#3', 'A#3'), ('D#3', 'A#3')), 'Eb2': ('D#2', ('D#2', 'A#2', 'D#3', 'F3', 'A#3', 'F4'), ('D#3', 'A#3')), 'Gdim': ('G1', ('G1', 'C#2', 'G2', 'A#2', 'C#3', 'G3'), ('C#3', 'G3')),
      'F': ('F1', ('F2', 'C3', 'F3', 'A3', 'C4', 'F4'), ('C3', 'A3')), 'Bb': ('A#1', ('A#1', 'F2', 'A#2', 'D3', 'F3', 'A#3'), ('D3', 'F3')), 'C': ('C2', ('C2', 'G2', 'C3', 'E3', 'G3', 'C4'), ('E3', 'G3')),
      'Dm': ('D2', ('D2', 'A2', 'D3', 'F3', 'A3', 'D4'), ('D3', 'A3')), 'Gm': ('G1', ('G1', 'D2', 'G2', 'A#2', 'D3', 'G3'), ('D3', 'A#3'))}
PAT = (0, 2, 4, 3, 5, 4, 2, 3)


def roll(s, t, ch, v=.42, gap=.07, n=6, dur=3.5):
    """A harp chord spread from the bottom up."""
    for i, q in enumerate(CH[ch][1][:n]): s.play('harp', q, t + i * gap, dur, v * (1.08 - .05 * i), rel=1.2)


def harp(s, t0, t1, chs, v=.36, step=.62, v1=None):
    """Slow harp figures, never on a grid: each note a little early or late."""
    n = len(chs); v1 = v if v1 is None else v1; r = np.random.default_rng(int(t0 * 10))
    for i, ch in enumerate(chs):
        a, b = t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n; m = max(2, round((b - a) / step))
        for j in range(m): s.play('harp', CH[ch][1][PAT[j % len(PAT)]], a + (b - a) * j / m + r.uniform(-.05, .07), 2.2, (v + (v1 - v) * (i + j / m) / n) * (1.15 if j == 0 else .85 + .1 * r.random()), rel=1.)


def pad(s, t0, t1, chs, v=.26, low=True, v1=None):
    n = len(chs); v1 = v if v1 is None else v1
    for i, ch in enumerate(chs):
        a, b = t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n; vv = v + (v1 - v) * i / max(1, n - 1)
        for q in CH[ch][2]: s.play('viola', q, a, b - a + .2, vv, .7, 1.)
        if low: s.play('bass', CH[ch][0], a, b - a + .2, vv * .8, .8, 1.)


def solo(s, t, line_, v=.3):
    """The solo violin, low and close: [(note, beats)] at about 0.55 s a beat."""
    for q, d in line_:
        if q: s.play('vsolo', q, t, d * .55 + .1, v * 1.7, .18, .5)
        t += d * .55


def score(s):
    # 1 · the road: harp alone, the viola a breath under it, silence before "a BAD man"
    s.play('harp', 'F1', .2, 4., .7, rel=2.); s.play('bass', 'F1', .2, 4.6, .3, .3, 1.5); roll(s, .4, 'Fm', .36); pad(s, .6, 5.5, ('Fm',), .18)
    harp(s, 1.6, 5.5, ('Fm', 'Fm7'), .3); pad(s, 5.6, 9.4, ('Db2',), .22, False); harp(s, 5.7, 9.4, ('Db2', 'Bbm'), .3); roll(s, w(1, 'never'), 'Bbm', .3)
    harp(s, 9.5, 13.2, ('Fm', 'Cm'), .3, .7); pad(s, 9.5, 18.3, ('Fm', 'Ab2', 'Bbm'), .2); harp(s, 13.3, 18.3, ('Ab2', 'Eb2'), .26, .8)
    roll(s, w(1, 'what') - .1, 'Fm', .3); pad(s, 18.4, 23.2, ('Fm7', 'Db2'), .22, False); solo(s, 21.2, (('C4', 2), ('G#3', 2), ('G3', 3)), .22)
    pad(s, 23.3, 27.5, ('C5',), .2); s.play('harp', 'C2', 23.4, 4., .4, rel=2.); s.play('harp', 'G3', 25.2, 3., .2, rel=2.)
    pad(s, 27.6, 30.0, ('Bbm', 'Gdim'), .22, True, .26); harp(s, 27.7, 29.4, ('Bbm', 'Gdim'), .26, .7)
    tb = w(1, 'bad') + .1; s.timp(tb, .8, 'F2'); s.play('bass', 'F1', tb, 2.6, .6, .02, 1.5); s.play('harp', 'F1', tb, 4., .9, rel=2.); s.play('harp', 'C2', tb + .02, 4., .7, rel=2.); s.play('viola', 'C3', tb, 2.6, .4, .05, 1.4); s.play('viola', 'G#3', tb + 1.0, 1.8, .2, .4, 1.2)
    # 2 · the promise; the door; the three questions; our signature
    harp(s, 35.2, 41.2, ('Fm', 'Db2', 'Fm'), .26, .66); pad(s, 35.0, 41.2, ('Fm', 'Db2'), .18, False); s.timp(w(2, 'locks') + .05, .5, 'F2'); pad(s, 41.4, 45.5, ('Bbm', 'Gdim'), .24); roll(s, w(2, 'already'), 'Bbm', .34)
    harp(s, 45.6, 51.4, ('Ab2', 'Fm', 'Eb2'), .3, .6); [s.play('harp', q, w(2, 'three') + .1 + i * .14, 3., .45, rel=1.5) for i, q in enumerate(('C5', 'G#4', 'F4'))]
    pad(s, 51.6, 54.3, ('Ab2',), .22, False, ); harp(s, 51.6, 54.3, ('Ab2',), .3, .5); roll(s, w(2, 'stronger'), 'Eb2', .36); pad(s, 54.5, 57.6, ('Eb2', 'Db2'), .24, True, .18); s.play('harp', 'C#2', w(2, 'worse'), 3., .4, rel=2.)
    pad(s, 57.8, 61.8, ('C5', 'Gdim'), .22); roll(s, w(2, 'answer') - .2, 'C5', .3, .1)
    for i, q in enumerate(('C4', 'F4', 'G#4', 'C5')): s.play('harp', q, 62.0 + .32 * i, 3., .5 * (.85 + .06 * i), rel=1.5)
    s.play('harp', 'F1', 62.0, 4., .55, rel=2.); pad(s, 62.0, 68.4, ('Fm', 'Fm7'), .24, True, .2); roll(s, w(2, 'steadfast'), 'Fm7', .3, .09)
    harp(s, 68.6, 75.6, ('Db2', 'Eb2', 'Fm', 'Fm'), .28, .62); pad(s, 68.6, 75.6, ('Db2', 'Eb2', 'Fm'), .2, False); roll(s, w(2, 'subscribe'), 'Fm', .34)
    # 3 · the first question: a clock with no beat
    harp(s, 76.0, 84.6, ('Fm', 'Bbm', 'Cm', 'Fm'), .26, .7); [s.play('harp', q, w(3, 'avoid', i + 1) + .05, 2.5, .5, rel=1.4) for i, q in enumerate(('F2', 'C#2', 'C2'))]; pad(s, 79.3, 84.6, ('Fm', 'Db2', 'C5'), .2)
    pad(s, 84.8, 91.0, ('Ab2', 'Db2'), .22, False); solo(s, w(3, 'dare') - .1, (('C4', 2), ('C#4', 1), ('C4', 2), ('G#3', 2), ('G3', 2), ('F3', 4)), .26); roll(s, w(3, 'self'), 'Fm', .3)
    roll(s, w(3, 'one'), 'Cm', .4); s.play('harp', 'C5', w(3, 'one') + .3, 3., .4, rel=1.5); harp(s, 92.6, 97.0, ('Cm', 'Ab2'), .26, .66); pad(s, 92.6, 97.0, ('Cm', 'Ab2'), .2)
    s.timp(w(3, 'door') + .02, .45, 'F2'); pad(s, 97.2, 103.6, ('Fm7', 'Bbm', 'Db2'), .2); harp(s, 98.8, 103.6, ('Fm7', 'Bbm'), .24, .8)
    for i in range(10): s.play('harp', 'C4' if i % 2 == 0 else 'C#4', 103.9 + i * .6, 1.2, .32 - .01 * i, rel=.8)
    pad(s, 103.8, 109.6, ('Fm', 'Ab2'), .2); s.play('viola', 'C#4', 109.9, 2.8, .18, .4, .8); s.play('viola', 'C4', 109.9, 2.8, .18, .4, .8); s.play('bass', 'F1', 109.9, 2.8, .2, .4, 1.)
    tk = w(3, 'skipping'); s.timp(tk, .7, 'F2'); s.play('harp', 'F1', tk, 3., .7, rel=2.); roll(s, w(3, 'meeting'), 'Fm', .38); pad(s, tk, 115.3, ('Fm',), .3)
    # 4 · the second question: the same three notes, louder every time
    roll(s, w(4, 'two'), 'Gdim', .4); s.play('harp', 'C#5', w(4, 'two') + .3, 3., .38, rel=1.5); pad(s, 115.6, 120.6, ('Gdim', 'C5'), .22); harp(s, 117.0, 120.6, ('C5',), .26, .7)
    for i, q_ in enumerate(('argument', 'grudge', 'story')):
        t_ = w(4, q_) - .05; [s.play('harp', n_, t_ + j * .26, 1.6, .28 + .12 * i, rel=1.) for j, n_ in enumerate(('G#3', 'G3', 'F3'))]
    pad(s, 121.0, 130.6, ('Fm', 'Db2', 'Bbm'), .18, True, .26)
    pad(s, 130.8, 137.4, ('Db2', 'Ab2'), .22, False); solo(s, seq(4, 'no', 1)[0] - .2, (('F4', 2), ('D#4', 1), ('C#4', 2), ('C4', 3), (None, 1), ('C4', 1), ('G#3', 2), ('G3', 4)), .24)
    pad(s, 137.6, 142.2, ('Bbm', 'C5'), .24, True, .3); s.play('harp', 'A#1', 137.7, 4., .5, rel=2.); roll(s, w(4, 'repress'), 'Gdim', .34)
    harp(s, 142.4, 145.8, ('Ab2', 'Eb2'), .28, .5); pad(s, 142.4, 145.8, ('Ab2', 'Eb2'), .2, False); s.timp(w(4, 'guardrails') + .25, .55, 'C#2'); pad(s, 146.0, 149.8, ('Db2', 'C5'), .24); s.play('harp', 'C#2', w(4, 'guardrails') + .25, 3., .55, rel=2.)
    roll(s, w(4, 'rule'), 'Fm', .32); pad(s, 150.0, 158.5, ('Fm', 'Ab2', 'Db2', 'C5'), .2, True, .24); solo(s, w(4, 'live') - .1, (('C4', 3), ('G#3', 2), ('A#3', 2), ('C4', 4), (None, 1), ('C#4', 3), ('C4', 2), ('A#3', 2), ('G3', 4)), .24)
    # 5 · the third question: two men; the door gets heavy
    roll(s, w(5, 'third'), 'Fm7', .4); s.play('harp', 'F5', w(5, 'question') + .3, 3., .36, rel=1.5); pad(s, 159.7, 166.5, ('Fm7', 'Ab2', 'C5'), .22); s.play('harp', 'C2', w(5, 'breaks') + .2, 3., .5, rel=2.)
    pad(s, 166.7, 172.4, ('Db2', 'Bbm'), .22); roll(s, w(5, 'resting'), 'Db2', .32); s.play('harp', 'A#1', w(5, 'hiding'), 3., .5, rel=2.); s.timp(w(5, 'hiding'), .35, 'A#1')
    harp(s, 172.6, 178.2, ('Fm', 'Fm', 'Cm', 'Fm'), .3, .55); pad(s, 172.6, 178.2, ('Fm', 'Cm'), .18, False)
    harp(s, 178.4, 186.0, ('Ab2', 'Db2', 'Eb2', 'Ab2'), .3, .58); pad(s, 178.4, 186.0, ('Ab2', 'Eb2'), .2, False); roll(s, w(5, 'more'), 'Eb2', .38)
    pad(s, 186.1, 193.7, ('Bbm', 'Gdim', 'C5'), .22, True, .3); [s.timp(w(5, q_), .35, 'C2') for q_ in ('conversation', 'risk', 'told')]; [s.play('harp', n_, w(5, q_), 2.5, .45, rel=1.5) for n_, q_ in (('A#1', 'conversation'), ('G1', 'risk'), ('C2', 'told'))]
    harp(s, 193.8, 196.3, ('Fm',), .24, .7); pad(s, 193.8, 196.3, ('Fm',), .18, False); roll(s, w(5, 'rest'), 'Ab2', .3); roll(s, w(5, 'hiding', 3), 'Bbm', .3); pad(s, 196.5, 200.8, ('Ab2', 'Bbm'), .2)
    pad(s, 201.0, 205.6, ('Db2', 'C5'), .22, True, .26); roll(s, w(5, 'rest', 2), 'Db2', .3); s.play('harp', 'C2', w(5, 'never'), 3., .4, rel=2.)
    s.timp(w(5, 'door', 2) - .2, .45, 'F2', roll=1.1); s.timp(w(5, 'heavier') + .1, .5, 'F2'); s.play('bass', 'F1', w(5, 'heavier') + .1, 2.5, .4, .02, 1.4); s.play('harp', 'F1', w(5, 'heavier') + .1, 3.5, .5, rel=2.); pad(s, w(5, 'heavier') + .1, 208.6, ('Fm',), .32)
    # 6 · who wrote it: Rome, Nero, the closed door
    roll(s, w(6, 'rome'), 'Cm', .34); harp(s, 208.8, 213.7, ('Cm', 'Ab2'), .28, .62); pad(s, 208.8, 213.7, ('Cm', 'Ab2'), .2); harp(s, 213.8, 219.0, ('Fm', 'Db2'), .28, .6); pad(s, 213.8, 219.0, ('Fm', 'Db2'), .2, False)
    tn = w(6, 'nero'); s.timp(tn - .9, .5, 'F2', roll=.85); s.timp(tn, .9, 'F2'); s.play('bass', 'F1', tn, 2.4, .5, .02, 1.); s.play('harp', 'F1', tn, 3., .75, rel=2.); roll(s, tn + .05, 'Gdim', .4)
    pad(s, 221.9, 226.8, ('Bbm', 'C5'), .26, True, .32); s.timp(w(6, 'no'), .8, 'C2'); s.play('harp', 'C2', w(6, 'no'), 3., .7, rel=2.)
    s.play('viola', 'C4', 227.0, 3.3, .14, 1., 1.); s.play('harp', 'G4', w(6, 'disappears'), 3., .22, rel=2.); harp(s, 230.5, 238.6, ('Fm7', 'Bbm', 'Db2', 'C5'), .24, .78); pad(s, 230.5, 238.6, ('Fm7', 'Bbm', 'Db2', 'C5'), .18)
    [s.play('harp', q, 239.0 + i * .55, 2., .3 - .03 * i, rel=1.) for i, q in enumerate(('C5', 'G#4', 'F4', 'C4', 'G#3', 'F3'))]; pad(s, 238.7, 242.8, ('Fm',), .2)
    harp(s, 243.0, 245.5, ('Ab2',), .26, .7); s.timp(w(6, 'door') + .02, .55, 'F2'); pad(s, 245.6, 247.5, ('Gdim',), .22); roll(s, w(6, 'resting'), 'Db2', .3); s.play('harp', 'C2', w(6, 'hiding'), 3., .6, rel=2.); pad(s, 249.8, 251.9, ('C5',), .3)
    # 7 · what he did behind the door; the Gold Break, and the first F major of the film
    harp(s, 252.1, 257.5, ('Fm', 'Bbm'), .26, .66); pad(s, 252.1, 257.5, ('Fm', 'Bbm'), .18, False); s.timp(w(7, 'nero') - .3, .4, 'C#2'); s.timp(w(7, 'door') - 1.3, .4, 'F2')
    harp(s, 258.4, 263.8, ('Ab2', 'Eb2', 'Ab2'), .3, .45, .4); pad(s, 258.4, 263.8, ('Ab2', 'Eb2'), .2, True, .26)
    pad(s, 263.9, 270.4, ('Db2', 'Eb2'), .22, True, .26); harp(s, 263.9, 270.4, ('Db2', 'Eb2'), .26, .7); s.play('harp', 'G#1', w(7, 'smaller'), 3., .35, rel=2.); roll(s, w(7, 'useful'), 'Eb2', .38)
    pad(s, 270.5, 275.6, ('Bbm', 'C5'), .22, True, .3); solo(s, 271.0, (('F4', 2), ('D#4', 2), ('C#4', 2), ('C4', 4)), .2)
    tb = w(7, 'sound') + .1; s.play('viola', 'G3', tb - 1.0, 1.0, .3, .4, .1); s.play('viola', 'C4', tb - 1.0, 1.0, .3, .4, .1); s.timp(tb - .9, .6, 'C2', roll=.85)
    s.timp(tb, 1., 'F2'); s.play('bass', 'F1', tb, 4.5, .7, .02, 1.5); s.play('harp', 'F1', tb, 4., .9, rel=2.); roll(s, tb + .02, 'F', .62, .05); s.play('harp', 'A4', tb + .4, 3., .5, rel=2.); s.play('harp', 'C5', tb + .5, 3., .45, rel=2.)
    for q in ('C3', 'A3', 'F4'): s.play('viola', q, tb, 5.6, .48, .25, 1.4)
    solo(s, tb + .6, (('C5', 3), ('A4', 2), ('C5', 2), ('F5', 5)), .36); pad(s, tb + 5.8, 285.7, ('Bb', 'F'), .3, True, .26); harp(s, tb + 2.4, 285.7, ('F', 'Bb', 'F'), .34, .5, .3)
    roll(s, w(7, 'for', 4), 'C', .4); harp(s, 285.9, 294.3, ('Dm', 'Bb', 'C', 'F'), .3, .62); pad(s, 285.9, 294.3, ('Dm', 'Bb', 'C', 'F'), .22); s.play('harp', 'F5', w(7, 'you'), 3., .4, rel=2.)
    # 8 · your letter: the same harp, now in F major, a pen that writes on it
    harp(s, 294.6, 301.1, ('F', 'Dm'), .3, .6); pad(s, 294.6, 301.1, ('F', 'Dm'), .2, False); harp(s, 301.3, 311.8, ('Bb', 'F', 'Gm', 'C'), .28, .62); pad(s, 301.3, 311.8, ('Bb', 'F', 'Gm', 'C'), .2)
    harp(s, 312.0, 321.5, ('F', 'Dm', 'Bb', 'C'), .28, .66); pad(s, 312.0, 321.5, ('F', 'Dm', 'Bb', 'C'), .2, False); [s.play('harp', 'C5' if i % 2 == 0 else 'A4', w(8, 'ten') + i * 1., 1.2, .24, rel=.8) for i in range(3)]
    roll(s, w(8, 'morning') - .3, 'F', .4); s.play('harp', 'A5', w(8, 'morning'), 3., .3, rel=2.); harp(s, 323.0, 327.7, ('F', 'Bb'), .3, .55); pad(s, 321.7, 327.7, ('F', 'Bb'), .22); s.play('harp', 'D2', w(8, 'less'), 3., .45, rel=2.)
    pad(s, 327.9, 333.7, ('Dm', 'Gm', 'Bbm'), .22, True, .3); harp(s, 327.9, 333.7, ('Dm', 'Gm'), .26, .7); s.play('harp', 'A#1', w(8, 'retreating'), 3., .55, rel=2.)
    s.timp(w(8, 'open') - .6, .5, 'C2', roll=.6); s.timp(w(8, 'open'), .8, 'F2'); roll(s, w(8, 'open'), 'F', .55, .05); for_ = w(8, 'door'); [s.play('viola', q, w(8, 'open'), 2.4, .4, .2, 1.) for q in ('C3', 'A3')]; s.play('bass', 'F1', w(8, 'open'), 2.4, .5, .05, 1.2)
    # 9 · send it, and goodbye
    harp(s, 336.2, 342.0, ('Dm', 'Bb', 'Gm'), .26, .66); pad(s, 336.2, 342.0, ('Dm', 'Bb', 'Gm'), .18, False); roll(s, w(9, 'send'), 'C', .36); harp(s, 342.4, 346.8, ('C', 'F'), .3, .58); pad(s, 342.4, 346.8, ('C', 'F'), .22)
    harp(s, 347.0, 358.0, ('F', 'Dm', 'Bb', 'C'), .26, .62, .32); pad(s, 347.0, 358.0, ('F', 'Dm', 'Bb', 'C'), .2, True, .24); solo(s, 349.2, (('A4', 3), ('G4', 2), ('F4', 2), ('E4', 2), ('F4', 4)), .13)
    for i, q in enumerate(('C4', 'F4', 'A4', 'C5')): s.play('harp', q, w(9, 'stay') + .45 + .32 * i, 3., .5 * (.85 + .06 * i), rel=1.6)
    s.play('harp', 'F1', w(9, 'stay') + .45, 5., .55, rel=2.5); pad(s, w(9, 'stay') + .45, DUR, ('F',), .26); roll(s, DUR - 3.4, 'F', .3, .1)

if __name__ == '__main__': X.main(globals())
