"""'Rome Went Wild Every December. Seneca Wrote This.' · f10, 16:9, narrated by Jett (25/12/2026).
The symbol: the carbonised loaf of Pompeii. It sits in the middle of a full table, alone on an empty one at eleven at night, and at the end it breaks into gold: one wedge for each day marked in January.
Transitions new in this film: calendar_flip, tablecloth_pull, candle_light, bread_break, glass_fill, sundial_sweep. Objects new in kit.py: bread, glass_cup, sundial, jan_cal.
python3 sheet.py f10_december folha.png 1,3,5 4 .25   ·   python3 tools/audit.py f10_december   ·   VSCO=... tools/finish.sh f10_december <dir>"""
import json, math, sys
from film import *
import exile as E
X = Film('f10_december', {1: .40, 2: 36.89, 3: 74.71, 4: 118.80, 5: 156.29, 6: 199.18, 7: 239.37, 8: 286.90, 9: 327.11}, 354.7); w, em = X.w, X.em
N = lambda q, s: F(nr(q), s)
FL = lambda s, it=True: F(fell(it), s)
EDIT = []; STILL = []; WHITE = (244, 240, 230)


def seq(k, word, n, occ=1):
    """Times of n words said one after another, starting with the occ-th `word` of block k."""
    ws = X._w[k]; i = [j for j, q in enumerate(ws) if q[0] == word][occ - 1]; return [X.T0[k] + q[1] for q in ws[i:i + n]]


def hl(c, s, size, x, y, t, t0, wt=790, anchor='l', seed=5, dh=.12, **k):
    """A word on paper with the highlighter swiping under it on the beat."""
    f = N(wt, size); wd = f.measureText(s); x0 = x if anchor == 'l' else x - wd / 2; kk = eio(prog(t, t0 + dh, .32))
    if kk > 0: marker(c, x0 - 14, x0 + wd + 14, y - size * .36, size * .92, kk, seed)
    em(c, s, size, x, y, t, t0 - .05, w_=wt, anchor=anchor, **k)


def row(c, t, y, parts, gap=30):
    """A row of key words, centred, each landing on its own word. parts = (text, size, weight or 'fell', time, kwargs)."""
    fs = [F(fell(k.get('it', False)), sz) if wt == 'fell' else F(nr(wt), sz) for (s_, sz, wt, t0, k) in parts]; ws = [f.measureText(p[0]) for f, p in zip(fs, parts)]; x = CX - (sum(ws) + gap * (len(parts) - 1)) / 2
    for (s_, sz, wt, t0, k), wd in zip(parts, ws): em(c, s_, sz, x, y, t, t0, w_=wt, anchor='l', **k); x += wd + gap


def clay(c, x, y, s=1., a=1., rot=0.):
    """A little clay doll (a sigillum) with its feet at (x, y)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.drawOval(skia.Rect(-38, -8, 44, 12), P((40, 26, 10), .35 * a, MaskFilter=blur(6)))
    p = skia.Path(); p.moveTo(-28, 0); p.cubicTo(-32, -60, -20, -92, -11, -104); p.lineTo(11, -104); p.cubicTo(20, -92, 32, -60, 28, 0); p.close(); body = (226, 196, 150)
    c.drawPath(p, P(body, a)); c.drawPath(p, stroke(INK, a, 4)); c.drawCircle(0, -128, 23, P(body, a)); c.drawCircle(0, -128, 23, stroke(INK, a, 4)); c.drawLine(-15, -88, 15, -88, stroke(INK, .6 * a, 3)); [c.drawLine(q * 8, -72, q * 10, -26, stroke(INK, .4 * a, 2.4)) for q in (-1, 0, 1)]
    c.drawCircle(-8, -132, 2.8, P(INK, a)); c.drawCircle(8, -132, 2.8, P(INK, a)); c.restore()


def pilleus(c, x, y, s=1., a=1., rot=0., gold=0.):
    """The felt cap of a freed slave, (x, y) = the middle of its brim."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); p = skia.Path(); p.moveTo(-72, 0); p.cubicTo(-72, -80, -32, -140, 30, -152); p.cubicTo(54, -148, 64, -128, 54, -112); p.cubicTo(68, -70, 74, -30, 72, 0); p.quadTo(0, 30, -72, 0); p.close()
    c.drawOval(skia.Rect(-80, 6, 90, 34), P((40, 26, 10), .3 * a, MaskFilter=blur(8))); c.drawPath(p, P(mix((240, 230, 206), GOLD2, gold), a)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for i in range(16): u = i / 15; c.drawLine(-80 + 160 * u, -160, -100 + 190 * u, 10, stroke(INK, .10 + .22 * u, 2.2))
    c.restore(); c.drawPath(p, stroke(INK, a, 5)); c.drawOval(skia.Rect(-72, -12, 72, 14), stroke(INK, .7 * a, 3.4)); c.restore()


def bust(c, x, y, hh, a=1., rot=0.):
    """The marble head on the table (Pseudo-Seneca, a museum cut-out); (x, y) is its middle."""
    put_cut(c, sticker('head', hatch=.3), x, y, hh, rot)


# =============================================================== 1 · Rome, every December
def s1a(t):
    """Frame 0 is the thumbnail: DECEMBER = A YEAR. beside the loaf of Pompeii. The hit at 0.2 s: the loaf jumps and the highlighter swipes."""
    sf, c = sheet_bg(2); hit = .2; z = 1 + (.07 * math.exp(-(t - hit) * 7) if t >= hit else 0); put_cut(c, sticker('bread_real', .9, .22, 1.1, 22), 1560, 540, 640 * z, -3 + 1.5 * math.sin(t * .9))
    kk = eio(prog(t, hit, .45)); f = N(800, 150); wd = f.measureText('A YEAR.'); (marker(c, 134 - 14, 134 + wd + 14, 760 - 54, 150, kk, 6) if kk > 0 else None)
    em(c, 'DECEMBER', 138, 130, 430, t, -1, w_=800, anchor='l'); em(c, '=', 150, 134, 600, t, -1, w_='fell', it=False, anchor='l'); em(c, 'A YEAR.', 150, 134, 760, t, -1, w_=800, anchor='l')
    if t >= hit: c.drawRect(skia.Rect(0, 0, W, H), P((255, 214, 120), .38 * math.exp(-(t - hit) * 8), BlendMode=skia.BlendMode.kPlus))
    return out(sf)


def s1b(t):
    sf, c = sheet_bg(3); ts, tw, tt = w(1, 'seneca'), w(1, 'wrote'), w(1, 'this'); u = eo(prog(t, ts - .6, .7)); print_on(c, 'seneca_rubens.jpg', 1430, 545 + (1 - u) * 90, 600, 1.8 - (1 - u) * 5, u)
    hl(c, 'Seneca', 150, 134, 340, t, ts - .02); em(c, 'sat down', 80, 134, 450, t, w(1, 'sat') - .05, w_='fell', it=True, anchor='l')
    sheet(c, 560, 780, 800, 250, -1.6, eo(prog(t, tw - .5, .4)))
    for i in range(4): k = eio(prog(t, tw + .05 + i * .16, .5)); (c.drawLine(-340, -66 + i * 44, -340 + (560 if i < 3 else 300) * k, -66 + i * 44 + 3 * math.sin(i * 3 + k * 9), stroke(INK, .85, 4.4)) if k > 0 else None)
    c.restore(); em(c, 'and wrote this.', 80, 134, 570, t, tw - .08, w_='fell', it=True, anchor='l'); return out(sf)


def s1c(t):
    sf, c = sheet_bg(4); st = seq(1, 'it', 17, 2); quote(c, ['It is the month of December,', 'and yet the city is at this very', 'moment in a sweat.'], CX, 400, 108, t, st, INK, gold=('december', 'sweat'))
    ts = w(1, 'sweat')
    if t > ts:
        r = np.random.default_rng(5)
        for i in range(9): x0, v, d = 1010 + r.uniform(-10, 270), r.uniform(280, 520), r.uniform(0, .5); q = t - ts - d; (c.drawOval(skia.Rect(x0 - 6, 640 + v * q * q * .9, x0 + 6, 672 + v * q * q * .9), P((120, 150, 190) if False else (232, 196, 90), .75 * (1 - clamp(q / 1.4)))) if 0 < q < 1.4 else None)
    cite(c, 'Seneca, Letter 18.1', t, w(1, 'it', 2) + .3, CX, 950); return out(sf)


def s1d(t):
    sf, c = sheet_bg(5); ts = w(1, 'saturnalia'); u = eo(prog(t, ts - .8, .7)); print_on(c, 'fresco_table.jpg', 1470, 560 + (1 - u) * 60, 760, -1.2, u)
    stamp(c, 'SATURNALIA', N(800, 118), 590, 480, t, ts - .06, INK, 1., -3, 0.); em(c, "Rome's own winter festival", 66, 134, 620, t, w(1, 'festival') - .6, w_='fell', it=True, anchor='l'); return out(sf)


def s1e(t):
    sf, c = sheet_bg(6); tc, tw_, tg, tcl, tf = w(1, 'courts'), w(1, 'work'), w(1, 'candles'), w(1, 'clay'), w(1, 'figures')
    f = N(780, 150); em(c, 'courts', 150, 134, 330, t, tc - .05, w_=780, anchor='l'); k = eio(prog(t, tc + .25, .22)); strike(c, 120, 140 + f.measureText('courts') + 20, 330 - 50, k, 14); em(c, 'work', 150, 134, 520, t, tw_ - .05, w_=780, anchor='l'); strike(c, 120, 140 + f.measureText('work') + 20, 520 - 50, eio(prog(t, tw_ + .25, .22)), 14)
    c.drawLine(900, 840, 1800, 840, stroke(INK, .9, 6)); [c.drawLine(x, 846, x - 40, 880, stroke(INK, .2, 2.4)) for x in range(940, 1800, 36)]
    for i, tt in enumerate((w(1, 'gifts'), w(1, 'of', 3), tg)): candle(c, 1000 + i * 150, 840, 150 + 30 * (i % 2), eo(prog(t, tt + .05, .3)), 1., t, False)
    for i, tt in enumerate((tcl, tf, w(1, 'children'))):
        q = t - tt
        if q > -.05: y = lerp(300, 840, clamp((q + .05) / .3) ** 2) - (46 * abs(math.sin(clamp((q - .25) / .4) * math.pi)) if q > .25 else 0); clay(c, 1400 + i * 130, y, 1.1, clamp((q + .05) * 12), (1 - clamp(q / .5)) * (-12 + 24 * i))
    em(c, 'little clay figures', 66, 1300, 220, t, tcl - .1, w_='fell', it=True); return out(sf)


def toga_path():
    q = skia.Path(); q.moveTo(-330, -170); q.quadTo(0, -250, 330, -170); q.cubicTo(370, 40, 290, 200, 210, 250); q.quadTo(105, 310, 0, 250); q.quadTo(-105, 310, -210, 250); q.cubicTo(-290, 200, -370, 40, -330, -170); q.close(); return q


def tunic_path():
    q = skia.Path(); q.moveTo(-84, -230); q.lineTo(-262, -150); q.lineTo(-196, -52); q.lineTo(-116, -92); q.lineTo(-136, 250); q.lineTo(136, 250); q.lineTo(116, -92); q.lineTo(196, -52); q.lineTo(262, -150); q.lineTo(84, -230); q.quadTo(0, -170, -84, -230); q.close(); return q


def s1f(t):
    sf, c = sheet_bg(7); tt, tp = w(1, 'toga'), w(1, 'party'); ku = eo(prog(t, tp - .15, .4)); kk = ei(clamp((t - tt) / .55))
    for nm in ('toga', 'tunic'):
        if nm == 'toga': q, sx, sy, rot, al, col = toga_path(), 560 - 900 * kk, 560 - 420 * kk + 12 * math.sin(t * 1.3), -50 * kk + 1.5 * math.sin(t * 1.2), 1 - kk, (244, 238, 224)
        else: q, sx, sy, rot, al, col = tunic_path(), 1360, 560 + (1 - ku) * 60, 0, ku, GOLD2
        if al <= 0: continue
        c.save(); c.translate(sx, sy); c.rotate(rot); sh = skia.Path(q); sh.offset(12, 20); c.drawPath(sh, P((40, 26, 10), .35 * al, MaskFilter=blur(16))); c.drawPath(q, P(col, al)); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
        if nm == 'toga':
            for i in range(-5, 6): p_ = skia.Path(); p_.moveTo(i * 55, -230); p_.quadTo(i * 95 - 30, 20, i * 82, 300); c.drawPath(p_, stroke(INK, .36 * al, 2.6))
        else:
            for g in (-1, 1): c.drawLine(g * 50, -190, g * 56, 250, stroke(INK, .75 * al, 7))
            c.drawRect(skia.Rect(-150, 20, 150, 56), P(INK, .85 * al)); c.drawRect(skia.Rect(-30, 14, 30, 62), P((250, 218, 120), al)); c.drawRect(skia.Rect(-30, 14, 30, 62), stroke(INK, al, 4))
            for i in range(12): u = i / 11; c.drawLine(-140 + 280 * u, -230, -150 + 300 * u, 260, stroke(INK, .10 * al, 2.2))
        c.restore(); c.drawPath(q, stroke(INK, al, 5)); c.restore()
    if ku > .6: sparkle(c, 1360 + 270, 380, 34, ku, t * .5, HI, True)
    em(c, 'toga', 120, 560, 940, t, tt - .1, w_=780, out_=tt + .5); em(c, 'party clothes', 120, 1360, 940, t, tp - .05, w_=780); return out(sf)


def s1g(t):
    sf, c = sheet_bg(8); te, tf, tcap, ts = w(1, 'everyone'), w(1, 'felt'), w(1, 'cap'), w(1, 'slave')
    for i, (xx, hh) in enumerate(((430, 520), (960, 600), (1490, 520))):
        tt = (te, tf, tcap)[i] + .05; bust(c, xx, 600, hh, 1., (-3, 2, 4)[i]); q = t - tt
        if q > -.4: y = lerp(-60, 600 - hh * .50 + 62, clamp((q + .4) / .4) ** 2.2); c.save(); pilleus(c, xx + 4, y, .78 + .1 * (i == 1), clamp((q + .4) * 6), -4 + 8 * i, 0); c.restore()
    em(c, 'felt cap', 70, 960, 960, t, tf - .1, w_='fell', it=True); em(c, 'of a freed slave', 66, 960, 1040, t, w(1, 'freed') - .1, w_='fell', it=True); return out(sf)


def s1h(t):
    sf, c = sheet_bg(9); td = w(1, 'days'); f = N(800, 250); em(c, 'FOR DAYS.', 250, CX, 520, t, w(1, 'for', 3) - .1, w_=800); k = prog(t, td - .2, 1.5); tally(c, 560, 830, 17, k, 1.0, INK, (226, 178, 52), 48, 3); return out(sf)


def s1i(t):
    sf, c = sheet_bg(2); tm, tn, ty = w(1, 'month', 2), w(1, 'now'), w(1, 'year'); k1 = 1 - eio(prog(t, tn - .5, .5)); a1 = eo(prog(t, w(1, 'once') - .05, .5))
    jan_cal(c, 480, 560, 620 * (.7 + .3 * k1), 470 * (.7 + .3 * k1), (), a1 * 1., a1, t, 'DECEMBER', 1, 31)
    em(c, 'someone in Rome', 84, 1400, 430, t, w(1, 'someone') - .05, w_='fell', it=True, anchor='c', out_=w(1, 'once') + .25); fo = 1 - clamp((t - w(1, 'once') - .25) / .25); fj = N(800, 200); wj = fj.measureText('JOKED,'); marker(c, 1400 - wj / 2 - 14, 1400 + wj / 2 + 14, 690 - 72, 184, eio(prog(t, w(1, 'joked') + .1, .32)), 3, a=.82 * fo) if fo > 0 else None; em(c, 'JOKED,', 200, 1400, 690, t, w(1, 'joked') - .07, w_=800, anchor='c', out_=w(1, 'once') + .25)
    em(c, 'once December', 70, 480, 220, t, w(1, 'once') - .05, w_='fell', it=True, out_=tn - .1); em(c, 'was a month', 64, 480, 930, t, tm - .05, w_='fell', it=True, out_=tn - .1)
    for j in range(12):
        tt = tn + .06 * j if j < 3 else tn + .2 + .05 * (j - 3); u = eo(prog(t, tt, .3))
        if u > 0 and t > tn - .05: jan_cal(c, 1120 + (j % 4) * 235, 190 + (j // 4) * 235, 210 * u, 180 * u, (), 1., u, t, ('JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC')[j], 4, 31)
    hl(c, 'A YEAR.', 170, 1440, 990, t, ty - .1, 800, 'c', 6); return out(sf)


EDIT += [(0, s1a, 1, None, 0, {}), (3.75, s1b, 1, None, 0, {}), (7.2, s1c, 1, cross, .4, {}), (13.3, s1d, 1, tablecloth_pull, .7, {}), (16.9, s1e, 1, None, 0, {}), (22.3, s1f, 1, None, 0, {}), (25.1, s1g, 1, None, 0, {}), (29.0, s1h, 1, None, 0, {}), (30.9, s1i, 1, None, 0, {})]

# =============================================================== shared objects for blocks 2-9
def table_top(c, x, y, wd, ht, plates=1., people=0., cups=0., bill=0., loaf=1., a=1., t=0., dark=False, life=0., empty=-1, hot=()):
    """The table seen from above: a plate and a person for each of six seats, cups, the loaf in the middle, the January bill folded under a plate. empty = the seat nobody sits in; hot = seats lit gold."""
    if a <= 0: return
    ln = (232, 188, 96) if dark else INK; c.save()
    if not dark: c.drawRect(skia.Rect(x - wd / 2 + 12, y - ht / 2 + 26, x + wd / 2 + 26, y + ht / 2 + 40), P((40, 26, 10), .42 * a, MaskFilter=blur(24)))
    r = skia.Rect(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2); c.drawRoundRect(r, 18, 18, P((38, 28, 16) if dark else (243, 231, 204), a)); c.drawRoundRect(r, 18, 18, stroke(ln, a, 6))
    for i in range(7): yy = y - ht / 2 + ht * (i + .5) / 7; c.drawLine(x - wd / 2 + 30, yy, x + wd / 2 - 30, yy + 3 * math.sin(i * 2.1), stroke(ln, .10 * a, 2.4))
    seats = [(x + wd * dx, y - ht / 2 - 58, y - ht / 2 + 78, 180) for dx in (-.30, 0, .30)] + [(x + wd * dx, y + ht / 2 + 58, y + ht / 2 - 78, 0) for dx in (-.30, 0, .30)]
    for i, (sx, sy, py_, rot) in enumerate(seats):
        kp = eo(clamp(plates * 8 - i * .8)); kc = eo(clamp(cups * 8 - i * .8)); kh = eo(clamp(people * 8 - i * .8))
        if kp > 0: c.drawCircle(sx, py_, 50 * kp, P((252, 248, 238) if not dark else (60, 44, 24), a)); c.drawCircle(sx, py_, 50 * kp, stroke(ln, a, 4)); c.drawCircle(sx, py_, 33 * kp, stroke(ln, .5 * a, 2.4))
        if kc > 0: c.drawCircle(sx + 82, py_ - 4, 17 * kc, P((232, 172, 36), a)); c.drawCircle(sx + 82, py_ - 4, 17 * kc, stroke(ln, a, 3.4))
        if i == empty:
            q = skia.Rect(sx - 44, sy - 34, sx + 44, sy + 34); c.drawRoundRect(q, 14, 14, P((255, 214, 120), .16 * a * kh) if False else P((30, 22, 12), 0)); c.drawRoundRect(q, 14, 14, stroke((232, 188, 96) if dark else (150, 110, 30), .85 * a * kh, 4, PathEffect=skia.DashPathEffect.Make([14, 12], 0)))
        elif kh > 0: person_top(c, sx, sy + (1 - kh) * (-60 if rot else 60), 1.5, a * kh, 1. if i in hot else life, dark, 0)
    if bill > 0: u = eo(bill); c.save(); c.translate(x + wd * .30 + 10, y + ht / 2 - 52 + (1 - u) * 160); c.rotate(7); c.drawRect(skia.Rect(-58, -36, 58, 40), P((252, 248, 238), a * u)); c.drawRect(skia.Rect(-58, -36, 58, 40), stroke(INK, a * u, 3.4)); [c.drawLine(-42, -18 + 14 * j, 42 - 14 * (j == 3), -18 + 14 * j, stroke(INK, .6 * a * u, 2.4)) for j in range(4)]; c.restore()
    if loaf > 0 and not dark: bread(c, x, y, min(ht * .20, 86) * (.6 + .4 * eo(loaf)), a * clamp(loaf * 2), False, 0., 0., t * 0, True)
    elif loaf > 0: lay(c, goldcut('bread_real', 1.05, .4), x, y, min(ht * .78, 300), 0., a * clamp(loaf * 2))
    c.restore()


def coin_g(c, x, y, r, a=1., rot=0., dark=False):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); ln = (255, 236, 170) if dark else INK
    if dark: light(c, 0, 0, r * 2.2, .45 * a)
    else: c.drawCircle(r * .08, r * .14, r, P((40, 26, 10), .4 * a, MaskFilter=blur(r * .10)))
    c.drawCircle(0, 0, r, P((244, 196, 70), a)); c.drawCircle(0, 0, r, stroke(ln, a, max(3, r * .07))); c.drawCircle(0, 0, r * .74, stroke(ln, .55 * a, 2.4)); c.drawLine(-r * .22, r * .3, r * .22, r * .3, stroke(ln, .8 * a, 3)); c.drawLine(0, -r * .38, 0, r * .3, stroke(ln, .8 * a, 3)); c.drawCircle(0, -r * .42, r * .12, P(ln, .8 * a)); c.restore()


def crowd(c, cx, cy, n, spread, t, a=1., life=.0, s=1.2, dark=False, seed=3):
    r = np.random.default_rng(seed)
    for i in range(n):
        an = i * 2.39996; rr = spread * math.sqrt((i + .5) / n); x_ = cx + rr * math.cos(an) + 7 * math.sin(t * 3.1 + i * 1.7); y_ = cy + rr * .72 * math.sin(an) + 7 * math.cos(t * 2.6 + i * 2.3)
        person_top(c, x_, y_, s, a, life, dark, 30 * math.sin(t * 2 + i) + r.uniform(-30, 30))


def gift(c, x, y, s=1., o=0., a=1., rot=0.):
    """A wrapped gift, (x, y) = the middle of its base; o 0..1 lifts the lid off."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.drawOval(skia.Rect(-120, 20, 140, 50), P((40, 26, 10), .35 * a, MaskFilter=blur(14)))
    c.drawRect(skia.Rect(-100, -110, 100, 30), P((226, 210, 176), a)); c.drawRect(skia.Rect(-100, -110, 100, 30), stroke(INK, a, 5)); c.drawRect(skia.Rect(-16, -110, 16, 30), P((244, 196, 70), a)); c.drawRect(skia.Rect(-16, -110, 16, 30), stroke(INK, a, 3.4))
    c.save(); c.translate(-60 * eo(o), -170 * eo(o)); c.rotate(-18 * eo(o)); c.drawRect(skia.Rect(-112, -150, 112, -106), P((236, 222, 190), a)); c.drawRect(skia.Rect(-112, -150, 112, -106), stroke(INK, a, 5)); c.drawRect(skia.Rect(-16, -150, 16, -106), P((244, 196, 70), a)); c.drawRect(skia.Rect(-16, -150, 16, -106), stroke(INK, a, 3.4))
    for g in (-1, 1): p = skia.Path(); p.moveTo(0, -150); p.cubicTo(g * 70, -230, g * 96, -160, 0, -150); c.drawPath(p, P((244, 196, 70), a)); c.drawPath(p, stroke(INK, a, 4))
    c.restore()
    if o > .3: light(c, 0, -80, 220, .6 * eo(o) * a)
    c.restore()


# =============================================================== 2 · the promise
def s2a(t):
    sf, c = sheet_bg(2); tt = w(2, 'today'); k = eo(prog(t, tt - .3, .5)); jan_cal(c, 1380, 540, 760, 640, [(25, eo(prog(t, tt + .15, .5)))], k, k, t, 'DECEMBER', 1, 31)
    hl(c, 'Today', 150, 134, 400, t, tt - .02); em(c, "it's our", 80, 134, 540, t, w(2, "it's") - .05, w_='fell', it=True, anchor='l'); hl(c, 'December.', 160, 134, 720, t, w(2, 'december') - .02, 790, 'l', 7); return out(sf)


def s2b(t):
    sf, c = sheet_bg(3); tt, tf, td = w(2, 'table'), w(2, 'family'), w(2, 'drinks'); table_top(c, CX, 540, 1200, 400, prog(t, tt - .1, .7), prog(t, tf - .1, .8), prog(t, td - .1, .8), 0., 1., 1., t)
    em(c, 'the table', 70, 380, 1000, t, tt - .05, w_='fell', it=True); em(c, 'the family', 70, CX, 1000, t, tf - .05, w_='fell', it=True); em(c, 'the drinks', 70, 1540, 1000, t, td - .05, w_='fell', it=True); return out(sf)


def s2c(t):
    sf, c = sheet_bg(4); tb, tj = w(2, 'bill'), w(2, 'january'); k = eo(prog(t, tb - .3, .5)); sheet(c, 560, 560, 560, 700, -2.4, k)
    for i in range(6): kk = eio(prog(t, tb + .05 + i * .07, .3)); (c.drawLine(-200, -240 + i * 66, -200 + (260 + 90 * ((i * 5) % 3)) * kk, -240 + i * 66, stroke(INK, .7, 4)) if kk > 0 else None)
    c.drawLine(-210, 170, 210, 170, stroke(INK, .9, 5)); c.restore()
    hl(c, 'the bill', 120, 560, 190, t, tb - .02, 790, 'c', 5); ku = eo(prog(t, tj - .3, .5)); jan_cal(c, 1380, 560, 640, 540, (), ku, ku, t, 'JANUARY', 4, 31); em(c, 'in January', 80, 1380, 960, t, tj - .05, w_='fell', it=True); return out(sf)


def s2d(t):
    sf, c = dark_bg(CX, 480, .9); tu, tq, tf = w(2, 'under'), w(2, 'quiet'), w(2, 'fear'); k = eo(prog(t, tu - .3, .6)); table_top(c, CX, 440, 900, 320, k, k, k, 0., 1., k, t, True)
    em(c, 'under all of it,', 66, CX, 130, t, tu - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'the quiet', 84, CX, 820, t, tq - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'FEAR.', 230, CX, 1020, t, tf - .02, gold=True, w_=800); dust(c, t, 40, 3, .6); return out(sf)


def s2e(t):
    sf, c = dark_bg(CX, 540, .95); tl, tg = w(2, 'lose'), w(2, 'got'); em(c, 'next year', 66, CX, 170, t, w(2, 'next') - .05, rgb=LIGHT, w_='fell', it=True)
    for i in range(5):
        x_, y_ = 500 + i * 230, 520; u = clamp((t - tl) / 1.2) if t > tl else 0; a = 1 - clamp(u * 1.5)
        if i < 3 or True: coin_g(c, x_, y_ - 160 * u ** 1.5 * (1 + .2 * i) - (30 * math.sin(t * 2 + i) if t < tl else 0), 92 * (1 - .15 * u), a * eo(prog(t, w(2, 'might') - .3 + i * .05, .4)), 8 * u * (-1) ** i, True)
    em(c, 'LOSE', 220, CX, 940, t, tl - .02, gold=True, w_=800); em(c, "what you've got", 70, CX, 780, t, w(2, 'what') - .05, rgb=LIGHT, w_='fell', it=True, out_=tl + .3); dust(c, t, 60, 4, .7); return out(sf)


def s2f(t):
    sf, c = sheet_bg(5); ts, tm = w(2, 'seneca'), w(2, 'more'); bust(c, 560, 600, 700, 1., 0.); k = eo(prog(t, tm - .2, 1.6)); n = int(20 * k)
    for i in range(n): coin_g(c, 1660 + 6 * (i % 3) - 3, 940 - i * 30, 104, 1., (i * 37) % 11 - 5)
    hl(c, 'Seneca', 130, 960, 190, t, ts - .02, 790, 'l', 4); em(c, 'MORE to lose', 100, 960, 340, t, tm - .05, w_=780, anchor='l'); return out(sf)


def s2g(t):
    sf, c = sheet_bg(6); tl, tg, tf = w(2, 'letter'), w(2, 'gives'), w(2, 'friend'); u = eo(prog(t, tl - .5, .7)); envelope(c, 600 + (1 - u) * -500, 560, 760, -5 + (1 - u) * -20, u, None, None, True)
    em(c, 'his letter', 110, 1380, 420, t, tl - .05, w_=780); em(c, 'to his friend', 78, 1380, 560, t, tf - .1, w_='fell', it=True); cite(c, 'Seneca, Letter 18', t, tl + .6, 1380, 700); return out(sf)


def s2h(t):
    sf, c = sheet_bg(7); tt, tm = w(2, 'three'), w(2, 'moves'); u = eo(prog(t, tt - .1, .4)); em(c, '3', 560, 500, 640, t, tt - .02, w_=800, gold=False); [pstar(c, 1000 + i * 250, 540, 90, eo(prog(t, tt + .15 + i * .12, .3)), t * .4, 1., True) for i in range(3)]
    hl(c, 'MOVES.', 230, CX, 930, t, tm - .02, 800, 'c', 8); return out(sf)


def card(c, x, y, t, t0, rot, label, draw, n='1'):
    k = eo(prog(t, t0 - .35, .5))
    if k <= 0: return
    sheet(c, x, y + (1 - k) * 260, 460, 640, rot, k, (252, 248, 238)); line(c, n, FL(64), -170, -250, (150, 110, 30), k); draw(c, 0, 20, k); line(c, label, N(800, 80), 0, 250, INK, k, 5); c.restore()


def s2i(t):
    sf, c = sheet_bg(8); a, b, d = w(2, 'table', 2), w(2, 'glass'), w(2, 'fear', 2)
    card(c, 400, 540, t, a, -3, 'TABLE', lambda c, x, y, k: (bread(c, x, y - 10, 110, k), None)[1], '1'); card(c, CX, 540, t, b, 1.6, 'GLASS', lambda c, x, y, k: glass_cup(c, x, y + 120, 280, .8, k, False, 0., t), '2')
    card(c, 1520, 540, t, d, 3., 'FEAR', lambda c, x, y, k: thought(c, x, y - 20, 320, 220, '?', FL(150), k, (x - 100, y + 190), INK, False, 5), '3'); return out(sf)


def s2j(t):
    sf, c = sheet_bg(2); ti, tc = w(2, 'insane'), w(2, 'completely'); em(c, 'that sounds', 80, 134, 250, t, w(2, 'sounds') - .05, w_='fell', it=True, anchor='l'); em(c, 'completely', 110, 134, 400, t, tc - .05, w_=780, anchor='l')
    stamp(c, 'INSANE.', N(800, 290), CX + 120, 760, t, ti - .05, INK, 1., -4, eo(prog(t, ti + .35, .5))); return out(sf)


def s2k(t):
    sf, c = sheet_bg(3); tt, tg = w(2, 'tired'), w(2, 'grateful'); an = .30 * eio(prog(t, tt - .2, .8)); em(c, 'December leaves you', 70, CX, 170, t, w(2, 'december', 2) - .05, w_='fell', it=True)
    balance(c, CX, 280, 470, an, False, lambda c, x, y, pw: weight(c, x, y - 40, .9, 0, 1., False, eo(prog(t, tg - .1, .4)), 'GRATEFUL'), lambda c, x, y, pw: weight(c, x, y - 60, 1.2, 0, 1., False, eo(prog(t, tt - .2, .4)), 'TIRED'))
    em(c, 'TIRED.', 130, 1540, 960, t, tt - .02, w_=800); em(c, 'grateful', 80, 400, 640, t, tg - .05, w_='fell', it=True); return out(sf)


def s2l(t):
    sf, c = sheet_bg(4); ts = w(2, 'subscribe'); k = eo(prog(t, ts - .12, .4)); pstar(c, CX, 470, 210 * (.6 + .4 * k), k, t * .3, 1., True); hl(c, 'SUBSCRIBE', 170, CX, 860, t, ts - .02, 800, 'c', 9); em(c, 'free · every Monday, Wednesday, Friday', 44, CX, 960, t, ts + .5, w_='fell', it=True); return out(sf)


def s2m(t):
    sf, c = sheet_bg(5); th, tk = w(2, 'holiday', 1), w(2, 'keep'); table_top(c, CX, 560, 1200, 400, 1., 1., 1., 0., 1., 1., t, False, .0, -1, (0, 1, 2, 3, 4, 5) if t > th else ()); em(c, 'here we', 66, 380, 150, t, w(2, 'here') - .05, w_='fell', it=True)
    hl(c, 'keep the holiday', 120, CX, 1000, t, th - .02, 790, 'c', 3); return out(sf)


def s2n(t):
    sf, c = sheet_bg(6); th = w(2, 'heads'); bust(c, 1470, 580, 760, 1.); em(c, 'and keep', 74, 134, 360, t, w(2, 'keep', 2) - .05, w_='fell', it=True, anchor='l'); em(c, 'our', 100, 134, 480, t, w(2, 'our', 2) - .05, w_=700, anchor='l'); hl(c, 'HEADS.', 250, 134, 760, t, th - .02, 800, 'l', 5); return out(sf)


EDIT += [(36.89, s2a, 1, calendar_flip, .8, {}), (39.50, s2b, 1, None, 0, {}), (42.50, s2c, 1, None, 0, {}), (44.80, s2d, 0, None, 0, {}), (47.20, s2e, 0, None, 0, {}), (51.00, s2f, 1, None, 0, {}), (54.30, s2g, 1, None, 0, {}), (56.00, s2h, 1, None, 0, {}), (58.60, s2i, 1, None, 0, {}), (62.80, s2j, 1, None, 0, {}), (65.60, s2k, 1, None, 0, {}), (68.90, s2l, 1, None, 0, {}), (70.60, s2m, 1, None, 0, {}), (72.60, s2n, 1, None, 0, {})]


# =============================================================== 3 · ten in the morning: the table
def s3a(t):
    sf, c = sheet_bg(7); tt = w(3, 'ten'); hr = lerp(7., 10., eio(prog(t, tt - .5, 1.))); k = eo(prog(t, tt - .5, .5)); sundial(c, 540, 560, 360 * (.8 + .2 * k), hr, k, False, 0., t); hl(c, '10', 330, 1000, 600, t, tt - .02, 800, 'l', 4); em(c, 'a.m.', 90, 1000, 740, t, w(3, 'morning') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s3b(t):
    sf, c = sheet_bg(8); th, tl = w(3, 'house'), w(3, 'loud'); k = eo(prog(t, th - .3, .5)); floorplan(c, 560, 560, 860, 640, k, None, k, False, 0., 2)
    for i in range(9):
        a_ = i * 2.4 + t * (.6 + .1 * (i % 3)); person_top(c, 560 + 280 * math.cos(a_ * .8 + i) * (.4 + .06 * i % .6), 560 + 210 * math.sin(a_ * 1.1 + i), 2.0, k, 0., False, 40 * math.sin(a_ * 2))
    for j in range(3):
        u = ((t - tl) * 1.1 + j / 3) % 1 if t > tl else None
        if u is not None: c.drawCircle(560, 560, 120 + 420 * u, stroke(INK, .5 * (1 - u), 6))
    em(c, 'already', 80, 1300, 380, t, w(3, 'already') - .05, w_='fell', it=True, anchor='l'); em(c, 'LOUD.', 220, 1300, 600, t + (math.sin(t * 60) * .0), tl - .02, w_=800, anchor='l'); return out(sf)


def s3c(t):
    sf, c = sheet_bg(2); tw_, to = w(3, 'two'), w(3, 'options'); hl(c, 'TWO', 250, 134, 440, t, tw_ - .02, 800, 'l', 3); hl(c, 'OPTIONS.', 250, 134, 720, t, to - .02, 800, 'l', 6)
    for g, y1 in ((-1, 380), (1, 760)): k = eio(prog(t, to + .2 + (g > 0) * .2, .5)); p = skia.Path(); p.moveTo(1470, 560); p.cubicTo(1580, 560, 1620, y1, 1800, y1); m = skia.PathMeasure(p, False); d = skia.Path(); m.getSegment(0, m.getLength() * k, d, True); c.drawPath(d, stroke(INK, 1, 12)); (c.drawCircle(1800, y1, 14 * k, P(INK, k)) if k > .98 else None)
    return out(sf)


def s3d(t):
    sf, c = sheet_bg(3); tc = w(3, 'crowd'); k = eo(prog(t, tc - .4, .5)); crowd(c, 1450, 560, 22, 340, t, k, 0.); em(c, 'become', 70, 134, 400, t, w(3, 'become') - .05, w_='fell', it=True, anchor='l'); hl(c, 'the crowd', 170, 134, 590, t, tc - .02, 790, 'l', 4); return out(sf)


def s3e(t):
    sf, c = sheet_bg(4); tc, tj = w(3, 'corner'), w(3, 'judging'); k = eo(prog(t, tc - .3, .4)); c.drawLine(1160, 160 - (1 - k) * 300, 1160, 960, stroke(INK, k, 12)); c.drawLine(1160, 960, 1800, 960, stroke(INK, k, 12)); person_top(c, 1520, 840, 2.4, k, 0.); c.save(); c.restore()
    kk = eo(prog(t, tj - .1, .4)); thought(c, 1480, 520, 520, 260, 'tsk.', FL(100), kk, (1520, 780), INK, False, 6); em(c, 'stand in', 70, 134, 340, t, w(3, 'stand') - .05, w_='fell', it=True, anchor='l'); em(c, 'the corner,', 150, 134, 520, t, tc - .05, w_=780, anchor='l'); em(c, 'judging it.', 110, 134, 700, t, tj - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s3f(t):
    sf, c = sheet_bg(5); ts, tn = w(3, 'seneca', 1), w(3, 'neither'); bust(c, 560, 580, 700, 1.); em(c, 'Seneca wants', 70, 1120, 300, t, ts - .05, w_='fell', it=True, anchor='l'); em(c, 'NEITHER.', 190, 1120, 520, t, tn - .02, w_=800, anchor='l'); k = eio(prog(t, tn + .45, .35)); strike(c, 1100, 1100 + 640, 520 - 70, k, 16, INK, 3); return out(sf)


def s3g(t):
    sf, c = sheet_bg(6); tn, tc, tu = w(3, 'not'), w(3, 'crowd', 2), w(3, 'unlike'); d0 = 0.; d1 = 660.; u1 = eio(prog(t, w(3, 'nor') - .1, 1.4)); d = lerp(60, 690, u1) if t < w(3, 'unlike') + .4 else lerp(690, 440, eio(prog(t, w(3, 'unlike') + .4, .9)))
    xa, xb = CX - d / 2, CX + d / 2; c.drawCircle(xa, 520, 290, P((226, 210, 176), .45)); c.drawCircle(xb, 520, 290, P((248, 196, 70), .35)); c.drawCircle(xa, 520, 290, stroke(INK, 1, 7)); c.drawCircle(xb, 520, 290, stroke((150, 100, 14), 1, 7))
    em(c, 'THE CROWD', 70, CX - 400, 170, t, tc - .5, w_=780); em(c, 'YOU', 70, CX + 400, 170, t, tn - .2, w_=780); em(c, 'not like the crowd in all ways', 64, CX, 960, t, tn - .05, w_='fell', it=True, out_=w(3, 'nor') - .1); em(c, 'nor in all ways unlike them', 64, CX, 960, t, w(3, 'nor') - .05, w_='fell', it=True); return out(sf)


def s3h(t):
    sf, c = sheet_bg(7); ts, te, tl = w(3, 'sit'), w(3, 'eat'), w(3, 'laugh'); table_top(c, CX, 560, 1100, 380, prog(t, ts - .2, .5), 0., prog(t, te - .2, .5), 0., 1. if t > te else 0., 1., t)
    k = eo(prog(t, ts - .1, .4)); person_top(c, CX, 190 + (1 - k) * -80, 1.7, k, 1.)
    em(c, 'SIT.', 110, 360, 1000, t, ts - .02, w_=800); em(c, 'EAT.', 110, CX, 1000, t, te - .02, w_=800); em(c, 'LAUGH.', 110, 1540, 1000, t, tl - .02, w_=800)
    for i in range(3):
        u = clamp((t - tl - i * .12) / .5)
        if 0 < u < 1: line(c, 'ha', F(fell(True), 70), CX + 220 + i * 110, 300 - 80 * u + (i % 2) * 40, INK, (1 - u) * eo(clamp(u * 5)))
    return out(sf)


def s3i(t):
    sf, c = sheet_bg(8); tg = w(3, 'gifts'); o = eo(prog(t, tg + .1, .5)); gift(c, 1400, 780, 1.9, o, 1., -2); em(c, 'open', 90, 134, 400, t, w(3, 'open') - .05, w_='fell', it=True, anchor='l'); hl(c, 'the gifts.', 160, 134, 600, t, tg - .02, 790, 'l', 2); return out(sf)


def s3j(t):
    sf, c = sheet_bg(2); tf, tq = w(3, 'father'), w(3, 'question'); k = eo(prog(t, tf - .3, .5)); person_top(c, 560, 640, 4., k, 0.); person_top(c, 1360, 640, 4., k, 1.)
    kk = eo(prog(t, tq - .1, .4)); thought(c, 620, 330, 420, 260, '?', FL(170), kk, (560, 560), INK, False, 3); hl(c, 'Ask your father', 100, CX, 140, t, tf - .02, 790, 'c', 6); em(c, "the question he's waited all year for", 62, CX, 960, t, tq - .05, w_='fell', it=True)
    kw = eo(prog(t, w(3, 'waited') - .1, .4)); thought(c, 1330, 370, 460, 240, '...', N(800, 120), kw, (1360, 560), INK, False, 8); return out(sf)


def s3k(t):
    sf, c = sheet_bg(3); td = w(3, 'different'); em(c, 'just do it in a', 70, CX, 220, t, w(3, 'just') - .05, w_='fell', it=True); hl(c, 'DIFFERENT', 260, CX, 640, t, td - .02, 800, 'c', 7); em(c, 'way.', 100, CX, 840, t, w(3, 'way', 2) - .05, w_='fell', it=True)
    k = eo(prog(t, td + .3, .5)); table_top(c, CX, 960, 520, 120, 1., 0., 0., 0., 0., k * .0, t) if False else None; return out(sf)


def s3l(t):
    sf, c = sheet_bg(4); st = [w(3, 'for', 2), w(3, 'one'), w(3, 'may'), w(3, 'keep'), w(3, 'holiday'), w(3, 'without'), w(3, 'extravagance')]
    quote(c, ['For one may keep holiday', 'without extravagance.'], CX, 440, 118, t, st, INK, gold=('without', 'extravagance')); cite(c, 'Seneca, Letter 18.4', t, st[0] + .3, CX, 900); return out(sf)


def s3m(t):
    sf, c = sheet_bg(5); tm, tn, th = w(3, 'show'), w(3, 'celebrating'), w(3, 'himself'); floor_ink(c, 960, 160, 1760); u = eo(prog(t, tm - .5, .5)); figure(c, 560, 960, 1.5, 0, 0, u, False, False, False, True)
    sx, sy = 560, 330; c.drawLine(sx, sy + 90, sx, sy + 300, stroke(INK, u, 10)); sheet(c, sx, sy, 560, 190, -2, u, (252, 248, 238)); c.restore()
    k1 = 1 - eio(prog(t, th - .25, .3)); k2 = eo(prog(t, th - .05, .3)); c.save(); c.translate(sx, sy); c.rotate(-2); line(c, 'NOT CELEBRATING', N(800, 58), 0, 18, INK, k1 * u); line(c, 'ME.', N(800, 110), 0, 36, INK, k2); c.restore()
    em(c, 'a show of not celebrating', 70, 1300, 400, t, tm - .05, w_='fell', it=True, anchor='l'); em(c, 'is still about', 80, 1300, 600, t, w(3, 'still') - .05, w_='fell', it=True, anchor='l'); hl(c, 'HIMSELF.', 200, 1300, 800, t, th - .02, 800, 'l', 3); return out(sf)


def s3n(t):
    sf, c = sheet_bg(6); ts, tn = w(3, 'sermon'), w(3, 'needs'); table_top(c, CX, 700, 1200, 360, 1., 1., 1., 0., 1., 1., t); k = eo(prog(t, ts - .15, .4)); thought(c, CX, 260, 760, 300, 'sermon', FL(130), k, None, INK, False, 2)
    if k > 0: strike(c, CX - 330, CX + 330, 260, eio(prog(t, ts + .35, .35)), 16, INK, 5)
    em(c, 'nobody at that table needs a', 64, CX, 90, t, w(3, 'nobody') - .05, w_='fell', it=True); return out(sf)


EDIT += [(74.71, s3a, 1, sundial_sweep, .9, dict(cx=540, cy=560)), (76.00, s3b, 1, None, 0, {}), (78.40, s3c, 1, None, 0, {}), (81.60, s3d, 1, None, 0, {}), (83.40, s3e, 1, None, 0, {}), (86.00, s3f, 1, None, 0, {}), (88.40, s3g, 1, None, 0, {}), (93.40, s3h, 1, None, 0, {}), (96.55, s3i, 1, None, 0, {}), (98.20, s3j, 1, None, 0, {}), (102.50, s3k, 1, None, 0, {}), (105.20, s3l, 1, None, 0, {}), (109.40, s3m, 1, None, 0, {}), (114.70, s3n, 1, None, 0, {})]


# =============================================================== 4 · three in the afternoon: the glass
def s4a(t):
    sf, c = sheet_bg(3); tt = w(4, 'three'); hr = lerp(12., 15., eio(prog(t, tt - .5, 1.))); k = eo(prog(t, tt - .5, .5)); sundial(c, 1470, 560, 330 * (.8 + .2 * k), hr, k, False, 0., t)
    hl(c, 'THREE', 220, 134, 560, t, tt - .02, 800, 'l', 5); em(c, 'in the afternoon', 80, 134, 700, t, w(4, 'afternoon') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s4b(t):
    sf, c = sheet_bg(4); tf, tg, t4 = w(4, 'fills'), w(4, 'glass'), w(4, 'fourth'); fl = eio(prog(t, tf - .1, 1.1)); glass_cup(c, 560, 960, 640, fl, 1., False, 0., t); k = prog(t, t4 - .3, .8); tally(c, 1100, 700, 4, k, 1.5, INK, (226, 178, 52), 60, 3)
    em(c, 'your glass', 80, 1330, 260, t, tg - .05, w_='fell', it=True); hl(c, 'FOURTH', 150, 1330, 960, t, t4 - .02, 800, 'c', 5); em(c, 'time.', 80, 1330, 1040, t, w(4, 'time') - .05, w_='fell', it=True) if False else None; return out(sf)


def s4c(t):
    sf, c = sheet_bg(5); tk = w(4, 'knew'); bust(c, 520, 600, 700, 1.); u = eo(prog(t, w(4, 'moment') - .6, .6)); put_cut(c, sticker('glass_walters', .9, .2, 1.1, 22), 1370, 560 + (1 - u) * 80, 660 * u, 3)
    em(c, 'Seneca knew', 80, 960, 160, t, w(4, 'seneca') - .05, w_=780); em(c, 'this moment too.', 76, 960, 270, t, w(4, 'moment') - .05, w_='fell', it=True); return out(sf)


def s4d(t):
    sf, c = sheet_bg(6); tm, tc = w(4, 'much'), w(4, 'courage'); k = eo(prog(t, tc - .3, .6)); bal = .22 * eio(prog(t, tc - .1, .9)); em(c, 'it shows much more', 70, CX, 150, t, w(4, 'shows') - .05, w_='fell', it=True)
    balance(c, CX, 230, 430, -bal, False, lambda c, x, y, pw: pstar(c, x, y - 70, 70, k, t * .4, 1., True), lambda c, x, y, pw: coin_g(c, x, y - 50, 40, k * .0)); hl(c, 'COURAGE', 190, CX, 1010, t, tc - .02, 800, 'c', 7); return out(sf)


def s4e(t):
    sf, c = sheet_bg(7); td, ts, tm, tr = w(4, 'dry'), w(4, 'sober'), w(4, 'drunk'), w(4, 'vomiting')
    glass_cup(c, 520, 900, 480, 0., eo(prog(t, td - .4, .5)), False, 0., t); em(c, 'DRY.', 150, 520, 290, t, td - .02, w_=800); em(c, 'SOBER.', 150, 520, 1040, t, ts - .02, w_=800)
    k = eo(prog(t, w(4, 'mob') - .3, .5)); crowd(c, 1380, 560, 16, 300, t * 2.2, k, 0., 1.4); [c.drawOval(skia.Rect(1380 + 260 * math.sin(t * 1.3 + i) - 60, 140 + i * 40 - 20, 1380 + 260 * math.sin(t * 1.3 + i) + 60, 140 + i * 40 + 20), stroke(INK, .0, 2)) for i in range(0)]
    em(c, 'the mob', 70, 1380, 200, t, w(4, 'mob') - .05, w_='fell', it=True); em(c, 'DRUNK', 110, 1380, 960, t, tm - .02, w_=800, rot=0) if False else em(c, 'DRUNK', 110, 1380, 960, t, tm - .02, w_=800); return out(sf)


def s4f(t):
    sf, c = sheet_bg(8); tw_, tv = w(4, 'wrote'), w(4, 'vomiting', 2); em(c, 'Yes.', 100, 134, 200, t, w(4, 'yes') - .05, w_=780, anchor='l'); em(c, 'He really wrote', 70, 134, 330, t, w(4, 'really') - .05, w_='fell', it=True, anchor='l')
    f = FL(250); wd = f.measureText('vomiting'); k = eio(prog(t, tv - .1, .35)); (marker(c, CX - wd / 2 - 14, CX + wd / 2 + 14, 700 - 80, 190, k, 8) if k > 0 else None); a = eo(prog(t, tv - .12, .25))
    if a > 0: line(c, 'vomiting', f, CX, 700 + (1 - a) * 30, INK, a)
    cite(c, 'Seneca, Letter 18.4', t, tv + .4, CX, 900); return out(sf)


def s4g(t):
    sf, c = sheet_bg(2); tf = w(4, 'further'); em(c, 'But then he goes', 76, 134, 400, t, w(4, 'but') - .05, w_='fell', it=True, anchor='l'); em(c, 'FURTHER.', 220, 134, 640, t, tf - .02, w_=800, anchor='l')
    k = eio(prog(t, tf, .8)); p = skia.Path(); p.moveTo(134, 800); p.lineTo(134 + 1500 * k, 800); c.drawPath(p, stroke(INK, 1, 14)); (c.drawLine(134 + 1500 * k, 800, 134 + 1500 * k - 50, 760, stroke(INK, 1, 14)) if k > .02 else None); (c.drawLine(134 + 1500 * k, 800, 134 + 1500 * k - 50, 840, stroke(INK, 1, 14)) if k > .02 else None); return out(sf)


def s4h(t):
    sf, c = sheet_bg(3); tg, ts = w(4, 'greater'), w(4, 'control'); bal = lerp(-.22, .26, eio(prog(t, tg - .1, .9))); em(c, 'it shows', 66, CX, 150, t, w(4, 'shows', 2) - .05, w_='fell', it=True)
    balance(c, CX, 230, 430, bal, False, lambda c, x, y, pw: pstar(c, x, y - 70, 60, 1., t * .4, 1., True), lambda c, x, y, pw: weight(c, x, y - 40, 1.25, 0, 1., False, eo(prog(t, tg - .2, .4))))
    hl(c, 'GREATER', 120, CX, 880, t, tg - .02, 800, 'c', 4); em(c, 'SELF-CONTROL', 130, CX, 1030, t, w(4, 'self') - .02, w_=800); return out(sf)


def s4i(t):
    sf, c = sheet_bg(4); tr, tw_ = w(4, 'refuse'), w(4, 'withdraw'); door(c, 1400, 900, 360, 620, eio(prog(t, tr - .4, .6)) * .5, False, 1.); em(c, 'WITHDRAW', 126, 134, 500, t, tw_ - .02, w_=800, anchor='l'); strike(c, 120, 120 + F(nr(800), 126).measureText('WITHDRAW') + 30, 500 - 46, eio(prog(t, tw_ + .35, .3)), 16, INK, 3); em(c, 'refuse to', 76, 134, 330, t, tr - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s4j(t):
    sf, c = sheet_bg(5); tc, td = w(4, 'crowd'), w(4, 'different'); k = eo(prog(t, w(4, 'what') - .3, .5)); crowd(c, 1150, 560, 17, 330, t, k, 0., 1.3)
    u = eio(prog(t, td - .1, .8)); gold_ = clamp(u * 2); person_top(c, 1150 + 40 * math.sin(t * 2.1), 560 + 30 * math.cos(t * 1.9), 2.2, 1., gold_, False, 0.); (light(c, 1150, 560, 200 * u, .35 * u) if u > 0 else None)
    em(c, 'do what the crowd does,', 66, 134, 330, t, w(4, 'do', 1) - .05, w_='fell', it=True, anchor='l'); hl(c, 'in a different way', 90, 134, 760, t, td - .02, 780, 'l', 6) if False else hl(c, 'DIFFERENT', 130, 134, 760, t, td - .02, 800, 'l', 6); return out(sf)


def s4k(t):
    sf, c = sheet_bg(6); tw_, te = w(4, 'walking'), w(4, 'easy'); floor_ink(c, 900, 160, 1760); door(c, 1560, 900, 300, 520, eo(prog(t, tw_, .8)), False, 1.); u = eio(prog(t, tw_ + .1, 1.7)); figure(c, lerp(560, 1500, u), 900, 1.3, 1., t * 6, 1. - clamp((u - .85) * 6), False, False, False, True)
    em(c, 'walking out of the party', 68, 134, 220, t, tw_ - .05, w_='fell', it=True, anchor='l'); hl(c, 'is EASY.', 170, 134, 420, t, te - .02, 800, 'l', 2); return out(sf)


def s4l(t):
    sf, c = sheet_bg(7); ts, ty = w(4, 'staying'), w(4, 'yourself'); floor_ink(c, 900, 160, 1760); light(c, 560, 600, 460 * eo(prog(t, ts + .4, 1.)), .5 * eo(prog(t, ts + .4, 1.))); figure(c, 560, 900, 1.5, 0, 0, 1., False, False, False, True)
    em(c, 'staying', 90, 1000, 400, t, ts - .05, w_='fell', it=True, anchor='l'); em(c, 'and staying', 70, 1000, 520, t, w(4, 'staying', 2) - .05, w_='fell', it=True, anchor='l'); hl(c, 'YOURSELF', 140, 1000, 720, t, ty - .02, 800, 'l', 4); return out(sf)


def s4m(t):
    sf, c = sheet_bg(8); th = w(4, 'hard'); k = eo(prog(t, th - .3, .4)); weight(c, 420, 760 + (1 - k) * -300, 1.9, 0, 1., False, k); hl(c, 'the HARD part.', 128, 1290, 640, t, th - .02, 800, 'c', 3); return out(sf)


def s4n(t):
    sf, c = sheet_bg(2); th, tg = w(4, 'hand'), w(4, 'glass', 2); k = eo(prog(t, th - .5, .8)); glass_cup(c, 1330, 960, 560, 1., 1., False, 0., t); hand_live(c, 1350, 520 - 260 * (1 - k), 640, 92, k, False, 'hand_reach')
    em(c, 'a hand over', 76, 134, 300, t, th - .1, w_='fell', it=True, anchor='l'); em(c, 'the glass.', 140, 134, 450, t, tg - .1, w_=780, anchor='l'); return out(sf)


def s4o(t):
    sf, c = sheet_bg(3); ts, tw_ = w(4, 'story'), w(4, 'waiting'); k = eo(prog(t, ts - .5, .5)); crowd(c, CX, 600, 9, 380, t * .5, k, .0, 1.8); person_top(c, CX, 600, 2.8, 1., 1.); kk = eo(prog(t, ts - .1, .4)); thought(c, CX, 270, 760, 280, 'a story', FL(110), kk, None, INK, False, 3)
    em(c, 'tell the', 70, 134, 960, t, w(4, 'tell') - .05, w_='fell', it=True, anchor='l'); hl(c, 'STORY', 150, 134 + 250, 960, t, ts - .02, 800, 'l', 5); em(c, 'everybody is waiting for', 62, 1100, 960, t, tw_ - .1, w_='fell', it=True, anchor='l'); return out(sf)


EDIT += [(118.80, s4a, 1, glass_fill, .9, {}), (120.30, s4b, 1, None, 0, {}), (123.40, s4c, 1, None, 0, {}), (125.65, s4d, 1, None, 0, {}), (128.30, s4e, 1, None, 0, {}), (132.70, s4f, 1, None, 0, {}), (134.80, s4g, 1, None, 0, {}), (136.90, s4h, 1, None, 0, {}), (139.00, s4i, 1, None, 0, {}), (140.55, s4j, 1, None, 0, {}), (144.30, s4k, 1, None, 0, {}), (146.55, s4l, 1, None, 0, {}), (149.15, s4m, 1, None, 0, {}), (150.60, s4n, 1, None, 0, {}), (153.00, s4o, 1, None, 0, {})]


# =============================================================== 5 · eleven at night: the strange order
def s5a(t):
    sf, c = dark_bg(CX, 560, .85); tt = w(5, 'eleven'); k = eo(prog(t, tt - .5, .6)); sundial(c, CX, 520, 340 * (.8 + .2 * k), 11., k, True, 1., t); em(c, 'ELEVEN', 200, CX, 1010, t, tt - .02, gold=True, w_=800); em(c, 'at night.', 70, CX, 120, t, w(5, 'night') - .05, rgb=LIGHT, w_='fell', it=True); dust(c, t, 40, 3, .6); return out(sf)


def s5b(t):
    sf, c = dark_bg(CX, 600, .8); ta, tf = w(5, 'asleep'), w(5, 'fear'); off = lambda i, j: (1. - eo(prog(t, ta - .8 + .06 * (i * 3 + j), .3))) if not (i == 1 and j == 1) else (1. - eo(prog(t, ta - .8 + .06 * 4, .3))) * (1 - eo(prog(t, tf - .1, .01))) + eo(prog(t, tf, .5)) * .95
    insula(c, CX, 1000, 760, 780, 3, 3, off, True, 1., (.42, .5)); em(c, "everyone's asleep", 74, 134, 300, t, w(5, "everyone's") - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'and the fear', 62, 1360, 300, t, w(5, 'and', 1) + .05 if False else tf - .45, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'comes back.', 76, 1360, 410, t, w(5, 'comes') - .05, gold=True, w_=780, anchor='l'); return out(sf)


def s5c(t):
    sf, c = dark_bg(CX, 640, .85); tj, tm, ta = w(5, 'job'), w(5, 'money'), w(5, 'january'); person_top(c, CX, 930, 3., 1., 0., True, 90)
    for (xx, yy, tt, s_, sd) in ((430, 360, tj, 'JOB', 2), (CX, 250, tm, 'MONEY', 3), (1490, 360, ta, 'JANUARY', 4)): k = eo(prog(t, tt - .1, .4)); thought(c, xx, yy, 520 if s_ != 'JANUARY' else 600, 260, s_, N(800, 80), k, (CX + (xx - CX) * .2, 800), INK, True, sd)
    return out(sf)


def s5d(t):
    sf, c = dark_bg(CX, 620, .85); tm = w(5, 'math'); r = np.random.default_rng(4); person_top(c, CX, 960, 2.4, 1., 0., True, 90)
    for i in range(7):
        k = eio(prog(t, w(5, 'doing') - .1 + i * .12, .4)); y0 = 200 + i * 90; x0 = 300 + r.uniform(0, 500); [c.drawLine(x0 + j * 170, y0, x0 + j * 170 + r.uniform(60, 130), y0 + r.uniform(-12, 12), stroke((232, 188, 96), .85 * k * (1 if j * 170 < 1000 * k else 0), 7)) for j in range(5)]
    em(c, 'the', 66, 134, 1020, t, w(5, 'the', 3) - .05, rgb=LIGHT, w_='fell', it=True, anchor='l') if False else None; em(c, 'MATH.', 230, CX, 1020, t, tm - .02, gold=True, w_=800); return out(sf)


def s5e(t):
    sf, c = dark_bg(CX, 560, .85); tg = w(5, 'goes'); u = eio(prog(t, tg - .05, .6)); k = 1 - u; table_top(c, CX, 540, 1200, 400, k, k, k, 0., 1., 1., t, True)
    em(c, 'what if it all goes?', 80, CX, 1010, t, w(5, 'what') - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'ALL', 140, 300, 280, t, w(5, 'all') - .05, gold=True, w_=800) if False else None; dust(c, t, 40, 3, .5); return out(sf)


def s5f(t):
    sf, c = dark_bg(900, 560, .85); ts = w(5, 'strange'); G = goldcut('head', 1.05, .4); u = eo(prog(t, w(5, "seneca's") - .6, .7)); light(c, 520, 560, 560, .25 * u); lay(c, G, 520, 570, 760, 0., u)
    em(c, "Seneca's letter gets", 68, 1000, 400, t, w(5, "seneca's") - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'STRANGE.', 210, 1000, 640, t, ts - .02, gold=True, w_=800, anchor='l'); return out(sf)


def s5g(t):
    sf, c = dark_bg(CX, 560, .85); tr = w(5, 'richest'); k = eo(prog(t, tr - .6, 2.0)); [coin_g(c, 240 + 5 * (i % 3), 960 - i * 28, 104, clamp(k * 40 - i) * .95, (i * 31) % 9 - 4, True) for i in range(26)]; [coin_g(c, 1680 + 5 * (i % 3), 960 - i * 28, 104, clamp(k * 40 - i - 6) * .95, (i * 17) % 9 - 4, True) for i in range(15)]
    em(c, 'one of the', 66, CX, 230, t, w(5, 'one') - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'RICHEST', 190, CX, 480, t, tr - .02, gold=True, w_=800); em(c, 'men in Rome', 80, CX, 640, t, w(5, 'men') - .05, rgb=LIGHT, w_='fell', it=True); return out(sf)


def s5h(t):
    sf, c = dark_bg(CX, 560, .85); ts, td = w(5, 'set'), w(5, 'days'); em(c, 'set aside', 120, CX, 330, t, ts - .05, rgb=WHITE, w_=780); em(c, 'a few days.', 140, CX, 520, t, w(5, 'few') - .05, gold=True, w_='fell', it=True, anchor='c'); tally(c, 790, 900, 4, eio(prog(t, td - .3, 1.2)), 1.3, (232, 188, 96), (255, 244, 205), 64, 3); return out(sf)


def s5i(t):
    sf, c = dark_bg(CX, 600, .85); tc, tc2 = w(5, 'scantiest'), w(5, 'cheapest'); k = eo(prog(t, tc - .3, .5)); c.drawOval(skia.Rect(CX - 330, 620, CX + 330, 840), P((60, 44, 24), k)); c.drawOval(skia.Rect(CX - 330, 620, CX + 330, 840), stroke((232, 188, 96), k, 5)); c.drawOval(skia.Rect(CX - 230, 660, CX + 230, 800), stroke((232, 188, 96), .5 * k, 3))
    bread(c, CX, 730, 70, k, 0., True); em(c, 'the scantiest,', 100, CX, 240, t, tc - .05, rgb=WHITE, w_=780); em(c, 'cheapest', 140, CX, 440, t, tc2 - .05, gold=True, w_='fell', it=True); em(c, 'food.', 90, CX, 1000, t, w(5, 'food') - .05, rgb=LIGHT, w_=780); return out(sf)


def s5j(t):
    sf, c = dark_bg(CX, 560, .85); tc, tr, tl = w(5, 'coarse'), w(5, 'rough'), w(5, 'clothes'); k = eo(prog(t, tc - .3, .5)); c.save(); c.translate(CX, 600); q = tunic_path(); c.drawPath(q, P((40, 29, 16), k)); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True); r = np.random.default_rng(7)
    for i in range(70): x0, y0 = r.uniform(-260, 260), r.uniform(-230, 250); c.drawLine(x0, y0, x0 + r.uniform(-60, 60), y0 + r.uniform(-30, 30), stroke((232, 188, 96), .18 * k, 2.4))
    c.restore(); c.drawPath(q, stroke((232, 188, 96), k, 5)); c.restore(); em(c, 'coarse,', 120, 150, 330, t, tc - .05, rgb=WHITE, w_=780, anchor='l'); em(c, 'rough', 120, 150, 480, t, tr - .05, gold=True, w_=780, anchor='l'); em(c, 'clothes.', 90, 1450, 1000, t, tl - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); return out(sf)


def s5k(t):
    sf, c = dark_bg(CX, 640, .85); tp, tr = w(5, 'pallet'), w(5, 'real'); k = eo(prog(t, tp - .3, .5)); floor_dark(c, 800)
    pp = skia.Path(); pp.moveTo(300, 800); pp.lineTo(380, 700); pp.lineTo(1540, 700); pp.lineTo(1620, 800); pp.close(); c.drawPath(pp, P((40, 29, 16), k)); c.drawPath(pp, stroke((232, 188, 96), k, 5)); [c.drawLine(380 + i * 60, 700, 330 + i * 62, 800, stroke((232, 188, 96), .2 * k, 2.4)) for i in range(20)]
    person_top(c, 900, 750, 2.6, k, 0., True, 90); em(c, 'the pallet', 110, 134, 260, t, tp - .05, rgb=WHITE, w_=780, anchor='l'); em(c, 'a REAL one.', 130, 1100, 260, t, tr - .05, gold=True, w_='fell', it=True, anchor='l'); return out(sf)


def s5l(t):
    sf, c = dark_bg(CX, 560, .85); tb, th, tg = w(5, 'bread', 1), w(5, 'hard'), w(5, 'grimy'); G = goldcut('bread_real', 1.05, .4); u = eo(prog(t, tb - .5, .7)); light(c, CX, 600, 700, .3 * u); lay(c, G, CX, 610, 700 * (1 + .1 * (1 - u)), 0., u)
    em(c, 'HARD', 200, 150, 330, t, th - .02, gold=True, w_=800, anchor='l'); em(c, 'and grimy.', 100, 1130, 960, t, tg - .05, rgb=WHITE, w_='fell', it=True, anchor='l'); return out(sf)


def s5m(t):
    sf, c = dark_bg(CX, 560, .85); tt, tf = w(5, 'three'), w(5, 'four'); k = eio(prog(t, tt - .3, 1.1)); tally(c, 560, 640, 4, k, 2., (232, 188, 96), (255, 244, 205), 100, 3); em(c, 'THREE or four', 150, CX, 260, t, tt - .02, gold=True, w_=800); em(c, 'days at a time.', 80, CX, 960, t, w(5, 'days', 2) - .05, rgb=LIGHT, w_='fell', it=True); return out(sf)


def s5n(t):
    sf, c = dark_bg(CX, 560, .85); tn, tf, ts = w(5, 'not', 1), w(5, 'fast'), w(5, 'show'); em(c, 'a fast', 170, CX, 520, t, tf - .05, rgb=WHITE, w_=780); em(c, 'NOT', 140, CX, 300, t, tn - .02, gold=True, w_=800); em(c, 'to show off.', 90, CX, 760, t, ts - .05, rgb=LIGHT, w_='fell', it=True); strike(c, CX - 260, CX + 260, 760 - 30, eio(prog(t, w(5, 'off') + .2, .35)), 12, (232, 188, 96), 3); return out(sf)


def s5o(t):
    sf, c = dark_bg(CX, 560, .85); tr = w(5, 'rehearsal'); u = eio(prog(t, tr - .6, .9)); table_top(c, CX, 600, 1000, 340, 0., 0., 0., 0., 1., 1., t, True); [c.drawRect(skia.Rect(0 - 0, 0, CX - 80 - g * 0, H) if False else skia.Rect(0, 0, 0, 0), P(INK)) for g in (0,)]
    for g in (-1, 1): q = skia.Path(); xs = CX + g * (60 + 900 * u); q.moveTo(CX + g * 1100, 0); q.lineTo(xs, 0); q.lineTo(xs, H); q.lineTo(CX + g * 1100, H); q.close(); c.drawPath(q, P((46, 12, 12))); c.drawPath(q, stroke((232, 188, 96), 1, 5)); [c.drawLine(xs + g * i * 70 * (1 - u * .3), 0, xs + g * i * 70 * (1 - u * .3), H, stroke((120, 40, 30), .5, 6)) for i in range(1, 9)]
    em(c, 'A REHEARSAL.', 190, CX, 300, t, tr - .02, gold=True, w_=800); return out(sf)


def s5p(t):
    sf, c = dark_bg(CX, 640, .85); tq = w(5, 'question'); person_top(c, CX, 900, 3., 1., 0., True, 90); k = eo(prog(t, tq - .2, .6)); thought(c, CX, 400, 560, 360, '?', FL(260), k, (CX, 750), INK, True, 3)
    em(c, 'ask yourself', 70, 134, 200, t, w(5, 'ask') - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'one question.', 100, 134, 330, t, tq - .05, rgb=WHITE, w_=780, anchor='l'); return out(sf)


def s5q(t):
    sf, c = dark_bg(CX, 520, .8); st = [w(5, 'is', 2), w(5, 'this', 2), 196.8, w(5, 'condition'), w(5, 'that'), w(5, 'i'), w(5, 'feared')]
    quote(c, ['Is this the condition', 'that I feared?'], CX, 420, 132, t, st, LIGHT, gold=('this', 'feared'), dark=True); cite(c, 'Seneca, Letter 18.5', t, st[0] + .4, CX, 900, True); return out(sf)


def s5r(t):
    sf, c = dark_bg(CX, 600, .85); k = eo(prog(t, 197.6, .8)); table_top(c, CX, 560, 1200, 400, 0., 0., 0., 0., 1., 1., t, True); light(c, CX, 560, 560 * k, .5 * k)
    f = N(800, 150); s_ = 'IS THIS IT?'; wd = f.measureText(s_); a = prog(t, 197.8, 1.2)
    if a > 0: c.save(); c.clipRect(skia.Rect(CX - wd / 2 - 30, 760, CX - wd / 2 - 30 + (wd + 60) * a, 1000)); neon(c, text_path(s_, f, CX, 940), 1., .35, 1.1); c.restore()
    return out(sf)


EDIT += [(156.29, s5a, 0, candle_light, 1.0, dict(cx=CX, cy=520)), (157.95, s5b, 0, None, 0, {}), (160.35, s5c, 0, None, 0, {}), (164.40, s5d, 0, None, 0, {}), (166.55, s5e, 0, None, 0, {}), (168.60, s5f, 0, None, 0, {}), (171.40, s5g, 0, None, 0, {}), (174.60, s5h, 0, None, 0, {}), (176.95, s5i, 0, None, 0, {}), (178.90, s5j, 0, None, 0, {}), (181.15, s5k, 0, None, 0, {}), (183.30, s5l, 0, None, 0, {}), (185.60, s5m, 0, None, 0, {}), (187.50, s5n, 0, None, 0, {}), (189.50, s5o, 0, None, 0, {}), (192.70, s5p, 0, None, 0, {}), (195.20, s5q, 0, None, 0, {}), (197.75, s5r, 0, None, 0, {})]
STILL += [s5r]


# =============================================================== shared: gold chips of a break
def chips(c, cx, cy, u, seed=4, n=70, a=1., rad=1.):
    """Chips of marble that turn to gold light as they fly out of a break: u = seconds since it broke."""
    if u <= 0: return
    r = np.random.default_rng(seed)
    for i in range(n):
        an = r.uniform(0, 6.283); v = r.uniform(300, 1100) * rad; sz = r.uniform(10, 40); x = cx + math.cos(an) * v * u; y = cy + math.sin(an) * v * u * .8 + 700 * u * u; al = a * (1 - clamp((u - 1.1) / 1.2))
        if al <= 0: continue
        p = skia.Path(); p.addPoly([skia.Point(x + sz * math.cos(an + j * 2.1 + u * 5 * (1 if i % 2 else -1)), y + sz * math.sin(an + j * 2.1 + u * 5 * (1 if i % 2 else -1))) for j in range(3)], True); g = clamp(u * 3); col = mix((236, 232, 220), (255, 200, 80), g)
        c.drawPath(p, P(col, al)); c.drawPath(p, stroke((255, 236, 170), al * .9, 2.4)); c.drawPath(p, P((255, 190, 70), .5 * al, Style=skia.Paint.kStroke_Style, StrokeWidth=9, MaskFilter=blur(7), BlendMode=skia.BlendMode.kPlus))


def strips(c, name, x, y, ww, hh, t, t0, n=4, d=.35, step=.12, rot=0.):
    """A print that arrives piece by piece: n vertical strips drop in one after another."""
    for i in range(n):
        u = eo(prog(t, t0 + i * step, d))
        if u <= 0: continue
        c.save(); c.translate(x, y); c.rotate(rot); c.clipRect(skia.Rect(-ww / 2 + ww * i / n - 2, -hh / 2 - 20, -ww / 2 + ww * (i + 1) / n + 2, hh / 2 + 20)); c.translate(0, -(1 - u) * 900 * (1 if i % 2 else -1)); print_on(c, name, 0, 0, ww, 0., clamp(u * 2)); c.restore()


# =============================================================== 6 · the soldier in peacetime
def s6a(t):
    sf, c = sheet_bg(2); tr, tp = w(6, 'rich'), w(6, 'poor'); em(c, 'Why would a', 70, CX, 150, t, w(6, 'why') - .05, w_='fell', it=True); k = eo(prog(t, tr - .3, .5)); [coin_g(c, 480 + 4 * (i % 3), 900 - i * 30, 100, 1. * clamp(k * 22 - i), (i * 37) % 9 - 4) for i in range(16)]
    kk = eo(prog(t, tp - .5, .6)); bread(c, 1440, 760, 110, kk, 0.); em(c, 'RICH', 130, 480, 330, t, tr - .02, w_=800); em(c, 'POOR', 130, 1440, 330, t, tp - .02, w_=800); em(c, 'practice being', 70, CX, 1010, t, w(6, 'practice') - .05, w_='fell', it=True); return out(sf)


def s6b(t):
    sf, c = sheet_bg(3); tf, tk = w(6, 'fortune'), w(6, 'kind'); wheel(c, 560, 560, 360, math.radians(t * 12 + 10), 1., INK, eo(prog(t, tk, .6)) * .7); em(c, 'while', 70, 1100, 300, t, w(6, 'while') - .05, w_='fell', it=True, anchor='l'); hl(c, 'Fortune', 170, 1100, 480, t, tf - .02, 800, 'l', 3); em(c, 'is', 70, 1100, 600, t, w(6, 'is') - .05, w_='fell', it=True, anchor='l'); hl(c, 'KIND.', 200, 1100, 800, t, tk - .02, 800, 'l', 6); return out(sf)


def s6c(t):
    sf, c = sheet_bg(4); tfy, tv = w(6, 'fortify'), w(6, 'violence'); r = np.random.default_rng(3); k = prog(t, tfy - .2, tv - tfy)
    for row in range(7):
        for col in range(9):
            if (row * 9 + col) / 63. > k: continue
            x0 = 330 + col * 140 + (row % 2) * 70; y0 = 900 - row * 70; c.drawRect(skia.Rect(x0, y0 - 66, x0 + 136, y0), P((232, 220, 192), 1)); c.drawRect(skia.Rect(x0, y0 - 66, x0 + 136, y0), stroke(INK, 1, 3.4))
    pstar(c, 960, 420, 100, eo(prog(t, w(6, 'soul') - .2, .4)), t * .4, 1., True); u = prog(t, tv - .05, .22); bolt_ = u
    if 0 < u < 1 or t > tv: c.drawLine(1800, 40, 1420 - 60 * u, 480, stroke((250, 200, 70), clamp((tv + .5 - t) * 3), 14)); c.drawLine(1800, 40, 1420 - 60 * u, 480, stroke(INK, clamp((tv + .5 - t) * 3), 4))
    em(c, 'FORTIFY', 150, 134, 250, t, tfy - .02, w_=800, anchor='l'); em(c, 'against her violence.', 70, 134, 360, t, tv - .15, w_='fell', it=True, anchor='l'); return out(sf)


def s6d(t):
    sf, c = sheet_bg(5); ts = w(6, 'soldier'); strips(c, 'trajan_p011.jpg', 1400, 560, 880, 562, t, ts - .6, 4, .35, .12, -1.2); em(c, 'think of a', 70, 134, 330, t, w(6, 'think') - .05, w_='fell', it=True, anchor='l'); hl(c, 'SOLDIER.', 180, 134, 540, t, ts - .02, 800, 'l', 4); em(c, 'in days of peace', 66, 134, 700, t, w(6, 'days') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s6e(t):
    sf, c = sheet_bg(6); td, te = w(6, 'digs'), w(6, 'enemy'); strips(c, 'trajan_p057.jpg', 1470, 540, 760, 586, t, td - .6, 4, .35, .12, 1.0); em(c, 'he digs', 80, 134, 330, t, w(6, 'he', 2) - .05, w_='fell', it=True, anchor='l'); hl(c, 'EARTHWORKS', 106, 134, 500, t, w(6, 'earthworks') - .02, 800, 'l', 5); em(c, 'no enemy in sight.', 74, 134, 700, t, te - .15, w_='fell', it=True, anchor='l'); strike(c, 130, 700, 790 - 28, eio(prog(t, w(6, 'sight') + .15, .3)), 10, INK, 2) if False else None; return out(sf)


def s6f(t):
    sf, c = sheet_bg(7); tw_, tn = w(6, 'wears'), w(6, 'nothing'); floor_ink(c, 900, 160, 1760); k = clamp((t - tw_) / 3.)
    p = skia.Path(); p.moveTo(1100, 900); p.quadTo(1330, 900 - 300 * (.3 + .7 * k), 1560, 900); p.close(); c.drawPath(p, P((226, 210, 176))); c.drawPath(p, stroke(INK, 1, 5)); figure(c, 760, 900, 1.36, 1., t * 7, 1., False, True, False, True)
    for i in range(6): u = ((t - tw_) * 1.2 + i * .3) % 1.2; (c.drawOval(skia.Rect(820 + i * 8 - 6, 540 + u * 120, 820 + i * 8 + 6, 568 + u * 120), P((232, 196, 90), .8 * (1 - u / 1.2))) if t > tw_ else None)
    em(c, 'wears himself out', 74, 134, 100, t, tw_ - .05, w_='fell', it=True, anchor='l'); hl(c, 'FOR NOTHING.', 130, 134, 252, t, tn - .02, 800, 'l', 3); return out(sf)


def s6g(t):
    sf, c = sheet_bg(8); tr, ty = w(6, 'real'), w(6, 'ready'); floor_ink(c, 900, 160, 1760); u = eo(prog(t, ty - .2, .8)); light(c, 560, 600, 500 * u, .55 * u); figure(c, 560, 900, 1.6, 0, 0, 1., False, False, False, True)
    em(c, 'the day', 70, 1000, 300, t, w(6, 'day') - .05, w_='fell', it=True, anchor='l'); em(c, "it's real,", 100, 1000, 430, t, tr - .05, w_=780, anchor='l'); hl(c, 'READY.', 190, 980, 700, t, ty - .02, 800, 'l', 8); return out(sf)


def s6h(t):
    sf, c = sheet_bg(2); tfl = w(6, 'flinch'); floor_ink(c, 900, 160, 1760); b = clamp((t - tfl) / .18) * (1 - clamp((t - tfl - .18) / .5)) if t > tfl else 0
    c.save(); c.translate(560, 900); c.rotate(-12 * b); figure(c, 0, 0, 1.5, 0, 0, 1., False, False, False, True); c.restore()
    if b > 0 or t > tfl: [c.drawLine(780 + 40 * i, 520 - 20 * i, 840 + 60 * i, 500 - 40 * i, stroke(INK, .8 * (1 - clamp((t - tfl) / .8)), 6)) for i in range(3)]
    em(c, 'would not have a man', 66, 1000, 330, t, w(6, 'not') - .05, w_='fell', it=True, anchor='l'); hl(c, 'FLINCH', 160, 980, 560, t, tfl - .02, 800, 'l', 5); em(c, 'when the crisis comes', 66, 1000, 700, t, w(6, 'crisis') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s6i(t):
    sf, c = sheet_bg(3); tb, ti = w(6, 'before'), w(6, 'comes', 2); em(c, 'train him', 80, CX, 190, t, w(6, 'train') - .05, w_='fell', it=True); stamp(c, 'BEFORE', N(800, 280), CX, 560, t, tb - .05, INK, 1., -3., 0.); stamp(c, 'IT COMES.', N(800, 230), CX, 860, t, ti - .12, INK, 1., 2., 0.); return out(sf)


def s6j(t):
    sf, c = sheet_bg(4); to = w(6, 'opposite'); k = eo(prog(t, to - .4, .6)); jan_cal(c, 1380, 560, 560, 470, (), k, k, t, 'JANUARY', 4, 31); u = eio(prog(t, to, 1.3)); person_top(c, lerp(1000, 300, u), 560, 2.6, 1., 0., False, 0)
    em(c, 'most of us do the', 70, 134, 250, t, w(6, 'most') - .05, w_='fell', it=True, anchor='l'); hl(c, 'OPPOSITE', 150, 134, 960, t, to - .02, 800, 'l', 3); return out(sf)


def s6k(t):
    sf, c = sheet_bg(5); td, tp, tj = w(6, 'december'), w(6, 'pretending'), w(6, 'january'); k = eo(prog(t, td - .3, .5)); jan_cal(c, 540, 560, 640, 540, [(25, 1.)], k, k, t, 'DECEMBER', 1, 31); jan_cal(c, 1380, 560, 640, 540, (), k, k, t, 'JANUARY', 4, 31)
    u = eio(prog(t, tp, .6)); sheet(c, 1380, 560 - (1 - u) * 800, 700, 600, 1.4 * (1 - u), u, (250, 244, 228)); c.restore(); em(c, 'spend December', 70, 540, 150, t, td - .05, w_='fell', it=True); em(c, 'pretending', 70, 1380, 150, t, tp - .05, w_='fell', it=True); em(c, "January won't come", 70, CX, 1000, t, tj - .05, w_='fell', it=True); return out(sf)


def s6l(t):
    sf, c = sheet_bg(6); ta = w(6, 'afraid'); sh = 6 * math.sin(t * 50) * clamp((t - ta + .1) * 4) * (1 - clamp((t - ta - 1) / .8)); jan_cal(c, CX + sh, 510, 850, 700, (), 1., 1., t, 'JANUARY', 4, 31)
    em(c, 'and then we spend January', 70, CX, 110, t, w(6, 'then') - .05, w_='fell', it=True); em(c, 'AFRAID.', 200, CX, 1030, t, ta - .02, w_=800); return out(sf)


def s6m(t):
    sf, c = sheet_bg(7); bust(c, 540, 600, 700, 1.); em(c, 'Seneca would call that', 76, 1000, 380, t, w(6, 'seneca') - .05, w_='fell', it=True, anchor='l'); hl(c, 'training', 150, 1000, 560, t, w(6, 'training') - .02, 800, 'l', 4); return out(sf)


def s6n(t):
    sf, c = sheet_bg(8); tw_, td = w(6, 'wrong'), w(6, 'day', 2); em(c, 'on the', 70, CX, 220, t, w(6, 'on') - .05, w_='fell', it=True); stamp(c, 'WRONG DAY.', N(800, 190), CX, 700, t, tw_ - .05, INK, 1., -3., eo(prog(t, td + .3, .5)), None, 5); return out(sf)


EDIT += [(199.18, s6a, 1, None, 0, {}), (202.50, s6b, 1, None, 0, {}), (206.40, s6c, 1, None, 0, {}), (209.55, s6d, 1, None, 0, {}), (212.30, s6e, 1, None, 0, {}), (215.30, s6f, 1, None, 0, {}), (217.60, s6g, 1, None, 0, {}), (220.40, s6h, 1, None, 0, {}), (224.00, s6i, 1, None, 0, {}), (226.55, s6j, 1, None, 0, {}), (228.75, s6k, 1, None, 0, {}), (231.90, s6l, 1, calendar_flip, .8, {}), (234.80, s6m, 1, None, 0, {}), (236.95, s6n, 1, None, 0, {})]


# =============================================================== 7 · even the teacher of pleasure
def s7a(t):
    sf, c = sheet_bg(2); tn, tt = w(7, 'nobody'), w(7, 'tells'); em(c, "here's the part", 90, 134, 380, t, w(7, "here's") - .05, w_='fell', it=True, anchor='l'); f = N(800, 190); wd = f.measureText('nobody'); em(c, 'nobody', 190, 134, 620, t, tn - .05, w_=800, anchor='l')
    k = 1 - eio(prog(t, tt - .05, .5)); c.drawRect(skia.Rect(120, 620 - 150, 120 + wd + 40, 620 + 40), P(INK, k * eo(prog(t, tn + .1, .2)))); em(c, 'tells you.', 100, 134, 800, t, tt - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s7b(t):
    sf, c = sheet_bg(3); ti = w(7, 'invent'); print_on(c, 'seneca_rubens.jpg', 1450, 560, 520, 2., eo(prog(t, w(7, 'seneca') - .5, .5))); hl(c, 'Seneca', 140, 134, 340, t, w(7, 'seneca') - .02, 800, 'l', 4); em(c, "didn't", 76, 134, 470, t, w(7, "didn't") - .05, w_='fell', it=True, anchor='l'); em(c, 'invent this.', 130, 134, 620, t, ti - .05, w_=780, anchor='l'); strike(c, 120, 120 + F(nr(780), 130).measureText('invent') + 20, 620 - 46, eio(prog(t, w(7, 'this') + .3, .3)), 13, INK, 4); return out(sf)


def s7c(t):
    sf, c = sheet_bg(4); tt, tl = w(7, 'teachers'), w(7, 'last')
    for i, x_ in enumerate((420, CX, 1500)):
        k = eo(prog(t, w(7, 'great') - .3 + .22 * i, .5)); sheet(c, x_, 560 + (1 - k) * 300, 400, 560, (-3, 1, 3)[i], k, (252, 248, 238)); person_top(c, 0, -60, 4.2, k, 0.); line(c, '?', FL(150), 0, 190, (150, 110, 30), k * (1 if i < 2 or t > tl else 0)); c.restore()
    em(c, 'great teachers', 74, CX, 150, t, w(7, 'great') - .05, w_='fell', it=True); u = eo(prog(t, tl, .5)); (light(c, 1500, 560, 420 * u, .5 * u) if u > 0 else None); em(c, 'the LAST man you would expect', 70, CX, 1000, t, tl - .05, w_='fell', it=True); return out(sf)


def s7d(t):
    sf, c = sheet_bg(5); tp = w(7, 'pleasure'); u = eo(prog(t, w(7, 'man', 2) - .2, .7)); print_on(c, 'fresco_table.jpg', 1380, 520 + (1 - u) * 60, 760, 1.4, u); glass_cup(c, 1090, 920, 330, .9 * u, u, False, 0., t)
    em(c, 'the man he himself calls', 66, 134, 300, t, w(7, 'man', 2) - .05, w_='fell', it=True, anchor='l'); em(c, 'the teacher of', 76, 134, 460, t, w(7, 'teacher') - .05, w_='fell', it=True, anchor='l'); hl(c, 'PLEASURE', 134, 134, 680, t, tp - .02, 800, 'l', 3); return out(sf)


def s7e(t):
    sf, c = sheet_bg(6); te = w(7, 'epicurus'); put_cut(c, sticker('epicurus', .95, .22, 1.1, 22), 540, 580, 700 * (.9 + .1 * eo(prog(t, te - .5, .7))), -2); stamp(c, 'EPICURUS.', N(800, 160), 1280, 600, t, te - .05, INK, 1., -3.); return out(sf)


def s7f(t):
    sf, c = sheet_bg(7); tb, tp = w(7, 'boasted'), w(7, 'penny'); k = eo(prog(t, tp - .5, .6)); coin_g(c, 1440, 560, 80 * (.6 + .4 * k), k, -10); em(c, 'he boasted', 70, 134, 330, t, tb - .05, w_='fell', it=True, anchor='l'); em(c, 'LESS', 220, 134, 560, t, w(7, 'less') - .02, w_=800, anchor='l'); em(c, 'than a penny', 90, 134, 720, t, tp - .15, w_='fell', it=True, anchor='l'); return out(sf)


def s7g(t):
    sf, c = sheet_bg(8); ta, tl = w(7, 'ate'), w(7, 'little'); k = eo(prog(t, ta - 1.6, .5)); c.drawOval(skia.Rect(CX - 380, 520, CX + 380, 800), P((252, 248, 238), k)); c.drawOval(skia.Rect(CX - 380, 520, CX + 380, 800), stroke(INK, k, 6)); c.drawOval(skia.Rect(CX - 270, 560, CX + 270, 760), stroke(INK, .5 * k, 3))
    bread(c, CX + 20, 650, 44, k, .35, False, 0., 12); em(c, 'every so often,', 70, CX, 190, t, w(7, 'often') - .15, w_='fell', it=True); em(c, 'as little as he could', 100, CX, 980, t, tl - .1, w_=780); return out(sf)


def s7h(t):
    sf, c = sheet_bg(2); ts, tl, th = w(7, 'see'), w(7, 'less', 2), w(7, 'happy'); pstar(c, CX, 520, 190 + 12 * math.sin(t * 3), 1., t * .3, 1., True); em(c, 'to see if he was any', 70, CX, 150, t, ts - .05, w_='fell', it=True); hl(c, 'less happy?', 150, CX, 960, t, th - .02, 800, 'c', 4); return out(sf)


def s7i(t):
    sf, c = sheet_bg(3); tw_, tb, tc = w(7, 'water'), w(7, 'meal'), w(7, 'crusts')
    def jug(k, x):
        if k <= 0: return
        c.save(); c.translate(x, 700 + (1 - k) * 120); p = skia.Path(); p.moveTo(-60, -240); p.cubicTo(-150, -150, -160, 40, -90, 120); p.lineTo(90, 120); p.cubicTo(160, 40, 150, -150, 60, -240); p.close(); c.drawOval(skia.Rect(-120, 100, 150, 150), P((40, 26, 10), .3 * k, MaskFilter=blur(14))); c.drawPath(p, P((226, 210, 176), k)); c.drawPath(p, stroke(INK, k, 6)); c.drawOval(skia.Rect(-62, -258, 62, -226), stroke(INK, k, 5)); [c.drawArc(skia.Rect(-80 + 40 * j, -20 + 30 * i, -20 + 40 * j, 20 + 30 * i), 200, 140, False, stroke((120, 140, 170), .8 * k, 4)) for i in range(2) for j in range(2)]; c.restore()
    def bowl(k, x):
        if k <= 0: return
        c.save(); c.translate(x, 700 + (1 - k) * 120); p = skia.Path(); p.moveTo(-170, -80); p.quadTo(-150, 110, 0, 120); p.quadTo(150, 110, 170, -80); p.close(); c.drawPath(p, P((226, 210, 176), k)); c.drawPath(p, stroke(INK, k, 6)); r = np.random.default_rng(2); [c.drawCircle(r.uniform(-130, 130), -80 - r.uniform(0, 60) * (1 - abs(0) / 1), r.uniform(4, 8), P(INK, .6 * k)) for _ in range(70)]; c.restore()
    jug(eo(prog(t, tw_ - .3, .5)), 400); bowl(eo(prog(t, tb - .5, .5)), CX); k = eo(prog(t, tc - .3, .5)); bread(c, 1520, 700 + (1 - k) * 120, 100, k, .55, False, 0., 10)
    em(c, 'WATER', 64, 400, 960, t, tw_ - .02, w_=800); em(c, 'BARLEY MEAL', 64, CX, 960, t, w(7, 'barley') - .02, w_=800); em(c, 'CRUSTS', 64, 1520, 960, t, tc - .02, w_=800); return out(sf)


def s7j(t):
    sf, c = sheet_bg(4); tp = w(7, 'pleasure', 2); k = eo(prog(t, tp - .3, .7)); pstar(c, CX, 540, 280 * (.7 + .3 * k), k, t * .25, 1., True); em(c, 'there is', 70, CX, 190, t, w(7, 'there') - .05, w_='fell', it=True); hl(c, 'PLEASURE', 160, CX, 1010, t, tp - .02, 800, 'c', 2); return out(sf)


def s7k(t):
    sf, c = sheet_bg(5); ts, tf, tfi = w(7, 'shifty'), w(7, 'fleeting'), w(7, 'fillip'); fl = 0 if t < ts else (1 if math.sin(t * 17) > -.2 and math.sin(t * 5.3) > -.5 else 0); pstar(c, 560, 540, 220, fl * eo(prog(t, ts - .1, .2)), t * 2, .6, True)
    for i in range(5): u = (t - tfi - i * .1); (c.drawLine(900 + i * 60, 760, 900 + i * 60 + 30, 700 - 60 * clamp(u * 3), stroke(INK, .7 * (1 - clamp(u * 2)), 5)) if u > 0 else None)
    em(c, 'not the', 70, 1100, 270, t, w(7, 'not') - .05, w_='fell', it=True, anchor='l'); em(c, 'shifty,', 130, 1100, 420, t, ts - .05, w_=780, anchor='l'); em(c, 'fleeting', 130, 1100, 580, t, tf - .05, w_=780, anchor='l'); em(c, 'kind.', 90, 1100, 700, t, w(7, 'kind') - .05, w_='fell', it=True, anchor='l'); strike(c, 1080, 1080 + 640, 420 - 46, eio(prog(t, tf + .6, .35)), 12, INK, 4); return out(sf)


def s7l1(t):
    """Cold marble: Epicurus, with a line of Seneca on top, and a crack that starts when the word 'steadfast' is first said."""
    sf, c = dark_bg(CX, 520, .9); G = coldcut('epicurus', 2.2, 1.05); tb = 278.2; k = eo(prog(t, 274.6, .6)); light(c, CX, 470, 560, .30 * k, (235, 230, 214)); lay(c, G, CX, 480, 720, 0., k)
    crack_lines(c, CX - 20, 420, eo(prog(t, 275.7, 2.2)), 9, 14, 1.2, a=.9); quote(c, ['a pleasure that is steadfast and sure.'], CX, 1010, 68, t, [274.8, 274.95, 275.5, 275.7, 275.8, 276.7, 276.8], LIGHT, ('steadfast', 'sure'), dark=True); return out(sf)


def s7l2(t):
    sf, c = dark_bg(CX, 520, .9); tb = 278.2; u = t - tb; Gc = coldcut('epicurus', 2.2, 1.05); Gg = goldcut('epicurus', 1.05, .4)
    if u < 0:
        light(c, CX, 470, 560, .30, (235, 230, 214)); lay(c, Gc, CX, 480, 720, 0., 1.); crack_lines(c, CX - 20, 420, 1., 9, 14, 1.2 + .8 * eo(prog(t, 277.0, 1.1)), a=.9); quote(c, ['a pleasure that is steadfast and sure.'], CX, 1010, 68, t, [274.8, 274.95, 275.5, 275.7, 275.8, 276.7, 276.8], LIGHT, ('steadfast', 'sure'), dark=True, dim=1. - clamp((t - 277.4) / .5))
    else:
        e = math.exp(-u * 5); light(c, CX, 470, 1100 * (1 - e * .4), .8 * e + .25); lay(c, Gc, CX, 480, 720, 0., 1. - clamp(u * 6)); lay(c, Gg, CX, 480, 720, 0., clamp(u * 3)); crack_lines(c, CX - 20, 420, 1., 9, 26, 2.4 + 2 * u, a=1 - clamp(u * 2)); chips(c, CX, 440, u, 5, 70, 1., 1.)
        c.drawRect(skia.Rect(0, 0, W, H), P((255, 214, 120), .6 * e, BlendMode=skia.BlendMode.kPlus))
    em(c, 'STEADFAST.', 200, CX, 1010, t, tb - .02, gold=True, w_=800); em(c, 'his word,', 70, 300, 200, t, w(7, 'word') - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'two thousand years', 70, 1560, 200, t, w(7, 'thousand') - .1, rgb=LIGHT, w_='fell', it=True); em(c, 'before it was ours.', 70, 1560, 290, t, w(7, 'before') - .05, rgb=LIGHT, w_='fell', it=True); dust(c, t, 60, 3, .8); return out(sf)


def s7m(t):
    sf, c = sheet_bg(6); tk, tf, tl = w(7, 'knowing'), w(7, 'fine'), w(7, 'less', 3); u = eo(prog(t, tk - .4, .8)); bread(c, 1380, 560, 230 * u, 1., 0., False, eo(prog(t, tl - .3, 1.)), 0.); em(c, 'the pleasure of knowing', 70, 134, 330, t, w(7, 'pleasure', 4) - .1, w_='fell', it=True, anchor='l') if False else em(c, 'the pleasure of knowing', 70, 134, 330, t, tk - .6, w_='fell', it=True, anchor='l')
    em(c, "you'll be", 80, 134, 480, t, w(7, "you'll") - .05, w_='fell', it=True, anchor='l'); hl(c, 'FINE', 220, 134, 700, t, tf - .02, 800, 'l', 5); em(c, 'with', 76, 134, 820, t, w(7, 'with') - .05, w_='fell', it=True, anchor='l'); hl(c, 'LESS.', 170, 134, 980, t, tl - .02, 800, 'l', 2); return out(sf)


EDIT += [(239.37, s7a, 1, cross, .4, {}), (242.00, s7b, 1, None, 0, {}), (245.30, s7c, 1, None, 0, {}), (250.00, s7d, 1, None, 0, {}), (253.30, s7e, 1, None, 0, {}), (254.90, s7f, 1, None, 0, {}), (258.40, s7g, 1, None, 0, {}), (261.70, s7h, 1, None, 0, {}), (264.00, s7i, 1, None, 0, {}), (268.00, s7j, 1, None, 0, {}), (270.60, s7k, 1, None, 0, {}), (274.60, s7l1, 0, None, 0, {}), (278.00, s7l2, 0, None, 0, {}), (282.70, s7m, 1, None, 0, {})]
STILL += [s7l1, s7l2]


# =============================================================== 8 · your december
def s8a(t):
    sf, c = sheet_bg(7); td, tt = w(8, 'december'), w(8, 'today'); k = eo(prog(t, td - .3, .5)); jan_cal(c, 1380, 560, 760, 640, [(25, eo(prog(t, tt, .5)))], k, k, t, 'DECEMBER', 1, 31); em(c, 'So here is', 70, 134, 350, t, w(8, 'so') - .05, w_='fell', it=True, anchor='l') if False else em(c, "So here's your", 76, 134, 400, t, w(8, "here's") - .05, w_='fell', it=True, anchor='l'); hl(c, 'December.', 150, 134, 620, t, td - .02, 790, 'l', 3); return out(sf)


def s8b(t):
    sf, c = sheet_bg(8); th, tt, tw_ = w(8, 'holiday'), w(8, 'table'), w(8, 'way'); table_top(c, CX, 540, 1200, 400, 1., 1., 1., 0., 1., 1., t, False, 0., -1, (0, 1, 2, 3, 4, 5) if t > th else ()); em(c, 'today, keep the holiday', 70, CX, 130, t, w(8, 'today') - .05, w_='fell', it=True); hl(c, 'at the table.', 110, 600, 1000, t, tt - .02, 790, 'c', 6); em(c, 'your way.', 90, 1400, 1000, t, tw_ - .05, w_='fell', it=True); return out(sf)


def s8c(t):
    sf, c = sheet_bg(2); to, tk = w(8, 'open'), w(8, 'calendar'); k = eo(prog(t, tk - .5, .6)); jan_cal(c, 1380, 560, 700, 600, (), k, k, t, 'JANUARY', 4, 31); em(c, 'then open', 80, 134, 420, t, w(8, 'then') - .05, w_='fell', it=True, anchor='l'); em(c, 'your calendar', 100, 134, 560, t, tk - .05, w_=780, anchor='l'); return out(sf)


def s8d(t):
    sf, c = sheet_bg(3); t1, t2, t3 = w(8, 'three'), w(8, 'days'), w(8, 'january'); jan_cal(c, 500, 540, 840, 720, [(11, eo(prog(t, t1, .5))), (12, eo(prog(t, t2, .5))), (13, eo(prog(t, t3, .5)))], 1., 1., t, 'JANUARY', 4, 31)
    em(c, 'pick', 80, 1050, 380, t, w(8, 'pick') - .05, w_='fell', it=True, anchor='l'); hl(c, 'THREE', 170, 1050, 580, t, t1 - .02, 800, 'l', 4); hl(c, 'DAYS.', 170, 1050, 790, t, t2 - .02, 800, 'l', 6); return out(sf)


def s8e(t):
    sf, c = sheet_bg(4); tc, ts = w(8, 'cheapest'), w(8, 'stand'); k = eo(prog(t, tc - .4, .6)); c.drawOval(skia.Rect(1000, 520, 1760, 840), P((252, 248, 238), k)); c.drawOval(skia.Rect(1000, 520, 1760, 840), stroke(INK, k, 6)); c.drawOval(skia.Rect(1100, 570, 1660, 790), stroke(INK, .5 * k, 3)); bread(c, 1380, 680, 56, k, .5, False, 0., 8)
    em(c, 'the cheapest', 110, 134, 420, t, tc - .05, w_=780, anchor='l'); em(c, 'food', 110, 134, 570, t, w(8, 'food') - .05, w_=780, anchor='l'); em(c, 'you can stand.', 80, 134, 700, t, ts - .15, w_='fell', it=True, anchor='l'); return out(sf)


def s8f(t):
    sf, c = sheet_bg(5); to, tc = w(8, 'oldest'), w(8, 'clothes'); k = eo(prog(t, to - .4, .6)); c.save(); c.translate(1380, 560); q = tunic_path(); c.drawPath(q, P((214, 200, 170), k)); c.drawPath(q, stroke(INK, k, 6)); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
    for (x0, y0) in ((-80, -60), (70, 100), (-30, 170)): c.drawRect(skia.Rect(x0 - 40, y0 - 34, x0 + 40, y0 + 34), P((190, 170, 130), k)); c.drawRect(skia.Rect(x0 - 40, y0 - 34, x0 + 40, y0 + 34), stroke(INK, .8 * k, 3)); [c.drawLine(x0 - 40, y0 - 24 + 16 * j, x0 + 40, y0 - 24 + 16 * j, stroke(INK, .5 * k, 2)) for j in range(4)]
    c.restore(); c.restore(); em(c, 'your', 80, 134, 400, t, w(8, 'your', 4) - .05, w_='fell', it=True, anchor='l'); hl(c, 'OLDEST', 170, 134, 590, t, to - .02, 800, 'l', 3); em(c, 'clothes.', 120, 134, 760, t, tc - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s8g(t):
    sf, c = sheet_bg(6); tn, ts = w(8, 'no'), w(8, 'spending'); k = eo(prog(t, tn - .3, .5)); coin_g(c, 1380, 540, 170 * k, k, -8); em(c, 'NO', 200, 134, 460, t, tn - .02, w_=800, anchor='l'); em(c, 'spending,', 120, 134, 640, t, ts - .05, w_=780, anchor='l'); strike(c, 1180, 1580, 540, eio(prog(t, ts + .25, .35)), 18, INK, 5); return out(sf)


def s8h(t):
    sf, c = sheet_bg(7); te, to = w(8, 'except'), w(8, 'owe'); k = eo(prog(t, te - .4, .5)); sheet(c, 1380, 560, 520, 680, 2.2, k)
    for i in range(6): kk = eio(prog(t, te + .1 + i * .08, .3)); (c.drawLine(-190, -230 + i * 66, -190 + (260 + 90 * ((i * 5) % 3)) * kk, -230 + i * 66, stroke(INK, .7, 4)) if kk > 0 else None)
    c.restore(); em(c, 'except what', 80, 134, 420, t, te - .05, w_='fell', it=True, anchor='l'); hl(c, 'you OWE.', 180, 134, 640, t, to - .02, 800, 'l', 4); return out(sf)


def s8i(t):
    sf, c = sheet_bg(8); tn, tk = w(8, 'nobody'), w(8, 'know'); k = eo(prog(t, tn - .4, .6)); envelope(c, 1470, 600, 600, -4, k, None, None, True); em(c, 'NOBODY', 170, 134, 430, t, tn - .02, w_=800, anchor='l'); em(c, 'needs to know.', 100, 134, 620, t, w(8, 'needs') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s8j(t):
    sf, c = sheet_bg(2); tt, ty, tn, ts = w(8, 'test'), w(8, 'yourself'), w(8, 'not'), w(8, 'show'); em(c, "it's a test of", 70, 134, 300, t, w(8, "it's") - .05, w_='fell', it=True, anchor='l'); hl(c, 'YOURSELF,', 190, 134, 520, t, ty - .02, 800, 'l', 3); em(c, 'not a', 70, 134, 740, t, tn - .05, w_='fell', it=True, anchor='l')
    stamp(c, 'A SHOW.', N(800, 190), 1320, 920, t, ts - .05, INK, 1., -3.); strike(c, 1020, 1640, 880 - 60, eio(prog(t, ts + .45, .3)), 16, INK, 3) if t > ts + .4 else None; return out(sf)


def s8k(t):
    sf, c = sheet_bg(3); tw_, ta = w(8, 'write'), w(8, 'afraid'); k = eo(prog(t, tw_ - .5, .6)); sheet(c, CX, 540, 1100, 640, -1.2, k, (252, 248, 238)); line(c, "the thing I'm most afraid of losing", FL(64), 0, -180, INK, k * eo(prog(t, tw_ - .1, .4)))
    for i in range(2): kk = eio(prog(t, ta + .1 + i * .35, .5)); (c.drawLine(-440, -20 + 110 * i, -440 + 820 * kk, -20 + 110 * i + 5 * math.sin(i * 3 + kk * 9), stroke(INK, .8, 5)) if kk > 0 else None)
    c.restore(); em(c, 'write down', 100, CX, 1000, t, tw_ - .05, w_=780); return out(sf)


def s8l(t):
    sf, c = sheet_bg(4); tt, tr = w(8, 'third'), w(8, 'read'); sheet(c, 520, 620, 700, 480, -2.4, 1., (252, 248, 238)); c.drawLine(-260, 20, 240, 22, stroke(INK, .8, 5)); c.drawLine(-260, 100, 120, 98, stroke(INK, .8, 5)); c.restore(); candle(c, 1380, 900, 380, eo(prog(t, tt - .5, .5)), 1., t, False)
    hl(c, 'THIRD NIGHT.', 130, 134, 200, t, tt - .02, 800, 'l', 5); em(c, 'read it again.', 90, 1000, 1030, t, tr - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s8m(t):
    sf, c = sheet_bg(5); ts, ta = w(8, 'seneca'), w(8, 'asked'); bust(c, 560, 600, 700, 1.); em(c, 'and ask what', 76, 1000, 330, t, w(8, 'ask') - .05, w_='fell', it=True, anchor='l'); hl(c, 'Seneca', 150, 1000, 520, t, ts - .02, 800, 'l', 4); em(c, 'asked.', 110, 1000, 680, t, ta - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s8n(t):
    sf, c = sheet_bg(6); st = [w(8, 'is'), w(8, 'this'), w(8, 'what', 3), w(8, 'i'), w(8, 'feared')]; quote(c, ['Is THIS', 'what I feared?'], CX, 440, 190, t, st, INK, gold=('this', 'feared'), lead=1.15); return out(sf)


def s8o(t):
    sf, c = sheet_bg(7); tm, tf = w(8, 'find'), w(8, 'out'); k = eo(prog(t, tm - .6, .6)); crowd(c, CX, 560, 21, 420, t, k, 0., 1.5, False, 7)
    for i in range(21):
        an = i * 2.39996; rr = 420 * math.sqrt((i + .5) / 21); x_ = CX + rr * math.cos(an) + 7 * math.sin(t * 3.1 + i * 1.7); y_ = 560 + rr * .72 * math.sin(an) + 7 * math.cos(t * 2.6 + i * 2.3); g = eo(prog(t, tf + .02 * i, .3)); (person_top(c, x_, y_, 1.5, g, 1., False, 0.) if g > 0 else None)
    em(c, 'most men', 80, 134, 250, t, w(8, 'men') - .05, w_='fell', it=True, anchor='l'); hl(c, 'FIND OUT', 130, 134, 1030, t, tf - .02, 800, 'l', 3); return out(sf)


def s8p(t):
    sf, c = sheet_bg(8); tn, tb, te = w(8, 'never'), w(8, 'bread'), w(8, 'expensive'); put_cut(c, sticker('bread_real', .9, .22, 1.1, 22), 560, 560, 620, -3); k = eo(prog(t, te - .5, .5)); c.save(); c.translate(1380, 560); c.rotate(3); p = skia.Path(); p.moveTo(-260, -80); p.lineTo(200, -80); p.lineTo(280, 0); p.lineTo(200, 80); p.lineTo(-260, 80); p.close(); c.drawPath(p, P((252, 248, 238), k)); c.drawPath(p, stroke(INK, k, 6)); c.drawCircle(220, 0, 12, stroke(INK, k, 5)); line(c, 'EXPENSIVE', N(800, 70), -30, 24, INK, k); c.restore()
    strike(c, 1090, 1630, 560, eio(prog(t, te + .4, .35)), 16, INK, 3) if t > te + .35 else None; em(c, 'it was never the', 70, 134, 150, t, w(8, 'it', 2) - .05, w_='fell', it=True, anchor='l') if False else em(c, 'never the', 80, 1380, 250, t, tn - .05, w_='fell', it=True); hl(c, 'BREAD', 150, 1380, 860, t, tb - .02, 800, 'c', 2); return out(sf)


def s8q(t):
    sf, c = sheet_bg(2); tf = w(8, 'fear'); u = eo(prog(t, tf, .8)); bread(c, CX, 520, 270, 1., eo(prog(t, tf + .1, .9)) * .55, False, u, 0.); em(c, 'it was the', 80, CX, 170, t, w(8, 'it', 3) - .05 if False else tf - .45, w_='fell', it=True); hl(c, 'FEAR.', 220, CX, 1020, t, tf - .02, 800, 'c', 4); return out(sf)


EDIT += [(286.90, s8a, 1, cross, .4, {}), (289.45, s8b, 1, None, 0, {}), (293.10, s8c, 1, None, 0, {}), (295.15, s8d, 1, None, 0, {}), (297.55, s8e, 1, None, 0, {}), (299.55, s8f, 1, None, 0, {}), (300.95, s8g, 1, None, 0, {}), (302.15, s8h, 1, None, 0, {}), (303.95, s8i, 1, None, 0, {}), (305.30, s8j, 1, None, 0, {}), (308.30, s8k, 1, None, 0, {}), (312.00, s8l, 1, None, 0, {}), (316.00, s8m, 1, None, 0, {}), (318.10, s8n, 1, None, 0, {}), (320.40, s8o, 1, None, 0, {}), (322.20, s8p, 1, None, 0, {}), (325.00, s8q, 1, None, 0, {})]


# =============================================================== 9 · send it
def s9a(t):
    sf, c = sheet_bg(3); tg = w(9, 'guy'); table_top(c, CX, 560, 1200, 400, 1., 1., 1., 0., 1., 1., t, False, 0., 3, (1,) if t > tg else ()); em(c, 'if someone came to mind,', 70, CX, 140, t, w(9, 'if') - .05, w_='fell', it=True); em(c, 'the guy smiling at the table', 72, CX, 1010, t, tg - .05, w_='fell', it=True); return out(sf)


def s9b(t):
    sf, c = sheet_bg(4); ts, tj = w(9, 'scared'), w(9, 'january'); person_top(c, 560, 640, 5., 1., 1.); k = eo(prog(t, ts - .2, .5)); thought(c, 1100, 400, 700, 340, 'JANUARY', N(800, 100), k, (700, 600), INK, False, 5)
    em(c, "who's scared of", 70, CX, 980, t, w(9, "who's") - .05, w_='fell', it=True) if False else em(c, "who's", 70, 1050, 780, t, w(9, "who's") - .05, w_='fell', it=True, anchor='l'); hl(c, 'SCARED', 130, 1050, 920, t, ts - .02, 800, 'l', 5); return out(sf)


def s9c(t):
    sf, c = sheet_bg(5); ts, tt = w(9, 'send'), w(9, 'tonight'); table_top(c, CX, 600, 1200, 400, 1., 1., 1., 0., 1., 1., t, False, 0., 3, ()); u = eio(prog(t, ts - .1, 1.3)); ex, ey = lerp(CX - 360, CX + 340, u), lerp(1000, 600, u) - 140 * math.sin(math.pi * u)
    envelope(c, ex, ey, 260, -12 + 20 * u, 1., None, None, True); hl(c, 'SEND HIM THIS.', 130, 134, 250, t, ts - .02, 800, 'l', 3); em(c, 'THIS.', 150, 134, 440, t, w(9, 'this') - .02, w_=800, anchor='l') if False else None; sundial(c, 1740, 190, 110, 11., eo(prog(t, tt - .4, .5)), False, 1., t); em(c, 'tonight.', 70, 1740, 390, t, tt - .05, w_='fell', it=True); return out(sf)


def s9d(t):
    sf, c = dark_bg(CX, 560, .85); tn, tk, tm = w(9, 'fix'), w(9, 'knows'), w(9, 'math'); person_top(c, 560, 760, 3.4, 1., 0., True, 90); person_top(c, 1360, 760, 3.4, eo(prog(t, w(9, 'somebody') - .3, .5)), 1., True, 90)
    k = eo(prog(t, tm - .2, .4)); thought(c, 560, 300, 560, 300, 'math', FL(110), 1., (560, 640), INK, True, 3); thought(c, 1360, 300, 560, 300, 'math', FL(110), k, (1360, 640), INK, True, 4)
    kk = eio(prog(t, w(9, 'too') - .1, .6)); c.drawLine(760, 760, 760 + 400 * kk, 760, stroke((255, 214, 120), 1, 8)); em(c, 'not to fix his year.', 66, CX, 130, t, tn - .15, rgb=LIGHT, w_='fell', it=True, out_=tk - .1); em(c, 'somebody else does the math', 66, CX, 1000, t, w(9, 'somebody') - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'too.', 120, CX, 1090, t, w(9, 'too') - .02, gold=True, w_=800) if False else None; return out(sf)


def s9e(t):
    """The end screen: the page for Monday on the left; on the right, room for the next video (YouTube end screen)."""
    sf, c = sheet_bg(4); tm, tl, tw_, tu, tk, ts = w(9, 'monday'), w(9, 'letter'), w(9, 'waste'), w(9, 'until'), w(9, 'keep'), w(9, 'stay')
    k = eo(prog(t, tm - .5, .7)); n = 25 + int(3 * eio(prog(t, tm - .1, .7))); c.save(); c.translate(530, 560); sheet(c, 0, 0, 760, 820, -1.2, k, (252, 248, 238)); c.drawRect(skia.Rect(-380, -410, 380, -300), P(INK, k)); line(c, 'DECEMBER', N(760, 46), 0, -335, (250, 244, 228), k, 9); line(c, str(n), N(800, 400), 0, 130, (24, 19, 14), k); line(c, 'MONDAY' if n == 28 else 'FRIDAY', N(760, 56), 0, 240, (150, 110, 30), k, 10); c.restore(); c.restore()
    light(c, 530, 560, 520, .22 * k * (1 + .2 * math.sin(t * 1.5))); r = skia.Rect(1000, 250, 1840, 724); u = eo(prog(t, 343.0, .7))
    if u > 0:
        c.drawRect(r, P((18, 13, 8), u)); p = skia.Path(); p.addRect(r); m = skia.PathMeasure(p, False); d = skia.Path(); m.getSegment(0, m.getLength() * u, d, True); c.drawPath(d, stroke((250, 214, 130), 1, 6)); c.drawRect(r, P((255, 180, 60), (.28 + .3 * (.5 + .5 * math.sin(t * 2.4))) * u, Style=skia.Paint.kStroke_Style, StrokeWidth=20, MaskFilter=blur(14), BlendMode=skia.BlendMode.kPlus))
    em(c, 'a new letter', 70, 1420, 170, t, tl - .1, w_='fell', it=True, out_=w(9, 'seneca') - .1); em(c, 'Seneca', 84, 1420, 170, t, w(9, 'seneca') - .05, w_='fell', it=True); em(c, 'Monday', 70, 1420, 800, t, 343.3, w_='fell', it=True, rgb=INK)
    em(c, 'what you are about to waste', 66, 530, 1010, t, tw_ - .3, w_='fell', it=True, out_=tu + .1); u2 = eo(prog(t, ts - .06, .4))
    if u2 > 0: line(c, 'Stay steadfast.', FL(92), 1420, 930, INK, u2); line(c, 'THE STEADFAST', N(560, 40), 1420, 1030, INK, u2, 12)
    e = prog(t, X.DUR - .8, .8); (c.drawRect(skia.Rect(0, 0, W, H), P((0, 0, 0), e)) if e > 0 else None); return out(sf)


EDIT += [(326.40, s9a, 1, bread_break, .9, {}), (330.40, s9b, 1, None, 0, {}), (332.30, s9c, 1, None, 0, {}), (336.00, s9d, 0, None, 0, {}), (341.00, s9e, 1, cross, .5, {})]
STILL += [s9e]


# ==== TAIL ====
X.start(sorted(EDIT, key=lambda r: r[0]), still=tuple(STILL)); ED = X.ED
q = X.cues(); A = q.add; T = X.T0
# 1 · Rome's December
q.big(.20, .7, 10, .45); A(.25, 'crack', .35, 1.2); q.land(w(1, 'rome') + .05, .7, .9); A(w(1, 'wild'), 'pop', .5, 1.); q.ink(w(1, 'december', 1) + .05, .4); A(w(1, 'seneca'), 'paper', .4, .9); A(w(1, 'wrote'), 'marker', .5, 1.05)
A(w(1, 'saturnalia') - .1, 'stamp', .8, .9); q.hit(w(1, 'saturnalia') - .1, 9); q.ink(w(1, 'courts') + .05, .5); q.ink(w(1, 'work') + .05, .5, 1.1); q.land(w(1, 'gifts') + .05, .6); A(w(1, 'candles'), 'flame', .35, 1.1); A(w(1, 'clay'), 'tap', .5, .9); A(w(1, 'children'), 'pop', .4, 1.1)
A(w(1, 'toga') - .1, 'whoosh', .35, .9); A(w(1, 'cap') + .05, 'pop', .4, .85); q.land(w(1, 'slave') + .4, .4, .9); A(w(1, 'someone'), 'snuff', .25); A(w(1, 'joked'), 'tick', .4, 1.2); q.hit(w(1, 'year') - .05, 12); A(35.87, 'hit_big', .7); A(35.87, 'boom', .45); A(35.9, 'bell', .4, .9)
# 2 · our December: the table, the bill, the fear, three moves
for k_, n_ in enumerate(('table', 'family', 'drinks', 'bill')): q.land(w(2, n_) + .05, .55, .95 - .04 * k_)
A(w(2, 'january'), 'paper', .4, .9); A(w(2, 'quiet'), 'snuff', .3); A(w(2, 'fear'), 'sub', .4); A(w(2, 'lose'), 'drop', .35, .8); q.ink(w(2, 'seneca') + .05, .5); A(w(2, 'lose', 2), 'coin', .4, .85); q.tick(w(2, 'three') + .05, 3, .22, 'tick', .35, 1.1, .05)
q.mark(w(2, 'one'), .5); q.mark(w(2, 'one', 2), .5, 1.05); q.mark(w(2, 'one', 3), .5, 1.1); A(w(2, 'completely') - .2, 'riser', .18); ti = w(2, 'insane') - .05; q.big(ti, .8, 12, .6); A(ti, 'stamp', .9, .85); q.hit(ti, 11)
A(w(2, 'tired'), 'snuff', .25); q.star(w(2, 'grateful') + .1, .3); A(w(2, 'subscribe'), 'click', .6); q.star(w(2, 'subscribe') + .05, .4); A(w(2, 'keep', 1), 'paper_land', .5); A(w(2, 'heads') - .1, 'whoosh', .3, 1.1)
# 3 · ten in the morning: the table
A(w(3, 'ten') + .02, 'bell', .45, 1.); A(w(3, 'morning'), 'tick', .3, 1.2); A(w(3, 'loud'), 'pop', .5, .9); A(w(3, 'loud') + .05, 'whoosh_low', .25, .9); q.tick(w(3, 'two'), 2, .25, 'tap', .45, 1.); A(w(3, 'crowd') - .1, 'whoosh_low', .3, .8); A(w(3, 'corner'), 'step', .5, .9); A(w(3, 'judging'), 'snuff', .3)
q.big(w(3, 'neither') - .05, .8, 10, .55); A(w(3, 'neither'), 'glass', .25, .8); q.ink(w(3, 'not') + .05, .5); q.ink(w(3, 'unlike') + .05, .5, 1.1); A(w(3, 'sit'), 'paper_land', .6, .9); A(w(3, 'eat'), 'pop', .5, .9); A(w(3, 'laugh'), 'pop', .5, 1.05); A(w(3, 'open'), 'paper', .5, 1.); A(w(3, 'gifts') + .05, 'pop', .5, 1.15)
A(w(3, 'ask'), 'tap', .5, 1.); A(w(3, 'question'), 'bell', .25, 1.3); A(w(3, 'waited'), 'sub', .25); A(w(3, 'just') - .05, 'whoosh', .3, 1.); A(w(3, 'different') + .05, 'shimmer', .4); A(w(3, 'writes'), 'marker', .5, 1.); A(w(3, 'extravagance'), 'glass', .3, .9)
A(w(3, 'show') - .05, 'hit_soft', .5, .8); q.hit(w(3, 'show') - .05, 8); A(w(3, 'himself') - .05, 'punch', .5, .8); q.land(w(3, 'sermon') + .45, .55, .9); A(w(3, 'nobody') + .1, 'snuff', .3)
# 4 · three in the afternoon: the glass
A(w(4, 'three') + .02, 'bell', .45, .9); A(w(4, 'afternoon'), 'tick', .3, 1.2); A(w(4, 'fills') - .05, 'glass', .4, .9); q.tick(w(4, 'fourth') - .3, 4, .12, 'glass2', .15, 1., .04); A(w(4, 'seneca'), 'paper', .4, .9); q.ink(w(4, 'courage') + .05, .5); A(w(4, 'dry') - .05, 'snuff', .3); A(w(4, 'sober'), 'glass', .3, 1.2)
A(w(4, 'mob'), 'whoosh_low', .35, .8); A(w(4, 'drunk'), 'drop', .4, .8); A(w(4, 'vomiting', 1), 'suck', .4); A(w(4, 'yes'), 'marker', .6, 1.1); A(w(4, 'really'), 'tap', .5, .9); q.land(w(4, 'vomiting', 2) + .05, .7, .85); A(w(4, 'further'), 'whoosh', .3, 1.)
q.ink(w(4, 'control') + .05, .6); A(w(4, 'refuse'), 'latch', .5, 1.); A(w(4, 'crowd') + .05, 'whoosh_low', .3, .9); A(w(4, 'different') + .05, 'shimmer', .4); A(w(4, 'walking'), 'step', .5, 1.); A(w(4, 'easy'), 'tap', .5, 1.1); A(w(4, 'staying') - .05, 'sub', .35)
q.big(w(4, 'hard') - .05, .8, 12, .55); A(w(4, 'hard'), 'stone', .4, .8); A(w(4, 'hand'), 'paper_land', .55, .85); A(w(4, 'glass', 2), 'glass', .4, .8); A(w(4, 'story') - .05, 'whoosh_low', .3, .8)
# 5 · eleven at night: the fear (dark, gold neon, a heartbeat)
A(w(5, 'eleven') - .05, 'bell', .5, .6); A(w(5, 'eleven') - .05, 'sub', .4); A(w(5, 'night'), 'bell', .3, .5); A(w(5, 'asleep'), 'snuff', .25); A(w(5, 'fear'), 'sub', .45); A(w(5, 'fear') + .05, 'tick2', .3, .8); q.land(w(5, 'job') + .05, .4, .8); q.land(w(5, 'money') + .05, .4, .75)
A(w(5, 'january'), 'drop', .4, .7); A(w(5, 'lie'), 'creak', .3); q.tick(w(5, 'math') - .1, 4, .16, 'tick2', .2, .9); A(w(5, 'goes') - .1, 'suck', .35); A(w(5, 'strange'), 'shimmer', .3, .8); A(w(5, 'richest') - .05, 'coin', .5, .85); q.land(w(5, 'set') + .05, .5, .85)
A(w(5, 'scantiest') - .05, 'paper', .4, .8); A(w(5, 'cheapest'), 'tap', .4, .8); A(w(5, 'food'), 'knock', .35, .9); A(w(5, 'coarse'), 'paper', .4, .8); A(w(5, 'pallet'), 'creak', .35); A(w(5, 'bread'), 'knock', .45, .8); A(w(5, 'hard'), 'stone', .4, .8)
q.tick(w(5, 'three') + .02, 3, .25, 'tick2', .3, .95, .05); A(w(5, 'fast'), 'snuff', .3); A(w(5, 'off', 1), 'tear', .25, .9); q.mark(w(5, 'rehearsal'), .55, .9); A(w(5, 'ask') - .05, 'riser', .3); q.ink(w(5, 'question') + .05, .5, .9); A(w(5, 'is', 2) - .05, 'sub', .5)
q.ink(197.85, .7, .9); A(197.9, 'sub', .55); q.tick(198.0, 5, .2, 'crack', .1, 1.4, .05); A(198.9, 'snuff', .3)
# 6 · why would a rich man practice being poor: the soldier, the wrong day
q.big(199.20, .6, 8, .4); A(w(6, 'practice'), 'marker', .5, .9); q.land(w(6, 'poor') + .05, .8, .85); A(w(6, 'fortune'), 'coin', .5, .9); A(w(6, 'kind'), 'shimmer', .3, 1.1); A(w(6, 'soul'), 'glass', .3, .9); A(w(6, 'fortify'), 'stone', .5, .9); q.land(w(6, 'violence') + .05, .7, .9)
A(w(6, 'soldier') - .1, 'step', .5, .9); q.tick(w(6, 'peace') + .1, 3, .3, 'step', .3, 1., .05); A(w(6, 'digs'), 'chisel', .5, 1.); A(w(6, 'earthworks'), 'chisel', .45, .9); A(w(6, 'enemy'), 'snuff', .3); A(w(6, 'sight'), 'whoosh_low', .25, 1.1); A(w(6, 'nothing') - .05, 'drop', .4, .9)
q.hit(w(6, 'real') - .02, 10); A(w(6, 'real') - .02, 'hit_big', .6); A(w(6, 'real') - .02, 'boom', .25); A(w(6, 'ready'), 'bell', .45, 1.); A(w(6, 'flinch') - .05, 'buzz', .3, .8); q.big(w(6, 'crisis') - .05, .8, 12, .55); A(w(6, 'train') - .05, 'ink', .5, .9); tb6 = w(6, 'before'); A(tb6 - .05, 'stamp', .9, .9); q.hit(tb6 - .05, 9); ti6 = w(6, 'comes', 2) - .12; A(ti6, 'stamp', .95, .8); q.hit(ti6, 11)
A(w(6, 'opposite'), 'whoosh_low', .3, .8); A(w(6, 'december'), 'sand', .3, 1.); A(w(6, 'pretending'), 'snuff', .25); A(w(6, 'january') - .05, 'drop', .4, .8); A(w(6, 'afraid'), 'sub', .45); A(w(6, 'training') - .05, 'riser2', .3); tw = w(6, 'wrong') - .05; q.big(tw, 1., 16, .8); A(tw, 'stamp', .9, .8); q.hit(tw, 12); A(w(6, 'day', 2) + .3, 'sub', .45)
# 7 · the teacher of pleasure: a Gold Break at "steadfast"
A(w(7, 'part') + .05, 'tick', .4, 1.1); A(w(7, 'nobody'), 'snuff', .25); q.ink(w(7, 'seneca', 1) + .05, .5); A(w(7, 'invent'), 'tap', .5, .9); A(w(7, 'great'), 'paper', .4, .9); A(w(7, 'teachers'), 'paper_land', .5, .9); A(w(7, 'last') - .05, 'sub', .3); A(w(7, 'expect') + .05, 'tick', .4, .9); A(w(7, 'calls'), 'ink', .4, .9)
A(w(7, 'pleasure', 1) - .05, 'glass', .3, 1.1); te = w(7, 'epicurus') - .05; q.big(te, .8, 12, .6); A(te, 'stamp', .9, .85); q.hit(te, 11); A(w(7, 'boasted'), 'tick', .4, 1.3); A(w(7, 'penny'), 'coin', .6, 1.05); A(w(7, 'penny') + .12, 'coin', .4, 1.2); q.ink(w(7, 'epicurus', 2) + .05, .4)
A(w(7, 'ate'), 'tap', .5, .9); A(w(7, 'little') + .05, 'snuff', .25); A(w(7, 'less', 1), 'tick', .4, .9); A(w(7, 'happy'), 'shimmer', .3, .9); A(w(7, 'water') - .05, 'drop', .6, 1.); A(w(7, 'barley'), 'paper', .45, .9); A(w(7, 'meal'), 'tap', .4, .9); A(w(7, 'crusts'), 'knock', .5, .85); A(w(7, 'bread'), 'knock', .45, .8)
A(w(7, 'pleasure', 2), 'glass', .35, 1.); A(w(7, 'seneca', 2) + .05, 'ink', .4, .9); A(w(7, 'not') - .05, 'snuff', .3); A(w(7, 'shifty'), 'whoosh', .25, 1.1); A(w(7, 'needs') - .05, 'tick2', .3, 1.1); A(w(7, 'fillip') + .05, 'pop', .4, 1.2)
q.ink(w(7, 'pleasure', 3) + .05, .5, .95); A(w(7, 'steadfast') - .1, 'riser', .45); q.tick(275.7, 8, .30, 'crack', .16, 1.1, .035); A(276.8, 'sub', .5); A(277.0, 'riser2', .5, 1.1); tbg = 278.2; q.tick(tbg - .8, 6, .11, 'crack', .2, 1.3, .03)
q.big(tbg, 1.3, 30, 1.3); A(tbg + .02, 'glass', .9); A(tbg + .06, 'glass2', .85); A(tbg + .05, 'crack', .9, .8); A(tbg + .10, 'stone', .7, .8); A(tbg + .12, 'shimmer', .85); A(tbg + .35, 'chisel', .3, 1.2); A(tbg + 2.4, 'bell', .35)
q.land(w(7, 'word') + .05, .5, .9); q.tick(w(7, 'two') + .02, 2, .3, 'tick', .3, 1.); A(w(7, 'years') + .05, 'tick', .3, .9); A(w(7, 'ours'), 'bell', .35, 1.1); q.ink(w(7, 'pleasure', 4) + .05, .4); A(w(7, 'fine') - .05, 'shimmer', .35, 1.1)
# 8 · your December: keep it, then three days in January
A(w(8, "here's") - .02, 'tick', .4, 1.1); q.ink(w(8, 'december') + .05, .5); A(w(8, 'holiday') - .05, 'pop', .5, 1.); A(w(8, 'table') - .02, 'paper_land', .5, .95); A(w(8, 'way') + .02, 'tap', .45, 1.); A(w(8, 'open') - .02, 'paper_land', .6, .9); A(w(8, 'calendar') + .05, 'paper', .5, .95)
A(w(8, 'pick') + .35, 'marker', .45, 1.); q.tick(w(8, 'three') - .02, 3, .22, 'tick', .4, 1.1, .06); A(w(8, 'january'), 'drop', .35, 1.); A(w(8, 'cheapest') - .05, 'tap', .5, .9); A(w(8, 'food') + .05, 'knock', .35, .9); A(w(8, 'oldest') - .05, 'paper', .45, .8); A(w(8, 'clothes'), 'tap', .4, .9)
A(w(8, 'no') - .05, 'tick2', .4, .9); A(w(8, 'spending') + .02, 'tick2', .35, .85); A(w(8, 'owe') + .02, 'coin', .4, .9); A(w(8, 'nobody'), 'paper_land', .5, .9); A(w(8, 'know') + .02, 'snuff', .3); A(w(8, 'test') - .02, 'marker', .5, 1.); q.ink(w(8, 'yourself') + .02, .5, .9)
tsh = w(8, 'show') - .05; A(tsh, 'stamp', .85, .9); q.hit(tsh, 8); A(tsh + .45, 'tear', .3, 1.1); A(w(8, 'write') - .05, 'paper', .5, .9); q.tick(w(8, 'down'), 5, .14, 'ink', .14, 1.05, .02); A(w(8, 'afraid'), 'sub', .3); A(w(8, 'losing') + .02, 'tick2', .35, .8)
A(w(8, 'third') - .02, 'bell', .35, .9); A(w(8, 'night'), 'sub', .25); A(w(8, 'read') - .05, 'paper', .45, .9); A(w(8, 'ask') - .05, 'tick', .4, 1.); A(w(8, 'this') - .05, 'pop', .35, .9); q.ink(w(8, 'feared') + .05, .4); A(w(8, 'men') - .05, 'whoosh', .3, 1.)
A(w(8, 'never') - .05, 'snuff', .3); A(w(8, 'bread') - .02, 'knock', .4, .85); A(w(8, 'expensive') - .02, 'coin', .55, .8); q.hit(w(8, 'fear') - .05, 14); A(326.1, 'hit_big', .8); A(326.1, 'boom', .55); A(326.14, 'sub', .5)
# 9 · send it to him
A(w(9, 'mind') - .02, 'pop', .5, .9); A(w(9, 'smiling'), 'tick', .35, 1.3); A(w(9, 'table') + .02, 'paper_land', .4, 1.); A(w(9, 'scared') - .05, 'sub', .35); A(w(9, 'send') - .02, 'route', .6); A(w(9, 'send') + .22, 'pop', .5, 1.1); A(w(9, 'tonight'), 'tick', .4, 1.); A(w(9, 'fix') - .02, 'snuff', .25)
A(w(9, 'knows') - .02, 'bell', .3, 1.1); A(w(9, 'night') - .05, 'sub', .3); A(w(9, 'monday') - .02, 'paper_land', .6, .9); A(343.0, 'click', .4); A(343.05, 'shimmer', .3); A(w(9, 'letter'), 'tick', .4, 1.1); A(w(9, 'word') - .02, 'paper', .4, .9); A(w(9, 'waste'), 'snuff', .25)
A(w(9, 'holiday', 1) - .02, 'pop', .4, 1.); A(w(9, 'stay'), 'bell', .5, .95); A(w(9, 'stay') + .05, 'shimmer', .6); q.star(w(9, 'steadfast'), .3)
CUES, HITS = q.done()
frame, DUR, OFF, T0 = X.frame, X.DUR, 0., X.T0
if 'mixer' in sys.modules: more_sounds(sys.modules['mixer'])

# =============================================================== the score: Bb major (glockenspiel, pizzicato, marimba) → at 23:00 one oboe in G minor → full Bb major only at "steadfast"
import numpy as np
#      bass     cello pair       viola pair       violin pair          (A#=Bb, D#=Eb)
CH = {'B': ('A#1', ('A#2', 'F3'), ('D4', 'F4'), ('A#4', 'D5')), 'E': ('D#2', ('D#3', 'A#3'), ('G3', 'A#3'), ('D#4', 'G4')), 'F': ('F2', ('F3', 'C4'), ('A3', 'C4'), ('F4', 'A4')),
      'Gm': ('G1', ('G2', 'D3'), ('A#3', 'D4'), ('G4', 'A#4')), 'Cm': ('C2', ('C3', 'G3'), ('D#4', 'G4'), ('C5', 'D#5')), 'Dm': ('D2', ('D3', 'A3'), ('F3', 'A3'), ('D4', 'F4')),
      'D': ('D2', ('D3', 'A3'), ('F#4', 'A4'), ('D5', 'F#5')), 'G5': ('G1', ('G2', 'D3'), ('G3', 'D4'), ('D4', 'G4')), 'B5': ('A#1', ('A#2', 'F3'), ('A#3', 'F4'), ('F4', 'A#4')),
      'B8': ('A#1', ('A#2', 'F3'), ('D4', 'A#4'), ('F5', 'D6')), 'Ed': ('D#2', ('D#3', 'A#3'), ('G3', 'A#3'), ('F#4', 'A#4'))}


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


def oline(s, t, notes, v=.3, beat=.7):
    """The oboe: long breaths, [(note, beats)]; None is a rest."""
    for nn, d in notes:
        if nn: s.play('oboe', nn, t, d * beat + .15, v, .28, .7)
        t += d * beat


def pulse(s, t0, t1, chs, v=.3, step=.5, bar=4, mar=True):
    """A festive pulse: pizzicato bass on the beat, violin pizzicato on the off-beats, marimba every second bar; the chord changes each bar."""
    i = 0; t = t0
    while t < t1:
        bs, ce, va, vl = CH[chs[(i // bar) % len(chs)]]; n = i % bar
        if n % 2 == 0: s.play('bass_pizz', bs, t, .9, v * 1.2)
        else: s.play('vpizz', vl[(i // 2) % 2], t, .5, v)
        if mar and n == 2: s.play('marimba', ce[1], t, .5, v * .9)
        i += 1; t += step


def beat_(s, t0, t1, p, v=.2, note='D2'):
    """A plain heartbeat on the timpani: two beats, a rest."""
    t = t0; r = np.random.default_rng(int(t0))
    while t < t1: s.timp(t, v, note); s.timp(t + .22 + r.uniform(-.015, .015), v * .7, note); t += p * (1 + r.uniform(-.02, .02))


TA = (('D6', 1), ('F6', 1), ('D6', 1), ('C6', 1), ('A#5', 2), ('C6', 1), ('D6', 1), ('F6', 3), (None, 1))                          # the festive tune
TB = (('A#5', 1), ('C6', 1), ('D6', 2), ('F6', 1), ('G6', 1), ('F6', 2), ('D6', 1), ('C6', 1), ('A#5', 3), (None, 1))


def score(s):
    # 1 · Rome's December: a plain fifth, then the festival tune in B-flat
    pad(s, .4, 4.6, ('B5',), .16, 'bc', None, 1.4); tune(s, 4.7, TA, .24); pad(s, 4.6, 10.2, ('B', 'E'), .2, 'bcv'); pulse(s, 10.3, 31.0, ('B', 'E', 'F', 'B', 'Gm', 'E', 'F', 'B'), .28); pad(s, 10.3, 31.0, ('B', 'E', 'F', 'B', 'Gm', 'E', 'F', 'B'), .2, 'bcvl', .24)
    tune(s, 13.9, TB, .26); tune(s, 22.0, TA[:7], .14); pad(s, 31.0, 34.6, ('Gm',), .18, 'bcv'); pad(s, 34.6, 36.9, ('F',), .18, 'bcvl', None, .6); s.timp(35.87, .6, 'A#1')
    # 2 · our December: the same chords, with the fear under them
    pulse(s, 36.9, 43.4, ('B', 'E', 'F', 'B'), .26); pad(s, 36.9, 43.4, ('B', 'E', 'F', 'B'), .2, 'bcvl'); tune(s, 37.7, TB, .22)
    pad(s, 43.5, 51.0, ('Gm', 'Cm', 'D'), .2, 'bcv', .27); [s.play('trem', nn, 46.0, 4.6, .18, 1.2, .8) for nn in ('G3', 'D4')]; pad(s, 51.0, 56.0, ('Cm', 'Gm'), .2, 'bcv'); pad(s, 56.0, 63.2, ('B', 'Gm', 'Cm'), .22, 'bcvl'); pulse(s, 56.2, 63.4, ('B', 'Gm', 'Cm'), .2, .5, 4, False)
    s.timp(ti, .8, 'A#1'); s.play('bass', 'A#1', ti, 2., .5, .02, 1.3); pad(s, 65.4, 68.9, ('Gm', 'Dm'), .2, 'bcv'); pad(s, 69.0, 74.7, ('B', 'E', 'F', 'B'), .24, 'bcvl', .3); pulse(s, 69.2, 74.7, ('B', 'E', 'F', 'B'), .2); tune(s, 70.2, TB, .15)
    # 3 · ten in the morning: join the table, in a different way
    pulse(s, 74.7, 87.2, ('B', 'E', 'F', 'B'), .3, .5); pad(s, 74.7, 87.2, ('B', 'E', 'F', 'B'), .2, 'bcvl'); tune(s, 75.9, TA, .26); pad(s, 87.3, 93.4, ('Gm', 'Cm', 'F'), .22, 'bcv'); pad(s, 93.4, 98.2, ('B', 'E'), .22, 'bcvl')
    pulse(s, 94.2, 98.2, ('B', 'E'), .3); tune(s, 94.3, TB, .26); pad(s, 98.3, 102.5, ('F', 'B'), .2, 'bcv'); tune(s, 99.0, (('F6', 3), ('D6', 2), ('C6', 3)), .22, 'glock', .6); pad(s, 102.6, 109.6, ('B', 'E', 'F', 'B'), .26, 'bcvl'); pulse(s, 102.7, 109.6, ('B', 'E', 'F', 'B'), .3); tune(s, 103.0, TA, .26)
    pad(s, 109.7, 115.4, ('Gm', 'Cm', 'Gm'), .2, 'bcv'); [s.play('trem', nn, 111.0, 4., .16, 1., .8) for nn in ('G3', 'D4')]; pad(s, 115.5, 118.8, ('F', 'B'), .22, 'bcvl', None, .8)
    # 4 · three in the afternoon: the festival tilts
    pulse(s, 118.8, 123.4, ('E', 'B'), .26, .6, 4, False); pad(s, 118.8, 123.4, ('E', 'B'), .18, 'bcv'); pad(s, 123.5, 130.0, ('B', 'Gm', 'Cm'), .2, 'bcv', .24); tune(s, 124.0, (('F6', 2), ('D6', 2), ('C6', 4)), .2, 'glock', .6)
    pad(s, 130.2, 134.6, ('Gm', 'D'), .24, 'bcvl', .3); [s.play('trem', nn, 130.4, 4., .2, 1., .8) for nn in ('G3', 'D4')]; s.play('vpizz', 'D5', w(4, 'yes'), .6, .4); pad(s, 134.8, 143.6, ('Cm', 'E', 'B', 'F'), .22, 'bcvl', .3)
    pad(s, 143.7, 146.6, ('Gm',), .2, 'bcv'); pad(s, 146.7, 150.5, ('Cm', 'F'), .26, 'bcvl', .3); pad(s, 150.6, 155.0, ('B', 'Gm'), .24, 'bcvl', .2); tune(s, 151.0, (('D6', 3), ('C6', 2), ('A#5', 4)), .2, 'glock', .6)
    # 5 · eleven at night: the party is gone; one oboe and a heartbeat
    pad(s, 155.0, 156.3, ('Gm',), .16, 'bc', None, 1.); beat_(s, 156.8, 195.4, 1.25, .2); pad(s, 156.6, 172.0, ('G5',), .14, 'bc', None, 1.4)
    oline(s, 157.4, (('D5', 4), ('A#4', 3), ('A4', 2), ('G4', 6)), .3); oline(s, 163.4, (('A#4', 3), ('G4', 3), ('A4', 2), ('F4', 7)), .3); oline(s, 168.4, (('D5', 3), ('C5', 2), ('A#4', 4), ('A4', 3)), .2)
    pad(s, 172.0, 177.0, ('Gm', 'Cm'), .18, 'bcv', .22); oline(s, 173.0, (('G4', 2), ('A#4', 2), ('D5', 5)), .17); pad(s, 177.0, 185.5, ('Cm', 'Gm', 'D'), .2, 'bcv', .28); oline(s, 179.5, (('F5', 4), ('D#5', 2), ('D5', 5)), .28)
    pad(s, 185.6, 191.5, ('Cm', 'D'), .26, 'bcvl', .32); [s.play('trem', nn, 186.0, 5., .22, 1.2, .8) for nn in ('G3', 'D4')]; pad(s, 191.6, 195.4, ('Gm',), .26, 'bcv', .32); oline(s, 192.6, (('D5', 5), ('A#4', 4)), .3)
    s.timp(195.6, .5, 'G2', roll=1.6)
    # 6 · why would a rich man practice being poor: the soldier, the wrong day
    pad(s, 199.2, 202.6, ('G5',), .16, 'bc', None, 1.); oline(s, 199.8, (('G4', 3), ('A#4', 2), ('D5', 5)), .26); pad(s, 202.7, 209.0, ('Gm', 'Cm', 'D'), .2, 'bcv', .28); beat_(s, 209.5, 218.0, .9, .22, 'G2'); pad(s, 210.4, 218.0, ('G5', 'Cm', 'G5'), .18, 'bcv', .22)
    for k_ in range(9): s.play('bass_pizz', 'G1', 210.8 + k_ * .9, .8, .5)
    pad(s, 218.1, 220.8, ('F', 'B'), .17, 'bcvl', .26, .5); s.timp(218.2, .5, 'A#1'); pad(s, 220.9, 223.8, ('Cm', 'D'), .26, 'bcvl', .32); pad(s, 223.9, 226.4, ('Gm', 'Cm'), .24, 'bcv'); beat_(s, 224.4, 226.4, .8, .3, 'G2')
    pad(s, 226.5, 228.2, ('G5',), .16, 'bc'); tune(s, 228.3, (('D6', 1), ('F6', 1), ('D6', 1), ('C6', 1), ('A#5', 2)), .14, 'glock', .6); pad(s, 228.3, 231.9, ('B5',), .16, 'bc'); pad(s, 232.0, 235.0, ('Gm', 'Cm'), .2, 'bcv'); s.timp(tw, .75, 'G2'); s.play('bass', 'G1', tw, 3., .5, .02, 1.3); oline(s, tw + .5, (('D5', 5),), .24)
    # 7 · the teacher of pleasure; the Gold Break
    pad(s, 239.4, 244.0, ('G5',), .14, 'bc'); oline(s, 240.2, (('G4', 3), ('A#4', 3), ('A4', 5)), .24); pad(s, 244.2, 253.0, ('Gm', 'Cm', 'Gm'), .18, 'bcv', .24); s.timp(te, .75, 'G2'); s.play('bass', 'G1', te, 3., .5, .02, 1.3); tune(s, w(7, 'penny') - .1, (('D6', 1), ('G6', 2)), .16, 'glock', .7)
    pad(s, 254.0, 263.5, ('Cm', 'Gm', 'D'), .18, 'bcv', .24); oline(s, 258.6, (('F5', 4), ('D5', 3), ('A#4', 5)), .26); pad(s, 263.6, 268.2, ('G5',), .15, 'bc'); [s.play('cello_spic', nn, t_, .6, .5) for nn, t_ in (('G2', w(7, 'water')), ('D3', w(7, 'barley')), ('G3', w(7, 'crusts')))]
    pad(s, 268.3, 274.0, ('Gm', 'B', 'F'), .2, 'bcv', .28); oline(s, 269.6, (('D5', 3), ('F5', 3), ('A#5', 4)), .28); pad(s, 274.1, 277.7, ('E', 'F'), .26, 'bcvl', .38, .5); [s.play('trem', nn, 275.7, 2., .2, .8, .5) for nn in ('F3', 'C4')]; s.timp(tbg - 1.2, .55, 'A#1', roll=1.1)
    s.timp(tbg, 1., 'A#1'); s.play('bass', 'A#1', tbg, 6., .7, .02, 1.5); pad(s, tbg, tbg + 7.4, ('B8',), .34, 'bcvl', None, .08); tune(s, tbg + .2, (('F6', 1), ('A#5', 1), ('D6', 1), ('F6', 1), ('A#6', 4)), .24, 'glock', .6); pad(s, tbg + 2.4, 286.9, ('B', 'E', 'F'), .24, 'bcvl', .3, .8)
    # 8 · your December: warm, then three small days
    pulse(s, 286.9, 293.0, ('B', 'E', 'F', 'B'), .26); pad(s, 286.9, 293.0, ('B', 'E', 'F', 'B'), .22, 'bcvl'); tune(s, 288.0, TA, .24); pad(s, 293.2, 296.0, ('F', 'B'), .2, 'bcv'); tune(s, w(8, 'pick') + .3, (('F6', 1), ('D6', 1), ('A#5', 3)), .2, 'glock', .6)
    pad(s, 296.2, 304.0, ('Gm', 'Cm', 'Gm', 'D'), .18, 'bcv', .22); pad(s, 304.1, 308.2, ('E', 'B'), .22, 'bcvl'); pad(s, 308.3, 313.0, ('G5',), .15, 'bc'); oline(s, 309.6, (('D5', 3), ('A#4', 2), ('G4', 6)), .26); pad(s, 313.1, 320.2, ('Gm', 'Cm', 'Gm', 'D'), .18, 'bcv', .24); oline(s, 316.2, (('A#4', 3), ('D5', 3), ('C5', 5)), .26)
    pad(s, 320.4, 324.6, ('E', 'F', 'B'), .22, 'bcvl', .26); s.timp(326.1, .6, 'A#1'); s.play('bass', 'A#1', 326.1, 3., .5, .02, 1.3); pad(s, 326.1, 327.3, ('B5',), .18, 'bcv')
    # 9 · send it to him, Monday, goodbye
    oline(s, 327.4, (('D5', 3), ('A#4', 3), ('A4', 4)), .24); pad(s, 327.1, 332.4, ('Gm', 'Cm'), .16, 'bcv'); pad(s, 332.4, 335.3, ('F', 'B'), .22, 'bcvl'); pad(s, 335.4, 340.6, ('B', 'E', 'B'), .22, 'bcvl'); tune(s, 336.0, (('F6', 2), ('D6', 2), ('A#5', 4)), .18, 'glock', .6)
    pulse(s, 341.0, 349.0, ('B', 'E', 'F', 'B'), .24); pad(s, 341.0, 349.0, ('B', 'E', 'F', 'B'), .2, 'bcvl', .26); tune(s, 343.0, TB, .24); tune(s, 349.2, (('D6', 1), ('F6', 2)), .2, 'glock', .6)
    tf = w(9, 'stay'); s.timp(tf - 1.0, .5, 'A#1', roll=.95); s.timp(tf, .85, 'A#1'); pad(s, tf - .05, DUR + .8, ('B8',), .36, 'bcvl', None, .12); tune(s, tf + .3, (('F6', 3), ('A#6', 5)), .2, 'glock', .7)


if __name__ == '__main__': X.main(globals())
