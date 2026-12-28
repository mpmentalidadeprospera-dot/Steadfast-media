"""'Where Did Your Year Go? Seneca Had Three Answers.' · f11 (Steadfast Letters), 16:9, narrated by Jett (28/12/2026).
The symbol: a Roman storage jar with three cracks. It leaks a gold thread from each one (forced, filched, slipped), drains to the dregs in the dark, and at the end a signet seal plugs ONE crack.
New in this film: objects amphora, abacus, ledger (kit.py) and transitions pour_drain, abacus_slide, ledger_rule, coin_flip, seal_stamp.
python3 sheet.py f11_audit folha.png 1,3,5 4 .25   ·   python3 tools/audit.py f11_audit   ·   VSCO=... tools/finish.sh f11_audit <dir>"""
import json, math, sys
from film import *
X = Film('f11_audit', {1: .40, 2: 29.89, 3: 58.37, 4: 99.27, 5: 139.22, 6: 178.87, 7: 233.89, 8: 276.15, 9: 328.31}, 365.2); w, em = X.w, X.em
N = lambda q, s: F(nr(q), s)
FL = lambda s, it=True: F(fell(it), s)
EDIT = []; STILL = []; WHITE = (244, 240, 230); LIGHT2 = (250, 244, 228)


def seq(k, word, n, occ=1):
    """Times of n words said one after another, starting with the occ-th `word` of block k."""
    ws = X._w[k]; i = [j for j, q in enumerate(ws) if q[0] == word][occ - 1]; return [X.T0[k] + q[1] for q in ws[i:i + n]]


def hl(c, s, size, x, y, t, t0, wt=790, anchor='l', seed=5, dh=.12, **k):
    """A word on paper with the highlighter swiping under it on the beat."""
    f = N(wt, size); wd = f.measureText(s); x0 = x if anchor == 'l' else x - wd / 2; kk = eio(prog(t, t0 + dh, .32))
    if kk > 0: marker(c, x0 - 14, x0 + wd + 14, y - size * .36, size * .92, kk, seed)
    em(c, s, size, x, y, t, t0 - .05, w_=wt, anchor=anchor, **k)


def pic(c, name, x, y, hh, rot=0., a=1., hatch=.3, gamma=.95, contrast=1., border=25):
    """A museum cut-out lying on the paper."""
    K = sticker(name, gamma, hatch, contrast, border)
    if a <= 0: return
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    put_cut(c, K, x, y, hh, rot)
    if a < 1: c.restore()


def scribble(c, x0, y, ln, k, seed=1, rgb=INK, wd=4.6, amp=6.):
    """A line of handwriting that writes itself from the left (k 0..1)."""
    if k <= 0: return
    r = np.random.default_rng(seed); n = 46; x = x0; yy = y
    for i in range(int(n * k)):
        nx = x0 + ln * (i + 1) / n; ny = y + amp * math.sin(i * 1.9 + seed) * r.uniform(.4, 1) - (4 if i % 5 == 0 else 0); c.drawLine(x, yy, nx, ny, stroke(rgb, .86, wd * r.uniform(.8, 1.1))); x, yy = nx, ny


def crack_xy(i, x, y, hh, n=3):
    s = hh / 1000.; lx, ly = crack_pts(i)[n]; return x + s * lx, y + s * ly


def sub_button(c, t, t1, y=880, dark=True):
    """The Subscribe pill: it drops in, a cursor taps it, it turns gold."""
    k = spring(t - t1 + .08, 13, .62)
    if k <= 0: return
    f = N(700, 78); ww = f.measureText('Subscribe') + 130; on = eio(prog(t, t1 + .62, .12)); c.save(); c.translate(CX, y); z = k * (1 - .07 * math.sin(math.pi * prog(t, t1 + .52, .24))); c.scale(z, z); r = skia.RRect.MakeRectXY(skia.Rect(-ww / 2, -74, ww / 2, 74), 74, 74)
    c.drawRRect(r, P((222, 142, 30), .5 * on, MaskFilter=blur(34), BlendMode=skia.BlendMode.kPlus)); c.drawRRect(r, P(mix((28, 20, 12), (240, 196, 86), on))); c.drawRRect(r, stroke((246, 206, 110), 1, 5)); line(c, 'Subscribe', f, 0, 26, mix(LIGHT, INK, on)); c.restore()
    cu = prog(t, t1 + .1, .45)
    if cu > 0:
        x, yy = lerp(1500, CX + 170, eo(cu)), lerp(y + 220, y + 45, eo(cu)); p = skia.Path(); [p.moveTo(x, yy) if i == 0 else p.lineTo(x + a, yy + b) for i, (a, b) in enumerate(((0, 0), (0, 62), (15, 48), (26, 74), (37, 69), (26, 44), (46, 44)))]; p.close(); c.drawPath(p, P((250, 244, 228))); c.drawPath(p, stroke(INK, 1, 4))


# =============================================================== 1 · it leaked, in three
def s1a(t):
    """Frame 0 is thumbnail A: the jar with three gold threads, WHERE DID IT GO? At 0.2 s the jar jolts, the threads open wider and the highlighter swipes GO?"""
    sf, c = sheet_bg(2); hit = .2; q = t - hit; kick = math.exp(-q * 7) if q > 0 else 0; op = eo(clamp(q / .5)) if q > 0 else 0
    amphora(c, 1560, 520, 760 * (1 + .04 * kick), 1, -2.5 + 3 * kick * math.sin(q * 40), False, (1, 1, 1), (.78 + .22 * op,) * 3, t, 1010, .22 + .2 * op)
    em(c, 'WHERE DID IT', 128, 120, 380, t, -1, w_=800, anchor='l'); f = N(800, 330); wd = f.measureText('GO?'); kk = eio(prog(t, hit, .5))
    if kk > 0: marker(c, 116, 150 + wd + 30, 810 - 120, 290, kk, 6, (244, 186, 36), .95)
    em(c, 'GO?', 330, 130, 810, t, -1, w_=800, anchor='l')
    if q > 0: c.drawRect(skia.Rect(0, 0, W, H), P((255, 214, 120), .32 * math.exp(-q * 8), BlendMode=skia.BlendMode.kPlus))
    return out(sf)


def s1b(t):
    sf, c = sheet_bg(3); tl, t3 = w(1, 'leaked', 1), w(1, 'three'); jx, jy, jh = 1560, 540, 780
    amphora(c, jx, jy, jh, 1, 1.5, False, (1, 1, 1), (.62, .5, .35), t, 1010, min(.3, .1 + .05 * (t - 4.)))
    stamp(c, 'LEAKED.', N(800, 190), 120 + N(800, 190).measureText('LEAKED.') / 2, 540, t, tl - .06, INK, 1., -3, 0.); em(c, 'Seneca says:', 84, 134, 730, t, w(1, 'seneca') - .1, w_='fell', it=True, anchor='l', out_=w(1, 'leaked', 2) + .5)
    em(c, 'in three.', 130, 134, 880, t, w(1, 'leaked', 2) - .05, w_=800, anchor='l'); f = N(800, 54)
    for i in range(3):
        tt = t3 + .02 + .26 * i; k = spring(t - tt, 13, .62)
        if k > 0: px, py = crack_xy(i, jx, jy, jh, 2); ox = (-130, 130, -130)[i]; c.save(); c.translate(px + ox, py); c.scale(k, k); c.drawCircle(0, 0, 44, P(GOLD2)); c.drawCircle(0, 0, 44, stroke(INK, 1, 5)); line(c, str(i + 1), f, 0, 19, INK); c.restore(); c.drawLine(px, py, px + ox * (.7 if ox > 0 else .7), py, stroke(INK, .7 * clamp(k), 3))
    return out(sf)


def s1c(t):
    sf, c = sheet_bg(4); tf, ta = w(1, 'first'), w(1, 'about', 1); u = eo(prog(t, tf - .5, .6)); c.save(); c.translate(560, 560 + (1 - u) * 110); sheet(c, 0, 0, 640, 820, -2 + (1 - u) * 6, u, (252, 248, 238)); line(c, 'LETTER', N(760, 60), 0, -300, INK, u, 14); line(c, '1', N(800, 440), 0, 150, INK, u); c.restore(); c.restore()
    em(c, 'not about', 66, 1000, 260, t, ta - .05, w_='fell', it=True, anchor='l')
    for tt, s_, yy, sz in ((w(1, 'death'), 'death', 450, 140), (w(1, 'virtue'), 'virtue', 640, 140), (w(1, 'gods'), 'the gods', 830, 140)):
        em(c, s_, sz, 1000, yy, t, tt - .05, w_='fell', it=True, anchor='l'); strike(c, 980, 1020 + F(fell(True), sz).measureText(s_), yy - sz * .30, eio(prog(t, tt + .30, .26)), 13, INK, int(yy))
    return out(sf)


def s1d(t):
    sf, c = sheet_bg(5); tl, tt = w(1, 'ledger'), w(1, 'lucilius'); u = spring(t - tl + .15, 10, .78); ly = lerp(1300, 720, clamp(u)) if u > 0 else 1300
    ledger(c, 1330, ly, 1100, 520, (0, 0, 0), hk=(0, 0, 0), a=1., rows=8)
    hl(c, 'LEDGER', 200, 130, 330, t, tl - .02, 800, 'l', 5); em(c, 'your time', 76, 134, 470, t, w(1, 'your') - .1, w_='fell', it=True, anchor='l')
    e = eio(prog(t, tt - .9, .85)); ex, ey = lerp(2100, 1560, e), lerp(100, 300, e) + 40 * math.sin(math.pi * e)
    if e > 0: envelope(c, ex, ey, 460, -10 + 7 * e, 1., None, N(700, 34), True, 0., 'LUCILIUS', 1.)
    em(c, 'to his friend', 66, 134, 560, t, w(1, 'friend') - .1, w_='fell', it=True, anchor='l'); return out(sf)


def s1e(t):
    sf, c = sheet_bg(6); tf, tfi, ts = w(1, 'forced'), w(1, 'filched'), w(1, 'slips'); K = [eo(prog(t, q, .5)) for q in (tf, tfi, ts)]
    amphora(c, CX, 520, 840, 1, 0, False, tuple(K), (K[0] * 1., K[1] * .5, K[2] * .3), t, 1010, clamp((t - tf) / 5.))
    em(c, 'forced', 130, 300, 430, t, tf - .05, w_='fell', it=True, anchor='c'); em(c, 'filched', 130, 1620, 520, t, tfi - .05, w_='fell', it=True, anchor='c'); em(c, 'slips', 130, 300, 830, t, ts - .05, w_='fell', it=True, anchor='c')
    em(c, 'from you', 60, 300, 505, t, w(1, 'from', 1) - .05, w_='fell', it=True); em(c, 'away', 60, 1620, 595, t, w(1, 'away') - .05, w_='fell', it=True); em(c, 'from your hands', 60, 300, 905, t, w(1, 'from', 2) - .05, w_='fell', it=True); return out(sf)


def s1f(t):
    sf, c = dark_bg(CX, 600, .9); tc, tcl = w(1, 'count'), w(1, 'closing'); k = [eio(prog(t, w(1, 'seneca') - .2 + .22 * i, .5)) for i in range(3)]
    ledger(c, CX, 500, 1400, 540, (k[0], k[1], k[2]), hk=tuple(eo(prog(t, tc - .05 + .08 * i, .3)) for i in range(3)), a=1., rows=8, dark=True)
    em(c, 'the year is closing', 74, CX, 150, t, tcl - .5, rgb=LIGHT, w_='fell', it=True, out_=w(1, 'so') + .1); em(c, 'COUNT IT.', 200, CX, 1000, t, tc - .06, rgb=LIGHT, w_=800, d=.12); dust(c, t, 50, 3, .8); return out(sf)


EDIT += [(0, s1a, 1, None, 0, {}), (3.9, s1b, 1, coin_flip, .55, {}), (8.3, s1c, 1, pour_drain, .8, {}), (13.5, s1d, 1, None, 0, {}), (17.9, s1e, 1, cross, .4, {}), (24.3, s1f, 0, ink_mix, .55, dict(cx=CX, cy=560))]


# =============================================================== 2 · the plan: three columns, a pen, twenty minutes
def s2a(t):
    sf, c = sheet_bg(2); tc = w(2, 'columns'); k = eio(prog(t, tc - .15, .9)); tt = (w(2, 'one'), w(2, 'each'), w(2, 'lose'))
    ledger(c, CX, 600, 1560, 780, (k, k, k), hk=tuple(eo(prog(t, q + .05, .3)) for q in tt), a=1., rows=9, f=N(800, 66))
    em(c, "here's the plan:", 76, 134, 130, t, w(2, 'plan') - .5, w_='fell', it=True, anchor='l'); hl(c, 'THREE', 100, 1400, 150, t, w(2, 'three') - .02, 800, 'l', 4); return out(sf)


def s2b(t):
    sf, c = sheet_bg(3); tp, ts, tw_ = w(2, 'pen'), w(2, 'sheet'), w(2, 'twenty'); em(c, 'nothing complicated.', 78, CX, 170, t, w(2, 'nothing') - .1, w_='fell', it=True)
    u = eo(prog(t, tp - .3, .45)); pic(c, 'inkwell', 430, 640 + (1 - u) * 160, 330, -4, u)
    if u > 0: c.save(); c.translate(560, 560); c.rotate(-32); c.drawLine(-210, 0, 210, 0, stroke(INK, u, 17)); c.drawLine(-210, 0, 210, 0, stroke((176, 132, 60), u, 9)); c.drawLine(-210, -2, 210, -2, stroke((255, 232, 170), .6 * u, 3)); c.restore()
    em(c, 'a pen', 90, 430, 930, t, tp - .05, w_='fell', it=True)
    u2 = eo(prog(t, ts - .3, .5)); sheet(c, 1010, 600 + (1 - u2) * 120, 520, 700, -2 + (1 - u2) * 7, u2); c.restore(); em(c, 'a sheet', 90, 1010, 1010, t, ts - .05, w_='fell', it=True)
    hl(c, '20', 330, 1460, 700, t, tw_ - .02, 800, 'l', 6); em(c, 'honest', 90, 1470, 400, t, w(2, 'honest') - .05, w_='fell', it=True, anchor='l'); em(c, 'minutes', 90, 1560, 840, t, w(2, 'minutes') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s2c(t):
    sf, c = sheet_bg(4); tl, ty = w(2, 'ledger'), w(2, 'year'); u = spring(t - tl + .2, 10, .8); y = lerp(1400, 650, clamp(u)) if u > 0 else 1400
    geo, ys, hy = ledger(c, 1000, y, 1400, 640, (1, 1, 1), ('TAKEN', 'FILCHED', 'SLIPPED'), (1, 1, 1), 1., 9)
    em(c, 'a ledger', 120, 134, 190, t, tl - .05, w_=800, anchor='l'); em(c, 'of your own year.', 70, 560, 190, t, w(2, 'your', 2) - .1, w_='fell', it=True, anchor='l')
    for i, (gx, gw) in enumerate(geo):
        for j in range(4): scribble(c, gx - gw * .4, ys[j + 1] - 10, gw * (.5 + .08 * ((i + j) % 3)), eio(prog(t, ty + .1 + (i * 4 + j) * .06, .3)), i * 10 + j, INK, 3.6, 3.)
    return out(sf)


def s2d(t):
    sf, c = sheet_bg(5); te, tb = w(2, 'entry'), w(2, 'blank'); geo, ys, hy = ledger(c, 1130, 590, 1400, 600, (1, 1, 1), ('TAKEN', 'FILCHED', 'SLIPPED'), (1, 1, 1), 1., 8)
    for i, (gx, gw) in enumerate(geo):
        for j in range(8):
            if (i, j) == (2, 4): continue
            scribble(c, gx - gw * .4, ys[j] - 10, gw * (.45 + .1 * ((i + j) % 3)), 1., i * 10 + j, INK, 3.4, 3.)
    gx, gw = geo[2]; y0 = ys[3]; y1 = ys[4]; marker(c, gx - gw * .46, gx + gw * .46, (y0 + y1) / 2, y1 - y0 - 4, eio(prog(t, te - .1, .5)), 8, (244, 186, 36), .85)
    em(c, 'one entry', 82, 130, 190, t, te - .1, w_='fell', it=True, anchor='l'); u = eo(prog(t, w(2, 'seneca') - .4, .5)); pic(c, 'head', 1760, 960, 250, 3, u)
    em(c, 'blank.', 170, 134, 1010, t, tb - .08, w_='fell', it=True, anchor='l', d=.3); tr = 3 * math.sin(t * 30) * clamp(prog(t, w(2, 'could'), .4)) if t > w(2, 'could') else 0
    c.save(); c.translate(gx + tr, y1 - 8); c.rotate(-40); c.drawLine(0, -70, 0, 0, stroke(INK, 1, 9)); c.drawLine(0, -70, 0, 0, stroke((176, 132, 60), 1, 4)); c.restore(); return out(sf)


def s2e(t):
    sf, c = sheet_bg(6); tg, tn, tsu = w(2, 'goals'), w(2, 'next'), w(2, 'subscribe'); u = eo(prog(t, tg - .5, .5)); c.save(); c.translate(CX, 470 + (1 - u) * 90); sheet(c, 0, 0, 700, 640, -1.5, u, (252, 248, 238)); line(c, 'GOALS', N(800, 110), 0, -170, INK, u, 8)
    for i in range(3): scribble(c, -250, -40 + i * 100, 480, eio(prog(t, tg + .25 + i * .22, .5)), i + 3, INK, 4., 4.); line(c, f'{i + 1}.', N(700, 56), -290, -24 + i * 100, INK, u * eio(prog(t, tg + .25 + i * .22, .2)))
    c.restore(); c.restore(); em(c, 'for next year', 70, CX, 880, t, tn - .1, w_='fell', it=True, out_=tsu + .15); sub_button(c, t, tsu, 880); return out(sf)


def s2f(t):
    sf, c = sheet_bg(7); tc, tf, tt, tp = w(2, 'count'), w(2, 'first'), w(2, 'then'), w(2, 'plan')
    hl(c, 'COUNT', 250, 130, 430, t, tc - .02, 800, 'l', 3); em(c, 'first.', 130, 134, 600, t, tf - .05, w_='fell', it=True, anchor='l')
    em(c, 'THEN we', 130, 134, 850, t, tt - .05, w_=800, anchor='l'); em(c, 'plan.', 130, 134 + N(800, 130).measureText('THEN we ') + 8, 850, t, tp - .05, w_='fell', it=True, anchor='l'); x0 = 134 + N(800, 130).measureText('THEN we ') + 8; strike(c, x0 - 6, x0 + 270, 800, eio(prog(t, tp + .45, .3)) * .55, 9, INK, 2)
    abacus(c, 1440, 520, 780, (clamp((t - tc) / .9) * 5, clamp((t - tc - .5) / .9) * 3, 0, 0), 1., False, -2); return out(sf)


EDIT += [(29.5, s2a, 1, ledger_rule, .9, {}), (34.9, s2b, 1, pan, .5, dict(dx=-1)), (40.5, s2c, 1, sheet_drop, .55, {}), (45.1, s2d, 1, cross, .4, {}), (50.1, s2e, 1, flip, .45, {}), (54.0, s2f, 1, None, 0, {})]


# =============================================================== 3 · column one: forced from you
def clock(c, x, y, r, hh=9, mm=0, a=1., rgb=INK):
    c.drawCircle(x, y, r, P((250, 244, 228), a)); c.drawCircle(x, y, r, stroke(rgb, a, 9)); c.drawCircle(x, y, r * .93, stroke(rgb, .5 * a, 2.5))
    for i in range(12): z = i * math.pi / 6; r0 = r * (.80 if i % 3 else .74); c.drawLine(x + r0 * math.sin(z), y - r0 * math.cos(z), x + r * .88 * math.sin(z), y - r * .88 * math.cos(z), stroke(rgb, a, 6 if i % 3 == 0 else 3))
    for ang, ln, wd in (((hh % 12 + mm / 60) * 30, .5, 11), (mm * 6, .76, 7)): z = math.radians(ang); c.drawLine(x, y, x + r * ln * math.sin(z), y - r * ln * math.cos(z), stroke(rgb, a, wd))
    c.drawCircle(x, y, 11, P(GOLD2, a)); c.drawCircle(x, y, 11, stroke(rgb, a, 3))


def s3a(t):
    sf, c = sheet_bg(2); st = seq(3, 'set', 7); u = eo(prog(t, w(3, 'seneca') - .3, .6)); pic(c, 'head', 1640, 700 + (1 - u) * 80, 520, 2, u)
    quote(c, ['Set yourself free', 'for your own sake;'], 880, 440, 124, t, st, INK, gold=('free',)); cite(c, 'SENECA, LETTER 1.1', t, w(3, 'sake') - .1, 880, 860)
    em(c, 'to his friend', 62, 134, 170, t, w(3, 'friend') - .3, w_='fell', it=True, anchor='l'); return out(sf)


def s3b(t):
    sf, c = sheet_bg(3); jx, jy, jh = 1420, 570, 780; k = eo(prog(t, w(3, 'goes') - .1, .7)); tg, ts = w(3, 'gather'), w(3, 'save')
    amphora(c, jx, jy, jh, 1, 0, False, (k, k, k), (.8 * k,) * 3, t, 1010, .25 * k, 1, 1)
    for i in range(5):
        t0 = tg + .12 * i + (.3 if i > 2 else 0); u = prog(t, t0, .55)
        if 0 < u < 1: x = lerp(300 + 150 * i, jx - 40 + 20 * (i % 3), eio(u)); y = lerp(150 + 40 * (i % 2), jy - jh * .47, u * u); coin(c, 'coin_a' if i % 2 else 'coin_b', x, y, 110, 30 * u + 40 * i, math.cos(u * 6 + i), clamp(1 - prog(u, .85, .15)))
    em(c, 'gather', 150, 134, 520, t, tg - .05, w_=800, anchor='l'); em(c, 'and save', 100, 134, 650, t, ts - .1, w_='fell', it=True, anchor='l'); em(c, 'your time', 100, 134, 790, t, w(3, 'time') - .1, w_='fell', it=True, anchor='l')
    em(c, 'where it goes', 84, 134, 960, t, w(3, 'where') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s3c(t):
    sf, c = sheet_bg(4); tc, tf = w(3, 'column'), w(3, 'forced'); k = eio(prog(t, tc - .1, .7))
    geo, ys, hy = ledger(c, 1430, 620, 960, 740, (k, 0, 0), ('TAKEN', 'FILCHED', 'SLIPPED'), (eo(prog(t, tc + .3, .3)), 0, 0), 1., 8, N(800, 44))
    em(c, 'column one', 76, 134, 190, t, tc - .05, w_='fell', it=True, anchor='l'); hl(c, 'FORCED', 130, 134, 380, t, tf - .02, 800, 'l', 7)
    for i, (s_, wd) in enumerate((('JOB', 'job'), ('SUNDAYS', 'sundays'), ('FAVOR', 'favor'))):
        t0 = w(3, wd); yy = 590 + i * 140; em(c, s_, 96, 134, yy, t, t0 - .05, w_=800, anchor='l'); gx, gw = geo[0]
        scribble(c, gx - gw * .42, ys[i + 1] - 10, gw * (.7 - .1 * i), eio(prog(t, t0 + .1, .5)), i + 5, INK, 4., 4.)
    em(c, 'could not refuse', 56, 134, 990, t, w(3, 'could') - .05, w_='fell', it=True, anchor='l'); strike(c, 134, 134 + 160, 970, eio(prog(t, w(3, 'refuse') + .35, .25)) * 0, 8, INK, 3); return out(sf)


def s3d(t):
    sf, c = sheet_bg(5); te, ty, tn = w(3, 'emergency'), w(3, 'yours'), w(3, 'nine'); u = spring(t - te + .1, 11, .62)
    if u > 0:
        c.save(); c.translate(560, 120); c.rotate(-2 + 3 * (1 - clamp(u))); c.translate(-560, -120); tagcard(c, 560, 480, 760, 460, -4 + (1 - clamp(u)) * 9, 1., (560, -40)); line(c, 'EMERGENCY', N(800, 92), 0, 40, INK); c.restore(); c.restore()
    stamp(c, 'NOT YOURS', N(800, 110), 560, 850, t, ty - .35, INK, 1., -5, 0.)
    tt = eo(prog(t, tn - .6, .6)); clock(c, 1430, 520 + (1 - tt) * 70, 300, 9, 0, tt); em(c, '9 PM', 120, 1430, 960, t, tn - .05, w_=800); em(c, 'in your lap', 62, 560, 960, t, w(3, 'lap') - .05, w_='fell', it=True); return out(sf)


def s3e(t):
    sf, c = sheet_bg(6); th, tt = w(3, 'hand'), w(3, 'taken'); em(c, 'you did not hand those hours over', 70, CX, 170, t, w(3, "didn't") - .1, w_='fell', it=True)
    geo, ys, hy = ledger(c, 640, 540, 900, 520, (1, 0, 0), ('TAKEN', 'FILCHED', 'SLIPPED'), (1, 0, 0), 1., 7, N(800, 44)); gx, gw = geo[0]
    for i in range(3):
        u = eio(prog(t, th + .15 * i + .15, .7)); x = lerp(gx, 1500, u); y = lerp(ys[i + 1] - 12, 420 + 120 * i, u); rot = -6 + 5 * i; c.save(); c.translate(x, y); c.rotate(rot * u); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-110, -38, 110, 38), 10, 10), P((250, 244, 228), 1)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-110, -38, 110, 38), 10, 10), stroke(INK, 1, 4)); line(c, f'{i + 1} HOUR' + ('S' if i else ''), N(700, 40), 0, 14, INK); c.restore()
    u = eio(prog(t, th - .35, .6)); hand_live(c, lerp(2200, 1700, u) + 160 * eio(prog(t, th + .3, .9)), 560, 520, -90 + 8 * u, 1., False); stamp(c, 'TAKEN.', N(800, 190), 1000, 990, t, tt - .06, INK, 1., -4, 0.); return out(sf)


def s3f(t):
    sf, c = sheet_bg(7); ts, tsh, th = w(3, 'seneca'), w(3, 'shameful'), w(3, 'hold'); em(c, 'Seneca will not call this column', 66, CX, 230, t, ts - .1, w_='fell', it=True)
    em(c, 'shameful', 250, CX, 620, t, tsh - .05, w_='fell', it=True, d=.3); wd = F(fell(True), 250).measureText('shameful'); strike(c, CX - wd / 2 - 20, CX + wd / 2 + 20, 540, eio(prog(t, tsh + .55, .35)), 15, INK, 5)
    em(c, 'hold that thought', 80, CX, 880, t, th - .05, w_='fell', it=True); return out(sf)


def s3g(t):
    sf, c = sheet_bg(2); tn, tb, tth = w(3, 'name'), w(3, 'biggest'), w(3, 'thief'); em(c, 'now name the', 80, 134, 250, t, tn - .15, w_='fell', it=True, anchor='l')
    em(c, 'BIGGEST', 210, 134, 460, t, tb - .05, w_=800, anchor='l'); stamp(c, 'THIEF', N(800, 270), 640, 760, t, tth - .06, INK, 1., -3, 0.); em(c, 'of your year', 80, 1160, 760, t, w(3, 'of') - .05, w_='fell', it=True, anchor='l')
    tl = w(3, 'line'); em(c, 'one line', 70, 134, 940, t, w(3, 'one', 3) - .05, w_='fell', it=True, anchor='l'); c.drawLine(420, 950, 1500, 950, stroke(INK, .35, 3)); scribble(c, 430, 940, 1000, eio(prog(t, tl - .25, 1.0)), 4, INK, 4.6, 5.); return out(sf)


def s3h(t):
    sf, c = sheet_bg(3); tw_, tn = w(3, 'who', 2), w(3, 'no'); em(c, 'a man who cannot say', 80, CX, 200, t, w(3, 'man') - .1, w_='fell', it=True)
    hl(c, 'WHO?', 330, CX, 640, t, tw_ - .02, 800, 'c', 3); em(c, 'took it', 80, CX, 780, t, w(3, 'took') - .05, w_='fell', it=True)
    u = eo(prog(t, tn - .1, .3)); em(c, 'cannot say NO', 90, CX, 960, t, w(3, "can't", 2) - .1, w_='fell', it=True)
    for i, tt in enumerate((w(3, 'next') - .1, )): v = prog(t, tt, 1.2); coin(c, 'coin_b', lerp(CX + 420, 2100, eio(v)), 960 + 10 * math.sin(v * 9), 120, 400 * v, math.cos(v * 14), 1.) if v > 0 else None
    return out(sf)


EDIT += [(57.9, s3a, 1, cross, .5, {}), (63.9, s3b, 1, pour_drain, .7, {}), (68.9, s3c, 1, ledger_rule, .8, {}), (77.0, s3d, 1, flip, .45, {}), (81.9, s3e, 1, coin_flip, .5, {}), (85.5, s3f, 1, cross, .4, {}), (89.9, s3g, 1, cross, .4, {}), (94.0, s3h, 1, pan, .45, dict(dx=1))]

# ==== TAIL ====
X.start(sorted(EDIT, key=lambda r: r[0]), still=tuple(STILL)); ED = X.ED
q = X.cues(); A = q.add; T = X.T0
CUES, HITS = q.done()
frame, DUR, OFF, T0 = X.frame, X.DUR, 0., X.T0
if 'mixer' in sys.modules: more_sounds(sys.modules['mixer'])
if __name__ == '__main__': X.main(globals())
