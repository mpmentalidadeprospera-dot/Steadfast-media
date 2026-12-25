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
    for i, tt in enumerate((w(1, 'gifts'), w(1, 'of'), tg)): candle(c, 1000 + i * 150, 840, 150 + 30 * (i % 2), eo(prog(t, tt + .05, .3)), 1., t, False)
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
    sf, c = sheet_bg(9); td = w(1, 'days'); f = N(800, 250); em(c, 'FOR DAYS.', 250, CX, 520, t, w(1, 'for') - .1, w_=800); k = prog(t, td - .2, 1.5); tally(c, 560, 830, 17, k, 1.0, INK, (226, 178, 52), 48, 3); return out(sf)


def s1i(t):
    sf, c = sheet_bg(2); tm, tn, ty = w(1, 'month', 2), w(1, 'now'), w(1, 'year'); k1 = 1 - eio(prog(t, tn - .5, .5)); a1 = eo(prog(t, w(1, 'once') - .3, .5))
    jan_cal(c, 480, 560, 620 * (.7 + .3 * k1), 470 * (.7 + .3 * k1), (), a1 * 1., a1, t, 'DECEMBER', 1, 31)
    em(c, 'once December', 70, 480, 220, t, w(1, 'once') - .05, w_='fell', it=True, out_=tn - .1); em(c, 'was a month', 64, 480, 930, t, tm - .05, w_='fell', it=True, out_=tn - .1)
    for j in range(12):
        tt = tn + .06 * j if j < 3 else tn + .2 + .05 * (j - 3); u = eo(prog(t, tt, .3))
        if u > 0 and t > tn - .05: jan_cal(c, 1120 + (j % 4) * 235, 190 + (j // 4) * 235, 210 * u, 180 * u, (), 1., u, t, ('JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC')[j], 4, 31)
    hl(c, 'A YEAR.', 170, 1440, 990, t, ty - .1, 800, 'c', 6); return out(sf)


EDIT += [(0, s1a, 1, None, 0, {}), (3.75, s1b, 1, None, 0, {}), (7.2, s1c, 1, cross, .4, {}), (13.3, s1d, 1, tablecloth_pull, .7, {}), (16.9, s1e, 1, None, 0, {}), (22.3, s1f, 1, None, 0, {}), (25.1, s1g, 1, None, 0, {}), (29.0, s1h, 1, None, 0, {}), (30.9, s1i, 1, None, 0, {})]

# ==== TAIL ====
X.start(sorted(EDIT, key=lambda r: r[0]), still=tuple(STILL)); ED = X.ED
frame, DUR, OFF, T0 = X.frame, X.DUR, 0., X.T0
if __name__ == '__main__': X.main(globals())
