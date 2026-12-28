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
    hl(c, 'LEDGER', 200, 130, 330, t, tl - .02, 800, 'l', 5); em(c, 'your time', 76, 134, 470, t, w(1, 'your', 2) - .1, w_='fell', it=True, anchor='l')
    e = eio(prog(t, tt - .9, .85)); ex, ey = lerp(2100, 1560, e), lerp(100, 300, e) + 40 * math.sin(math.pi * e)
    if e > 0: envelope(c, ex, ey, 460, -10 + 7 * e, 1., None, N(700, 34), True, 0., 'LUCILIUS', 1.)
    em(c, 'to his friend', 66, 134, 560, t, w(1, 'friend') - .1, w_='fell', it=True, anchor='l'); return out(sf)


def s1e(t):
    sf, c = sheet_bg(6); tf, tfi, ts = w(1, 'forced'), w(1, 'filched'), w(1, 'slips'); K = [eo(prog(t, q, .5)) for q in (tf, tfi, ts)]
    amphora(c, CX, 520, 840, 1, 0, False, tuple(K), (K[0] * 1., K[1] * .5, K[2] * .3), t, 1010, clamp((t - tf) / 5.))
    em(c, 'forced', 130, 300, 430, t, tf - .05, w_='fell', it=True, anchor='c'); em(c, 'filched', 130, 1620, 520, t, tfi - .05, w_='fell', it=True, anchor='c'); em(c, 'slips', 130, 300, 830, t, ts - .05, w_='fell', it=True, anchor='c')
    em(c, 'from you', 60, 300, 505, t, w(1, 'from', 1) - .05, w_='fell', it=True); em(c, 'away', 60, 1620, 595, t, w(1, 'away') - .05, w_='fell', it=True); em(c, 'from your hands', 60, 300, 905, t, w(1, 'from', 2) - .05, w_='fell', it=True); return out(sf)


def s1f(t):
    sf, c = dark_bg(CX, 600, .9); tc, tcl = w(1, 'count'), w(1, 'closing'); k = [eio(prog(t, w(1, 'seneca', 2) - .2 + .22 * i, .5)) for i in range(3)]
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
    em(c, 'by the end of this letter,', 96, CX, 470, t, w(2, 'by') - .02, w_='fell', it=True, out_=tl - .2); em(c, "you'll have", 96, CX, 620, t, w(2, "you'll") - .05, w_='fell', it=True, out_=tl - .2)
    em(c, 'a ledger', 120, 134, 190, t, tl - .05, w_=800, anchor='l'); em(c, 'of your own year.', 70, 700, 190, t, w(2, 'your') - .1, w_='fell', it=True, anchor='l')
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
    sf, c = sheet_bg(7); tc, tf, tt, tp = w(2, 'count'), w(2, 'first'), w(2, 'then'), w(2, 'plan', 2)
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
    sf, c = sheet_bg(7); ts, tsh, th = w(3, 'seneca', 2), w(3, 'shameful'), w(3, 'hold'); em(c, 'Seneca will not call this column', 66, CX, 230, t, ts - .1, w_='fell', it=True)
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

# =============================================================== 4 · column two: filched away
def coins_pile(c, x, y, n, d=150, seed=3, miss=-1):
    """A heap of denarii on the paper, n of them; `miss` leaves a pale ring where one was."""
    r = np.random.default_rng(seed)
    for i in range(n):
        px = x + (i % 4 - 1.5) * d * .5 + r.uniform(-14, 14) + (i // 4) * d * .25; py = y - (i // 4) * d * .30 + r.uniform(-8, 8)
        if i == miss: c.drawOval(skia.Rect(px - d / 2, py - d * .22, px + d / 2, py + d * .22), stroke(INK, .25, 3)); continue
        coin(c, 'coin_a' if i % 2 else 'coin_b', px, py, d, r.uniform(-30, 30), math.cos(r.uniform(0, 1) * 6) * .25 + .75, 1.)


def s4a(t):
    sf, c = sheet_bg(2); tc, tq, tf, ta = w(4, 'column'), w(4, 'quiet'), w(4, 'filched'), w(4, 'away'); em(c, 'column two', 76, 134, 190, t, tc - .05, w_='fell', it=True, anchor='l')
    em(c, 'the', 80, 134, 380, t, w(4, 'the') - .05, w_='fell', it=True, anchor='l'); hl(c, 'QUIET', 150, 134 + 130, 380, t, tq - .02, 800, 'l', 4); em(c, 'one', 80, 134 + 130 + 560, 380, t, w(4, 'one') - .05, w_='fell', it=True, anchor='l')
    em(c, 'filched', 200, 134, 700, t, tf - .05, w_='fell', it=True, anchor='l'); em(c, 'away', 110, 134 + 540, 800, t, ta - .05, w_='fell', it=True, anchor='l')
    k = eio(prog(t, ta - .05, .8)); coins_pile(c, 1180, 800, 7, 150, 3, 6 if k > .3 else -1); hx = lerp(2300, 1400, eio(prog(t, tf - .4, .8))) + 800 * k
    hand_live(c, hx, 620 + 100 * k, 560, 95, 1., True)
    if 0 < k < 1: coin(c, 'coin_b', lerp(1400, 2200, k), lerp(740, 600, k) - 90 * math.sin(math.pi * k), 150, 25 * k, math.cos(k * 8), 1.)
    return out(sf)


def s4b(t):
    sf, c = sheet_bg(3); em(c, "a pickpocket's word", 84, CX, 190, t, w(4, "pickpocket's") - .1, w_='fell', it=True); tsm, tq, tb, tf = w(4, 'small'), w(4, 'quick'), w(4, 'barely'), w(4, 'felt')
    em(c, 'SMALL', 250, 134, 520, t, tsm - .04, w_=800, anchor='l'); em(c, 'quick', 150, 1280, 520, t, tq - .04, w_='fell', it=True, anchor='l')
    em(c, 'barely', 90, 134, 760, t, tb - .04, w_='fell', it=True, anchor='l'); em(c, 'felt.', 60, 134 + 260, 760, t, tf - .04, w_='fell', it=True, anchor='l')
    for i in range(3): k = prog(t, tsm + .35 * i, 1.2); coin(c, 'coin_a' if i % 2 else 'coin_b', lerp(1500, 1900, eio(k)) - 40 * i, 880 - 160 * i - 60 * math.sin(k * 3), 110 - 14 * i, 300 * k, math.cos(k * 13 + i), clamp(1.4 - k) * (k > 0)) if k > 0 else None
    return out(sf)


def feed_card(c, y, i, k=1.):
    c.drawRoundRect(skia.Rect(14, y, 386, y + 250), 22, 22, P((228, 220, 200), k)); c.drawRoundRect(skia.Rect(14, y, 386, y + 250), 22, 22, stroke(INK, .5 * k, 2.5)); c.drawCircle(60, y + 44, 24, P((120, 100, 70), k))
    for j, ww in enumerate((220, 300, 250)): c.drawRoundRect(skia.Rect(96 if j == 0 else 34, y + (36 if j == 0 else 92 + 30 * j), 96 + ww if j == 0 else 34 + ww, y + (52 if j == 0 else 106 + 30 * j)), 7, 7, P((110, 96, 76), k * .8))


def s4c(t):
    sf, c = sheet_bg(4); tp, tm, tfd = w(4, 'phone'), w(4, 'minute'), w(4, 'feed'); u = eo(prog(t, tp - .4, .6))
    phone(c, 1560, 560 + (1 - u) * 160, 780, 4, u)
    for i in range(7): feed_card(c, 30 + i * 270 - ((t - tp) * 330) % 270 - 0, i)
    c.restore(); em(c, 'the phone', 96, 134, 330, t, tp - .05, w_='fell', it=True, anchor='l'); em(c, 'you picked up', 70, 134, 440, t, w(4, 'picked') - .05, w_='fell', it=True, anchor='l')
    hl(c, 'ONE MINUTE', 120, 134, 640, t, w(4, 'one', 2) - .02, 800, 'l', 5); em(c, 'the', 80, 134, 860, t, w(4, 'the', 3) - .05, w_='fell', it=True, anchor='l'); em(c, 'FEED', 190, 134 + 120, 860, t, tfd - .04, w_=800, anchor='l'); return out(sf)


def s4d(t):
    sf, c = sheet_bg(5); ta, ts, tn, tt = w(4, 'argument'), w(4, 'shower'), w(4, 'someone'), w(4, 'there'); k = eo(prog(t, ta - .1, .6))
    thought(c, 700, 420, 820, 360, 'ARGUMENT', N(800, 96), k, (900, 760), INK, False, 3); em(c, 'in the shower', 80, 134, 930, t, ts - .1, w_='fell', it=True, anchor='l')
    u = eo(prog(t, tn - .2, .5)); chair(c, 1420, 900, 1.0, u, False, True); em(c, 'not even there', 76, 1560, 980, t, tt - .35, w_='fell', it=True, anchor='c')
    if u > 0:
        p = skia.Path(); p.addCircle(1560, 400, 90); p.moveTo(1470, 780); p.cubicTo(1450, 600, 1480, 520, 1560, 500); p.cubicTo(1640, 520, 1680, 600, 1650, 780); c.drawPath(p, skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color4f=skia.Color4f(.1, .08, .05, .5 * u), PathEffect=skia.DashPathEffect.Make([16, 14], 0)))
    return out(sf)


def s4e(t):
    sf, c = sheet_bg(6); ts, tsc, tb, tth = w(4, 'seneca'), w(4, 'screen'), w(4, 'but'), w(4, 'thief'); u = eo(prog(t, ts - .3, .6)); pic(c, 'head', 420, 560 + (1 - u) * 90, 480, -2, u)
    em(c, 'Seneca never saw', 80, 1160, 260, t, ts - .1, w_='fell', it=True); u2 = eo(prog(t, tsc - .5, .5)); phone(c, 1250, 650 + (1 - u2) * 120, 520, -5, u2)
    for i in range(3): feed_card(c, 20 + i * 270, i, 1)
    c.restore(); c.drawLine(1010, 880, 1500, 400, stroke(INK, eio(prog(t, tsc + .05, .22)), 14)); em(c, 'a screen', 90, 1250, 990, t, tsc - .05, w_='fell', it=True)
    em(c, 'but he knew', 80, 134, 170, t, tb - .05, w_='fell', it=True, anchor='l'); hl(c, 'THIS THIEF', 140, 134, 1040, t, tth - .02, 800, 'l', 6); return out(sf)


def s4f(t):
    sf, c = sheet_bg(7); tn1, tf_, tn2, ta, tl = w(4, 'nobody'), w(4, 'forced'), w(4, 'nobody', 2), w(4, 'asked'), w(4, 'loss')
    em(c, 'nobody', 100, 134, 300, t, tn1 - .05, w_='fell', it=True, anchor='l'); em(c, 'FORCED', 200, 134 + 400, 300, t, tf_ - .05, w_=800, anchor='l'); strike(c, 134 + 380, 134 + 400 + F(nr(800), 200).measureText('FORCED') + 20, 235, eio(prog(t, tf_ + .45, .25)), 15, INK, 3)
    em(c, 'nobody even', 100, 134, 620, t, tn2 - .05, w_='fell', it=True, anchor='l'); em(c, 'ASKED', 200, 134 + 640, 620, t, ta - .05, w_=800, anchor='l'); strike(c, 134 + 620, 134 + 640 + F(nr(800), 200).measureText('ASKED') + 20, 555, eio(prog(t, ta + .4, .25)), 15, INK, 5)
    em(c, 'it never feels like a', 76, 134, 900, t, w(4, 'never', 2) - .1, w_='fell', it=True, anchor='l'); em(c, 'LOSS', 150, 134 + 760, 900, t, tl - .04, w_=800, anchor='l'); return out(sf)


def s4g(t):
    sf, c = sheet_bg(2); tb, tr, tn, tl = w(4, 'break'), w(4, 'rest'), w(4, 'nothing'), w(4, 'all'); em(c, "while it's happening", 76, CX, 190, t, w(4, "it's") - .1, w_='fell', it=True, out_=w(4, 'feels', 2) + .1)
    em(c, 'it feels like', 80, 134, 420, t, w(4, 'feels', 2) - .1, w_='fell', it=True, anchor='l', out_=tl + .6); em(c, 'a break', 200, 134, 640, t, tb - .05, w_='fell', it=True, anchor='l', out_=tr + .3)
    em(c, 'rest', 210, 134 + 360, 800, t, tr - .05, w_='fell', it=True, anchor='l', out_=tn + .3); em(c, 'nothing at all', 150, 134 + 120, 980, t, tn - .05, w_='fell', it=True, anchor='l', out_=tl + 1.4); return out(sf)


def s4h(t):
    sf, c = sheet_bg(3); tl, th, tg = w(4, 'looked'), w(4, 'hour'), w(4, 'gone'); em(c, 'you just looked down', 84, CX, 190, t, tl - .1, w_='fell', it=True); k = eio(prog(t, th - .1, 1.0))
    coins_pile(c, CX - 120, 600, 8, 190, 5, 7 if k > .4 else -1)
    if 0 < k < 1: coin(c, 'coin_b', lerp(CX + 120, 2150, k), 520 - 220 * math.sin(math.pi * k) + 300 * k * k, 190, 600 * k, math.cos(k * 15), 1.)
    em(c, 'an hour', 120, 134, 900, t, th - .05, w_='fell', it=True, anchor='l'); em(c, 'GONE.', 200, 134 + 520, 960, t, tg - .04, w_=800, anchor='l'); return out(sf)


def s4i(t):
    sf, c = sheet_bg(4); tw_, tn, th, ts = w(4, 'write'), w(4, 'name'), w(4, 'hours'), w(4, 'stole'); geo, ys, hy = ledger(c, CX, 560, 1500, 620, (1, 1, 1), ('TAKEN', 'FILCHED', 'SLIPPED'), (1, 1, 1), 1., 7, N(800, 56)); gx, gw = geo[1]
    marker(c, gx - gw * .48, gx + gw * .48, (ys[0] + ys[2]) / 2 + 14, ys[2] - ys[0] + 6, eio(prog(t, tw_ - .1, .6)), 9, (244, 186, 36), .45)
    em(c, "write the thief's", 80, 134, 170, t, tw_ - .05, w_='fell', it=True, anchor='l'); scribble(c, gx - gw * .42, ys[1] - 10, gw * .8, eio(prog(t, tn - .1, 1.0)), 17, INK, 5., 4.)
    em(c, 'NAME', 150, 134 + 640, 190, t, tn - .04, w_=800, anchor='l'); em(c, 'and how many HOURS it stole', 84, CX, 1010, t, w(4, 'how') - .1, w_='fell', it=True)
    u = eo(prog(t, th, .4)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(gx - 150, ys[3] - 62, gx + 150, ys[3] + 6), 12, 12), stroke(INK, u, 4)); em(c, '___ h', 54, gx, ys[3] - 14, t, th, w_=700); return out(sf)


EDIT += [(98.9, s4a, 1, pour_drain, .6, {}), (104.1, s4b, 1, cross, .4, {}), (108.3, s4c, 1, abacus_slide, .7, {}), (111.7, s4d, 1, flip, .45, {}), (115.7, s4e, 1, cross, .4, {}), (119.6, s4f, 1, coin_flip, .5, {}), (124.2, s4g, 1, cross, .5, {}), (129.6, s4h, 1, pan, .45, dict(dx=-1)), (133.3, s4i, 1, ledger_rule, .8, {})]


# =============================================================== 5 · column three: slipped
def s5a(t):
    sf, c = sheet_bg(5); tc, tt3, tb = w(5, 'column'), w(5, 'three'), w(5, 'bother'); k = eo(prog(t, tt3 - .05, .8))
    amphora(c, 1450, 560, 800, 1, 0, False, (1, 1, 1), (k, k, k), t, 1010, .3 * k, 1, 1); em(c, 'column', 80, 134, 190, t, tc - .05, w_='fell', it=True, anchor='l'); em(c, 'THREE', 200, 134, 380, t, tt3 - .05, w_=800, anchor='l')
    em(c, 'and this is the one', 70, 134, 560, t, w(5, 'and') - .05, w_='fell', it=True, anchor='l'); em(c, 'that should', 70, 134, 650, t, w(5, 'that', 1) - .05, w_='fell', it=True, anchor='l'); hl(c, 'BOTHER', 190, 134, 840, t, tb - .02, 800, 'l', 8); em(c, 'you.', 80, 134 + 620, 840, t, w(5, 'you') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s5b(t):
    sf, c = sheet_bg(6); ts, th, tn1, tn2, tj, tr, tfi = w(5, 'slipped'), w(5, 'hands'), w(5, 'nobody'), w(5, 'nobody', 2), w(5, 'just'), w(5, 'ran'), w(5, 'fingers'); u = eio(prog(t, ts - .5, .6))
    hand_live(c, lerp(2200, 1470, u), 500, 600, 20, 1., False)
    for i in range(14):
        t0 = ts + .1 + .12 * i if i < 5 else tr - .05 + .09 * (i - 5); v = prog(t, t0, 1.1)
        if v > 0: coin(c, 'coin_a' if i % 2 else 'coin_b', 1420 + 60 * math.sin(i * 2.3) - 90 * v * (1 if i % 2 else -1), lerp(560, 1090, v * v), 90, 280 * v * (1 if i % 2 else -1), math.cos(v * 12 + i), clamp(1.3 - v) if v < 1 else 0)
    hl(c, 'SLIPPED', 170, 134, 330, t, ts - .02, 800, 'l', 2); em(c, 'from your hands', 70, 134, 440, t, w(5, 'from') - .05, w_='fell', it=True, anchor='l')
    em(c, 'nobody took it.', 80, 134, 640, t, tn1 - .05, w_='fell', it=True, anchor='l'); em(c, 'nobody stole it.', 80, 134, 750, t, tn2 - .05, w_='fell', it=True, anchor='l')
    em(c, 'it just ran', 88, 134, 920, t, tj - .05, w_='fell', it=True, anchor='l'); em(c, 'through your fingers.', 88, 134, 1030, t, w(5, 'through') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s5c(t):
    sf, c = sheet_bg(7); ts, td = w(5, 'seneca'), w(5, 'disgraceful'); u = eo(prog(t, ts - .3, .6)); pic(c, 'statue_sen', 1560, 560 + (1 - u) * 80, 780, 1, u)
    em(c, 'and that, Seneca says,', 76, 134, 230, t, w(5, 'that', 2) - .05, w_='fell', it=True, anchor='l'); em(c, 'is the', 76, 134, 340, t, w(5, 'is', 2) - .05, w_='fell', it=True, anchor='l')
    em(c, 'MOST', 140, 134, 540, t, w(5, 'most') - .05, w_=800, anchor='l'); hl(c, 'DISGRACEFUL', 150, 134, 720, t, td - .02, 800, 'l', 9); em(c, 'kind of loss', 90, 134, 890, t, w(5, 'kind') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s5d(t):
    sf, c = sheet_bg(2); tc = w(5, 'carelessness'); em(c, 'the one due to', 80, 134, 250, t, w(5, 'one', 2) - .1, w_='fell', it=True, anchor='l')
    amphora(c, 1500, 560, 800, 1, 0, False, (1, 1, 1), (.7 + .3 * clamp((t - tc) / 1.5),) * 3, t, 1010, .3 + .1 * clamp((t - tc) / 1.5), 1, 1)
    stamp(c, 'CARELESSNESS', N(800, 130), 640, 640, t, tc - .06, INK, 1., -3, 0.); return out(sf)


def s5e(t):
    sf, c = sheet_bg(3); tb, tl = w(5, 'breakdown'), w(5, 'largest'); em(c, 'then he gives you', 76, 134, 220, t, w(5, 'then') - .05, w_='fell', it=True, anchor='l'); hl(c, 'THE BREAKDOWN', 150, 134, 440, t, tb - .02, 800, 'l', 3)
    em(c, 'the', 80, 134, 720, t, w(5, 'the', 5) - .05, w_='fell', it=True, anchor='l'); hl(c, 'LARGEST', 200, 134 + 130, 720, t, tl - .02, 800, 'l', 5); hl(c, 'PORTION', 200, 134, 920, t, w(5, 'portion') - .02, 800, 'l', 6)
    em(c, 'of our life', 90, 134 + 1130, 920, t, w(5, 'of', 2) - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s5f(t):
    sf, c = sheet_bg(4); gx, gy, gw = 420, 760, 1200; em(c, 'passes while we are doing', 70, 134, 170, t, w(5, 'passes') - .1, w_='fell', it=True, anchor='l')
    rows = (('ILL', w(5, 'ill'), .82, 3), ('NOTHING', w(5, 'nothing'), .52, 5), ('THE WHOLE WHILE', w(5, 'whole'), 1., 7))
    for i, (s_, t0, f_, sd) in enumerate(rows):
        y = 330 + i * 230; em(c, s_, 70 if i < 2 else 56, 134, y + 40, t, t0 - .1, w_=800, anchor='l') if False else None; line(c, s_, N(800, 54), 0, 0, INK, 0) if False else None
        k = eo(prog(t, t0 - .05, .9)); c.drawRect(skia.Rect(860, y, 860 + 1000 * f_ * k, y + 130), P((228, 190, 90) if i < 2 else (210, 150, 40), .95)); c.drawRect(skia.Rect(860, y, 860 + 1000 * f_ * k, y + 130), stroke(INK, .9, 5))
        em(c, s_, 58, 134, y + 84, t, t0 - .1, w_=800, anchor='l')
    c.drawLine(860, 300, 860, 1020, stroke(INK, .8, 5)); return out(sf)


def s5g(t):
    sf, c = sheet_bg(5); tp = w(5, 'purpose'); tx, ty = 560, 600; u = eo(prog(t, tp - .5, .6)); c.save(); c.translate(tx, ty); c.scale(u, u)
    for r_, cl in ((330, (250, 244, 228)), (250, (210, 150, 40)), (170, (250, 244, 228)), (90, (210, 150, 40)), (30, (24, 19, 14))): c.drawCircle(0, 0, r_, P(cl)); c.drawCircle(0, 0, r_, stroke(INK, 1, 6))
    c.restore(); a = eio(prog(t, tp + .05, .35)); ax, ay = lerp(2000, 1050, a), lerp(300, 330, a)
    if a > 0: c.drawLine(ax, ay, ax + 560, ay - 40, stroke(INK, 1, 10)); c.drawLine(ax, ay, ax + 40, ay - 36, stroke(INK, 1, 10)); c.drawLine(ax, ay, ax + 38, ay + 38, stroke(INK, 1, 10)); c.drawCircle(1050, 330, 40, stroke(GOLD2, .0, 1))
    em(c, 'not to the purpose', 84, tx, 1010, t, w(5, 'not') - .05, w_='fell', it=True); return out(sf)


def s5h(t):
    sf, c = sheet_bg(6); wds = (('ILL', w(5, 'ill', 2), 150), ('NOTHING', w(5, 'nothing', 2), 150), ('BESIDE THE POINT', w(5, 'beside'), 150))
    for i, (s_, t0, sz) in enumerate(wds):
        y = 300 + i * 220; em(c, s_, sz, CX, y, t, t0 - .6, w_=800, d=.2); wd = F(nr(800), sz).measureText(s_); strike(c, CX - wd / 2 - 20, CX + wd / 2 + 20, y - sz * .34, eio(prog(t, t0 + .3, .3)), 14, INK, i + 3)
    return out(sf)


def s5i(t):
    sf, c = sheet_bg(7); tw_, ty = w(5, 'which', 2), w(5, 'year'); em(c, 'WHICH', 120, 134, 330, t, tw_ - .05, w_=800, anchor='l'); em(c, 'of those', 110, 134 + F(nr(800), 120).measureText('WHICH') + 36, 330, t, w(5, 'of', 3) - .05, w_='fell', it=True, anchor='l')
    em(c, 'was', 100, 134, 560, t, w(5, 'was') - .05, w_='fell', it=True, anchor='l'); hl(c, 'YOUR YEAR?', 230, 134, 800, t, ty - .02, 800, 'l', 4)
    em(c, 'be honest.', 90, 134, 1010, t, w(5, 'honest') - .05, w_='fell', it=True, anchor='l'); em(c, "nobody's reading.", 90, 134 + 460, 1010, t, w(5, "nobody's") - .05, w_='fell', it=True, anchor='l'); return out(sf)


EDIT += [(138.9, s5a, 1, ledger_rule, .8, {}), (143.3, s5b, 1, pour_drain, .6, {}), (151.0, s5c, 1, cross, .4, {}), (154.8, s5d, 1, flip, .45, {}), (157.6, s5e, 1, coin_flip, .5, {}), (162.4, s5f, 1, abacus_slide, .7, {}), (168.3, s5g, 1, pan, .45, dict(dx=1)), (170.0, s5h, 1, cross, .35, {}), (173.5, s5i, 1, cross, .5, {})]

# =============================================================== 6 · what has already passed
GOLDT = (240, 196, 86)


def s6a(t):
    sf, c = sheet_bg(2); em(c, 'now the part that', 90, CX, 400, t, w(6, 'now') - .1, w_='fell', it=True); hl(c, 'STINGS.', 330, CX, 740, t, w(6, 'stings') - .02, 800, 'c', 3); return out(sf)


def s6b(t):
    sf, c = sheet_bg(3); ts, tq = w(6, 'seneca'), w(6, 'question'); u = eo(prog(t, ts - .3, .6)); pic(c, 'head', 520, 580 + (1 - u) * 90, 640, -2, u)
    em(c, 'Seneca asks', 100, 1100, 420, t, ts - .1, w_='fell', it=True, anchor='l'); em(c, 'a question.', 100, 1100, 540, t, tq - .45, w_='fell', it=True, anchor='l'); em(c, '?', 560, 1380, 1000, t, tq - .05, w_=800, rgb=(200, 146, 28)); return out(sf)


def s6c(t):
    sf, c = sheet_bg(4); st = seq(6, 'what', 27)
    quote(c, ['What man can you show me', 'who places any value on his time,', 'who reckons the worth of each day,', 'who understands that he is dying daily?'], CX, 190, 80, t, st, INK, gold=('daily', 'day', 'time'), lead=1.25)
    cite(c, 'SENECA, LETTER 1.2', t, w(6, 'show') - .1, CX, 560, False, 32)
    tr = w(6, 'reckons'); pos = tuple(7 * eio(prog(t, tr + .12 * i, .6)) * f_ for i, f_ in enumerate((1, .6, .9, .4, .75))); abacus(c, CX, 850, 700, pos, 1., False, 0); return out(sf)


def s6d(t):
    sf, c = dark_bg(CX, 520, .9); ta, tb, tc, td = w(6, 'dying'), w(6, 'daily'), w(6, 'dying', 2), w(6, 'daily', 2)
    em(c, 'DYING', 230, CX, 470, t, ta - .06, rgb=LIGHT, w_=800, out_=tc + .4); em(c, 'DAILY.', 230, CX, 730, t, tb - .06, rgb=LIGHT, w_=800, out_=tc + .4)
    em(c, 'DYING', 230, CX, 470, t, tc - .06, rgb=GOLDT, w_=800); em(c, 'DAILY.', 230, CX, 730, t, td - .06, rgb=GOLDT, w_=800)
    k1 = eio(prog(t, tb, .5)); k2 = eio(prog(t, td, .5)); tally(c, CX - 200, 940, 3, k1, .7, LIGHT, None, 44, 2); tally(c, CX - 200, 940, 7, k2, .7, LIGHT, GOLDT, 44, 2) if k2 > 0 else None; dust(c, t, 40, 5, .7); return out(sf)


def s6e(t):
    sf, c = sheet_bg(5); tl, td_, tm = w(6, 'looking'), w(6, 'death', 1), w(6, 'mistaken'); u = eo(prog(t, tl - .4, .7)); pic(c, 'statue_sen', 460, 590 + (1 - u) * 70, 820, 0, u)
    door(c, 1450, 880, 380, 640, 0., False, eo(prog(t, tl, .6)), 0., 0.); em(c, 'DEATH', 120, 1450, 205, t, td_ - .05, w_=800)
    em(c, 'we keep looking forward', 66, 620, 130, t, w(6, 'we') - .05, w_='fell', it=True, anchor='c')
    stamp(c, 'MISTAKEN', N(800, 150), 1180, 1010, t, tm - .06, INK, 1., -4, 0.); return out(sf)


def s6f(t):
    sf, c = sheet_bg(6); tm, tp, td_ = w(6, 'major'), w(6, 'portion'), w(6, 'death', 2); c.save(); c.translate(0, 0)
    pos = tuple(8 * eio(prog(t, tm + .05 * i, 1.0)) for i in range(5)); abacus(c, CX, 720, 1200, pos, 1., False, 0, 9); c.restore()
    em(c, 'the', 70, 134, 220, t, w(6, 'the', 3) - .05, w_='fell', it=True, anchor='l'); hl(c, 'MAJOR PORTION', 130, 134 + 110, 220, t, tp - .02, 800, 'l', 4); em(c, 'of death', 80, 1500, 220, t, w(6, 'of', 2) - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s6g(t):
    sf, c = dark_bg(CX, 540, .9); ta, tp, ty, tl, th = w(6, 'already'), w(6, 'passed'), w(6, 'years'), w(6, 'lie'), w(6, "death's")
    em(c, 'ALREADY', 190, CX, 400, t, ta - .06, rgb=LIGHT, w_=800, out_=ty + .5); em(c, 'PASSED.', 190, CX, 620, t, tp - .06, rgb=LIGHT, w_=800, out_=ty + .5)
    em(c, 'whatever years lie behind us', 80, 700, 380, t, ty - .05, rgb=LIGHT, w_='fell', it=True); u = eo(prog(t, th - .5, .8)); hand_cold(c, 1480, 640 + (1 - u) * 160, 640, -8, u, False, 'hand_cold', u)
    em(c, "in death's hands", 80, 700, 560, t, th - .05, rgb=GOLDT, w_='fell', it=True); dust(c, t, 40, 9, .7); return out(sf)


def s6h(t):
    sf, c = sheet_bg(7); ty, tg, th = w(6, 'year'), w(6, 'spent'), w(6, 'hands', 2); hand_live(c, CX, 940, 560, -90, 1., False)
    for i in range(8):
        t0 = ty + .26 * i; v = prog(t, t0, 1.1)
        if v > 0: x = CX - 380 + 108 * i + 24 * math.sin(i * 3.1); y = lerp(330, 1160, v * v); c.save(); c.translate(x, y); c.rotate(14 * math.sin(i * 1.7) + 30 * v); c.drawRoundRect(skia.Rect(-62, -38, 62, 38), 9, 9, P((250, 244, 228))); c.drawRoundRect(skia.Rect(-62, -38, 62, 38), 9, 9, stroke(INK, 1, 3.4)); line(c, str(2019 + i), N(800, 36), 0, 12, INK); c.restore()
    hl(c, 'EVERY YEAR', 120, 134, 200, t, w(6, 'year') - .02, 800, 'l', 6); em(c, 'out of your hands', 80, 134, 1010, t, w(6, 'out') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s6i(t):
    sf, c = sheet_bg(2); tt, tr, tl = w(6, 'threat'), w(6, 'reason'), w(6, 'ledger'); em(c, "that's not a", 80, 134, 230, t, w(6, "that's") - .05, w_='fell', it=True, anchor='l'); em(c, 'threat.', 150, 134 + 460, 230, t, tt - .05, w_='fell', it=True, anchor='l')
    u = eo(prog(t, tl - .7, .8)); ledger(c, 1300, 850 + (1 - u) * 400, 1100, 440, (u, u, u), ('TAKEN', 'FILCHED', 'SLIPPED'), (u, u, u), 1., 7, N(800, 50))
    em(c, "it's the reason", 76, 134, 436, t, tr - .1, w_='fell', it=True, anchor='l'); hl(c, 'THE LEDGER', 110, 134, 560, t, tl - .02, 800, 'l', 4); em(c, 'matters.', 76, 134, 640, t, w(6, 'matters') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s6j(t):
    sf, c = sheet_bg(3); tn, ti, te, tt = w(6, 'nothing'), w(6, 'ours'), w(6, 'except'), w(6, 'time', 2)
    for i in range(9): c.drawLine(80, 180 + i * 110, 1840, 180 + i * 110, stroke((190, 170, 130), .45, 2.4))
    em(c, 'NOTHING', 210, 134, 330, t, tn - .05, w_=800, anchor='l'); em(c, 'is OURS', 210, 134, 580, t, w(6, 'is', 3) - .05, w_=800, anchor='l'); em(c, 'except', 130, 134, 780, t, te - .05, w_='fell', it=True, anchor='l')
    hl(c, 'TIME.', 330, 134 + 560, 900, t, tt - .02, 800, 'l', 3); em(c, 'he tells Lucilius', 62, 1250, 150, t, w(6, 'tells') - .1, w_='fell', it=True, anchor='l'); cite(c, 'SENECA, LETTER 1.3', t, tt + .3, 1500, 1040, False, 34); return out(sf)


def s6k(t):
    sf, c = sheet_bg(4); tl, tg, tc, tr = w(6, 'loan'), w(6, 'grateful'), w(6, 'cannot'), w(6, 'repay'); u = eo(prog(t, w(6, 'one') - .3, .7)); pic(c, 'wax_tablet', 1460, 620 + (1 - u) * 80, 540, -4, u)
    u2 = eo(prog(t, tl - .3, .6)); pic(c, 'ring_commodus', 1560, 540 + (1 - u2) * 120 - 20 * math.sin(t * 1.2), 280, 10, u2)
    em(c, 'the one', 80, 134, 260, t, w(6, 'one') - .05, w_='fell', it=True, anchor='l'); hl(c, 'LOAN', 240, 134, 520, t, tl - .02, 800, 'l', 5)
    em(c, 'even a grateful recipient', 76, 134, 760, t, tg - .35, w_='fell', it=True, anchor='l'); em(c, 'cannot', 80, 134, 880, t, tc - .05, w_='fell', it=True, anchor='l'); em(c, 'REPAY', 150, 134 + 330, 890, t, tr - .05, w_=800, anchor='l')
    wd = F(nr(800), 150).measureText('REPAY'); strike(c, 134 + 310, 134 + 330 + wd + 20, 835, eio(prog(t, tr + .4, .3)), 14, INK, 2); return out(sf)


def s6l(t):
    sf, c = sheet_bg(5); tp, tw_, tl, ts = w(6, 'postponing'), w(6, 'postponing', 2), w(6, 'life'), w(6, 'speeds'); em(c, 'and still we keep', 80, 134, 250, t, w(6, 'still') - .05, w_='fell', it=True, anchor='l')
    hl(c, 'POSTPONING', 190, 134, 520, t, tp - .02, 800, 'l', 2); wd = F(nr(790), 190).measureText('POSTPONING'); strike(c, 134 - 10, 134 + wd + 20, 450, eio(prog(t, tw_ + .2, .35)), 15, INK, 6)
    em(c, 'while we are postponing,', 76, 134, 760, t, w(6, 'while') - .05, w_='fell', it=True, anchor='l')
    k = prog(t, ts - .15, 1.0); x0 = 134; ff = F(fell(True), 150); txt = 'life speeds by'; a = eo(prog(t, tl - .05, .2))
    for j in range(7): off = (eio(clamp(k)) ** 2) * 2300 - j * 60 * clamp(k * 3) * (1 if k > 0 else 0); a2 = a * (1 - j / 7.5 if k > 0 else (1 if j == 0 else 0)) * clamp(1.6 - k)
    if a > 0:
        for j in range(7):
            off = (eio(clamp(k)) ** 2) * 2300 - j * 70 * (clamp(k * 4)); a2 = a * (1 - j / 7.5 if k > 0 else (1 if j == 0 else 0)) * clamp(1.5 - k)
            if a2 > 0: c.drawString(txt, x0 + off, 1000, ff, P(INK, a2))
    return out(sf)


EDIT += [(178.4, s6a, 1, ledger_rule, .8, {}), (180.6, s6b, 1, cross, .4, {}), (183.0, s6c, 1, pan, .45, dict(dx=-1)), (192.4, s6d, 0, ink_mix, .55, dict(cx=CX, cy=500)), (196.6, s6e, 1, ink_mix, .55, dict(cx=CX, cy=540)), (200.6, s6f, 1, abacus_slide, .8, {}), (203.0, s6g, 0, burn, .55, {}), (209.0, s6h, 1, flip, .45, {}), (213.0, s6i, 1, cross, .4, {}), (217.3, s6j, 1, coin_flip, .5, {}), (221.9, s6k, 1, pour_drain, .6, {}), (226.6, s6l, 1, cross, .4, {})]

# =============================================================== 7 · the confession
def goldword(c, txt, size, cx, y, t, t0, a=1., rgb=GOLDT):
    """Gold text with its own light: the Gold Break."""
    k = eo(prog(t, t0, .22))
    if k <= 0: return
    f = F(nr(800), size); wd = f.measureText(txt); z = 1 + .22 * (1 - k); c.save(); c.translate(cx, y - size * .3); c.scale(z, z); c.translate(-cx, -(y - size * .3))
    c.drawString(txt, cx - wd / 2, y, f, P(rgb, .55 * a * k, MaskFilter=blur(46), BlendMode=skia.BlendMode.kPlus)); c.drawString(txt, cx - wd / 2, y, f, P(rgb, .35 * a * k, MaskFilter=blur(14), BlendMode=skia.BlendMode.kPlus)); c.drawString(txt, cx - wd / 2, y, f, P((255, 226, 140), a * k)); c.restore()


def s7a(t):
    sf, c = sheet_bg(2); tt, tl, ta = w(7, 'different'), w(7, 'lecture'), w(7, 'above'); em(c, "and here's what makes this letter", 70, 134, 220, t, w(7, "here's") - .1, w_='fell', it=True, anchor='l'); hl(c, 'DIFFERENT', 190, 134, 440, t, tt - .02, 800, 'l', 3)
    c.drawRect(skia.Rect(1500, 700, 1820, 1080), P((226, 214, 188))); c.drawRect(skia.Rect(1500, 700, 1820, 1080), stroke(INK, 1, 6)); c.drawRect(skia.Rect(1480, 676, 1840, 716), P((236, 226, 202))); c.drawRect(skia.Rect(1480, 676, 1840, 716), stroke(INK, 1, 6))
    d = eio(prog(t, tl - .05, 1.0)); u = eo(prog(t, w(7, 'seneca') - .5, .6)); pic(c, 'statue_sen', lerp(1660, 1280, d), lerp(380, 780, d) + (1 - u) * 60, 600, 0, u)
    em(c, "Seneca doesn't", 80, 134, 780, t, w(7, 'seneca') - .1, w_='fell', it=True, anchor='l'); em(c, 'lecture from above', 80, 134, 890, t, tl - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s7b(t):
    sf, c = sheet_bg(3); to, th, tb = w(7, 'opens'), w(7, 'his'), w(7, 'books'); u = eo(prog(t, w(7, 'he') - .3, .5)); pic(c, 'head', 280, 400 + (1 - u) * 60, 400, -3, u)
    em(c, 'he opens', 80, 520, 300, t, to - .1, w_='fell', it=True, anchor='l'); hl(c, 'HIS', 190, 520, 500, t, th - .02, 800, 'l', 5); hl(c, 'BOOKS', 190, 520 + F(nr(790), 190).measureText('HIS ') + 30, 500, t, tb - .02, 800, 'l', 9)
    k = eio(prog(t, tb - .2, .8)); ledger(c, CX, 850 + (1 - k) * 300, 1500, 330, (k, k, k), ('', '', ''), (0, 0, 0), 1., 4); return out(sf)


def s7c(t):
    sf, c = sheet_bg(4); st = [w(7, q) for q in ('my', 'expense', 'account', 'balances')] + seq(7, 'as', 11)
    quote(c, ['my expense account balances,', 'as you would expect from one who', 'is freehanded but careful.'], CX, 420, 104, t, st, INK, gold=('balances', 'freehanded', 'careful'), lead=1.3); cite(c, 'SENECA, LETTER 1.4', t, w(7, 'balances') + .2, CX, 860, False, 34)
    em(c, 'he writes', 66, 134, 200, t, w(7, 'writes') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s7d(t):
    sf, c = sheet_bg(5); tc, ti, tn = w(7, 'confession'), w(7, 'cannot'), w(7, 'nothing'); em(c, 'then', 80, 134, 270, t, w(7, 'then') - .05, w_='fell', it=True, anchor='l'); hl(c, 'THE CONFESSION', 140, 134 + 150, 270, t, tc - .02, 800, 'l', 2)
    quote(c, ['I cannot boast', 'that I waste nothing,'], CX, 620, 130, t, [w(7, q) for q in ('i', 'cannot', 'boast', 'that', 'i', 'waste', 'nothing')], INK, gold=(), lead=1.25)
    f = F(fell(), 130); x1 = CX + f.measureText('that I waste nothing,') / 2 - 10; x0 = x1 - f.measureText('nothing,'); strike(c, x0 - 6, x1 + 6, 735, eio(prog(t, tn + .3, .3)), 13, INK, 6); cite(c, 'SENECA, LETTER 1.4', t, w(7, 'boast') + .2, CX, 1000, False, 34); return out(sf)


def s7e(t):
    sf, c = sheet_bg(6); tw_, tc, tm = w(7, 'what', 2), w(7, 'cause'), w(7, 'manner'); em(c, 'but I can at least tell you', 74, 134, 190, t, w(7, 'but', 2) - .1, w_='fell', it=True, anchor='l')
    for i, (s_, t0) in enumerate((('WHAT', tw_), ('CAUSE', tc), ('MANNER', tm))):
        y = 430 + i * 220; em(c, s_, 150, 134, y, t, t0 - .05, w_=800, anchor='l'); c.drawLine(900, y - 10, 1800, y - 10, stroke(INK, .45 * eo(prog(t, t0, .3)), 3)); scribble(c, 920, y - 22, 840 - 100 * i, eio(prog(t, t0 + .25, .8)), 20 + i, INK, 4.4, 5.)
    em(c, 'I am wasting', 66, 134 + 560, 480 - 90, t, w(7, 'wasting') - .05, w_='fell', it=True, anchor='l') if False else None; em(c, 'of the loss', 70, 134, 1040, t, w(7, 'loss') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s7f(t):
    sf, c = sheet_bg(7); em(c, 'I can give you the reasons', 90, CX, 400, t, w(7, 'give') - .1, w_='fell', it=True); em(c, 'why I am', 120, CX, 620, t, w(7, 'why') - .05, w_='fell', it=True)
    return out(sf)


def s7g(t):
    sf, c = dark_bg(CX, 520, 1.8); t0 = w(7, 'poor') + .1; k = eo(prog(t, t0, .3)); light(c, CX, 540, 1100, .55 * k, (255, 200, 90)); goldword(c, 'POOR', 380, CX, 560, t, t0); goldword(c, 'MAN', 380, CX, 900, t, t0 + .12); dust(c, t, 90, 4, k); return out(sf)


def s7h(t):
    sf, c = dark_bg(CX, 600, 1.1); tr, tp, tt = w(7, 'richest'), w(7, 'poor', 2), w(7, 'time'); em(c, 'one of the richest men in Rome', 80, CX, 200, t, w(7, 'one', 2) - .05, rgb=LIGHT, w_='fell', it=True)
    r = np.random.default_rng(8)
    for i in range(34):
        t0 = tr - .6 + .045 * i; v = eo(prog(t, t0, .5))
        if v > 0: row = int(((i * 2.2) ** .5)); px = CX + (i % 7 - 3) * 105 + 40 * (row % 2) + r.uniform(-12, 12); py = 1040 - row * 32 + (1 - v) * -200 + r.uniform(-6, 6); coin(c, 'coin_a' if i % 2 else 'coin_b', px, py, 170, r.uniform(-25, 25), math.cos(r.uniform(0, 6)) * .3 + .7, v)
    stamp(c, 'POOR', N(800, 230), CX, 470, t, tp - .06, GOLDT, 1., -3, 0.); em(c, 'in', 90, 640, 650, t, w(7, 'in', 2) - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'TIME', 130, 730, 650, t, tt - .05, rgb=GOLDT, w_=800, anchor='l'); return out(sf)


def s7i(t):
    sf, c = sheet_bg(2); tn, tp, tpf = w(7, 'notice'), w(7, 'promise'), w(7, 'perfection'); em(c, 'notice what he', 84, 134, 200, t, tn - .1, w_='fell', it=True, anchor='l'); em(c, "doesn't promise:", 84, 134, 320, t, w(7, "doesn't", 2) - .05, w_='fell', it=True, anchor='l')
    em(c, 'PERFECTION', 220, CX, 800, t, tpf - .06, w_=800); wd = F(nr(800), 220).measureText('PERFECTION'); strike(c, CX - wd / 2 - 20, CX + wd / 2 + 20, 720, eio(prog(t, tpf + .55, .35)), 17, INK, 4); return out(sf)


def s7j(t):
    sf, c = sheet_bg(3); ta, th, tc = w(7, 'an'), w(7, 'honest'), w(7, 'count'); em(c, 'an', 110, 134, 400, t, ta - .05, w_='fell', it=True, anchor='l'); em(c, 'HONEST', 240, 134 + 140, 400, t, th - .05, w_=800, anchor='l'); hl(c, 'COUNT.', 300, 134, 760, t, tc - .02, 800, 'l', 6); return out(sf)


def s7k(t):
    sf, c = sheet_bg(4); ts, tg = w(7, 'shame'), w(7, 'goes'); em(c, "the ledger isn't there to", 80, 134, 250, t, w(7, 'ledger') - .1, w_='fell', it=True, anchor='l'); em(c, 'SHAME', 190, 134, 440, t, ts - .05, w_=800, anchor='l'); wd = F(nr(800), 190).measureText('SHAME'); strike(c, 114, 134 + wd + 20, 370, eio(prog(t, ts + .35, .3)), 15, INK, 7)
    em(c, 'you.', 90, 134 + wd + 40, 440, t, w(7, 'you', 4) - .05, w_='fell', it=True, anchor='l'); em(c, "it's there to show you where it", 76, 134, 760, t, w(7, "it's") - .1, w_='fell', it=True, anchor='l'); hl(c, 'GOES.', 250, 134, 990, t, tg - .02, 800, 'l', 5)
    amphora(c, 1550, 560, 700, 1, 0, False, (1, 1, 1), (.8, .8, .8), t, 1010, .25, 1, 1); return out(sf)


EDIT += [(233.4, s7a, 1, ink_mix, .55, dict(cx=CX, cy=500)), (238.2, s7b, 1, cross, .4, {}), (240.4, s7c, 1, coin_flip, .5, {}), (247.0, s7d, 1, flip, .45, {}), (251.2, s7e, 1, ledger_rule, .8, {}), (256.8, s7f, 1, cross, .4, {}), (259.55, s7g, 0, None, 0, {}), (261.15, s7h, 0, cross, .5, {}), (265.9, s7i, 1, ink_mix, .55, dict(cx=CX, cy=700)), (268.8, s7j, 1, cross, .35, {}), (270.9, s7k, 1, pour_drain, .6, {})]

# =============================================================== 8 · the dregs of the cask, and you
def s8a(t):
    sf, c = sheet_bg(5); em(c, "there's", 80, 134, 300, t, w(8, "there's") - .05, w_='fell', it=True, anchor='l'); em(c, 'ONE MORE', 190, 134, 530, t, w(8, 'one') - .05, w_=800, anchor='l'); hl(c, 'LINE.', 300, 134, 830, t, w(8, 'line') - .02, 800, 'l', 4); return out(sf)


def s8b(t):
    sf, c = sheet_bg(6); st = seq(8, 'i', 8) + seq(8, 'if', 9)
    quote(c, ['I do not regard a man as poor,', 'if the little which remains', 'is enough for him.'], CX, 400, 110, t, st, INK, gold=('poor', 'enough'), lead=1.3); cite(c, 'SENECA, LETTER 1.5', t, w(8, 'regard') + .2, CX, 900, False, 34)
    em(c, 'he writes', 62, 134, 200, t, w(8, 'writes') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s8c(t):
    sf, c = sheet_bg(7); tk, ty, tt = w(8, 'keep'), w(8, 'yours'), w(8, 'too'); em(c, 'then the advice:', 76, 134, 230, t, w(8, 'then') - .02, w_='fell', it=True, anchor='l'); hl(c, 'KEEP', 250, 134, 480, t, tk - .02, 800, 'l', 3)
    em(c, 'what is really', 90, 134, 640, t, w(8, 'what') - .05, w_='fell', it=True, anchor='l'); hl(c, 'YOURS', 220, 134, 900, t, ty - .02, 800, 'l', 8)
    u = eo(prog(t, tk - .3, .7)); pic(c, 'ring_commodus', 1650, 400 + (1 - u) * 100, 400, 8, u); hl(c, 'TOO EARLY', 96, 1110, 930, t, tt - .02, 800, 'l', 5); em(c, 'you cannot begin', 64, 1110, 810, t, w(8, 'cannot') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s8d(t):
    sf, c = dark_bg(1400, 560, .9); lv = .97 - .9 * eio(prog(t, w(8, 'late') - .2, 3.2)) if t > w(8, 'late') - .2 else .97
    amphora(c, 1450, 560, 800, 1, 0, True, (0, 0, 0), (0, 0, 0), t, None, 0., 1., lv)
    em(c, 'because, as our ancestors believed,', 68, 134, 240, t, w(8, 'because') - .05, rgb=LIGHT, w_='fell', it=True, anchor='l', out_=w(8, 'it') + .3); em(c, 'it is too late to spare', 90, 134, 520, t, w(8, 'it') - .05, rgb=LIGHT, w_='fell', it=True, anchor='l')
    em(c, 'when you reach', 80, 134, 700, t, w(8, 'when') - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'the', 80, 134, 860, t, w(8, 'the', 3) - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'DREGS', 190, 134 + 130, 880, t, w(8, 'dregs') - .05, rgb=GOLDT, w_=800, anchor='l'); em(c, 'of the cask.', 70, 134, 990, t, w(8, 'of') - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); return out(sf)


def s8e(t):
    sf, c = dark_bg(1400, 640, .8); amphora(c, 1450, 560, 800, 1, 0, True, (0, 0, 0), (0, 0, 0), t, None, 0., 1., .07)
    em(c, 'of what remains at the bottom,', 70, 134, 250, t, w(8, 'of', 2) - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'the amount is', 80, 134, 480, t, w(8, 'amount') - .1, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'slight.', 130, 134 + 520, 480, t, w(8, 'slight') - .05, rgb=LIGHT, w_='fell', it=True, anchor='l')
    em(c, 'and the quality is', 80, 134, 760, t, w(8, 'quality') - .1, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'VILE.', 240, 134, 1000, t, w(8, 'vile') - .05, rgb=(168, 132, 70), w_=800, anchor='l'); return out(sf)


def s8f(t):
    sf, c = dark_bg(CX, 560, .9); tl, tc, ty, td = w(8, 'life'), w(8, 'cask', 2), w(8, 'year'), w(8, 'drained'); lv = .07 - .02 * eio(prog(t, td - .2, 1.2))
    amphora(c, CX, 730, 640, 1, 0, True, (0, 0, 0), (0, 0, 0), t, None, 0., 1., lv); em(c, 'YOUR LIFE', 170, CX, 200, t, w(8, 'your') - .05, rgb=LIGHT, w_=800); em(c, 'is the cask.', 120, CX, 340, t, w(8, 'is', 6) - .05, rgb=GOLDT, w_='fell', it=True)
    em(c, 'this year drained', 70, 134, 1000, t, ty - .1, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'a little more.', 70, 1300, 1000, t, w(8, 'little', 2) - .05, rgb=LIGHT, w_='fell', it=True, anchor='l')
    v = prog(t, td, 1.0)
    if v > 0: c.drawCircle(CX + 20, lerp(520, 950, v * v), 14, P(GOLDT, clamp(1.4 - v)))
    return out(sf)


def s8g(t):
    sf, c = sheet_bg(2); tt, tm, ts = w(8, 'tonight'), w(8, 'tomorrow'), w(8, 'sheet'); em(c, 'so', 80, 134, 300, t, w(8, 'so') - .05, w_='fell', it=True, anchor='l'); hl(c, 'TONIGHT,', 150, 134 + 100, 300, t, tt - .02, 800, 'l', 3); em(c, 'or tomorrow.', 100, 134, 480, t, tm - .05, w_='fell', it=True, anchor='l')
    u = eo(prog(t, w(8, 'take') - .3, .6)); sheet(c, 1560, 560 + (1 - u) * 160, 560, 760, -2 + (1 - u) * 6, u); c.restore(); pic(c, 'inkwell', 1250, 900, 240, -4, eo(prog(t, ts - .2, .5)))
    em(c, 'a sheet of paper', 80, 134, 880, t, ts - .1, w_='fell', it=True, anchor='l'); return out(sf)


def s8h(t):
    sf, c = sheet_bg(3); tc = w(8, 'columns'); ht = tuple(eo(prog(t, q - .05, .3)) for q in (w(8, 'taken'), w(8, 'filched', 1), w(8, 'slipped')))
    geo, ys, hy = ledger(c, CX, 560, 1560, 700, (eio(prog(t, tc - .1, .6)),) * 3, ('TAKEN', 'FILCHED', 'SLIPPED'), ht, 1., 7, N(800, 62))
    em(c, 'three columns.', 84, 134, 170, t, w(8, 'three') - .05, w_='fell', it=True, anchor='l')
    exs = (('Sunday work', 'the feed', 'no plan'),)
    for i, (gx, gw) in enumerate(geo): line(c, exs[0][i], FL(54), gx, ys[1] - 14, INK, eo(prog(t, w(8, 'lost') + .1 * i, .4)))
    em(c, 'for each: what you lost,', 66, 134, 1000, t, w(8, 'each') - .1, w_='fell', it=True, anchor='l', out_=w(8, 'cause') - .1); em(c, 'the cause,', 66, 134, 1000, t, w(8, 'cause') - .05, w_='fell', it=True, anchor='l', out_=w(8, 'manner') - .1); em(c, 'the manner.', 66, 134, 1000, t, w(8, 'manner') - .05, w_='fell', it=True, anchor='l')
    for j, t0 in enumerate((w(8, 'what', 3), w(8, 'cause'), w(8, 'manner'))):
        for i, (gx, gw) in enumerate(geo):
            if j: scribble(c, gx - gw * .4, ys[j + 1] - 10, gw * (.6 - .08 * ((i + j) % 3)), eio(prog(t, t0 + .12 * i, .5)), 30 + i * 3 + j, INK, 3.8, 3.5)
    return out(sf)


def s8i(t):
    sf, c = sheet_bg(4); tc, to, tl = w(8, 'circle'), w(8, 'one', 2), w(8, 'leak')
    geo, ys, hy = ledger(c, CX, 560, 1560, 700, (1, 1, 1), ('TAKEN', 'FILCHED', 'SLIPPED'), (1, 1, 1), 1., 7, N(800, 62)); exs = ('Sunday work', 'the feed', 'no plan')
    for i, (gx, gw) in enumerate(geo):
        line(c, exs[i], FL(54), gx, ys[1] - 14, INK, 1.)
        for j in (2, 3): scribble(c, gx - gw * .4, ys[j] - 10, gw * (.6 - .08 * ((i + j) % 3)), 1., 30 + i * 3 + j, INK, 3.8, 3.5)
    gx, gw = geo[1]; k = eio(prog(t, tc + .05, .6)); cy = (ys[0] + ys[1]) / 2 + 22
    if k > 0:
        p = skia.Path(); n = 60
        for q_ in range(int(n * k) + 1): z = -1.2 + q_ / n * 6.6; rx, ry = gw * .5, 66; (p.moveTo if q_ == 0 else p.lineTo)(gx + rx * math.cos(z) * (1 + .03 * q_ / n), cy + ry * math.sin(z))
        c.drawPath(p, stroke((200, 140, 20), 1, 9)); c.drawPath(p, stroke(INK, .9, 3.6))
    em(c, 'then circle', 80, 134, 170, t, tc - .05, w_='fell', it=True, anchor='l'); hl(c, 'ONE LEAK.', 130, 134 + 460, 170, t, to - .05, 800, 'l', 4); return out(sf)


def s8j(t):
    sf, c = sheet_bg(5); tp, tj = w(8, 'plug'), w(8, 'january'); jx, jy, jh = 1450, 540, 820; k = eo(prog(t, tp, .3))
    amphora(c, jx, jy, jh, 1, 0, False, (1, 1, 1), (0., .8, .8), t, 1010, .12, 1, 1); px, py = crack_xy(0, jx, jy, jh, 2); z = 1 + .35 * (1 - k)
    if k > 0: c.save(); c.translate(px, py); c.scale(z, z); seal(c, 0, 0, 62, k, -.25); c.restore()
    em(c, 'and plug it', 90, 134, 300, t, tp - .1, w_='fell', it=True, anchor='l'); hl(c, 'IN JANUARY.', 150, 134, 900, t, tj - .02, 800, 'l', 6); return out(sf)


EDIT += [(275.8, s8a, 1, pour_drain, .6, {}), (278.0, s8b, 1, cross, .4, {}), (284.4, s8c, 1, flip, .45, {}), (291.0, s8d, 0, ink_mix, .6, dict(cx=1450, cy=560)), (298.4, s8e, 0, cross, .5, {}), (304.9, s8f, 0, cross, .5, {}), (310.0, s8g, 1, ink_mix, .55, dict(cx=CX, cy=540)), (313.6, s8h, 1, ledger_rule, .8, {}), (322.5, s8i, 1, cross, .35, {}), (325.0, s8j, 1, seal_stamp, .75, dict(cx=1294, cy=507))]

# =============================================================== 9 · send it, next, goodbye
def papyrus(c, x, y, w, h, rot=0., a=1., k=1.):
    """A papyrus scroll lying open: a sheet with a roll at each end (k = how far it is unrolled)."""
    ww = w * (.2 + .8 * k); c.save(); c.translate(x, y); c.rotate(rot); c.drawRect(skia.Rect(-ww / 2 + 8, -h / 2 + 20, ww / 2 + 14, h / 2 + 30), P((40, 26, 10), .38 * a, MaskFilter=blur(18))); c.drawRect(skia.Rect(-ww / 2, -h / 2, ww / 2, h / 2), P((232, 214, 168), a))
    for i in range(int(h / 22)): c.drawLine(-ww / 2, -h / 2 + 12 + i * 22, ww / 2, -h / 2 + 12 + i * 22, stroke((196, 172, 120), .38 * a, 2))
    c.drawRect(skia.Rect(-ww / 2, -h / 2, ww / 2, h / 2), stroke((160, 130, 80), .8 * a, 3))
    for sx in (-1, 1): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(sx * ww / 2 - 26, -h / 2 - 12, sx * ww / 2 + 26, h / 2 + 12), 22, 22), P((214, 190, 140), a)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(sx * ww / 2 - 26, -h / 2 - 12, sx * ww / 2 + 26, h / 2 + 12), 22, 22), stroke(INK, .9 * a, 3.4))
    c.restore()


def tent(c, x, y, s=1., a=1.):
    p = skia.Path(); p.moveTo(x - 110 * s, y); p.lineTo(x, y - 120 * s); p.lineTo(x + 110 * s, y); p.close(); c.drawPath(p, P((236, 224, 192), a)); c.drawPath(p, stroke(INK, a, 5 * s)); q = skia.Path(); q.moveTo(x - 26 * s, y); q.lineTo(x, y - 62 * s); q.lineTo(x + 26 * s, y); q.close(); c.drawPath(q, P(INK, .85 * a)); c.drawLine(x, y - 120 * s, x, y - 160 * s, stroke(INK, a, 4 * s)); c.drawRect(skia.Rect(x, y - 160 * s, x + 40 * s, y - 138 * s), P(GOLD2, a))


def person_front(c, x, y, s, a):
    """Somebody facing us: head and shoulders in ink on paper."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s); b = skia.Path(); b.moveTo(-100, 140); b.lineTo(-100, 40); b.quadTo(-100, -18, -48, -24); b.lineTo(48, -24); b.quadTo(100, -18, 100, 40); b.lineTo(100, 140); b.close()
    c.drawPath(b, P((34, 26, 18), a)); c.drawPath(b, stroke(INK, a, 5)); c.drawCircle(0, -82, 44, P((236, 226, 204), a)); c.drawCircle(0, -82, 44, stroke(INK, a, 5)); c.restore()


def s9a(t):
    sf, c = sheet_bg(6); tm, th = w(9, 'mind'), w(9, 'holidays'); em(c, 'if someone came to mind,', 84, 134, 190, t, w(9, 'if') - .05, w_='fell', it=True, anchor='l'); em(c, 'the man who keeps saying', 76, 134, 330, t, w(9, 'man') - .1, w_='fell', it=True, anchor='l')
    u = eo(prog(t, tm - .4, .6)); person_front(c, 520, 760 + (1 - u) * 90, 2.2, u); thought(c, 1330, 600, 1000, 460, 'AFTER THE HOLIDAYS', N(800, 66), eo(prog(t, th - .1, .5)), (660, 600), INK, False, 4); return out(sf)


def s9b(t):
    sf, c = sheet_bg(7); ts, tt, tl, tf = w(9, 'send'), w(9, 'tonight'), w(9, 'lecture'), w(9, 'favor'); k = eio(prog(t, ts - .05, .8)); u = eo(prog(t, ts - .9, .6))
    envelope(c, lerp(700, 2300, k) + (1 - u) * -100, 560 + 60 * math.sin(k * math.pi) * -1, 560, -8 + 12 * k, u, None, N(700, 40), True, 0., 'A FRIEND', 1.)
    em(c, 'send him this', 90, 134, 210, t, ts - .05, w_='fell', it=True, anchor='l'); hl(c, 'TONIGHT.', 180, 134, 420, t, tt - .02, 800, 'l', 4)
    em(c, 'not as a', 80, 134, 760, t, w(9, 'not') - .05, w_='fell', it=True, anchor='l'); em(c, 'LECTURE', 150, 134 + 400, 790, t, tl - .05, w_=800, anchor='l'); wd = F(nr(800), 150).measureText('LECTURE'); strike(c, 134 + 380, 134 + 400 + wd + 20, 735, eio(prog(t, tl + .4, .3)), 14, INK, 5)
    em(c, 'as a', 80, 134, 960, t, w(9, 'as', 2) - .05, w_='fell', it=True, anchor='l'); hl(c, 'FAVOR.', 170, 134 + 230, 960, t, tf - .02, 800, 'l', 3); return out(sf)


def s9c(t):
    sf, c = sheet_bg(2); ts, to = w(9, 'seneca'), w(9, 'one'); u = eo(prog(t, ts - .3, .6)); pic(c, 'head', 460, 600 + (1 - u) * 80, 640, -2, u); em(c, 'Seneca wrote this to', 80, 1000, 330, t, ts - .05, w_='fell', it=True, anchor='l')
    hl(c, 'ONE', 330, 1000, 640, t, to - .02, 800, 'l', 8); em(c, 'friend.', 140, 1000, 800, t, w(9, 'friend') - .05, w_='fell', it=True, anchor='l'); em(c, 'you can do the same', 84, 1000, 980, t, w(9, 'you') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s9d(t):
    sf, c = sheet_bg(3); tb, ty, tl = w(9, 'because'), w(9, 'year'), w(9, 'leaked'); k = eo(prog(t, tl - .1, .8))
    amphora(c, 1450, 560, 800, 1, 0, False, (k, k, k), (.8 * k,) * 3, t, 1010, .3 * k, 1, 1); em(c, 'because his', 90, 134, 330, t, tb - .05, w_='fell', it=True, anchor='l'); em(c, 'YEAR', 220, 134, 560, t, ty - .05, w_=800, anchor='l'); hl(c, 'leaked', 200, 134, 860, t, tl - .02, 800, 'l', 2)
    em(c, 'too.', 130, 134 + F(nr(790), 200).measureText('leaked') + 50, 860, t, w(9, 'too') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s9e(t):
    sf, c = sheet_bg(4); th, tc = w(9, "hasn't"), w(9, 'counted'); em(c, 'he just', 100, 134, 300, t, w(9, 'just') - .05, w_='fell', it=True, anchor='l'); em(c, "hasn't", 140, 134, 470, t, th - .05, w_='fell', it=True, anchor='l'); hl(c, 'COUNTED.', 190, 134, 760, t, tc - .02, 800, 'l', 5)
    ledger(c, 1620, 480, 480, 370, (1, 1, 1), ('', '', ''), (0, 0, 0), 1., 6, N(800, 30)); return out(sf)


def s9f(t):
    sf, c = sheet_bg(5); tw_, td = w(9, 'wednesday'), w(9, 'different'); em(c, 'and on', 84, 134, 250, t, w(9, 'on') - .05, w_='fell', it=True, anchor='l'); hl(c, 'WEDNESDAY', 210, 134, 480, t, tw_ - .02, 800, 'l', 3)
    u = eo(prog(t, td - .3, .8)); papyrus(c, 1420, 800 + (1 - u) * 160, 1000, 240, 2, u, eio(prog(t, td - .1, 1.1))); em(c, 'a different kind of ledger', 84, 134, 960, t, td - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s9g(t):
    sf, c = sheet_bg(6); te, tc, tf = w(9, 'emperor'), w(9, 'campaign'), w(9, 'rome'); u = eo(prog(t, te - .3, .7)); pic(c, 'aurelius', 420, 580 + (1 - u) * 90, 640, -2, u)
    em(c, 'an EMPEROR', 120, 900, 260, t, te - .05, w_='fell', it=True, anchor='l'); em(c, 'on campaign', 84, 900, 380, t, tc - .05, w_='fell', it=True, anchor='l')
    for i, (tx, ty_) in enumerate(((1250, 800), (1480, 840), (1700, 790))): v = eo(prog(t, tc + .12 * i, .4)); tent(c, tx, ty_ + (1 - v) * 40, 1.1 - .12 * i, v)
    c.drawLine(900, 880, 1650, 880, stroke(INK, .35 * eo(prog(t, tf - .8, .7)), 3)); em(c, 'far from Rome', 76, 1280, 990, t, tf - .5, w_='fell', it=True); return out(sf)


def s9h(t):
    """End screen: a papyrus with names on the left, an empty framed slot on the right for the next video (placed in YouTube Studio)."""
    sf, c = sheet_bg(7); tl, tn, tu, ts = w(9, 'list'), w(9, 'names'), w(9, 'until'), w(9, 'stay'); u = eo(prog(t, w(9, 'kept') - .3, .7)); papyrus(c, 560, 540 + (1 - u) * 100, 780, 640, -1.5, u, eio(prog(t, w(9, 'opens') - .1, 1.0)) * .6 + .4)
    for i, nm in enumerate(('VERUS', 'RUSTICUS', 'APOLLONIUS', 'SEXTUS')):
        k = eo(prog(t, tn + .1 + .32 * i, .35)); line(c, nm, FL(66, False), 560, 360 + i * 110 + (1 - k) * 14, INK, k)
    em(c, 'a list of names', 62, 560, 200, t, tl - .1, w_='fell', it=True); em(c, 'Until the next letter.', 70, 560, 960, t, tu - .05, w_='fell', it=True)
    kk = eo(prog(t, tu - .3, .6)); fx0, fy0, fx1, fy1 = 1080, 330, 1800, 735; c.drawRect(skia.Rect(fx0 + 6, fy0 + 14, fx1 + 12, fy1 + 24), P((40, 26, 10), .35 * kk, MaskFilter=blur(16))); c.drawRect(skia.Rect(fx0, fy0, fx1, fy1), P((244, 236, 214), kk)); c.drawRect(skia.Rect(fx0, fy0, fx1, fy1), stroke(INK, kk, 6)); c.drawRect(skia.Rect(fx0 + 14, fy0 + 14, fx1 - 14, fy1 - 14), stroke((200, 146, 28), .8 * kk, 3))
    em(c, 'WEDNESDAY', 74, 1440, 260, t, tu - .05, w_=800); em(c, 'the next letter', 62, 1440, 830, t, tu + .2, w_='fell', it=True)
    hl(c, 'Stay steadfast.', 110, 1440, 960, t, ts - .02, 800, 'c', 4); fade = clamp((t - 364.2) / .9); c.drawRect(skia.Rect(0, 0, W, H), P((0, 0, 0), fade)); return out(sf)


EDIT += [(327.9, s9a, 1, pour_drain, .6, {}), (332.7, s9b, 1, cross, .4, {}), (337.8, s9c, 1, coin_flip, .5, {}), (341.8, s9d, 1, pan, .45, dict(dx=1)), (345.0, s9e, 1, ledger_rule, .8, {}), (347.1, s9f, 1, flip, .45, {}), (350.2, s9g, 1, cross, .4, {}), (353.3, s9h, 1, ink_mix, .6, dict(cx=CX, cy=540))]; STILL += [s9h]

# ==== TAIL ====
X.start(sorted(EDIT, key=lambda r: r[0]), still=tuple(STILL)); ED = X.ED
q = X.cues(); A = q.add; T = X.T0

# ---- sound cues
# 1 · it leaked, in three
q.big(.20, .7, 10, .45); A(.25, 'crack', .35, 1.2); tl_ = w(1, 'leaked') - .05; A(tl_, 'stamp', .85, .9); q.hit(tl_, 9); q.tick(w(1, 'three') + .02, 3, .26, 'tick', .4, 1.1, .05); A(w(1, 'first'), 'paper', .4, .9)
for n_ in ('death', 'virtue', 'gods'): q.mark(w(1, n_) + .25, .45, 1.)
q.land(w(1, 'ledger') - .1, .7, .9); A(w(1, 'friend') - .3, 'whoosh', .3, 1.1); A(w(1, 'lucilius'), 'pop', .4, 1.); q.ink(w(1, 'forced') + .02, .5); q.ink(w(1, 'filched') + .02, .5, .95); A(w(1, 'slips'), 'drop', .45, .8)
A(w(1, 'closing') - .1, 'sub', .35); tc_ = w(1, 'count') - .06; q.big(tc_, .8, 12, .6); A(tc_, 'stamp', .8, .85)
# 2 · the plan
for n_ in ('one', 'each', 'lose'): q.ink(w(2, n_) + .05, .45, 1.)
A(w(2, 'pen'), 'tap', .5, 1.1); q.land(w(2, 'sheet'), .5, .95); q.mark(w(2, 'twenty'), .55); A(w(2, 'honest'), 'tick', .4, 1.2); q.land(w(2, 'ledger') - .1, .7, .9); q.ink(w(2, 'year') + .05, .5)
q.mark(w(2, 'entry'), .5); A(w(2, 'blank'), 'snuff', .3); q.tick(w(2, 'goals'), 3, .22, 'tick', .35, 1.1, .05); A(w(2, 'subscribe'), 'click', .6); q.star(w(2, 'subscribe') + .05, .4)
q.mark(w(2, 'count'), .55); q.tick(w(2, 'count') + .1, 5, .17, 'tick2', .3, 1., .05); A(w(2, 'then'), 'tick', .35, .9); A(w(2, 'plan', 2) + .5, 'marker', .4, .9)
# 3 · column one
A(w(3, 'seneca'), 'paper', .4, .9); q.mark(w(3, 'free'), .5); q.ink(w(3, 'sake') + .05, .4)
for i_ in range(5): A(w(3, 'gather') + .12 * i_ + (.3 if i_ > 2 else 0) + .5, 'coin', .33, 1. + .05 * i_)
A(w(3, 'goes') - .05, 'crack', .6, .9); A(w(3, 'goes') + .1, 'drop', .4, .8); A(w(3, 'column'), 'paper', .4, .9); q.mark(w(3, 'forced'), .5)
for n_ in ('job', 'sundays', 'favor'): q.ink(w(3, n_) + .15, .45, 1.)
A(w(3, 'emergency'), 'pop', .5, .9); A(w(3, 'emergency') + .2, 'swing', .3, 1.); A(w(3, 'yours') - .3, 'stamp', .9, .85); q.hit(w(3, 'yours') - .3, 9); A(w(3, 'nine'), 'bell', .4, 1.); A(w(3, 'nine') + .05, 'tick', .35, 1.2)
A(w(3, 'hand'), 'whoosh', .3, 1.); q.tick(w(3, 'hand') + .2, 3, .15, 'tap', .35, 1.); tt3 = w(3, 'taken') - .05; q.big(tt3, .9, 12, .65); A(tt3, 'stamp', .9, .85); q.ink(w(3, 'shameful') + .6, .5, .9); A(w(3, 'hold'), 'snuff', .3)
tth = w(3, 'thief') - .06; A(tth, 'stamp', .9, .85); q.hit(tth, 10); A(w(3, 'line') - .2, 'marker', .4, 1.); q.mark(w(3, 'who', 2), .55); q.ink(w(3, 'no') + .02, .5, .9); A(w(3, 'next') - .1, 'coin', .5, 1.1)
# 4 · column two
A(w(4, 'column'), 'paper', .4, .9); q.mark(w(4, 'quiet'), .5); q.ink(w(4, 'filched') + .02, .5, .95); A(w(4, 'away') - .2, 'whoosh', .35, 1.1); A(w(4, 'away') + .2, 'coin', .5, 1.2)
q.land(w(4, 'small'), .6, 1.); A(w(4, 'quick'), 'tick', .4, 1.3); A(w(4, 'barely'), 'snuff', .25); A(w(4, 'phone') - .05, 'tap', .5, 1.2); A(w(4, 'phone'), 'click', .4); q.mark(w(4, 'one', 2), .5); q.ink(w(4, 'feed') + .05, .5, .9)
A(w(4, 'argument'), 'pop', .5, .9); A(w(4, 'shower'), 'drop', .4, .9); A(w(4, 'someone'), 'step', .4, .9); A(w(4, 'seneca'), 'paper', .4, .9); A(w(4, 'screen') + .05, 'marker', .5, 1.1); q.mark(w(4, 'thief'), .5)
q.ink(w(4, 'forced') + .5, .5); q.ink(w(4, 'asked') + .45, .5, .9); q.ink(w(4, 'loss') + .02, .4, .9)
for n_ in ('break', 'rest', 'nothing'): A(w(4, n_), 'snuff', .22, 1.)
A(w(4, 'hour') - .05, 'coin', .5, .9); tg4 = w(4, 'gone') - .05; q.big(tg4, .8, 10, .5); A(tg4, 'stamp', .7, .9); A(w(4, 'write'), 'paper', .4, .9); q.mark(w(4, 'name'), .5); q.ink(w(4, 'hours') + .05, .5, .95)
# 5 · column three
q.land(w(5, 'three') - .05, .6, .9); q.mark(w(5, 'bother'), .55); A(w(5, 'slipped'), 'drop', .5, .8); q.tick(w(5, 'ran') - .05, 8, .09, 'coin', .25, 1.1, .03)
A(w(5, 'disgraceful') - .05, 'marker', .5, .9); tcr = w(5, 'carelessness') - .06; q.big(tcr, .9, 14, .7); A(tcr, 'stamp', .9, .85); q.mark(w(5, 'breakdown'), .5)
for n_ in ('ill', 'nothing', 'whole'): A(w(5, n_) - .05, 'whoosh', .25, .9 + .1 * ('ill', 'nothing', 'whole').index(n_))
A(w(5, 'purpose'), 'pop', .5, .9); A(w(5, 'purpose') + .1, 'whoosh', .4, 1.3); A(w(5, 'purpose') + .4, 'knock', .5, .9)
q.ink(w(5, 'ill', 2) + .35, .5); q.ink(w(5, 'nothing', 2) + .35, .5, .95); q.ink(w(5, 'beside') + .35, .5, .9); q.mark(w(5, 'which', 2), .5); q.land(w(5, 'year') - .02, .7, .85); A(w(5, 'honest'), 'tick', .4, 1.2); A(w(5, "nobody's"), 'snuff', .25)
# 6 · what has already passed
q.mark(w(6, 'stings'), .6); A(w(6, 'question'), 'bell', .3, 1.2); q.tick(w(6, 'reckons'), 5, .12, 'tick2', .25, 1., .05)
td1, td2 = w(6, 'dying') - .06, w(6, 'dying', 2) - .06; q.big(td1, .8, 12, .6); q.land(w(6, 'daily'), .5, .85); q.big(td2, .9, 14, .7); q.tick(w(6, 'daily') + .1, 3, .18, 'tick2', .3, .9, .05); q.tick(w(6, 'daily', 2) + .1, 5, .14, 'crack', .1, 1.4, .04)
A(w(6, 'looking'), 'step', .4, .9); A(w(6, 'death'), 'sub', .4); tm6 = w(6, 'mistaken') - .06; q.big(tm6, 1., 14, .7); A(tm6, 'stamp', .9, .85); A(w(6, 'major') - .05, 'whoosh', .3, 1.); q.tick(w(6, 'major') + .05, 8, .12, 'tick2', .3, .9, .04)
ta6 = w(6, 'already') - .06; q.big(ta6, 1., 16, .8); A(w(6, 'passed') - .05, 'sub', .5); A(w(6, 'years'), 'snuff', .25); A(w(6, "death's") - .1, 'shimmer', .4, .8); A(w(6, "death's"), 'sub', .4); A(w(6, 'hands'), 'glass', .3, .9)
q.mark(w(6, 'year'), .5); q.tick(w(6, 'year') + .4, 8, .26, 'whoosh', .12, 1.2, .0); A(w(6, 'threat'), 'tap', .5, .8); q.mark(w(6, 'ledger'), .5); q.ink(w(6, 'matters') + .05, .4)
q.land(w(6, 'nothing') - .05, .6, .9); tt6 = w(6, 'time', 2) - .05; q.big(tt6, .8, 12, .55); A(w(6, 'time', 2), 'bell', .45, .9); q.mark(w(6, 'loan'), .5); q.ink(w(6, 'repay') + .45, .5, .9); q.mark(w(6, 'postponing'), .5); q.ink(w(6, 'postponing', 2) + .25, .5)
A(w(6, 'speeds') - .2, 'whoosh', .5, 1.2); A(w(6, 'speeds'), 'riser', .4, 1.1)
# 7 · the confession
q.mark(w(7, 'different'), .5); A(w(7, 'lecture'), 'step', .5, .9); q.land(w(7, 'above') + .3, .5, .9); A(w(7, 'books') - .1, 'paper_land', .6, .9); q.mark(w(7, 'books'), .5); q.ink(w(7, 'balances') + .05, .4)
q.mark(w(7, 'confession'), .5); q.ink(w(7, 'nothing') + .35, .5); q.ink(w(7, 'what', 2) + .05, .5); q.ink(w(7, 'cause') + .05, .5, .95); q.ink(w(7, 'manner') + .05, .5, .9)
A(w(7, 'reasons'), 'riser', .5); q.tick(258.0, 6, .22, 'crack', .14, 1.2, .04); A(258.8, 'sub', .5); tbg = w(7, 'poor') + .1
q.big(tbg, 1.3, 30, 1.3); A(tbg + .02, 'glass', .9); A(tbg + .06, 'glass2', .85); A(tbg + .05, 'crack', .9, .8); A(tbg + .10, 'stone', .7, .8); A(tbg + .12, 'shimmer', .85); A(tbg + .35, 'chisel', .3, 1.2); A(tbg + 2.4, 'bell', .35)
q.tick(w(7, 'richest') - .5, 8, .2, 'coin', .3, 1., .04); tp7 = w(7, 'poor', 2) - .06; A(tp7, 'stamp', .8, .85); q.hit(tp7, 9); A(w(7, 'time'), 'bell', .4, .9)
A(w(7, 'perfection') - .05, 'tap', .5, .9); q.ink(w(7, 'perfection') + .6, .5); q.mark(w(7, 'count'), .55); q.ink(w(7, 'shame') + .4, .5); q.mark(w(7, 'goes'), .55); A(w(7, 'goes') + .1, 'drop', .5, .8)
# 8 · the dregs of the cask, and you
q.land(w(8, 'one') - .05, .6, .9); q.mark(w(8, 'line'), .55); q.ink(w(8, 'poor') + .05, .5, .9); q.mark(w(8, 'enough'), .5); q.mark(w(8, 'keep'), .55); q.mark(w(8, 'yours'), .55); q.mark(w(8, 'too'), .5)
td8 = w(8, 'dregs') - .06; A(td8 - .1, 'sub', .5); q.big(td8, .9, 12, .6); A(w(8, 'slight'), 'tick', .35, 1.3); A(w(8, 'vile') - .05, 'stone', .5, .8); q.hit(w(8, 'vile') - .05, 8); A(w(8, 'your') - .05, 'hit_soft', .6, .8); A(w(8, 'drained'), 'drop', .5, .7)
q.mark(w(8, 'tonight'), .5); A(w(8, 'sheet') - .1, 'paper_land', .6, .9)
for n_ in ('taken', 'filched', 'slipped'): q.ink(w(8, n_) + .05, .45, 1.)
q.tick(w(8, 'lost') + .1, 3, .12, 'tap', .3, 1.1); A(w(8, 'circle') + .1, 'marker', .5, .95); A(325.2, 'hit_big', .8); A(325.2, 'boom', .5); q.hit(325.2, 14); A(w(8, 'plug'), 'shimmer', .4); q.mark(w(8, 'january'), .55)
# 9 · send it, next, goodbye
A(w(9, 'mind') - .02, 'pop', .5, .9); A(w(9, 'holidays') - .1, 'pop', .5, .9); A(w(9, 'send') - .02, 'route', .6); A(w(9, 'send') + .4, 'whoosh', .3, 1.1); q.mark(w(9, 'tonight'), .5); q.ink(w(9, 'lecture') + .45, .5); q.mark(w(9, 'favor'), .5)
q.mark(w(9, 'one'), .5); A(w(9, 'leaked') - .1, 'crack', .6, .9); A(w(9, 'leaked') + .1, 'drop', .4, .8); q.mark(w(9, 'counted'), .5); q.mark(w(9, 'wednesday'), .5); A(w(9, 'different'), 'paper', .4, .9)
A(w(9, 'emperor') - .05, 'pop', .5, .9); q.tick(w(9, 'campaign'), 3, .12, 'tap', .3, 1.1, .05); A(w(9, 'kept'), 'paper_land', .5, .9)
for i_ in range(4): q.ink(w(9, 'names') + .1 + .32 * i_, .4, 1. - .04 * i_)
A(w(9, 'stay'), 'bell', .5, .95); A(w(9, 'stay') + .05, 'shimmer', .6); q.mark(w(9, 'stay'), .5); q.star(w(9, 'steadfast'), .3)
CUES, HITS = q.done()
frame, DUR, OFF, T0 = X.frame, X.DUR, 0., X.T0
if 'mixer' in sys.modules: more_sounds(sys.modules['mixer'])

# =============================================================== the score: C minor (marimba beads, cellos, violas) → silence → C major once, at "POOR MAN"
import numpy as np
#      bass     cello pair       viola pair       violin pair          (A#=Bb, D#=Eb, G#=Ab)
CH = {'Cm': ('C2', ('C3', 'G3'), ('D#4', 'G4'), ('C5', 'D#5')), 'Fm': ('F2', ('F3', 'C4'), ('G#3', 'C4'), ('F4', 'G#4')), 'Gm': ('G1', ('G2', 'D3'), ('A#3', 'D4'), ('G4', 'A#4')),
      'Ab': ('G#1', ('G#2', 'D#3'), ('C4', 'D#4'), ('G#4', 'C5')), 'Bb': ('A#1', ('A#2', 'F3'), ('D4', 'F4'), ('A#4', 'D5')), 'G': ('G1', ('G2', 'D3'), ('B3', 'D4'), ('G4', 'B4')),
      'C': ('C2', ('C3', 'G3'), ('E4', 'G4'), ('C5', 'E5')), 'C5': ('C2', ('C3', 'G3'), ('G3', 'C4'), ('G4', 'C5')), 'Eb': ('D#2', ('D#3', 'A#3'), ('G3', 'A#3'), ('D#4', 'G4'))}
MM = {'Cm': ('C4', 'D#4', 'G4', 'C5', 'D#5', 'G5'), 'Fm': ('F4', 'G#4', 'C5', 'F5', 'G#5', 'C6'), 'Gm': ('G4', 'A#4', 'D5', 'G5', 'A#5', 'D6'), 'Ab': ('G#4', 'C5', 'D#5', 'G#5', 'C6', 'D#6'),
      'Bb': ('A#4', 'D5', 'F5', 'A#5', 'D6', 'F6'), 'G': ('G4', 'B4', 'D5', 'G5', 'B5', 'D6'), 'C': ('C4', 'E4', 'G4', 'C5', 'E5', 'G5'), 'C5': ('C4', 'G4', 'C5', 'G5', 'C6', 'G6')}


def pad(s, t0, t1, chs, v=.2, lay='bcvl', v1=None, att=.9):
    """A slow string chord (bass, cello, viola, violin) for each chord in chs, shared out over [t0, t1]; v glides to v1."""
    n = len(chs); v1 = v if v1 is None else v1
    for i, ch in enumerate(chs):
        a, b = t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n; vv = v + (v1 - v) * i / max(1, n - 1); d = b - a + .45; bs, ce, va, vl = CH[ch]
        if 'b' in lay: s.play('bass', bs, a, d, vv * .8, att, 1.2)
        if 'c' in lay: [s.play('cello', nn, a, d, vv, att, 1.2) for nn in ce]
        if 'v' in lay: [s.play('viola', nn, a, d, vv * .85, att, 1.2) for nn in va]
        if 'l' in lay: [s.play('violin', nn, a, d, vv * .7, att + .2, 1.3) for nn in vl]


def tune(s, t, notes, v=.3, inst='glock', beat=.5):
    """One melody, [(note, beats)]; None is a rest."""
    for nn, d in notes:
        if nn: s.play(inst, nn, t, d * beat + .2, v, .003, .5 if inst == 'glock' else .3)
        t += d * beat


def cline(s, t, notes, v=.3, beat=.8):
    """The solo cello: long breaths, [(note, beats)]; None is a rest."""
    for nn, d in notes:
        if nn: s.play('cello', nn, t, d * beat + .2, v, .35, .8)
        t += d * beat


def beads(s, t0, t1, chs, v=.2, step=.5, bar=4, pat=(0, 3, 2, 4, 1, 5, 3, 2), pz=True):
    """The marimba as beads on a wire: one note every step, drawn from the chord of the bar; a pizzicato bass on each bar's first beat."""
    i = 0; t = t0; r = np.random.default_rng(int(t0 * 10))
    while t < t1:
        ch = chs[(i // bar) % len(chs)]; n = i % bar
        if pz and n == 0: s.play('bass_pizz', CH[ch][0], t, .9, v * 1.4)
        s.play('marimba', MM[ch][pat[i % len(pat)]], t + r.uniform(-.008, .008), .5, v * (1. if n else 1.2)); i += 1; t += step


def beat_(s, t0, t1, p, v=.2, note='C2'):
    """A plain heartbeat on the timpani: two beats, a rest."""
    t = t0; r = np.random.default_rng(int(t0))
    while t < t1: s.timp(t, v, note); s.timp(t + .22 + r.uniform(-.015, .015), v * .7, note); t += p * (1 + r.uniform(-.02, .02))


BEAD = (('G5', 1), ('C6', 1), ('D#6', 1), ('G6', 2), (None, 1)); BEAD2 = (('D#6', 1), ('C6', 1), ('G5', 2), ('A#5', 1), ('C6', 3), (None, 1))


def score(s):
    # 1 · it leaked, in three: a bare fifth, then the beads begin
    s.timp(.2, .6, 'C2'); pad(s, .4, 4.2, ('C5',), .14, 'bc', None, 1.4); tune(s, 4.6, BEAD, .22, 'marimba', .45); pad(s, 4.3, 24.2, ('Cm', 'Ab', 'Fm', 'G'), .2, 'bcv', .26); beads(s, 8.4, 24.2, ('Cm', 'Ab', 'Fm', 'G'), .2, .5)
    cline(s, 13.0, (('G3', 3), ('F3', 2), ('D#3', 6)), .22); pad(s, 24.3, 28.1, ('Cm',), .16, 'bc', None, 1.); s.timp(tc_, .85, 'C2'); s.play('bass', 'C2', tc_, 3., .55, .02, 1.3); pad(s, tc_, 29.8, ('Cm',), .22, 'bcv', None, .3)
    # 2 · the plan: the beads again, brighter
    beads(s, 30.0, 44.0, ('Cm', 'Bb', 'Ab', 'Bb'), .22, .5); pad(s, 29.9, 44.0, ('Cm', 'Bb', 'Ab', 'Bb'), .2, 'bcvl', .24); tune(s, 36.3, BEAD2, .2, 'marimba', .45); pad(s, 44.0, 52.4, ('Fm', 'Cm', 'G'), .18, 'bcv', .22)
    tune(s, w(2, 'subscribe') + .1, (('G6', 1), ('C7', 3)), .16, 'glock', .5); pad(s, 52.8, 58.3, ('Cm', 'G'), .2, 'bcv', .26); beads(s, 54.6, 58.3, ('Cm', 'G'), .24, .32, 4, (0, 2, 4, 5, 3, 1))
    # 3 · column one: forced from you
    pad(s, 58.4, 69.0, ('Cm', 'Fm', 'Cm'), .18, 'bcv'); beads(s, 63.9, 68.8, ('Cm',), .14, .6, 4); s.timp(w(3, 'column'), .5, 'C2'); beads(s, 69.4, 84.0, ('Cm', 'Fm', 'Gm', 'Cm'), .22, .6); pad(s, 69.0, 84.0, ('Cm', 'Fm', 'Gm', 'Cm'), .2, 'bcvl', .26)
    s.timp(tt3, .85, 'C2'); s.play('bass', 'C2', tt3, 3., .5, .02, 1.3); pad(s, 85.0, 98.4, ('Fm', 'Cm', 'G'), .18, 'bcv', .24); cline(s, 86.2, (('G3', 3), ('F3', 2), ('D#3', 5)), .26); beads(s, 91.0, 98.4, ('Cm', 'G'), .16, .75)
    # 4 · column two: filched away (small, quick, barely felt)
    pad(s, 98.4, 112.0, ('Fm', 'Cm'), .14, 'bcv', .18); beads(s, 99.6, 131.0, ('Fm', 'Cm', 'Bb', 'Cm'), .13, .9, 4, (0, 2, 4, 1, 5, 3)); pad(s, 112.0, 131.5, ('Cm', 'Bb', 'Fm', 'Cm'), .16, 'bcv', .2); s.play('marimba', 'G6', w(4, 'away') + .1, .6, .3)
    cline(s, 120.0, (('G3', 2), ('F3', 2), ('D#3', 6)), .22); s.timp(tg4, .75, 'C2'); s.play('bass', 'C2', tg4, 3., .5, .02, 1.3); pad(s, 132.6, 138.9, ('Fm', 'G'), .18, 'bcv', .22)
    # 5 · column three: slipped
    pad(s, 139.0, 151.0, ('Cm', 'Gm', 'Ab', 'G'), .2, 'bcvl', .27); beads(s, 143.3, 151.0, ('Cm', 'Gm'), .2, .45); cline(s, 140.2, (('G3', 3), ('A#3', 2), ('G3', 5)), .26); [s.play('trem', nn, 151.0, 4.5, .18, 1.2, .8) for nn in ('G3', 'D4')]
    pad(s, 151.0, 156.0, ('Fm', 'Cm'), .22, 'bcv', .3); s.timp(tcr, .9, 'C2'); s.play('bass', 'C2', tcr, 3., .6, .02, 1.3); pad(s, 157.8, 168.8, ('Cm', 'Ab', 'Fm', 'G'), .2, 'bcvl', .3); beads(s, 162.6, 168.8, ('Ab', 'Fm', 'G'), .22, .4, 4, (0, 2, 3, 5, 4, 1))
    pad(s, 168.9, 173.6, ('Gm', 'G'), .22, 'bcv', .3); beat_(s, 170.5, 173.6, .7, .22, 'C2'); pad(s, 173.7, 177.6, ('C5',), .14, 'bc', None, 1.2)
    # 6 · what has already passed: music stops for a second before "dying daily"
    pad(s, 178.4, 183.2, ('Cm',), .16, 'bc', None, 1.2); pad(s, 183.2, 191.3, ('Ab', 'Fm', 'Cm'), .17, 'bcv', .2); beads(s, 184.6, 191.2, ('Ab', 'Fm', 'Cm'), .13, .75)
    s.timp(td1, .9, 'C2'); s.play('bass', 'C1', td1, 4., .6, .02, 1.5); pad(s, 192.9, 197.0, ('Cm',), .2, 'bcv', None, .08); s.timp(td2, .95, 'C2'); beat_(s, 195.7, 199.0, 1.1, .2, 'C2')
    pad(s, 197.1, 201.0, ('Fm', 'Cm'), .22, 'bcv', .26); cline(s, 197.4, (('G3', 3), ('F3', 2), ('D#3', 4)), .26); s.timp(tm6, .9, 'C2'); s.play('bass', 'C2', tm6, 3., .6, .02, 1.3)
    for i_ in range(8): s.play('marimba', ('C5', 'D#5', 'G5', 'C6', 'D#6', 'G6', 'C7', 'D#7')[i_], w(6, 'major') + .05 + .125 * i_, .4, .26)
    pad(s, 201.4, 203.2, ('Cm', 'G'), .2, 'bcv', .26); s.timp(ta6, 1., 'C1'); s.play('bass', 'C1', ta6, 6., .7, .02, 1.5); pad(s, 203.5, 209.0, ('Cm',), .22, 'bc', None, .5); [s.play('trem', nn, 205.0, 4.5, .18, 1.2, .8) for nn in ('G3', 'D4')]
    for i_ in range(8): s.play('marimba', ('G5', 'F5', 'D#5', 'D5', 'C5', 'A#4', 'G#4', 'G4')[i_], w(6, 'year') + .26 * i_ + .2, .6, .24)
    pad(s, 209.2, 217.2, ('Fm', 'Cm', 'Gm', 'Cm'), .2, 'bcv', .24); cline(s, 211.0, (('G3', 3), ('G#3', 2), ('G3', 5)), .22); pad(s, 217.3, 222.0, ('Ab', 'Bb', 'Cm'), .22, 'bcvl', .3); tune(s, w(6, 'time', 2) + .05, (('G6', 1), ('C7', 4)), .24, 'glock', .6)
    cline(s, 222.5, (('G3', 3), ('G#3', 2), ('G3', 4)), .24); pad(s, 222.0, 227.4, ('Fm', 'Cm'), .2, 'bcv', .24)
    t_ = 227.9
    for i_ in range(15): s.play('marimba', ('C5', 'G5', 'D#5', 'C6', 'G5', 'D#6')[i_ % 6], t_, .4, .2 + .01 * i_); t_ += max(.14, .5 - .026 * i_)
    pad(s, 227.4, 232.8, ('Cm', 'Gm', 'G'), .2, 'bcv', .3); s.timp(w(6, 'speeds') - .1, .6, 'C2', roll=1.0)
    # 7 · the confession: still small, minor; the Gold Break at POOR MAN
    pad(s, 233.4, 240.3, ('Gm', 'Cm'), .17, 'bcv', .2); beads(s, 234.8, 240.3, ('Gm', 'Cm'), .12, .75); pad(s, 240.4, 247.0, ('Cm', 'Fm', 'Cm', 'G'), .17, 'bcv', .22); cline(s, 241.0, (('G3', 3), ('F3', 2), ('G3', 3), ('D#3', 4)), .24)
    pad(s, 247.1, 256.8, ('Cm', 'Gm', 'Fm'), .2, 'bcv', .26); beads(s, 251.2, 256.7, ('Fm', 'Cm'), .18, .5, 4, (0, 2, 4))
    for nm_, nn in (('what', 'G4'), ('cause', 'A#4'), ('manner', 'C5')): s.play('marimba', nn, w(7, nm_, 2 if nm_ == 'what' else 1) + .02, .6, .3)
    pad(s, 256.8, 259.6, ('Fm', 'Ab', 'G'), .22, 'bcvl', .34, .5); s.timp(tbg - 1.4, .55, 'C2', roll=1.3)
    s.timp(tbg, 1., 'C2'); s.play('bass', 'C2', tbg, 6., .7, .02, 1.5); pad(s, tbg, tbg + 4.0, ('C',), .34, 'bcvl', None, .08); tune(s, tbg + .2, (('G5', 1), ('C6', 1), ('E6', 1), ('G6', 1), ('C7', 4)), .24, 'glock', .6)
    pad(s, tbg + 4.0, 270.0, ('Cm', 'Fm', 'Gm', 'Cm'), .2, 'bcv', .24); beads(s, 265.9, 270.0, ('Gm', 'Cm'), .14, .6); pad(s, 270.1, 276.0, ('Fm', 'G', 'Cm'), .2, 'bcv', .26); cline(s, 270.6, (('G3', 3), ('F3', 2), ('D#3', 5)), .26)
    # 8 · the dregs of the cask, and you
    pad(s, 275.9, 283.0, ('C5',), .14, 'bc', None, 1.4); cline(s, 278.4, (('G3', 4), ('D#3', 3), ('F3', 3), ('C3', 6)), .26); pad(s, 284.4, 291.0, ('Ab', 'Fm', 'Cm'), .18, 'bcv', .22); beads(s, 285.0, 291.0, ('Ab', 'Fm', 'Cm'), .15, .7)
    pad(s, 291.0, 298.4, ('Cm', 'Gm'), .15, 'bc', .18); [s.play('bass', nn, 292.0 + 1.9 * i_, 2.4, .35, .6, 1.4) for i_, nn in enumerate(('C2', 'A#1', 'G#1', 'G1'))]; s.timp(td8, .9, 'C2'); s.play('bass', 'C1', td8, 6., .7, .02, 1.5)
    pad(s, 298.5, 305.0, ('Gm', 'C5'), .13, 'bc', .1); s.play('marimba', 'C5', w(8, 'slight'), .6, .2); s.timp(w(8, 'vile') - .05, .6, 'G1'); pad(s, 305.0, 310.0, ('Cm',), .2, 'bcv', .24); [s.play('trem', nn, 305.4, 4., .16, 1.2, .8) for nn in ('G3', 'D4')]
    tune(s, w(8, 'drained') + .1, (('G6', 1),), .14, 'glock', .6); pad(s, 310.0, 313.6, ('Fm', 'G'), .18, 'bcv', .22); pad(s, 313.6, 322.5, ('Cm', 'Ab', 'Bb', 'G'), .2, 'bcvl', .26)
    for nm_, nn in (('taken', 'G5'), ('filched', 'A#5'), ('slipped', 'C6')): s.play('marimba', nn, w(8, nm_) + .02, .6, .3)
    beads(s, 319.0, 322.5, ('Cm', 'G'), .16, .5, 4, (0, 2, 4, 5)); pad(s, 322.5, 325.2, ('G',), .22, 'bcv', .32, .5); s.timp(325.2, 1., 'C2'); s.play('bass', 'C2', 325.2, 5., .65, .02, 1.5); pad(s, 325.2, 328.6, ('C5',), .26, 'bcvl', None, .12)
    tune(s, 325.3, (('C6', 1), ('G6', 2)), .22, 'glock', .5); tune(s, w(8, 'january') + .05, (('C7', 4),), .2, 'glock', .6)
    # 9 · send it, next, goodbye
    pad(s, 328.4, 333.4, ('Cm', 'Gm'), .16, 'bcv', .2); pad(s, 333.5, 341.6, ('Ab', 'Bb', 'Cm', 'G'), .2, 'bcvl', .24); beads(s, 334.0, 341.6, ('Ab', 'Bb', 'Cm', 'G'), .18, .5); tune(s, 336.0, BEAD, .18, 'marimba', .45)
    pad(s, 341.7, 345.8, ('Ab', 'Fm', 'G'), .19, 'bcv', .24); cline(s, 342.0, (('G3', 3), ('F3', 2), ('D#3', 4)), .24); pad(s, 345.9, 347.4, ('Cm',), .18, 'bc'); pad(s, 347.5, 353.5, ('Ab', 'Bb', 'Cm'), .2, 'bcv', .24); tune(s, 349.6, BEAD2, .16, 'marimba', .45)
    pad(s, 353.6, 360.4, ('Cm', 'Ab', 'Bb', 'G'), .22, 'bcvl', .27); beads(s, 355.0, 360.2, ('Cm', 'Ab', 'Bb', 'G'), .15, .5); tf = w(9, 'stay'); s.timp(tf - 1.0, .5, 'C2', roll=.95); s.timp(tf, .85, 'C2'); pad(s, tf - .05, DUR + .8, ('C5',), .34, 'bcvl', None, .12); tune(s, tf + .3, (('G6', 3), ('C7', 5)), .2, 'glock', .7)
if __name__ == '__main__': X.main(globals())
