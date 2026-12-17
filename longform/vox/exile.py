"""'The exile' · narrated test for the long videos (17/12/2026). Jett's read (Gemini 3.8 Flash TTS) is the clock: every
gesture below is pinned to the word it belongs to. python3 exile.py 0 2 & python3 exile.py 1 2"""
import math, sys
from voxh import *
from voxh import _K
import exile_score
DUR = 46.9; OFF = .35
score = exile_score.score
# word times on the video clock
w = dict(rome=.55, year=1.73, one=2.92, man=3.94, walks=4.22, harbor=5.06, he=6.14, no=6.55, coming=6.99, they=8.33, money=8.74, they2=9.46, power=9.93, now=11.10, take=11.89, home=12.42, his=13.65, crime=13.79, nobody=14.70, say=15.49, sent=16.50, eight=17.64, years=17.89, barren=18.94, rock=19.44, corsica=20.16, so=21.73, what=22.94, does=23.30, man2=23.54, do=23.81, when=24.23, nothing=24.74, left=25.36, take2=25.79, picks=27.12, pen=27.61, writes=28.88, person=29.88, hurting=30.74, more=31.05, mother=32.88, tells=34.23, two=34.75, things=35.06, go=35.57, him=35.95, wher=36.17, goes=36.80, nhouse=37.64, house=37.88, ntitle=38.67, title=39.0, two2=39.91, that=40.54, noe=40.84, emp=41.31, has=42.03, managed=42.61, exile=43.29)

LAT = dict(hills=[(12.72, 41.74, 14, .07), (12.2, 42.13, 12, .08), (12.95, 42.02, 18, .1), (11.95, 42.2, 10, .08), (13.0, 41.6, 8, .08)], river=[(12.55, 42.25), (12.5, 42.05), (12.47, 41.9), (12.42, 41.83), (12.33, 41.79), (12.28, 41.76), (12.235, 41.742)])
WEST = [(a, b, 3, .12) for a, b in ((8.0, 44.35), (9.2, 44.45), (10.4, 44.2), (11.4, 43.9), (12.4, 43.3), (13.1, 42.7), (13.7, 42.1), (14.4, 41.5), (15.2, 40.9), (15.9, 40.3), (16.3, 39.4), (9.05, 42.3), (9.1, 42.0), (9.25, 40.2), (9.1, 40.7), (14.3, 37.8), (13.4, 37.8), (15.0, 37.75), (1.0, 42.6), (2.2, 42.4), (6.6, 44.3), (7.2, 44.2))]


def big(k):
    if k not in _K:
        _K[k] = {'lat': lambda: BigMap(12.0, 41.85, 1150, 2500, 1400, 1.5, **LAT), 'cor': lambda: BigMap(9.35, 42.18, 430, 2400, 1350, 1.4), 'west': lambda: BigMap(10.2, 41.2, 236, 3600, 2030, 1.7, hills=WEST)}[k]()
    return _K[k]


def em(c, s, size, x, y, t, t0, rgb=INK, w_=760, gold=False, d=.2, dy=34, out_=None, anchor='c', it=False):
    """One key word that lands with the voice."""
    k = eo(prog(t, t0 - .06, d)); a = k * (1 - prog(t, out_, .22) if out_ else 1)
    if a <= 0: return 0
    f = F(fell(it), size) if w_ == 'fell' else F(nr(w_), size); ln = f.measureText(s); cx = x if anchor == 'c' else x + ln / 2; yy = y + (1 - k) * dy
    if gold: neon(c, text_path(s, f, cx, yy), a, math.exp(-max(0, t - t0) * 4) * .7, .75 + .7 * math.exp(-max(0, t - t0) * 4))
    else: line(c, s, f, cx, yy, rgb, a)
    return ln


# ------------------------------------------------------------------ 1 · Rome, AD 41, the harbor
def s1(t):
    m = big('lat'); R_ = m.m.xy(12.48, 41.9); Hb = m.m.xy(12.236, 41.742); sf = S(); c = sf.getCanvas()
    cx, cy, z = key(t, [(0, 1330, 640, 1.16), (2.9, 1270, 690, 1.0), (4.0, 1290, 700, 1.02), (5.35, 1330, 790, 1.42), (6.3, 1130, 860, 1.22), (8.4, 1060, 880, 1.16)]); m.view(c, cx, cy, z, key(t, [(0, 1.2), (8.2, -1.)])[0])
    sea = along([Hb, (Hb[0] - 90, Hb[1] + 70), (Hb[0] - 250, Hb[1] + 100), (Hb[0] - 470, Hb[1] + 60), (Hb[0] - 760, Hb[1] + 120)]); land = along([R_, m.m.xy(12.44, 41.85), m.m.xy(12.37, 41.805), m.m.xy(12.29, 41.775), Hb])
    m.enter(c); k = eio(prog(t, w['walks'] - .1, 1.25)); dashes(c, land, k, w=8, gap=26); bk = prog(t, 5.55, 2.9) ** 1.25 * .86; route(c, sea, bk, .8, 6)
    c.drawCircle(*R_, 17, P(INK)); c.drawCircle(*R_, 8, P(CREAM)); q = t - w['rome']
    if 0 < q < 1.2: c.drawCircle(*R_, 20 + 170 * eo(q / 1.2), stroke(NEON, 1 - q / 1.2, 7))
    hk = eo(prog(t, w['harbor'] - .12, .25))
    if hk > 0: c.drawCircle(*Hb, 15 * hk, P(INK)); c.drawCircle(*Hb, 7 * hk, P(NEON))
    # the way back: an arrow that gets crossed out on "not"
    b = at(sea, bk); bx = lambda: None
    ak = eio(prog(t, w['he'] - .22, .5))
    if ak > 0:
        p0 = at(sea, .50); arc = along([p0, (p0[0] + 60, p0[1] - 190), (Hb[0] - 40, Hb[1] - 250), (R_[0] - 120, R_[1] - 40)]); dashes(c, arc, ak, INK, 7, 24, .9)
        if ak > .96: e = at(arc, 1); g = at(arc, .95); an = math.atan2(e[1] - g[1], e[0] - g[0]); [c.drawLine(*e, e[0] - 34 * math.cos(an + s), e[1] - 34 * math.sin(an + s), stroke(INK, 1, 9)) for s in (-.55, .55)]
        mx, my = at(arc, .5)
        for i, t0 in enumerate((w['no'] - .03, w['no'] + .08)):
            u = eio(prog(t, t0, .1))
            if u > 0: s = 1 if i == 0 else -1; c.drawLine(mx - 74 * s, my - 74, mx - 74 * s + 148 * s * u, my - 74 + 148 * u, stroke(INK, 1, 24)); c.drawLine(mx - 74 * s, my - 74, mx - 74 * s + 148 * s * u, my - 74 + 148 * u, stroke(NEON, 1, 11))
    if t > 5.3: s_ = eo(prog(t, 5.3, .3)); boat(c, b[0], b[1] - 8, 1.02 * s_, t, False)
    c.restore(); f = F(nr(700), 62); rx, ry = m.pt(*R_); drop_note(c, 'Rome', rx + 118, ry - 70, 3, f, t, w['rome'] - .2, pad=28, h=98, seed=31); hx, hy = m.pt(*Hb)
    c.save(); c.translate(0, 2600 * max(0, t - 5.95) ** 2); drop_note(c, 'the harbor', hx - 340, hy - 92, -2.5, F(nr(700), 58), t, w['harbor'] - .16, pad=28, h=94, seed=33); c.restore()
    # the city itself, an etching on the table, until the year arrives
    g = ei(prog(t, 1.12, .40))
    if g < 1:
        im, iw, ih, _ = engraving('forum_1636.jpg', gamma=.85, clahe=1.6, size=2.4); ww = 900; hh = ww * ih / iw; zz = 1.05 - .05 * eo(prog(t, 0, .7)); c.save(); c.translate(470 - 1300 * g, 560 + 60 * g); c.rotate(-3.5 - 9 * g); c.scale(zz, zz); r_ = skia.Rect(-ww / 2, -hh / 2, ww / 2, hh / 2); c.drawRect(skia.Rect(-ww / 2 + 6, -hh / 2 + 16, ww / 2 + 16, hh / 2 + 34), P((40, 26, 10), .45, MaskFilter=blur(18))); c.drawRect(skia.Rect(-ww / 2 - 18, -hh / 2 - 18, ww / 2 + 18, hh / 2 + 18), P((251, 246, 234))); c.drawImageRect(im, r_, LIN, skia.Paint()); c.drawRect(r_, P((240, 222, 180), 1, BlendMode=skia.BlendMode.kMultiply)); c.drawRect(r_, stroke(INK, .9, 2.5)); c.restore()
    # the year rolls back two thousand years
    k = prog(t, w['year'] - .18, 1.25); o = 1 - eio(prog(t, 3.75, .35))
    if k > 0 and o > 0:
        n = round(lerp(2026, 41, eio(k) ** .8)); fb = F(nr(760), 270); s = f'AD {n}'; wd = fb.measureText(s); c.save(); c.translate(-(1 - o) * 260 - 10, 0); a = clamp(k * 6) * o; mk = eio(prog(t, w['one'] - .06, .25)); marker(c, 140, 140 + fb.measureText('AD 41') + 30, 800 - 66, 150, mk, 9, NEON, .9 * o); left(c, s, fb, 150, 800, INK, a); c.restore()
    # Seneca steps in
    sk = spring(t - (w['man'] - .16), 13, .7)
    if sk > 0:
        x, y = key(t, [(3.9, 1690, 745), (5.5, 1680, 770), (6.4, 1730, 800)]); y += (1 - sk) * 820; c.save(); disc(c, x - 12, y + 30, 285); put_cut(c, seneca(), x, y, 690, 1.2 * math.sin(t * 1.3)); c.restore()
    if t > w['no'] - .1:
        f1 = F(nr(800), 250); wd = f1.measureText('not'); marker(c, 120, 120 + wd + 60, 250 - 62, 140, eio(prog(t, w['no'] + .02, .16)), 12, NEON, .92); em(c, 'not', 250, 148, 250, t, w['no'], w_=800, anchor='l', d=.1, dy=-40); em(c, 'coming back', 118, 160, 392, t, w['coming'], w_=600, anchor='l')
    return out(sf)


# ------------------------------------------------------------------ 2 · money, power, home
def s2(t):
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(paper_h(1)), 0, 0); m = big('lat'); c.saveLayer(None, skia.Paint(Alphaf=.16, BlendMode=skia.BlendMode.kMultiply)); m.view(c, 1200 + t * 8, 700, 1.5); c.restore()
    z = key(t, [(8.2, 1.), (10.9, 1.04), (12.4, 1.22)])[0]; c.save(); c.translate(1456 - 420 * eio(prog(t, 11.25, 1.1)), 560); c.scale(z, z); c.translate(-1456, -560)
    # the gold behind him drains with everything they take
    lost = eio(prog(t, w['money'] + .42, .3)) * .34 + eio(prog(t, w['power'] + .40, .3)) * .33 + eio(prog(t, w['take'], .45)) * .33; x, y, r = 1456, 560, 430
    c.drawCircle(x + 8, y + 14, r, P((40, 26, 10), .30, MaskFilter=blur(22))); c.drawCircle(x, y, r, P((214, 200, 170))); c.save(); c.clipRect(skia.Rect(x - r, y - r + 2 * r * lost, x + r, y + r)); c.drawCircle(x, y, r, P((226, 178, 52))); c.restore(); c.drawCircle(x, y, r, stroke(INK, .5, 3)); c.drawCircle(x, y, r - 24, stroke(INK, .3, 2.5)); ly = y - r + 2 * r * lost
    if 0 < lost < 1: hw = math.sqrt(max(0, r * r - (ly - y) ** 2)); c.drawLine(x - hw, ly, x + hw, ly, stroke((255, 226, 130), .95, 6))
    put_cut(c, seneca(), x + 4, y + 40, 970, .8 * math.sin(t * 1.1)); c.restore()
    for i, (s, t0, yy, ts) in enumerate((('money', w['money'], 470, w['money'] + .36), ('power', w['power'], 770, w['power'] + .34))):
        if t < t0 - .1: continue
        fall = max(0, t - (w['now'] - .12 + i * .07)); dy = 2600 * fall ** 2; f = F(nr(780), 246); wd = f.measureText(s); c.save(); c.translate(128, dy); c.rotate((6 - 13 * i) * fall * 2)
        k = eo(prog(t, t0 - .06, .14)); sc = 1.28 - .28 * k; c.save(); c.translate(wd / 2, yy - 70); c.scale(sc, sc); c.translate(-wd / 2, -(yy - 70)); left(c, s, f, 0, yy, INK, k); c.restore(); strike(c, -34, wd + 40, yy - 72, eio(prog(t, ts, .16)), 30, INK, 4 + i); strike(c, -34, wd + 40, yy - 74, eio(prog(t, ts + .02, .16)), 13, NEON, 4 + i); c.restore()
    r_ = np.random.default_rng(6)                                                        # the coins land with "money" and are swept off with the strike
    for i in range(11):
        x0, y0, d, ph = r_.uniform(140, 900), r_.choice([r_.uniform(90, 200), r_.uniform(575, 680)]), r_.uniform(112, 168), r_.uniform(0, 6.28); t0 = w['money'] - .12 + i * .022; k = prog(t, t0, .2); g = max(0, t - w['money'] - .40 - i * .012)
        if k > 0 and g < .8: coin(c, 'coin_a' if i % 3 else 'coin_b', x0 - 2600 * g * g - 500 * g, y0 - (1 - eo(k)) * 620 - 260 * g, d, math.degrees(ph) * .2 + 700 * g, math.cos(ph * .3 + 9 * (1 - k) + 12 * g) if (k < 1 or g) else math.cos(ph * .3))
    return out(sf)


def s2home(t):
    """HOME, cut out of a 1636 etching of the Roman Forum."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(paper_h(3)), 0, 0); im, iw, ih, _ = engraving('forum_1636.jpg', gamma=.8, clahe=2., size=2.4); f = F(nr(800), 640); p = text_path('home', f, CX, 728); q = t - w['home']; z = 1 + .16 * math.exp(-q * 16) + .05 * q; c.translate(CX, CY); c.scale(z, z); c.translate(-CX, -CY)
    sh = skia.Path(p); sh.offset(10, 18); c.drawPath(sh, P((40, 26, 10), .5, MaskFilter=blur(16))); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); hh = W * ih / iw; c.drawImageRect(im, skia.Rect(-40 - q * 60, -260, W + 60 - q * 60, -260 + hh + 60), LIN, skia.Paint()); c.drawRect(skia.Rect(0, 0, W, H), P((226, 178, 52), .34, BlendMode=skia.BlendMode.kMultiply)); c.restore(); c.drawPath(p, stroke(INK, 1, 9)); return out(sf)


# ------------------------------------------------------------------ 3 · the verdict, the rock
def s3(t):
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(paper_h(2)), 0, 0); z = key(t, [(13.2, 1.06), (18.8, 1.)])[0]; c.translate(CX, CY); c.scale(z, z); c.rotate(-.8); c.translate(-CX, -CY)
    c.drawRect(skia.Rect(206, 96, 1734, 1016), P((40, 26, 10), .4, MaskFilter=blur(22))); c.drawRect(skia.Rect(196, 80, 1724, 1000), P((250, 245, 232))); c.drawRect(skia.Rect(222, 106, 1698, 974), stroke(INK, .75, 4)); c.drawRect(skia.Rect(234, 118, 1686, 962), stroke(INK, .5, 1.6)); c.drawLine(234, 540, 1686, 540, stroke(INK, .5, 2))
    fl = F(nr(650), 118); em(c, 'Crime', 118, 300, 370, t, w['crime'], w_=650, anchor='l'); c.drawLine(680, 388, 1600, 388, stroke(INK, .7, 3.5)); k = prog(t, w['nobody'] - .5, 1.15)                          # a pen that starts three times and writes nothing
    if k > 0:
        p = skia.Path(); n = int(220 * eio(k)); r = np.random.default_rng(3)
        for i in range(n): u = i / 220; x = 700 + 560 * u; y = 350 + 46 * math.sin(u * 46) * (1 - .55 * u) * (.5 + .5 * math.sin(u * 9 + 1)); p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
        c.drawPath(p, stroke(INK, .85, 5)); st = eio(prog(t, w['say'] - .30, .16)); strike(c, 690, 1280, 352, st, 20, INK, 8)
    q = t - (w['say'] - .12)
    if q > 0: z2 = 1 + .5 * math.exp(-q * 18); c.save(); c.translate(1470, 300); c.scale(z2, z2); marker(c, -118, 118, 4, 176, eio(prog(q, 0, .16)), 15, NEON, .92); c.drawPath(text_path('?', F(nr(800), 330), 0, 112), P(INK)); c.restore()
    em(c, 'Sentence', 118, 300, 810, t, w['sent'], w_=650, anchor='l')
    r = np.random.default_rng(9)                                                          # eight years, one stroke each
    for i in range(8):
        k = eio(prog(t, w['eight'] - .03 + i * .118, .09))
        if k <= 0: continue
        if i == 4: x0, y0, x1, y1 = 852, 856, 1084, 642
        else: j = i if i < 4 else i + .7; x0 = x1 = 880 + j * 54; y0, y1 = 636 + r.uniform(-10, 8), 864 + r.uniform(-10, 10); x1 += r.uniform(-9, 9)
        xx, yy = lerp(x0, x1, k), lerp(y0, y1, k); c.drawLine(x0, y0, xx, yy, stroke(INK, 1, 19)); c.drawLine(x0 - 3, y0, xx - 3, yy, stroke(NEON, .9 * prog(t, w['eight'] + .95, .25), 8))
    em(c, 'years', 128, 1496, 810, t, w['years'], w_=700); return out(sf)


def s3rock(t):
    m = big('cor'); sf = S(); c = sf.getCanvas(); x0, y0 = m.m.xy(9.1, 42.2); cx, cy, z = key(t, [(18.5, x0 - 20, y0 - 60, 2.7), (19.35, x0 + 5, y0 - 30, 2.35), (20.25, x0 + 130, y0 + 10, 1.04), (21.9, x0 + 150, y0 + 12, 1.0)]); m.view(c, cx, cy, z, key(t, [(18.5, -3.), (20.3, 0)])[0]); m.enter(c)
    if 'corp' not in _K: _K['corp'] = m.m.path(CORSICA)
    p = _K['corp']; im, iw, ih, _ = engraving('rock.jpg', gamma=.92, clahe=2.6, hatch=.5); b = p.getBounds(); sh = skia.Path(p); sh.offset(12, 18); c.drawPath(sh, P((30, 18, 6), .55, MaskFilter=blur(16))); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); hh = b.height() * 1.06; ww = hh * iw / ih; c.drawImageRect(im, skia.Rect(b.centerX() - ww / 2 - 60, b.top() - 20, b.centerX() + ww / 2 - 60, b.top() - 20 + hh), LIN, skia.Paint()); c.restore()
    c.drawPath(p, stroke(INK, 1, 7)); g = eio(prog(t, w['corsica'] - .05, .3)); c.drawPath(p, P((240, 180, 50), .6 * g, Style=skia.Paint.kStroke_Style, StrokeWidth=26, MaskFilter=blur(13))) if g else None; c.drawPath(p, stroke(NEON, g, 6)); c.restore()
    x, y = m.scr(9.05, 41.92); k = spring(t - (w['corsica'] - .34), 12, .7)
    if k > 0: kk = min(1.06, max(.05, k)); yy = y + (1 - k) * -300; disc(c, x - 4, yy + 8, 118 * kk) if kk > .3 else None; put_cut(c, seneca(), x, yy, 284 * kk, 0)
    f = F(nr(760), 150); drop_note(c, 'Corsica', 1370, 400, -3, f, t, w['corsica'] - .18, pad=54, h=214, seed=32); em(c, 'alone, in the middle of the sea', 58, 1370, 590, t, w['corsica'] + .42, w_='fell', it=True, rgb=INK)
    return out(sf)


# ------------------------------------------------------------------ 4 · the question
def duo(path_key, v, gold=1.):
    """Luminance -> lit gold on black, with alpha."""
    if path_key not in _K:
        g = np.clip(v, 0, 1)[..., None]; col = np.where(g < .55, np.array((16, 10, 4)) + (np.array((176, 116, 34)) - np.array((16, 10, 4))) * (g / .55), np.array((176, 116, 34)) + (np.array((255, 240, 196)) - np.array((176, 116, 34))) * ((g - .55) / .45)); _K[path_key] = col
    return _K[path_key]


def s4(t):
    sf = S(); c = sf.getCanvas(); c.drawImage(void_h(), 0, 0); lum = seneca()[4]; h, wd = lum.shape; crop = lum[int(h * .02):int(h * .66), int(wd * .08):int(wd * .9)]
    if 'eye' not in _K: col = duo('eyec', crop ** 1.1); yy, xx = np.mgrid[0:crop.shape[0], 0:crop.shape[1]]; v = np.clip(1.22 - 2.62 * np.sqrt((xx / crop.shape[1] - .52) ** 2 + (yy / crop.shape[0] - .48) ** 2), 0, 1); _K['eye'] = to_img(np.dstack([col, v * 255])).withDefaultMipmaps()
    a = key(t, [(21.4, 0.), (21.95, .95), (22.75, .9), (23.3, .16), (24.7, .12), (24.9, 0.)])[0]; z = 1 + .05 * (t - 21.4)
    if a > .01: hh = 1240 * z; ww = hh * crop.shape[1] / crop.shape[0]; put(c, _K['eye'], CX - ww / 2, CY - hh * .46, ww, hh, a)
    dim = 1 - .80 * eio(prog(t, w['nothing'] - .05, .2)); gone = 1 - eio(prog(t, 26.02, .4)); f = F(nr(620), 150); s = 'What does a man do'; ws = s.split(' '); sp = f.measureText(' ') * 1.02; wl = [f.measureText(q) for q in ws]; x = CX - (sum(wl) + sp * 4) / 2
    for q, l, t0 in zip(ws, wl, (w['what'], w['does'], 23.48, w['man2'], w['do'])):
        k = eo(prog(t, t0 - .06, .2))
        if k > 0: c.drawString(q, x, 400 + (1 - k) * 30, f, P(LIGHT, k * dim * gone))
        x += l + sp
    if t > w['nothing'] - .08:
        q = t - w['nothing']; light(c, CX, 640, 1000, .5 * math.exp(-max(0, q) * 4) + .06); col = ei(prog(t, 26.1, .5)); f2 = F(nr(790), 360); p = text_path('nothing', f2, CX, 760); k = eo(prog(t, w['nothing'] - .05, .13)); sc = (1.22 - .22 * k) * (1 + .025 * max(0, q)) * (1 - .985 * col); c.save(); c.translate(CX, lerp(650, 560, col)); c.scale(sc, sc); c.translate(-CX, -650); neon(c, p, k, math.exp(-max(0, q) * 4) * .8 + col, .8 + .9 * math.exp(-max(0, q) * 5) + .05 * math.sin(t * 9)); c.restore()
        if col > .4: spark(c, CX, 560, prog(t, 26.35, .25), t)
    em(c, 'left to take?', 92, CX, 900, t, w['left'], rgb=LIGHT, w_=500, out_=25.98); dust(c, t, 60, 3, .8 * gone); return out(sf)


def spark(c, x, y, a, t, r=34):
    if a <= 0: return
    light(c, x, y, 260 * a, .55 * a); sparkle(c, x, y, (r + 5 * math.sin(t * 13)) * a, a, .15 * math.sin(t * 2)); c.drawCircle(x, y, 8 * a, P((255, 255, 246), a))


# ------------------------------------------------------------------ 5 · the pen, the letter, his mother
def reed(c, x, y, s=1., an=-38, k=1., gold=True):
    """A reed pen, nib at (x, y). k draws its outline with light."""
    c.save(); c.translate(x, y); c.rotate(an); c.scale(s, s); p = skia.Path(); p.moveTo(0, 0); p.lineTo(46, -13); p.lineTo(74, -19); p.lineTo(760, -23); p.lineTo(768, 0); p.lineTo(760, 23); p.lineTo(74, 19); p.lineTo(46, 13); p.close()
    if gold:
        m = skia.PathMeasure(p, False); d = skia.Path(); m.getSegment(0, m.getLength() * k, d, True)
        for s_, a in ((26, .35), (9, .6)): c.drawPath(d, P((255, 190, 80), a, Style=skia.Paint.kStroke_Style, StrokeWidth=12, MaskFilter=blur(s_), BlendMode=skia.BlendMode.kPlus))
        c.drawPath(d, stroke((255, 236, 180), 1, 4)); q = prog(k, .6, .4)
        if q: [c.drawLine(x0, -21 * q, x0, 21 * q, stroke((255, 220, 140), .8 * q, 2.6)) for x0 in (74, 250, 262, 470, 482)]; c.drawLine(4, 0, 70, 0, stroke((255, 236, 180), q, 2.4))
    else:
        sh = skia.Path(p); sh.offset(16, 26); c.drawPath(sh, P((40, 26, 10), .42, MaskFilter=blur(12))); g = skia.GradientShader.MakeLinear([skia.Point(0, -23), skia.Point(0, 23)], [C((250, 226, 160)).toColor(), C((222, 172, 72)).toColor(), C((150, 98, 28)).toColor()], [0, .45, 1]); c.drawPath(p, skia.Paint(Shader=g, AntiAlias=True)); c.drawPath(p, stroke(INK, 1, 4)); n = skia.Path(); n.moveTo(0, 0); n.lineTo(46, -13); n.lineTo(46, 13); n.close(); c.drawPath(n, P(INK)); [c.drawLine(x0, -21, x0, 21, stroke(INK, .8, 3)) for x0 in (74, 250, 262, 470, 482)]
    c.restore()


def s5dark(t):
    sf = S(); c = sf.getCanvas(); c.drawImage(void_h(), 0, 0); k = eio(prog(t, 26.82, .85)); x, y = key(t, [(26.75, CX, 560), (27.7, 700, 720)]); 
    if k > 0: reed(c, x, y, 1.12, -36 + 5 * (1 - k), k)
    spark(c, x, y, 1, t, 40); dust(c, t, 60, 3, .8); return out(sf)


LINES = [(98, 1110, 452), (98, 1096, 516), (98, 1105, 580), (98, 1130, 640)]


def s5letter(t):
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(paper_h(1)), 0, 0); im, iw, ih, _ = engraving('letter_c90inf.jpg', gamma=.8, lo=2, hi=72); cx, cy, z = key(t, [(28.1, 640, 560, 1.30), (30.2, 700, 640, 1.22), (32.6, 760, 720, 1.12)]); c.save(); c.translate(CX - 260, CY); c.rotate(-3.2); c.scale(z, z); c.translate(-cx, -cy)
    c.drawRect(skia.Rect(6, 14, iw + 14, ih + 22), P((40, 26, 10), .5, MaskFilter=blur(26))); c.drawImage(im, 0, 0, LIN); c.drawRect(skia.Rect(0, 0, iw, ih), P((236, 214, 168), 1, BlendMode=skia.BlendMode.kMultiply)); ys = [497 + i * 62.5 for i in range(8)]; tot = 4; u = prog(t, 28.55, 3.75) * tot; n = int(min(u, tot - 1e-6)); nib = (112, ys[0])
    for i in range(n + 1): kk = clamp(u - i) ** .92; marker(c, 108, 1180, ys[i] - 14, 46, kk, 20 + i, NEON, .85); nib = (lerp(108, 1180, kk), ys[i] - 4)
    lift = math.sin(math.pi * clamp((u - n) * 9)) if n else 0; reed(c, nib[0] + 4, nib[1] - 10 * lift + 3 * math.sin(t * 31), .86, -40 + 2.5 * math.sin(t * 6), 1, False); c.restore()
    f = F(nr(700), 78); drop_note(c, 'one person', 1500, 380, 2.5, f, t, w['person'] - .42, pad=40, h=126, seed=41); drop_note(c, 'hurting more', 1480, 560, -2, f, t, w['hurting'] - .16, pad=40, h=126, seed=42); drop_note(c, 'than he is', 1530, 734, 1.6, F(nr(700), 64), t, 31.46, pad=34, h=106, seed=43); a = eo(prog(t, 28.9, .4)); 
    if a > 0: s = 'Seneca, Dialogues · Milan, C 90 inf.'; fc = F(fell(True), 40); wd = fc.measureText(s); c.drawRect(skia.Rect(W - wd - 110, H - 104, W - 50, H - 44), P((250, 245, 232), .92 * a)); left(c, s, fc, W - wd - 80, H - 62, INK, .85 * a)
    return out(sf)


def s5mother(t):
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(paper_h(5)), 0, 0); q = t - w['mother']; z = 1 + .03 * max(0, t - 32.4); c.translate(CX, CY); c.scale(z, z); c.translate(-CX, -CY); light(c, CX, 520, 900, .34 * eo(prog(t, 32.5, .6)), (255, 214, 130)); fs = F(nr(600, 12), 40); line(c, 'AD HELVIAM MATREM', fs, CX, 300, INK, .75 * eo(prog(t, 32.62, .3)), 12); f = F(fell(True), 330); p = text_path('his mother', f, CX, 620); b = p.getBounds(); a = eo(prog(t, 32.62, .22)); c.drawPath(p, P(INK, a)); h = prog(t, w['mother'] - .05, .62)
    if h > 0: xe = lerp(b.left() - 60, b.right() + 60, eio(h)); c.save(); c.clipRect(skia.Rect(0, 0, xe, H)); molten(c, p, .35 * h); c.restore(); light(c, xe, 540, 240, .45 * math.sin(math.pi * h))
    k = eo(prog(t, 33.0, .35)); c.drawLine(CX - 210 * k, 740, CX + 210 * k, 740, stroke(INK, .6, 3)); sparkle(c, CX, 740, 30 * k, k, 0, (206, 146, 28), False) if k else None; return out(sf)


# ------------------------------------------------------------------ 6 · two things go with him
def s6(t):
    m = big('west'); sf = S(); c = sf.getCanvas(); Ro, Co = m.m.xy(12.3, 41.77), m.m.xy(9.56, 42.1); cx, cy, z = key(t, [(33.8, 2230, 880, 2.1), (34.9, 2180, 890, 1.9), (36.1, 1880, 880, 1.55), (37.35, 1790, 1010, .62), (40, 1790, 1010, .60)]); m.view(c, cx, cy, z, key(t, [(33.8, 1.5), (37.4, 0)])[0]); m.enter(c); iz = 1 / z; s = iz ** .55
    r0 = along([Ro, (Ro[0] - 120, Ro[1] + 70), (Co[0] + 230, Co[1] + 90), Co]); k = eio(prog(t, 34.2, 1.95)); c.drawPath(m.m.path(CORSICA), P(NEON, .85 * eio(prog(t, 35.9, .3)), BlendMode=skia.BlendMode.kMultiply)); route(c, r0, k, 1, 5 * s); c.drawCircle(*m.m.xy(12.48, 41.9), 13 * s, P(INK)); c.drawCircle(*m.m.xy(12.48, 41.9), 6 * s, P(CREAM))
    ends = [((5.35, 43.2), (7.4, 42.6)), ((2.2, 41.3), (5.4, 41.4)), ((-.2, 39.4), (4.6, 40.1)), ((9.1, 39.2), (8.0, 40.6)), ((10.3, 37.3), (8.2, 39.0)), ((13.3, 38.2), (11.0, 39.8)), ((18.4, 35.4), (12.6, 37.2)), ((8.9, 44.35), (8.6, 43.4)), ((3.1, 36.9), (5.9, 38.6)), ((-2.4, 36.7), (3.0, 38.4)), ((23.0, 36.6), (15.0, 36.2))]
    def twin(x, y, r, a, ph):                                                         # gold stars that read on paper: ink edge, gold body, hot heart
        for j in (0, 1):
            an = ph + j * math.pi; xx, yy = x + math.cos(an) * r * 1.9, y - 70 * s * min(1, r / 24) + math.sin(an) * r * .8; ro = .2 * math.sin(ph); c.drawCircle(xx, yy, r * 1.7, P((236, 170, 40), .75 * a, MaskFilter=blur(r * .6)))
            for q_, col in ((1.75, INK), (1.5, (232, 172, 36)), (.8, (255, 246, 212))): sparkle(c, xx, yy, r * q_, a, ro, col, False)
            c.drawCircle(xx, yy, r * .34, P((255, 252, 236), a))
    for i, (e, v) in enumerate(ends):
        t0 = w['wher'] + .10 + i * .055; kk = eio(prog(t, t0, .95))
        if kk > 0: q = along([Co, m.m.xy(*v), m.m.xy(*e)]); dashes(c, q, kk, INK, 5 * s, 19 * s, .9); x, y = at(q, kk); twin(x, y, 13 * s, 1, t * 4 + i)
    bx, by = at(r0, k); boat(c, bx, by - 8 * s, .95 * s, t, False); ig = eo(prog(t, w['two'] - .08, .25))
    if ig > 0: twin(bx, by - 128 * s, (24 + 26 * math.exp(-max(0, t - w['two']) * 5)) * s * ig, ig, t * 3)
    c.restore(); o = 37.45
    f1 = F(nr(780), 200); a = eo(prog(t, w['two'] - .06, .18)) * (1 - prog(t, o, .2))
    if a > 0: marker(c, 108, 130 + f1.measureText('two things') + 40, 950 - 56, 124, eio(prog(t, w['two'] + .05, .3)), 14, NEON, .9 * a); left(c, 'two things', f1, 130, 950, INK, a)
    fn = F(nr(720), 132); fall = lambda t0: 2400 * max(0, t - t0) ** 2
    for s_, t0, ts, x, y, ro, sd in (('the house', w['nhouse'], w['house'] + .22, 640, 420, -3, 51), ('the title', w['ntitle'], w['title'] + .2, 1280, 660, 2.4, 52)):
        c.save(); c.translate(0, fall(ts + .42)); drop_note(c, s_, x, y, ro, fn, t, t0 - .1, ts, pad=56, h=208, seed=sd); c.restore()
    return out(sf)


# ------------------------------------------------------------------ 7 · no emperor
def statue():
    if 'st' not in _K:
        from PIL import Image
        im = np.asarray(Image.open(A2 / 'augustus.webp').convert('RGBA')).astype(np.float32); hh = int(im.shape[0] * .66); im = im[:hh]; g = im[..., :3] @ np.array((.3, .59, .11), np.float32); al = im[..., 3] / 255; g8 = cv2.createCLAHE(3., (6, 6)).apply(np.clip(g, 0, 255).astype(np.uint8)).astype(np.float32); lo, hi = np.percentile(g8[al > .5], (2, 99.3)); v = np.clip((g8 - lo) / (hi - lo), 0, 1) ** 1.12
        h, wd = v.shape; yy, xx = np.mgrid[0:h, 0:wd].astype(np.float32); s = cv2.GaussianBlur(v, (0, 0), 8); ln = .5 + .5 * np.sin((yy * .92 + xx * .38) * 2 * math.pi / 8 + s * 22); ink = np.clip((np.clip(1.1 - v * 1.25, 0, 1) - ln) * 4 + .5, 0, 1); v = np.clip(v * .62 + (1 - ink) * .38 * (.3 + .7 * v), 0, 1); fade_ = np.clip((h - yy) / (h * .16), 0, 1); col = duo('stc', v) * (.25 + .75 * fade_[..., None]); _K['st'] = (to_img(np.dstack([col, al * 255])).withDefaultMipmaps(), wd, h, al)
    return _K['st']


SX, SY, SH = 830, 60, 1060


def shards_st():
    if 'ss' not in _K:
        im, iw, ih, al = statue(); r = np.random.default_rng(12); sc = SH / ih; g = 82; nx, ny = int(iw * sc / g) + 3, int(SH / g) + 3; Q = np.zeros((ny, nx, 2)); o = []
        for j in range(ny):
            for i in range(nx): Q[j, i] = ((i - 1 + .5 * (j % 2)) * g + r.uniform(-30, 30), (j - 1) * g + r.uniform(-30, 30))
        for j in range(ny - 1):
            for i in range(nx - 1):
                for tri in ((Q[j, i], Q[j, i + 1], Q[j + 1, i]), (Q[j, i + 1], Q[j + 1, i + 1], Q[j + 1, i])):
                    m = np.mean(tri, 0); px, py = int(m[0] / sc), int(m[1] / sc)
                    if not (0 <= px < iw and 0 <= py < ih) or al[max(0, py - 14):py + 14, max(0, px - 14):px + 14].max() < .5: continue
                    d = m - np.array((iw * sc * .55, SH * .42)); d = d / (np.linalg.norm(d) + 1e-6) + r.normal(0, .35, 2); o.append(dict(tri=np.array(tri) - m, m=m, d=d, v=r.uniform(260, 1500), w=r.uniform(-500, 500), z=r.uniform(-.3, 1.6), f=r.uniform(3, 11)))
        _K['ss'] = o
    return _K['ss']


def s7(t):
    sf = S(); c = sf.getCanvas(); c.drawImage(void_h(1250, 480), 0, 0); im, iw, ih, al = statue(); sc = SH / ih; q = t - w['exile']; k = eo(prog(t, w['noe'] - .10, .32)); ap = clamp(prog(t, w['noe'] - .12, .16)); y = SY + (1 - k) * 260; z = 1.05 + .022 * max(0, t - w['noe'])
    light(c, 1320, 420, 900, (.20 * ap + .5 * math.exp(-max(0, t - w['noe']) * 5) * ap) if q < 0 else .9 * math.exp(-q * 6), (255, 190, 80))
    if ap > 0 and q < 0:
        jit = 5 * prog(t, 42.2, 1.) ** 2; c.save(); c.translate(1320 + jit * math.sin(t * 97), 540 + jit * math.sin(t * 83)); c.scale(z, z); c.translate(-1320, -540); c.drawImageRect(im, skia.Rect(SX, y, SX + iw * sc, y + SH), LIN, skia.Paint(Alphaf=ap)); cr = prog(t, w['has'], 1.2)                          # cracks of light on "ever managed to"
        if cr > 0:
            r = np.random.default_rng(4); c.saveLayer(); c.clipRect(skia.Rect(SX + 2, y + 2, SX + iw * sc - 2, y + SH - 2))
            for i in range(16):
                x0, y0 = SX + iw * sc * r.uniform(.44, .72), y + SH * r.uniform(.10, .8); an = r.uniform(0, 6.28); p = skia.Path(); p.moveTo(x0, y0); n = int(9 * clamp(cr * 1.5 - i * .035))
                for _ in range(9): an += r.normal(0, .55); x0 += 34 * math.cos(an); y0 += 34 * math.sin(an); (p.lineTo(x0, y0) if _ < n else None)
                c.drawPath(p, P((255, 190, 70), .7 * cr, Style=skia.Paint.kStroke_Style, StrokeWidth=12, MaskFilter=blur(9), BlendMode=skia.BlendMode.kPlus)); c.drawPath(p, stroke((255, 246, 210), cr, 3.4))
            c.drawImageRect(im, skia.Rect(SX, y, SX + iw * sc, y + SH), LIN, skia.Paint(BlendMode=skia.BlendMode.kDstIn)); c.restore()
        c.restore()
    if q >= 0 and q < 2.6:
        e = 1 - math.exp(-2.6 * q); fa = 1 - prog(q, 1.2, 1.2)
        for s in sorted(shards_st(), key=lambda u: u['z']):
            x, yy = SX + s['m'][0] + s['d'][0] * s['v'] * e, SY + s['m'][1] + s['d'][1] * s['v'] * e * .8 + 420 * q * q; a = fa * clamp(1.4 - .3 * s['z'])
            if a <= 0 or not (-200 < x < W + 200 and -200 < yy < H + 200): continue
            c.save(); c.translate(x, yy); c.rotate(s['w'] * e); fl = math.cos(s['f'] * e); fl = fl if abs(fl) > .16 else .16; ss = 1 + s['z'] * e * .7; c.scale(ss * fl, ss); p = skia.Path(); p.addPoly([skia.Point(float(u), float(v)) for u, v in s['tri']], True); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImageRect(im, skia.Rect(-s['m'][0], -s['m'][1], -s['m'][0] + iw * sc, -s['m'][1] + SH), LIN, skia.Paint(Alphaf=a)); c.drawRect(skia.Rect(-90, -90, 90, 90), P((255, 200, 90), .35 * math.exp(-q * 3) * a, BlendMode=skia.BlendMode.kPlus)); c.restore(); c.drawPath(p, stroke((255, 232, 160), .9 * a, 2.2)); c.restore()
        r = np.random.default_rng(5)
        for _ in range(420):
            an, v, l, s, u = r.uniform(0, 6.28), r.gamma(2.2, 620), r.uniform(.5, 1.9), r.uniform(1.2, 4.4), r.random(); x0, y0 = 1330 + r.uniform(-240, 240), 440 + r.uniform(-320, 320)
            if q > l: continue
            g = lambda tt: (x0 + math.cos(an) * v * (1 - math.exp(-3 * tt)) / 3, y0 + math.sin(an) * v * .9 * (1 - math.exp(-3 * tt)) / 3 + 260 * tt * tt); a = (1 - q / l) ** .8; x1, y1 = g(q); x2, y2 = g(max(0, q - .035)); sparkle(c, x1, y1, 12 + 22 * s / 4, a, q * 2 + u * 9) if u > .95 else c.drawLine(x2, y2, x1, y1, stroke(mix((255, 250, 220), (240, 170, 50), q / l), a, s))
    # the two things: they were there before him and they are there after
    u = eio(prog(t, w['exile'] + .25, 1.0))
    for j in (0, 1):
        ig = eo(prog(t, w['two2'] - .06 + j * .16, .25)); x, yy = lerp((250, 560)[j], (CX - 120, CX + 120)[j], u), lerp(250, 390, u); br = 1 + .9 * math.exp(-max(0, t - w['two2'] - j * .16) * 5) + (1.1 * math.exp(-q * 3) if q > 0 else 0) + .06 * math.sin(t * 5 + j * 2)
        if ig > 0: light(c, x, yy, 330 * br * ig, .5 * ig); sparkle(c, x, yy, 66 * br * ig, ig, .06 * math.sin(t * 1.7 + j)); c.drawCircle(x, yy, 11 * ig, P((255, 255, 246), ig))
    o = w['exile'] - .02; a = 1 - prog(t, o, .08)
    if a > 0: em(c, 'No', 360, 130, 640, t, w['noe'], w_=790, gold=True, anchor='l', d=.12, out_=o); em(c, 'emperor', 190, 140, 840, t, w['emp'], rgb=LIGHT, w_=640, anchor='l', out_=o)
    if t > 44.2: em(c, 'Which two?', 190, CX, 700, t, 44.45, rgb=LIGHT, w_='fell', it=True, d=.45); line(c, 'SENECA, TO HELVIA 8', F(nr(600, 12), 32), CX, 820, (226, 186, 92), eo(prog(t, 45.0, .4)), 8)
    dust(c, t, 70, 3, .9); return out(sf)


# ------------------------------------------------------------------ the edit
def mixf(a, b, k): return cv2.addWeighted(a, 1 - k, b, k, 0)


def base(t):
    """(frame, paper world?)"""
    if t < 8.02: return s1(t), 1
    if t < 8.34: return sheet_drop(s1(t), s2(t), prog(t, 8.02, .32)), 1
    if t < w['home'] - .02: return s2(t), 1
    if t < 12.98: return s2home(t), 1
    if t < 13.52: return tear_open(s2home(t), s3(t), prog(t, 12.98, .54)), 1
    if t < 18.52: return s3(t), 1
    if t < 18.92: return dive(s3(t), s3rock(t), prog(t, 18.52, .4), 1060, 750), 1
    if t < 21.22: return s3rock(t), 1
    if t < 21.80: k = prog(t, 21.22, .58); return ink_mix(vign(s3rock(t)), s4(t), k, 700, 560), 0
    if t < 26.72: return s4(t), 0
    if t < 27.98: return s5dark(t), 0
    if t < 28.50: return bloom(s5dark(t), vign(s5letter(t)), prog(t, 27.98, .52), 700, 720), 0
    if t < 32.36: return s5letter(t), 1
    if t < 32.72: return mixf(s5letter(t), s5mother(t), eio(prog(t, 32.36, .36))), 1
    if t < 33.92: return s5mother(t), 1
    if t < 34.30: return dive(s5mother(t), s6(t), prog(t, 33.92, .38), CX, 740, 4.), 1
    if t < 39.56: return s6(t), 1
    if t < 39.94: return ink_mix(vign(s6(t)), s7(t), prog(t, 39.56, .38), 700, 420, 35), 0
    return s7(t), 0


CUES = [(.53, 'paper_land', .9), (1.30, 'whoosh', .5), *[(1.62 + 1.2 * (i / 15) ** .8, 'tick2', .30 + .01 * i, 1 - .012 * i) for i in range(16)], (2.98, 'marker', .8), (3.90, 'paper_land', .8, .9), *[(4.28 + i * .24, 'tap', .34, .85 + .06 * (i % 2)) for i in range(5)], (5.10, 'paper_land', .7), (5.85, 'route', .5), (6.22, 'ink', .5),
        (w['no'], 'punch', .9), (w['no'], 'hit_big', .65), (w['no'] + .12, 'ink', .7), (8.16, 'whoosh_low', .8), (8.33, 'paper_land', 1.), *[(8.66 + i * .05, 'coin', .34 - .02 * (i % 3), .8 + .09 * ((i * 5) % 7)) for i in range(8)], (w['money'] + .44, 'ink', .95), (9.32, 'whoosh', .65), (w['power'], 'tap', .95, .7), (w['power'] + .42, 'ink', .95), (11.35, 'whoosh_low', .6),
        (w['home'], 'hit_big', 1.1), (w['home'], 'boom', .9), (13.10, 'tear', 1.15), (13.80, 'ink', .35), (14.5, 'ink', .22, 1.2), (14.9, 'ink', .20, 1.3), (15.25, 'ink', .6), (15.39, 'paper_land', .85), (16.52, 'ink', .35), *[(17.66 + i * .118, 'tap', .50 + .02 * i, 1. + .03 * i) for i in range(8)], (18.78, 'dive', .85), (20.16, 'paper_land', 1.), (20.16, 'hit_soft', .9), (21.45, 'whoosh_low', .75, .7), (21.7, 'sub', .55),
        (w['nothing'], 'boom', .85), (w['nothing'], 'bell', .6), (26.50, 'suck', .42), (26.45, 'shimmer', .14), (27.55, 'route', .26), (28.25, 'whoosh', .5), (28.3, 'shimmer', .35), *[(28.7 + i * .94, 'ink', .30, .8 + .05 * i) for i in range(4)], (29.66, 'paper_land', .7), (30.78, 'paper_land', .7, .95), (31.66, 'paper_land', .6, 1.05), (w['mother'], 'shimmer', .6), (w['mother'] + .05, 'bell', .35, 1.2), (34.14, 'dive', .6),
        (w['two'], 'glass', .35), (w['two'] + .16, 'glass2', .3), (35.95, 'tap', .4), (36.55, 'route', .55), (w['nhouse'] + .08, 'paper_land', .9), (w['house'] + .30, 'ink', .95), (38.6, 'whoosh', .4), (w['ntitle'] + .08, 'paper_land', .9, .95), (w['title'] + .28, 'ink', .95), (39.7, 'whoosh_low', .75, .75), (w['two2'], 'glass', .45), (w['two2'] + .16, 'glass2', .4),
        (w['noe'], 'hit_big', 1.), (w['noe'], 'boom', .75), (42.12, 'crack', .25, 1.3), (42.42, 'crack', .3, 1.2), (42.68, 'crack', .36, 1.15), (42.88, 'crack', .42, 1.1), (43.25, 'riser', .6), (w['exile'], 'hit_big', 1.2), (w['exile'], 'boom', 1.1), (w['exile'] + .02, 'glass', .9), (w['exile'] + .06, 'glass2', .85), (w['exile'] + .2, 'shimmer', .7), (w['exile'] + .12, 'glass', .6, 1.3), (44.5, 'bell', .35)]
HITS = [(w['no'], 13), (w['home'], 24), (w['say'] - .12, 5), (w['corsica'] - .0, 8), (w['nothing'], 12), (w['noe'], 16), (w['exile'], 34), (w['money'] + .06, 5), (w['power'] + .06, 6)]


def frame(t):
    a, paper_ = base(t); a = np.ascontiguousarray(a)
    if paper_: a = vign(a)
    return grain(shake(a, t, HITS), t)


if __name__ == '__main__': render(sys.modules['__main__'], int(sys.argv[1]), int(sys.argv[2]), 'exile')
