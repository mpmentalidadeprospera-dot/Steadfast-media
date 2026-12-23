"""'How to Control Your Emotions Without Going Cold' · f09, 16:9, narrated by Jett (23/12/2026).
The symbol: two hands. A cold white plaster hand (Rodin, The Met) that holds nothing, and a small hand in gold; at the end a living hand in ink holds the small one.
Transitions new in this film: crack_open, floorplan_zoom, rope_pull, candle_out, page_turn (once). Objects new in kit.py: floorplan, person_top, coldcut, rope, wax_card, crack_lines, fasti, stamp.
python3 dev9.py folha.png 1,3,5 4 .25   ·   python3 tools/audit.py f09_father   ·   VSCO=... tools/finish.sh f09_father <dir>"""
import json, math, sys
from film import *
import exile as E
AUDIO = 'f09_the-father'
X = Film('f09_father', {1: .40, 2: 26.94, 3: 73.12, 4: 112.08, 5: 154.23, 6: 202.23, 7: 243.24, 8: 286.87, 9: 326.54}, 355.0, words='f09_the-father'); w, em = X.w, X.em
N = lambda q, s: F(nr(q), s)
FL = lambda s, it=True: F(fell(it), s)
WHITE = (244, 240, 230); EDIT = []; STILL = []


def seq(k, word, n, occ=1):
    """Times of n words said one after another, starting with the occ-th `word` of block k."""
    ws = X._w[k]; i = [j for j, q in enumerate(ws) if q[0] == word][occ - 1]; return [X.T0[k] + q[1] for q in ws[i:i + n]]


# =============================================================== the house: plan, people
PX, PY, PW_, PH_ = 1380, 540, 900, 760          # where the plan stands when text goes on the left


def plan(c, t, t0=0., dur=1., lit=None, dark=False, cx=PX, cy=PY, wd=PW_, hh=PH_, a=1.):
    """The Roman house in plan; draws itself from t0 for dur seconds. Returns the (u, v) -> canvas mapping."""
    return floorplan(c, cx, cy, wd, hh, eo(prog(t, t0, dur)) if dur else 1., lit, a, dark)


def sayno(c, x, y, k, s=1.):
    """A speech bubble with nothing in it, crossed out."""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * (.6 + .4 * eo(k)), s * (.6 + .4 * eo(k))); r = skia.RRect.MakeRectXY(skia.Rect(-120, -64, 120, 64), 40, 40); p = skia.Path(); p.moveTo(-40, 60); p.lineTo(-70, 120); p.lineTo(10, 62); p.close()
    c.drawRRect(r, P((252, 248, 236), clamp(k * 2))); c.drawPath(p, P((252, 248, 236), clamp(k * 2))); c.drawRRect(r, stroke(INK, clamp(k * 2), 6)); c.drawPath(p, stroke(INK, clamp(k * 2), 6)); c.restore()


# =============================================================== 1 · the father who left
def hook_text(c):
    f = N(800, 250); wn, wc = f.measureText('NOT'), f.measureText('COLD.'); x0 = CX - (wn + 50 + wc) / 2; neon(c, text_path('NOT', f, x0 + wn / 2, 290), 1., 0., 1.); line(c, 'COLD.', f, x0 + wn + 50 + wc / 2, 290, WHITE, 1.)


def thumb_a(c, t=0., hit=.2):
    """Thumbnail A, also the first frame: the cold hand that holds nothing, a small gold hand coming, NOT COLD."""
    hand_cold(c, 700, 610, 560, 0., 1., True, glow=1.); hand_small(c, 1640, 700, 210, 8., 1., 1.); hook_text(c)


def row(c, t, y, parts, gap=30):
    """A row of key words, centred, each landing on its own word. parts = (text, size, weight or 'fell', time, kwargs)."""
    fs = [F(fell(k.get('it', False)), sz) if wt == 'fell' else F(nr(wt), sz) for (s_, sz, wt, t0, k) in parts]; ws = [f.measureText(p[0]) for f, p in zip(fs, parts)]; x = CX - (sum(ws) + gap * (len(parts) - 1)) / 2
    for (s_, sz, wt, t0, k), wd in zip(parts, ws): em(c, s_, sz, x, y, t, t0, w_=wt, anchor='l', **k); x += wd + gap


def s1a(t):
    sf, c = dark_bg(CX, 600, .9); hit = .20
    if t < hit: thumb_a(c); return out(sf)
    u = prog(t, hit, 1.1); flash = math.exp(-(t - hit) * 7); hand_cold(c, 700, 610, 560, 0., 1., True, glow=1.); k_ = eo(prog(t, hit, 3.6)); hand_small(c, 1640 - 330 * k_, 700 - 30 * k_, 210, 8., 1., 1.)
    crack_lines(c, 780, 600, eo(u), 3, 14, 1.4, a=.9 * (1 - prog(t, 3.2, .8))); hook_text(c); c.drawRect(skia.Rect(0, 0, W, H), P((255, 214, 120), .45 * flash, BlendMode=skia.BlendMode.kPlus))
    row(c, t, 925, [('how to', 84, 'fell', w(1, "here's"), dict(rgb=LIGHT, it=True)), ('control', 200, 780, w(1, 'control'), dict(gold=True)), ('your emotions', 96, 620, w(1, 'emotions'), dict(rgb=LIGHT))], 34)
    row(c, t, 1030, [('without going', 76, 'fell', w(1, 'without'), dict(rgb=LIGHT, it=True)), ('cold', 112, 800, w(1, 'cold'), dict(rgb=WHITE))], 26)
    dust(c, t, 50, 3, .7); return out(sf)


def s1b(t):
    sf, c = sheet_bg(3); u = t - 4.4; print_on(c, 'epictetus_bonnart.jpg', 520, 540, 760 + 10 * u, -1.2, gamma=.95, clahe=1.8, size=1.6)
    em(c, 'Epictetus', 150, 1330, 300, t, w(1, 'epictetus') - .05, w_=790); em(c, 'two thousand', 96, 1330, 470, t, w(1, 'two'), w_=640); em(c, 'years ago', 96, 1330, 580, t, w(1, 'thousand') + .25, w_='fell', it=True)
    cite(c, 'EPICTETUS · ENGRAVING BY HENRI BONNART, C. 1700', t, 5.2, 520, 1040, size=19); return out(sf)


def s1c(t):
    sf, c = sheet_bg(4); mp = plan(c, t, 7.2, 1.2); tf, tt = w(1, 'father'), w(1, 'terrible'); x, y = mp(.5, lerp(.56, .50, eo(prog(t, tf, 1.5)))); person_top(c, x, y, 1.7, eo(prog(t, tf - .3, .3)), 0.)
    em(c, 'a father', 140, 130, 330, t, tf - .05, w_=790, anchor='l'); em(c, 'who had just done', 66, 134, 450, t, w(1, 'just'), w_='fell', it=True, anchor='l')
    f = N(780, 130); k = eo(prog(t, tt - .05, .2)); marker(c, 120, 140 + f.measureText('terrible') + 20, 690 - 52, 124, eio(prog(t, tt + .15, .3)), 6) if k > 0 else None; em(c, 'terrible', 130, 134, 690, t, tt - .05, w_=780, anchor='l'); em(c, 'something', 70, 134, 570, t, w(1, 'something'), w_='fell', it=True, anchor='l'); return out(sf)


def s1d(t):
    sf, c = dark_bg(CX, 560, .95); tl = w(1, 'love'); em(c, 'LOVE.', 460, CX, 690, t, tl - .02, gold=True, w_=800); em(c, 'out of', 80, CX, 260, t, w(1, 'out'), rgb=LIGHT, w_='fell', it=True); hand_small(c, 1560, 930, 120, 6., .8 * eo(prog(t, tl + .5, 1.)), 1.); dust(c, t, 60, 3, .8); return out(sf)


def s1e(t):
    sf, c = sheet_bg(5); td, ts, tn, tw = w(1, 'daughter'), w(1, 'sick'), w(1, 'nobody'), w(1, 'word'); fl = .85 + .15 * math.sin(t * 5.)
    mp = plan(c, t, 0, 0, {'L2': eo(prog(t, td, .9)) * fl}); x, y = mp(.16, .65); person_top(c, x, y, .9, 1., eo(prog(t, td, .9)), rot=90)
    for i, (u, v) in enumerate(((.42, .5), (.55, .62), (.46, .8))): xx, yy = mp(u, v); person_top(c, xx, yy, 1., eo(prog(t, tn + .1 * i, .3)), 0., rot=20 * i)
    sx, sy = mp(.64, .42); sayno(c, sx, sy, prog(t, tw - .05, .25)); k = eio(prog(t, tw + .5, .3)); (strike(c, sx - 130, sx + 130, sy, k, 12, INK, 4) if k > 0 else None)
    em(c, 'his little daughter', 74, 130, 300, t, td - .05, w_='fell', it=True, anchor='l'); em(c, 'was sick', 150, 130, 440, t, ts - .05, w_=790, anchor='l'); em(c, 'nobody in the house', 70, 134, 640, t, tn - .05, w_=640, anchor='l'); em(c, 'says the word', 70, 134, 740, t, tw - .3, w_='fell', it=True, anchor='l'); return out(sf)


def s1f(t):
    sf, c = sheet_bg(6); tf, tw = w(1, 'father', 2), w(1, 'watch'); mp = plan(c, t, 0, 0, {'L2': .9}); x, y = mp(.16, .65); person_top(c, x, y, .9, 1., 1., rot=90); u = eo(prog(t, tw - .2, .8)); x, y = mp(.31, .47); person_top(c, x, y, 1.2, 1., 0., rot=-110 * u)
    em(c, 'her father', 130, 130, 330, t, tf - .05, w_=790, anchor='l'); em(c, "couldn't stand", 74, 134, 470, t, w(1, 'stand') - .1, w_='fell', it=True, anchor='l'); f = N(780, 150); marker(c, 120, 140 + f.measureText('to watch') + 20, 650 - 58, 140, eio(prog(t, tw + .1, .3)), 8); em(c, 'to watch', 150, 134, 650, t, tw - .08, w_=780, anchor='l'); return out(sf)


def s1g(t):
    sf, c = dark_bg(PX, 580, .9); tl, tw, th = w(1, 'left'), w(1, 'walked'), w(1, 'house'); mp = plan(c, t, 0, 0, {'L2': .95}, True); x, y = mp(.16, .65); person_top(c, x, y, .9, 1., 1., True, 90)
    q = along([mp(.31, .47), mp(.46, .60), mp(.50, .86), mp(.50, 1.02), mp(.50, 1.30)]); k = eio(prog(t, w(1, 'he', 2) - .1, 2.3)); xx, yy = at(q, k); person_top(c, xx, yy, 1.2, 1., 0., True, 0)
    em(c, 'HE LEFT.', 200, 120, 330, t, tl - .04, gold=True, w_=800, anchor='l'); em(c, 'walked out of', 66, 130, 470, t, tw - .1, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'his own house', 100, 130, 580, t, th - .15, rgb=LIGHT, w_=640, anchor='l'); dust(c, t, 40, 3, .6); return out(sf)


def s1h(t):
    sf, c = dark_bg(CX, 600, .85); ts, tn, tb = w(1, 'stayed'), w(1, 'sent'), w(1, 'better'); z = lerp(1., .5, eio(prog(t, ts - .2, 1.2))); c.save(); cam(c, z, PX - (PX - CX) / z, PY - (PY - CY) / z); mp = plan(c, t, 0, 0, {'L2': .95 * (1 - .15 * prog(t, tb, .5))}, True)
    q = along([mp(.5, 1.3), (900, 1700), (-100, 1900)]); xx, yy = mp(.5, 1.3); person_top(c, xx, yy, 1.2, 1., 0., True, 0); c.restore()
    k = eio(prog(t, tn - .1, 1.4)); q2 = along([(1900, 160), (1500, 260), (1000, 500), (PX - 20, 540)]); x, y = at(q2, k); (envelope(c, x, y, 220, -10 + 18 * k, 1 - prog(t, tn + 1.4, .2)) if t < tn + 1.6 else None)
    em(c, 'and stayed away', 92, 130, 300, t, ts - .1, rgb=LIGHT, w_=640, anchor='l'); em(c, 'until word came', 70, 134, 420, t, tn - .35, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'she was better', 100, 130, 600, t, tb - .15, gold=True, w_=700, anchor='l'); dust(c, t, 40, 3, .6); return out(sf)


EDIT += [(0, s1a, 0, None, 0, {}), (4.40, s1b, 1, crack_open, .9, dict(cx=900, cy=640)), (7.20, s1c, 1, None, 0, {}), (10.30, s1d, 0, None, 0, {}), (12.00, s1e, 1, floorplan_zoom, .8, dict(cx=PX - 400, cy=PY + 60)), (17.20, s1f, 1, None, 0, {}), (20.30, s1g, 0, None, 0, {}), (23.00, s1h, 0, None, 0, {})]
STILL += [s1a]


# =============================================================== 2 · the promise
def pair(c, x, y, a, gap, k=0., life=0.):
    person_top(c, x - gap / 2, y, 2.4, a, life, rot=0); person_top(c, x + gap / 2 + 90 * k, y, 2.4, a, 0., rot=0)


def card(c, x, y, t, t0, rot, label, draw, w_=520, h_=470):
    """A paper card thrown on the table; draw(c) paints on it in its own coordinates; the caption comes after."""
    u = prog(t, t0, .25)
    if u <= 0: return
    k = eo(u); c.save(); c.translate(0, -(1 - k) * 420); sheet(c, x, y, w_, h_, rot, clamp(u * 2.4)); draw(c); line(c, label, FL(60), 0, h_ / 2 - 46, INK, clamp(u * 2.4)); c.restore(); c.restore()


def s2a(t):
    sf, c = sheet_bg(2); mp = plan(c, t, 0, 0, {}, False); tn = w(2, 'not'); u = eo(prog(t, w(2, 'maybe'), 2.4)); x, y = mp(.5, lerp(.55, 1.2, u)); person_top(c, x, y, 1.5, 1., 0.)
    em(c, 'maybe', 90, 134, 300, t, w(2, 'maybe') - .05, w_='fell', it=True, anchor='l'); em(c, "you've done it too.", 100, 130, 440, t, w(2, 'done') - .1, w_=780, anchor='l'); f = FL(90); a = eo(prog(t, tn - .1, .25))
    if a > 0: left(c, 'not with a child.', f, 134, 640, INK, a); strike(c, 120, 140 + f.measureText('not with a child.'), 612, eio(prog(t, tn + 1., .3)), 12, INK, 3)
    return out(sf)


def s2b(t):
    sf, c = sheet_bg(5); tb, tf, tm = w(2, 'brother'), w(2, 'friend'), w(2, 'marriage'); y = 470; em(c, 'maybe a', 60, 134, 150, t, w(2, 'brother') - .5, w_='fell', it=True, anchor='l', out_=tb + 4)
    def d1(c): pair(c, 0, -30, 1., 250, eo(prog(t, tb + .8, 1.6)), 0.)
    def d2(c):
        c.drawRect(skia.Rect(-190, -100, 130, 50), P((246, 240, 224))); c.drawRect(skia.Rect(-190, -100, 130, 50), stroke(INK, 1, 5)); c.drawRect(skia.Rect(-190, -100, -110, 50), P((234, 226, 206))); c.drawRect(skia.Rect(-190, -100, -110, 50), stroke(INK, 1, 4)); person_top(c, -90, -26, 2., 1., 0., rot=90); person_top(c, 205, -26, 2., eo(prog(t, tf + .6, .4)), 0.)
    def d3(c): person_top(c, -110, -30, 2.4, 1., 0., rot=-90); person_top(c, 110, -30, 2.4, 1., 0., rot=90); c.drawLine(0, -110, 0, 60, stroke(INK, .6 * eo(prog(t, tm + .6, .5)), 4))
    card(c, 360, y, t, tb - .3, -3, 'a brother', d1); card(c, 960, y + 20, t, tf - .3, 2, 'a friend', d2); card(c, 1560, y, t, tm - .3, -2, 'a marriage', d3)
    em(c, 'in trouble', 66, 360, 880, t, w(2, 'trouble') - .1, w_='fell', it=True); em(c, 'in a hospital bed', 66, 960, 880, t, w(2, 'bed') - .5, w_='fell', it=True); em(c, 'going quiet', 66, 1560, 880, t, w(2, 'quiet') - .35, w_='fell', it=True); return out(sf)


def s2c(t):
    sf, c = sheet_bg(6); u = t - 36.0; print_on(c, 'epictetus_seated.jpg', 540, 560, 860 + 10 * u, -1., gamma=.95, clahe=1.8, size=1.6)
    em(c, 'this father told', 70, 1280, 270, t, w(2, 'father') - .05, w_='fell', it=True); em(c, 'Epictetus', 150, 1280, 420, t, w(2, 'epictetus') - .05, w_=790); em(c, 'himself', 80, 1280, 520, t, w(2, 'himself'), w_='fell', it=True)
    f = N(780, 130); k = eio(prog(t, w(2, 'ashamed') - .1, .3)); em(c, "and wasn't", 70, 1280, 700, t, w(2, 'wasn') if False else w(2, "wasn't") - .1, w_='fell', it=True)
    if k > 0: marker(c, 1280 - f.measureText('ashamed') / 2 - 14, 1280 + f.measureText('ashamed') / 2 + 14, 830 - 50, 120, k, 7)
    em(c, 'ashamed', 130, 1280, 830, t, w(2, 'ashamed') - .05, w_=780); cite(c, 'EPICTETUS · LINE DRAWING, 1889', t, 37., 520, 1040, size=19); return out(sf)


def s2d(t):
    """The excuse, stamped in stone. It stays until the next scene cracks it open."""
    sf, c = sheet_bg(1); tn = w(2, 'naturally'); ts = w(2, 'said')
    if t > tn - .2: stamp(c, 'NATURALLY.', N(800, 196), CX, 480, t, tn - .1, INK, 1., -3.5)
    em(c, 'I acted', 70, 420, 270, t, w(2, 'acted') - .1, w_='fell', it=True)
    row(c, t, 700, [('Most fathers would.', 92, 700, w(2, 'most') - .05, {}), ('he said.', 62, 'fell', ts - .05, dict(it=True))], 30)
    em(c, 'what Epictetus answered', 60, CX, 880, t, w(2, 'what') - .05, w_='fell', it=True, out_=w(2, 'clearest') - .1); row(c, t, 895, [('the clearest lesson', 80, 700, w(2, 'clearest') - .05, {}), ('on emotional control', 80, 'fell', w(2, 'emotional') - .05, dict(it=True))], 26)
    f = N(700, 80); fi = FL(80); x0 = CX - (f.measureText('the clearest lesson') + 26 + fi.measureText('on emotional control')) / 2 + f.measureText('the clearest lesson') + 26; k = eio(prog(t, w(2, 'control') + .05, .35)); (marker(c, x0 + fi.measureText('on emotional ') - 6, x0 + fi.measureText('on emotional control') + 8, 895 - 36, 90, k, 9) if k > 0 else None); return out(sf)


def s2e(t):
    sf, c = sheet_bg(3); tt = w(2, 'two')
    em(c, 'takes that excuse apart', 70, CX, 250, t, w(2, 'takes') - .1, w_='fell', it=True, out_=tt + 1.3); em(c, 'two moves', 130, CX, 250, t, tt - .05, w_=790)
    for i, (x, n, t0) in enumerate(((560, '1', 51.35), (1360, '2', 51.95))):
        k = eo(prog(t, t0, .3))
        if k > 0: token(c, x, 640 - (1 - k) * 300, 230, n, k, 1.)
    em(c, 'was it natural?', 54, 560, 940, t, tt + .3, w_='fell', it=True); em(c, 'was it love?', 54, 1360, 940, t, tt + 1., w_='fell', it=True); return out(sf)


def s2f(t):
    sf, c = sheet_bg(4); tn, tc, tm = w(2, 'sentence'), w(2, 'control', 3), w(2, 'means'); k = eo(prog(t, tn - .3, .5)); bw = 1500; c.save(); c.translate(CX, 540)
    if k > 0:
        sheet(c, 0, 0, bw * k, 330, -1.2, k); f = N(780, 90); line(c, '________________________', f, 0, 20, INK, .35 * prog(t, tn + .3, .4)); c.restore()
    c.restore(); em(c, 'one sentence', 120, CX, 250, t, tn - .1, w_=790); em(c, 'that changes what', 62, 760, 860, t, w(2, 'changes') - .05, w_='fell', it=True)
    f = N(780, 130); k2 = eio(prog(t, tc, .3)); (marker(c, 1100 - 10, 1100 + f.measureText('control') + 10, 880 - 50, 120, k2, 5) if k2 > 0 else None); em(c, 'control', 130, 1100, 890, t, tc - .05, w_=780, anchor='l'); em(c, 'means.', 80, 1100 + f.measureText('control') + 30, 890, t, tm - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s2g(t):
    sf, c = dark_bg(CX, 560, .9); tn, tx, tl, tw = w(2, 'no'), w(2, 'excuse'), w(2, 'left'), w(2, 'neither'); person_top(c, CX, 840, 3.2, eo(prog(t, 59.6, .4)), 0., True)
    em(c, 'no excuse', 180, CX, 330, t, tx - .2, rgb=WHITE, w_=800, out_=tw - .1); em(c, 'left.', 100, CX, 450, t, tl - .05, rgb=LIGHT, w_='fell', it=True, out_=tw - .1); em(c, 'Neither do we.', 190, CX, 460, t, tw - .05, gold=True, w_=780); dust(c, t, 50, 3, .7); return out(sf)


def s2h(t):
    sf, c = sheet_bg(2); tl, tc, tf, tn = w(2, 'losing'), w(2, 'control', 2), w(2, 'feeling'), w(2, 'nothing'); c.drawLine(CX, 120, CX, 1000, stroke(INK, .55, 4))
    em(c, 'tired of choosing', 60, CX, 150, t, w(2, 'tired') - .05, w_='fell', it=True); r = np.random.default_rng(3); k = eo(prog(t, tl - .1, .25))
    if k > 0:
        em(c, 'losing control', 100, 520, 560, t, tl - .05, w_=780)
        for i in range(int(140 * eo(prog(t, tl, 1.1)))): x0, y0 = 500 + r.normal(0, 190), 820 + r.normal(0, 110); c.drawLine(x0, y0, x0 + r.uniform(-90, 90), y0 + r.uniform(-60, 60), stroke(INK, .5, 3))
    em(c, 'or feeling nothing', 100, 1400, 560, t, tf - .05, w_=780); kk = eo(prog(t, tf, .5)); c.save(); c.drawRoundRect(skia.Rect(1060, 640, 1760, 1010), 24, 24, P((20, 14, 8), kk)); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(1060, 640, 1760, 1010), 24, 24), skia.ClipOp.kIntersect, True); hand_cold(c, 1410, 830, 330, 0., kk, True); c.restore(); return out(sf)


def s2i(t):
    sf, c = sheet_bg(3); ts, tt, tw = w(2, 'subscribe'), w(2, 'third'), w(2, 'way'); qa = along([(CX - 60, 1020), (CX - 260, 760), (CX - 560, 460), (CX - 660, 110)]); qb = along([(CX + 60, 1020), (CX + 260, 760), (CX + 560, 460), (CX + 660, 110)]); qc = along([(CX, 1020), (CX, 700), (CX, 400), (CX, 110)])
    dashes(c, qa, eo(prog(t, 68.2, .7)), INK, 8, 30, .7); dashes(c, qb, eo(prog(t, 68.3, .7)), INK, 8, 30, .7); kk = eio(prog(t, tt - .3, 1.3)); dashes(c, qc, kk, NEON, 16, 36, 1.)
    em(c, 'losing control', 54, 360, 210, t, 68.4, w_='fell', it=True); em(c, 'feeling nothing', 54, 1560, 210, t, 68.5, w_='fell', it=True); f = N(790, 160); k = eio(prog(t, tt + .15, .35)); marker(c, CX - f.measureText('A THIRD WAY') / 2 - 14, CX + f.measureText('A THIRD WAY') / 2 + 14, 620 - 56, 150, k, 4) if k > 0 else None; em(c, 'A THIRD WAY', 160, CX, 620, t, tt - .1, w_=790)
    b = eo(prog(t, ts - .05, .3)); c.save(); c.translate(CX, 880); c.scale(.7 + .3 * b + .05 * math.sin(t * 6) * (t > ts), .7 + .3 * b); r_ = skia.RRect.MakeRectXY(skia.Rect(-250, -52, 250, 52), 52, 52); c.drawRRect(r_, P(GOLD2, b)); c.drawRRect(r_, stroke(INK, b, 5)); line(c, 'SUBSCRIBE', N(800, 54), 0, 20, INK, b, 8); c.restore(); return out(sf)


EDIT += [(26.94, s2a, 1, candle_out, 1.0, dict(cx=PX - 400, cy=PY)), (29.90, s2b, 1, None, 0, {}), (36.00, s2c, 1, None, 0, {}), (41.70, s2d, 1, None, 0, {}), (51.10, s2e, 1, crack_open, .9, dict(cx=CX, cy=520)), (54.40, s2f, 1, None, 0, {}), (58.60, s2g, 0, None, 0, {}), (63.70, s2h, 1, None, 0, {}), (68.00, s2i, 1, None, 0, {})]


# =============================================================== 3 · was it natural?
def s3a(t):
    sf, c = sheet_bg(2); tf, tn = w(3, 'first'), w(3, 'natural'); em(c, 'first move', 90, 130, 260, t, tf - .05, w_='fell', it=True, anchor='l'); token(c, 1400, 520 + (1 - eo(prog(t, tf, .4))) * -400, 250, '1', eo(prog(t, tf, .4)), 1.)
    em(c, 'was it', 80, 134, 520, t, w(3, 'was') - .05, w_='fell', it=True, anchor='l'); f = N(790, 190); k = eio(prog(t, tn + .1, .35)); (marker(c, 120, 140 + f.measureText('natural?') + 20, 760 - 70, 170, k, 6) if k > 0 else None); em(c, 'natural?', 190, 130, 760, t, tn - .05, w_=790, anchor='l'); return out(sf)


def s3b(t):
    sf, c = sheet_bg(5); ts, tm, td = w(3, 'sure'), w(3, 'most'), w(3, 'do'); u = eio(prog(t, td - .1, 1.6))
    for i in range(5): x = 440 + i * 260; person_top(c, x, 640 + 900 * u * (1 + .1 * i), 1.9, eo(prog(t, tm + .1 * i, .25)), 0., rot=180 * 0)
    em(c, 'Sure,', 110, 400, 230, t, ts - .05, w_=790); em(c, 'says Epictetus.', 70, 1160, 230, t, w(3, 'epictetus') - .05, w_='fell', it=True); em(c, 'Most fathers would do it.', 96, CX, 400, t, tm - .05, w_=720); return out(sf)


def plate(c, x, y, wd, hh, a=1., rot=0.):
    """An engraved plate: a cream card with a double rule, corner ornaments and an empty field (nothing is drawn on it)."""
    sheet(c, x, y, wd, hh, rot, a, (244, 236, 214)); c.drawRect(skia.Rect(-wd / 2 + 26, -hh / 2 + 26, wd / 2 - 26, hh / 2 - 26), stroke(INK, a, 5)); c.drawRect(skia.Rect(-wd / 2 + 40, -hh / 2 + 40, wd / 2 - 40, hh / 2 - 40), stroke(INK, .6 * a, 2.4))
    for sx in (-1, 1):
        for sy in (-1, 1): cx_, cy_ = sx * (wd / 2 - 70), sy * (hh / 2 - 70); c.drawCircle(cx_, cy_, 16, stroke(INK, a, 3)); c.drawCircle(cx_, cy_, 6, P(INK, a))
    for i in range(18): yy = -hh / 2 + 120 + i * (hh - 240) / 17; c.drawLine(-wd / 2 + 130, yy, wd / 2 - 130, yy, stroke(INK, .07 * a, 2))


def s3c(t):
    sf, c = sheet_bg(3); tt, ta, tb = w(3, 'tumours'), w(3, 'happen'), w(3, 'bodies'); k = eo(prog(t, tt - .5, .4)); plate(c, 560, 520, 640, 760, k, -1.5); line(c, 'PLATE IX', N(700, 36), 0, 330, INK, k * .8, 8); line(c, 'OF THE BODY', FL(30, False), 0, 366, INK, k * .8, 5); c.restore()
    em(c, 'tumours', 150, 1330, 330, t, tt - .05, w_=790); em(c, 'are natural, too.', 76, 1330, 450, t, w(3, 'natural', 2) - .1, w_='fell', it=True); em(c, 'they happen', 64, 1330, 700, t, ta - .05, w_=640); em(c, 'to most bodies.', 64, 1330, 780, t, w(3, 'most', 2) - .05, w_='fell', it=True); return out(sf)


def s3d(t):
    sf, c = sheet_bg(6); tg, tn, td = w(3, 'good'), w(3, 'nearly'), w(3, 'day'); f = N(790, 130); em(c, "that doesn't make them", 66, CX, 230, t, w(3, 'that') - .05, w_='fell', it=True); em(c, 'good', 130, CX, 360, t, tg - .05, w_=790)
    k = eio(prog(t, tg + .3, .3)); (strike(c, CX - f.measureText('good') / 2 - 20, CX + f.measureText('good') / 2 + 20, 360 - 44, k, 14, INK, 3) if k > 0 else None)
    em(c, 'nearly all of us', 70, CX, 560, t, tn - .05, w_='fell', it=True); u = eio(prog(t, tn + .9, 1.9)); tally(c, CX, 800, 35, u, 1.15, INK, None, 44, 5); em(c, 'every day', 90, CX, 990, t, w(3, 'every') - .05, w_=700); return out(sf)


def s3e(t):
    sf, c = sheet_bg(2); t0 = w(3, 'that', 2); u = eio(prog(t, w(3, 'right') - .7, .9)); f = N(790, 100); y0 = 540
    for i, (s_, y, dx) in enumerate((('natural', y0 - 110, -1), ('right', y0 + 110, 1))):
        x = CX + dx * 360 * u; c.drawRect(skia.Rect(x - 560, y - 56, x + 560, y + 56), P((246, 232, 190))); c.drawRect(skia.Rect(x - 560, y - 56, x + 560, y + 56), stroke(INK, 1, 5)); [c.drawLine(x - 560 + 40 * j, y - 56, x - 560 + 40 * j, y - 56 + (36 if j % 5 == 0 else 20), stroke(INK, .8, 3)) for j in range(1, 28)]
        em(c, s_.upper(), 90, x, y + 28, t, 0., w_=790)
    em(c, 'the same thing?', 60, CX, 230, t, t0 - .05, w_='fell', it=True, out_=w(3, 'right') - .3); em(c, 'not the same thing.', 74, CX, 900, t, w(3, 'right') + .1, w_='fell', it=True); return out(sf)


def feeling(c, x, y, r, a=1., k=1.):
    """The feeling: a gold ball of light."""
    light(c, x, y, r * 3 * k, .9 * a); g = skia.GradientShader.MakeRadial(skia.Point(x - r * .25, y - r * .3), r * 1.3, [C((255, 248, 214)).toColor(), C((248, 196, 70)).toColor(), C((178, 112, 22)).toColor()], [0, .5, 1]); c.drawCircle(x, y, r, skia.Paint(Shader=g, AntiAlias=True, Alphaf=a))


def s3f(t):
    sf, c = dark_bg(CX, 620, .95); tp, td = w(3, 'pushing'), w(3, 'down'); u = eio(prog(t, tp - .1, td - tp + .3)); y = lerp(-300, 560, u); r = 170 - 50 * u
    feeling(c, CX, 820 + 20 * u, r, 1., 1. - .4 * u); weight(c, CX, y, 1.6, 0, 1., True, 1., 'CONTROL')
    em(c, "here's the trap.", 70, CX, 160, t, w(3, "here's") - .05, rgb=LIGHT, w_='fell', it=True, out_=w(3, 'control') - .2); em(c, 'control = push it down', 74, CX, 160, t, w(3, 'control') - .05, rgb=LIGHT, w_=640); dust(c, t, 40, 3, .6); return out(sf)


def s3g(t):
    sf, c = dark_bg(CX, 620, .95); tc, tn = w(3, "can't"), w(3, 'natural', 2); k = eo(prog(t, tc - .3, 1.6)); y = 560 - 80 * k
    feeling(c, CX, 900, 110 + 40 * k, 1., 1. + .5 * k); y += 150; weight(c, CX + 14 * math.sin(t * 40) * (k > 0) * k, y, 1.6, 4 * k, 1., True, 1., 'CONTROL'); crack_lines(c, CX, y - 40, eo(prog(t, tc, 1.2)), 5, 10, 1.2)
    em(c, "and when we can't...", 64, CX, 140, t, w(3, 'and') - .05, rgb=LIGHT, w_='fell', it=True, out_=tn - .3); em(c, 'we call it', 70, CX, 140, t, w(3, 'call') - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'NATURAL.', 190, CX, 330, t, tn - .05, rgb=WHITE, w_=790); dust(c, t, 40, 3, .6); return out(sf)


def s3h(t):
    sf, c = sheet_bg(4); tw_, tn = w(3, 'slammed'), w(3, 'door'); u = 1 - eio(prog(t, tn - .45, .45)); door(c, 1330, 960, 520, 780, u, False, 1., 0., 1., True); em(c, 'the slammed', 110, 130, 480, t, tw_ - .05, w_=790, anchor='l'); em(c, 'door', 150, 130, 640, t, tn - .1, w_=790, anchor='l'); return out(sf)


def s3i(t):
    sf, c = sheet_bg(5); k = eo(prog(t, w(3, 'silent') - .1, .4)); chair(c, 430 - 40 * (1 - k), 880, 1.0, 1., False, False); chair(c, 1490 + 40 * (1 - k), 880, 1.0, 1., False, True); floor_ink(c, 884, 200, 1720)
    em(c, 'the silent treatment', 90, CX, 180, t, w(3, 'silent') - .05, w_=720); f = FL(100); [c.drawCircle(CX - 80 + i * 80, 540, 11, P(INK, (.4 + .6 * math.sin(t * 4 - i * 1.1) ** 2) * k)) for i in range(3)]; return out(sf)


def s3j(t):
    sf, c = sheet_bg(6); tt, tm = w(3, 'text'), w(3, 'midnight'); phone(c, 1400, 560, 840, 4., 1.); fs = F(nr(700, 40), 40); line(c, '12:00 AM', fs, 200, 70, INK, .7); bubble(c, 'we need to talk', F(nr(560, 14), 38), 360, 150, eo(prog(t, tm - .1, .3)), (30, 22, 14), (250, 244, 228), False); c.restore()
    em(c, 'the text', 100, 130, 400, t, tt - .05, w_=790, anchor='l'); em(c, 'at midnight', 100, 130, 530, t, tm - .15, w_='fell', it=True, anchor='l'); return out(sf)


def s3k(t):
    sf, c = sheet_bg(1); ts = seq(3, "that's", 5, 1); sheet(c, CX, 540, 1400, 520, -1., eo(prog(t, ts[0] - .3, .3))); quote(c, ('“That’s just', 'how I am.”'), 0, -50, 130, t, ts[:5], INK, ('am',)); c.restore(); return out(sf)


def s3l(t):
    sf, c = sheet_bg(3); u = t - 106.9; print_on(c, 'epictetus_bonnart.jpg', 480, 540, 700 + 8 * u, 1., gamma=.95, clahe=1.8, size=1.6); te = w(3, 'epictetus', 2)
    em(c, 'Epictetus would say', 70, 1290, 330, t, te - .05, w_='fell', it=True); em(c, "that's how", 90, 1290, 520, t, w(3, "that's", 2) - .05, w_=700); em(c, 'you are', 150, 1290, 680, t, w(3, 'you') - .05, w_=790); return out(sf)


def s3m(t):
    sf, c = dark_bg(CX, 560, .95); tb = w(3, 'so'); em(c, 'SO FAR.', 380, CX, 700, t, tb - .02, gold=True, w_=800); em(c, "that's how you are", 70, CX, 260, t, tb - .3, rgb=LIGHT, w_='fell', it=True); dust(c, t, 60, 3, .8); return out(sf)


EDIT += [(73.12, s3a, 1, None, 0, {}), (76.00, s3b, 1, None, 0, {}), (79.60, s3c, 1, None, 0, {}), (83.50, s3d, 1, None, 0, {}), (88.70, s3e, 1, None, 0, {}), (90.60, s3f, 0, None, 0, {}), (95.20, s3g, 0, None, 0, {}), (99.70, s3h, 1, None, 0, {}), (101.20, s3i, 1, None, 0, {}), (102.60, s3j, 1, None, 0, {}), (104.60, s3k, 1, None, 0, {}), (106.90, s3l, 1, None, 0, {}), (110.00, s3m, 0, None, 0, {})]
