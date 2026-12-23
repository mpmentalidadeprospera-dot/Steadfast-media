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
    sf, c = dark_bg(PX, 580, .9); tl, tw, th = w(1, 'left'), w(1, 'walked'), w(1, 'house', 2); mp = plan(c, t, 0, 0, {'L2': .95}, True); x, y = mp(.16, .65); person_top(c, x, y, .9, 1., 1., True, 90)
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
    sf, c = sheet_bg(4); tn, tc, tm = w(2, 'sentence'), w(2, 'control', 2), w(2, 'means'); k = eo(prog(t, tn - .3, .5)); bw = 1500; c.save(); c.translate(CX, 540)
    if k > 0:
        sheet(c, 0, 0, bw * k, 330, -1.2, k); f = N(780, 90); line(c, '________________________', f, 0, 20, INK, .35 * prog(t, tn + .3, .4)); c.restore()
    c.restore(); em(c, 'one sentence', 120, CX, 250, t, tn - .1, w_=790); em(c, 'that changes what', 62, 760, 860, t, w(2, 'changes') - .05, w_='fell', it=True)
    f = N(780, 130); k2 = eio(prog(t, tc, .3)); (marker(c, 1100 - 10, 1100 + f.measureText('control') + 10, 880 - 50, 120, k2, 5) if k2 > 0 else None); em(c, 'control', 130, 1100, 890, t, tc - .05, w_=780, anchor='l'); em(c, 'means.', 80, 1100 + f.measureText('control') + 30, 890, t, tm - .05, w_='fell', it=True, anchor='l'); return out(sf)


def s2g(t):
    sf, c = dark_bg(CX, 560, .9); tn, tx, tl, tw = w(2, 'no'), w(2, 'excuse', 2), w(2, 'left'), w(2, 'neither'); person_top(c, CX, 840, 3.2, eo(prog(t, 59.6, .4)), 0., True)
    em(c, 'after it,', 76, CX, 330, t, w(2, 'after') - .05, rgb=LIGHT, w_='fell', it=True, out_=tx - .3); em(c, 'the father has', 76, CX, 440, t, w(2, 'father', 2) - .05, rgb=LIGHT, w_='fell', it=True, out_=tx - .3)
    em(c, 'no excuse', 180, CX, 330, t, tx - .2, rgb=WHITE, w_=800, out_=tw - .1); em(c, 'left.', 100, CX, 450, t, tl - .05, rgb=LIGHT, w_='fell', it=True, out_=tw - .1); em(c, 'Neither do we.', 190, CX, 460, t, tw - .05, gold=True, w_=780); dust(c, t, 50, 3, .7); return out(sf)


def s2h(t):
    sf, c = sheet_bg(2); tl, tc, tf, tn = w(2, 'losing'), w(2, 'control', 3), w(2, 'feeling'), w(2, 'nothing'); c.drawLine(CX, 120, CX, 1000, stroke(INK, .55, 4))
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
    sf, c = dark_bg(CX, 620, .95); tc, tn = w(3, "can't"), w(3, 'natural', 3); k = eo(prog(t, tc - .3, 1.6)); y = 560 - 80 * k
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


# =============================================================== 4 · was it love?
ZX, ZY, ZW, ZH = 1750, 350, 1500, 1270                  # the plan seen close: the child's room (L2) lands on the right


def zplan(c, t, lit=1., dark=False, a=1.):
    return floorplan(c, ZX, ZY, ZW, ZH, 1., {'L2': lit}, a, dark)


def check(c, x, y, k, s=1., rgb=INK, w_=16):
    """A hand-drawn tick."""
    if k <= 0: return
    p = skia.Path(); p.moveTo(x - 70 * s, y); p.lineTo(x - 20 * s, y + 60 * s); p.lineTo(x + 80 * s, y - 80 * s); m = skia.PathMeasure(p, False); d = skia.Path(); m.getSegment(0, m.getLength() * clamp(k), d, True); c.drawPath(d, stroke(rgb, 1, w_))


def counter(c, n, x=210, y=960, a=1., label='STAYING WITH HER', rgb=INK, pop=1.):
    f = N(800, 260); z = 1 + .35 * (1 - eo(pop)); c.save(); c.translate(x, y); c.scale(z, z); line(c, str(n), f, 0, 0, rgb, a); c.restore(); line(c, label, N(650, 28), x, y + 56, rgb, .8 * a, 8)


def stay_n(t):
    """How many people are in the child's room: 0, then the mother, the nurse and the servant arrive; then all three leave."""
    ev = (w(4, 'love', 2), w(4, 'love', 3), w(4, 'servant') + .2)
    n = sum(t >= e for e in ev)
    return n


def s4a(t):
    sf, c = sheet_bg(2); tl = w(4, 'love'); em(c, 'second move', 90, 130, 260, t, w(4, 'second') - .05, w_='fell', it=True, anchor='l'); token(c, 1400, 520 + (1 - eo(prog(t, 112.06, .4))) * -400, 250, '2', eo(prog(t, 112.06, .4)), 1.)
    em(c, 'was it', 80, 134, 520, t, w(4, 'was') - .05, w_='fell', it=True, anchor='l'); f = N(790, 200); k = eio(prog(t, tl + .1, .35)); (marker(c, 120, 140 + f.measureText('love?') + 20, 760 - 74, 180, k, 6) if k > 0 else None); em(c, 'love?', 200, 130, 760, t, tl - .05, w_=790, anchor='l'); return out(sf)


def s4b(t):
    sf, c = sheet_bg(3); mp = plan(c, t, 0, 0, {'L2': .9}); x, y = mp(.16, .65); person_top(c, x, y, .9, 1., 1., rot=90); q = along([mp(.5, 1.05), mp(.5, .86), mp(.42, .66), mp(.30, .64), mp(.2, .65)]); k = eio(prog(t, w(4, 'walking') - .2, 2.2)); dashes(c, q, k, INK, 6, 22, .7); xx, yy = at(q, k); person_top(c, xx, yy, 1.6, 1., 0.)
    em(c, 'Epictetus walks him', 66, 134, 300, t, w(4, 'epictetus') - .05, w_='fell', it=True, anchor='l'); em(c, 'through the house', 100, 130, 440, t, w(4, 'through') - .1, w_=760, anchor='l'); return out(sf)


def s4c(t):
    sf, c = sheet_bg(4); tm, ty, tn = w(4, 'mother'), w(4, 'yes'), w(4, 'no'); mp = zplan(c, t, .9); x, y = mp(.16, .65); person_top(c, x, y, 2.2, 1., 1., rot=90); u = eo(prog(t, w(4, 'love', 2) + .1, .5)); xm, ym = mp(.24, .58); person_top(c, xm, ym, 2.4, eo(prog(t, tm, .3)), u)
    check(c, 560, 470, eio(prog(t, ty, .35)), .7, INK, 12); k = eo(prog(t, w(4, 'left') + .1, .4)); em(c, 'the mother', 110, 130, 330, t, tm - .05, w_=790, anchor='l'); em(c, 'loves her.', 76, 134, 450, t, w(4, 'love', 2) - .1, w_='fell', it=True, anchor='l'); em(c, 'should she leave?', 70, 134, 650, t, w(4, 'should') - .05, w_='fell', it=True, anchor='l'); em(c, 'NO.', 200, 130, 880, t, tn - .05, w_=800, anchor='l'); counter(c, 1 if t > w(4, 'love', 2) else 0, 1500, 1000, eo(prog(t, w(4, 'love', 2), .3)), pop=prog(t, w(4, 'love', 2), .3)) if t > w(4, 'love', 2) else None; return out(sf)


def s4d(t):
    sf, c = sheet_bg(5); tn_, tl, ty, tr, tb = w(4, 'nurse'), w(4, 'love', 3), w(4, 'does', 3), w(4, 'run'), w(4, 'means'); mp = zplan(c, t, .9); x, y = mp(.16, .65); person_top(c, x, y, 2.2, 1., 1., rot=90); xm, ym = mp(.24, .58); person_top(c, xm, ym, 2.4, 1., 1.)
    u = eo(prog(t, tl, .5)); xn, yn = mp(.08, .70); person_top(c, xn, yn, 2.4, eo(prog(t, tn_, .3)), u); check(c, 560, 470, eio(prog(t, ty, .35)), .7, INK, 12); em(c, 'the nurse', 110, 130, 330, t, tn_ - .05, w_=790, anchor='l'); em(c, 'loves her.', 76, 134, 450, t, tl - .1, w_='fell', it=True, anchor='l'); em(c, 'should she run?', 70, 134, 650, t, w(4, 'should', 2) - .05, w_='fell', it=True, anchor='l'); em(c, 'BY NO MEANS.', 120, 130, 870, t, tb - .15, w_=800, anchor='l'); counter(c, 2, 1500, 1000, 1., pop=prog(t, tl, .3)); return out(sf)


def s4e(t):
    sf, c = sheet_bg(6); ts, th = w(4, 'servant'), w(4, 'harm'); mp = zplan(c, t, .9); x, y = mp(.16, .65); person_top(c, x, y, 2.2, 1., 1., rot=90); xm, ym = mp(.24, .58); person_top(c, xm, ym, 2.4, 1., 1.); xn, yn = mp(.08, .70); person_top(c, xn, yn, 2.4, 1., 1.)
    xs, ys = mp(.24, .70); person_top(c, xs, ys, 2.4, eo(prog(t, ts, .3)), eo(prog(t, ts + .3, .5))); k = eo(prog(t, w(4, 'keep') - .1, .8)); c.drawCircle(x, y, 150 * k, stroke(GOLD2, k * .9, 8)); c.drawCircle(x, y, 150 * k, P((255, 214, 120), .12 * k))
    em(c, 'the servant', 100, 130, 330, t, ts - .05, w_=790, anchor='l'); em(c, 'whose whole job is', 64, 134, 450, t, w(4, 'whose') - .05, w_='fell', it=True, anchor='l'); em(c, 'to keep her', 76, 134, 560, t, w(4, 'keep') - .05, w_='fell', it=True, anchor='l'); em(c, 'from harm.', 110, 130, 700, t, th - .1, w_=790, anchor='l'); counter(c, 3 if t > ts + .2 else 2, 1500, 1000, 1., pop=prog(t, ts, .3)); return out(sf)


def s4f(t):
    sf, c = sheet_bg(2); tl, ta = w(4, 'left', 2), w(4, 'alone'); mp = zplan(c, t, .95); x, y = mp(.16, .65); person_top(c, x, y, 2.2, 1., 1., rot=90)
    for i, ((u0, v0), (u1, v1)) in enumerate((((.24, .58), (.62, 1.4)), ((.08, .70), (.5, 1.3)), ((.24, .70), (.4, 1.5)))): k = eio(prog(t, tl - .4 + i * .25, 1.7)); xx, yy = mp(lerp(u0, u1, k), lerp(v0, v1, k)); person_top(c, xx, yy, 2.4, 1 - prog(t, ta + .5 + i * .1, .5), 1.)
    n = 3 - sum(t >= tl - .2 + i * .25 + .9 for i in range(3)); counter(c, n, 1500, 1000, 1., pop=1.); em(c, 'so should the little girl', 70, 134, 330, t, w(4, 'little') - .1, w_='fell', it=True, anchor='l'); em(c, 'be left alone', 110, 130, 470, t, tl - .1, w_=790, anchor='l'); em(c, 'with people who', 64, 134, 650, t, w(4, 'people') - .1, w_='fell', it=True, anchor='l'); em(c, "don't care at all?", 90, 130, 780, t, w(4, 'care') - .1, w_=700, anchor='l'); return out(sf)


def s4g(t):
    sf, c = sheet_bg(4); tb = w(4, 'because'); tt = w(4, 'too', 2); tm = w(4, 'much'); mp = zplan(c, t, 1.); x, y = mp(.16, .65); person_top(c, x, y, 2.2, 1., 1., rot=90); counter(c, 0, 1500, 1000, 1., pop=1.)
    em(c, 'because everyone', 70, 134, 300, t, tb - .05, w_='fell', it=True, anchor='l'); em(c, 'who loves her', 76, 134, 410, t, w(4, 'everyone') + .5, w_='fell', it=True, anchor='l'); f = N(790, 150); k = eio(prog(t, tt + .05, .4)); (marker(c, 120, 140 + f.measureText('TOO MUCH?') + 20, 760 - 56, 140, k, 8) if k > 0 else None); em(c, 'loves her', 90, 134, 560, t, w(4, 'loves', 2) - .05, w_=700, anchor='l'); em(c, 'TOO MUCH?', 150, 130, 760, t, tt - .05, w_=790, anchor='l'); return out(sf)


def s4h(t):
    sf, c = sheet_bg(3); ty, tb, tl = w(4, 'you'), w(4, 'bed'), w(4, 'loved'); c.drawRect(skia.Rect(1050, 220, 1750, 900), P((246, 240, 224))); c.drawRect(skia.Rect(1050, 220, 1750, 900), stroke(INK, 1, 7)); c.drawRect(skia.Rect(1090, 260, 1340, 400), P((232, 224, 204))); c.drawRect(skia.Rect(1090, 260, 1340, 400), stroke(INK, 1, 5))
    k = eo(prog(t, tb - .2, .5)); person_top(c, 1215, 560, 5., k, k, rot=90); line(c, 'YOU', N(800, 70), 1400, 560, INK, k, 12)
    em(c, 'if you were the one', 62, 134, 300, t, ty - .1, w_='fell', it=True, anchor='l'); em(c, 'in that bed,', 110, 130, 430, t, tb - .15, w_=780, anchor='l'); em(c, 'would you want', 62, 134, 650, t, w(4, 'would') - .05, w_='fell', it=True, anchor='l'); em(c, 'to be', 62, 134, 730, t, w(4, 'be', 2) if False else w(4, 'want') + .2, w_='fell', it=True, anchor='l')
    f = N(790, 110); k2 = eio(prog(t, tl + .1, .35)); (marker(c, 120, 140 + f.measureText('loved like that?') + 20, 880 - 46, 110, k2, 6) if k2 > 0 else None); em(c, 'loved like that?', 110, 130, 880, t, tl - .05, w_=780, anchor='l'); return out(sf)


def s4i(t):
    sf, c = dark_bg(CX, 520, .95); st = seq(4, 'your', 8); em(c, 'then he says it:', 66, CX, 230, t, w(4, 'then') - .05, rgb=LIGHT, w_='fell', it=True, out_=st[0] - .1)
    quote(c, ('“Your behaviour', 'was not at all', 'an affectionate act.”'), CX, 420, 120, t, st, WHITE, ('affectionate', 'act'), 1.2, True); cite(c, 'EPICTETUS, DISCOURSES 1.11 · TR. GEORGE LONG', t, st[-1] + .2, CX, 1010, True, 26); dust(c, t, 50, 3, .7); return out(sf)


EDIT += [(112.08, s4a, 1, None, 0, {}), (114.90, s4b, 1, floorplan_zoom, .8, dict(cx=PX, cy=PY)), (117.80, s4c, 1, None, 0, {}), (123.70, s4d, 1, None, 0, {}), (129.40, s4e, 1, None, 0, {}), (133.20, s4f, 1, None, 0, {}), (138.20, s4g, 1, None, 0, {}), (142.30, s4h, 1, None, 0, {}), (147.90, s4i, 0, None, 0, {})]


# =============================================================== 5 · what moved you?
def plaster(c, cx, cy, u, seed=4, n=46, a=1.):
    """Chips of plaster flying out of a break: u = seconds since it broke."""
    if u <= 0: return
    r = np.random.default_rng(seed)
    for i in range(n):
        an = r.uniform(0, 6.283); v = r.uniform(260, 900); sz = r.uniform(10, 34); x = cx + math.cos(an) * v * u; y = cy + math.sin(an) * v * u * .8 + 900 * u * u; al = a * (1 - clamp((u - .8) / .9))
        if al <= 0: continue
        p = skia.Path(); p.addPoly([skia.Point(x + sz * math.cos(an + j * 2.1 + u * 6 * (1 if i % 2 else -1)), y + sz * math.sin(an + j * 2.1 + u * 6 * (1 if i % 2 else -1))) for j in range(3)], True); c.drawPath(p, P((226 - 30 * r.random(), 222 - 30 * r.random(), 210 - 30 * r.random()), al)); c.drawPath(p, stroke((255, 232, 170), al * .8, 2))


def s5a(t):
    sf, c = dark_bg(CX, 560, .9); k = eo(prog(t, 154.2, .6)); hand_cold(c, CX, 560, 640 + 20 * (t - 154.2) / 3., 0., k, False, glow=1.)
    em(c, "here's the part", 76, CX, 150, t, w(5, "here's") - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'most people never hear', 110, CX, 1000, t, w(5, 'most') - .05, rgb=WHITE, w_=720); dust(c, t, 40, 3, .6); return out(sf)


def s5b(t):
    sf, c = dark_bg(CX, 560, .95); tl, tn = w(5, 'less'), w(5, 'nothing'); feeling(c, CX, 560, 150, 1., 1. + .08 * math.sin(t * 3)); f = N(800, 130); f2 = FL(130)
    em(c, 'Epictetus does', 70, CX, 200, t, w(5, 'epictetus') - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'NOT', 100, CX, 330, t, w(5, 'not') - .05, gold=True, w_=800)
    a = eo(prog(t, w(5, 'love') - .1, .3)); s_ = 'tell him to love less.'; (line(c, s_, f2, CX, 860, LIGHT, a) if a > 0 else None); (strike(c, CX - f2.measureText(s_) / 2 - 10, CX + f2.measureText(s_) / 2 + 10, 860 - 40, eio(prog(t, tl + .15, .3)), 12, GOLD2, 3) if a > 0 else None)
    a2 = eo(prog(t, w(5, 'feel') - .1, .3)); s2_ = 'or to feel nothing.'; (line(c, s2_, f2, CX, 1010, LIGHT, a2) if a2 > 0 else None); (strike(c, CX - f2.measureText(s2_) / 2 - 10, CX + f2.measureText(s2_) / 2 + 10, 1010 - 40, eio(prog(t, tn + .15, .3)), 12, GOLD2, 5) if a2 > 0 else None); dust(c, t, 40, 3, .6); return out(sf)


def s5c(t):
    sf, c = dark_bg(CX, 560, .95); ta, tw_, tm = w(5, 'asks'), w(5, "wasn't"), w(5, 'moved'); person_top(c, CX, 900, 3., 1., 0., True)
    em(c, "if it wasn't love,", 84, CX, 300, t, tw_ - .05, rgb=LIGHT, w_='fell', it=True, out_=tm - .2); k = eo(prog(t, tm - .06, .14)); em(c, 'WHAT MOVED YOU?', 150, CX, 560, t, w(5, 'what') - .05, gold=True, w_=800); dust(c, t, 50, 3, .7); return out(sf)


def s5d(t):
    sf, c = sheet_bg(4); tp = w(5, 'philosophy'); k = 1.; sheet(c, CX, 540, 1500, 330, -1.2, 1.); f = N(780, 90); line(c, '________________________', f, 0, 20, INK, .35); c.restore()
    em(c, 'his answer', 80, CX, 250, t, w(5, 'answer') - .05, w_='fell', it=True); em(c, 'the whole philosophy', 100, CX, 860, t, tp - .1, w_=780); em(c, 'in one sentence', 74, CX, 980, t, w(5, 'one') - .05, w_='fell', it=True); return out(sf)


def s5e(t):
    sf, c = sheet_bg(4); st = seq(5, 'neither', 15); sheet(c, CX, 540, 1500, 330, -1.2, 1.); f = N(780, 90); line(c, '________________________', f, 0, 20, INK, .0); c.restore()
    sheet(c, CX, 540, 1560, 640, -1., 1.); quote(c, ('Neither death, nor exile, nor pain', 'is the cause of what we do.', 'Our opinions are.'), 0, -110, 92, t, st, INK, ('opinions',)); c.restore(); cite(c, 'EPICTETUS · DISCOURSES 1.11 · AFTER GEORGE LONG', t, st[0] + 1., CX, 1000, size=24); return out(sf)


def s5f(t):
    sf, c = sheet_bg(2); tf, td, tt = w(5, 'fever'), w(5, 'danger'), w(5, 'thought'); f = N(790, 150)
    for s_, y, t0, ts in (('NOT THE FEVER.', 300, tf - .3, tf + .5), ('NOT THE DANGER.', 520, td - .3, td + .5)):
        a = eo(prog(t, t0, .25)); (line(c, s_, f, CX, y, INK, a) if a > 0 else None); (strike(c, CX - f.measureText(s_) / 2 - 10, CX + f.measureText(s_) / 2 + 10, y - 50, eio(prog(t, ts, .3)), 14, INK, 3) if a > 0 else None)
    k = eio(prog(t, tt - .05, .4)); (marker(c, CX - 400, CX + 400, 860 - 80, 190, k, 11) if k > 0 else None); em(c, 'A THOUGHT.', 220, CX, 860, t, tt - .05, w_=800); return out(sf)


def s5g(t):
    sf, c = sheet_bg(5); ti, ts_ = w(5, 'i'), w(5, 'this'); fx = FL(84); k = eo(prog(t, ti - .1, .35)); person_top(c, CX, 860, 3., 1., 0.); thought(c, CX, 420, 1100, 440, "I can't handle this.", fx, k, (CX, 790), INK, False, 3)
    c.save(); c.restore(); em(c, 'the thought:', 66, 134, 150, t, ti - .4, w_='fell', it=True, anchor='l'); return out(sf)


def s5h(t):
    """The Gold Break: the cold hand breaks open in gold, on the word HIM."""
    sf, c = dark_bg(CX, 560, .9); tb, th = w(5, 'about'), w(5, 'him', 3); u = t - th
    if u < 0: hand_cold(c, CX, 560, 560, 0., 1., True, glow=1.); crack_lines(c, CX, 540, eo(prog(t, tb - .1, th - tb + .1)), 6, 8, 1.2, a=.8)
    else:
        e = math.exp(-u * 5); hand_cold(c, CX, 560, 560, 0., 1. - clamp(u * 3), True, glow=1.); crack_lines(c, CX, 540, 1., 6, 22, 2.2 + 2 * u, a=1 - clamp(u * 2)); plaster(c, CX, 540, u, 4); c.drawRect(skia.Rect(0, 0, W, H), P((255, 214, 120), .6 * e, BlendMode=skia.BlendMode.kPlus)); light(c, CX, 540, 1300 * (1 - e * .4), .9 * e)
    em(c, 'and that thought was', 70, CX, 170, t, w(5, 'and', 2) - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'ABOUT HIM.', 200, CX, 760, t, th - .02, gold=True, w_=800); dust(c, t, 60, 3, .8); return out(sf)


def s5i(t):
    sf, c = dark_bg(CX, 560, .95); tm_, tt = w(5, 'man'), w(5, 'too'); feeling(c, CX, 560, 140, 1., 1.); f = F(nr(800), 130)
    em(c, "the man didn't feel", 84, CX, 250, t, tm_ - .1, rgb=LIGHT, w_='fell', it=True); em(c, 'too much.', 190, CX, 900, t, tt - .05, rgb=WHITE, w_=790); k = eio(prog(t, tt + .6, .3)); (strike(c, CX - 360, CX + 360, 900 - 70, k, 14, GOLD2, 3) if k > 0 else None); return out(sf)


def s5j(t):
    sf, c = sheet_bg(3); tb, tw_, td = w(5, 'believed'), w(5, 'walked'), w(5, 'door'); mp = plan(c, t, 0, 0, {'L2': .85}); x, y = mp(.16, .65); person_top(c, x, y, .9, 1., 1., rot=90)
    q = along([mp(.3, .47), mp(.46, .62), mp(.5, .86), mp(.5, 1.02), mp(.5, 1.25)]); k = eio(prog(t, tw_ - .15, td - tw_ + .6)); xx, yy = at(q, k); person_top(c, xx, yy, 1.5, 1., 0.)
    qr = along([(PX + 380, 120), (PX + 150, 190), (PX + 40, 400), (xx + 6, yy - 18)]); rope(c, qr, eo(prog(t, tb + .2, .8)), 22, 1., False, 0., 17.); kk = eo(prog(t, tb, .4)); thought(c, PX + 380, 130, 420, 190, 'I can\'t...', FL(50), kk, None, INK, False, 4)
    em(c, 'he believed', 70, 134, 300, t, tb - .05, w_='fell', it=True, anchor='l'); em(c, 'one sentence', 110, 130, 430, t, w(5, 'sentence', 2) - .1, w_=780, anchor='l'); em(c, 'and it walked him', 70, 134, 600, t, tw_ - .05, w_='fell', it=True, anchor='l'); em(c, 'out the door.', 100, 130, 730, t, w(5, 'out') - .05, w_=780, anchor='l'); return out(sf)


def s5k(t):
    sf, c = sheet_bg(6); tc, tl, tf = w(5, 'control'), w(5, 'lid'), w(5, 'feeling'); em(c, "that's what", 66, 134, 220, t, w(5, "that's") - .05, w_='fell', it=True, anchor='l'); em(c, 'control really is.', 100, 130, 340, t, tc - .05, w_=780, anchor='l')
    k = eo(prog(t, w(5, 'not', 4) + .1, .4)); weight(c, 1400, 560 - (1 - k) * 300, 1.4, 4, 1., False, k, 'LID'); f = N(790, 120); a = eo(prog(t, tl - .1, .3)); s_ = 'a lid on the feeling'
    if a > 0: line(c, s_, f, CX, 930, INK, a); strike(c, CX - f.measureText(s_) / 2 - 10, CX + f.measureText(s_) / 2 + 10, 930 - 44, eio(prog(t, tf + .35, .3)), 14, INK, 5)
    em(c, 'NOT', 120, 134, 620, t, w(5, 'not', 4) - .05, w_=800, anchor='l'); return out(sf)


def s5l(t):
    sf, c = sheet_bg(2); th, tt = w(5, 'hand'), w(5, 'thought', 3); k = eo(prog(t, th - .3, .6)); hand_live(c, 760 + 260 * (1 - k), 700, 620, -8, k, True, 'hand_reach'); kk = eo(prog(t, tt - .2, .3)); thought(c, 1360, 400, 780, 400, 'thought', FL(110), kk, (1180, 640), INK, False, 6)
    em(c, 'a hand on', 100, 130, 330, t, th - .1, w_=780, anchor='l'); em(c, 'the thought.', 130, 130, 480, t, tt - .1, w_=790, anchor='l'); return out(sf)


EDIT += [(154.23, s5a, 0, None, 0, {}), (157.30, s5b, 0, None, 0, {}), (162.70, s5c, 0, None, 0, {}), (167.00, s5d, 1, None, 0, {}), (170.90, s5e, 1, None, 0, {}), (178.80, s5f, 1, None, 0, {}), (182.90, s5g, 1, None, 0, {}), (185.40, s5h, 0, rope_pull, .8, dict(seed=2)), (188.40, s5i, 0, None, 0, {}), (190.90, s5j, 1, None, 0, {}), (194.80, s5k, 1, None, 0, {}), (199.60, s5l, 1, None, 0, {})]


# =============================================================== 6 · not a statue
def bust(c, x, y, hh, a=1., k=0., seed=7, glow=0.):
    """The statue: a marble bust of Marcus Aurelius as cold stone, cracking from the chest when k grows."""
    G = coldcut('aurelius', 2.4, 1.05)
    if glow > 0: light(c, x, y, hh * .9, .3 * glow * a, (235, 230, 214))
    c.drawOval(skia.Rect(x - hh * .38, y + hh * .46, x + hh * .38, y + hh * .56), P((0, 0, 0), .5 * a, MaskFilter=blur(26))); lay(c, G, x, y, hh, 0., a)
    if k > 0: crack_lines(c, x - hh * .03, y + hh * .04, k, seed, 12, hh / 560, a=a)


def s6a(t):
    sf, c = dark_bg(1200, 540, .9); bust(c, 1260, 540, 840, eo(prog(t, 202.3, .6)), 0., 7, 1.); tw_ = w(6, 'stoic'); ta = w(6, 'actually')
    em(c, 'so what does', 70, 134, 330, t, w(6, 'what') - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'a Stoic', 150, 130, 480, t, tw_ - .05, rgb=WHITE, w_=790, anchor='l'); em(c, 'actually want?', 100, 134, 650, t, ta - .1, rgb=LIGHT, w_=640, anchor='l'); dust(c, t, 40, 3, .6); return out(sf)


def s6b(t):
    sf, c = sheet_bg(2); k = eo(prog(t, w(6, 'another') - .3, .4)); sheet(c, CX, 520, 1100, 560, -1., k); line(c, 'DISCOURSES', N(700, 54), 0, -120, INK, k, 12); line(c, 'BOOK 3 · CHAPTER 2', FL(70, False), 0, -20, INK, k); line(c, 'translated by George Long, 1877', FL(40), 0, 100, INK, .8 * k); c.restore()
    em(c, 'in another lesson', 66, CX, 130, t, w(6, 'another') - .05, w_='fell', it=True); em(c, 'Epictetus says it plainly.', 96, CX, 960, t, w(6, 'epictetus') - .05, w_=720); return out(sf)


def s6c(t):
    sf, c = dark_bg(1380, 540, .9); bust(c, 1400, 540, 860, 1., 0., 7, 1.); st = seq(6, 'i', 11)
    quote(c, ('I ought not to be', 'free from affects', 'like a statue.'), 120 + 540, 300, 96, t, st, WHITE, ('statue',), 1.2, True)
    cite(c, 'EPICTETUS · DISCOURSES 3.2 · AFTER GEORGE LONG', t, st[0] + .8, 660, 990, True, 24); cite(c, 'BUST OF MARCUS AURELIUS, C. 161 AD · WIKIMEDIA COMMONS', t, st[0] + 1.2, 1330, 1040, True, 15); dust(c, t, 40, 3, .6); return out(sf)


def s6d(t):
    sf, c = dark_bg(CX, 540, .9); ta, tf = w(6, 'affects', 2), w(6, 'feelings'); k = eio(prog(t, ta - .2, 2.4)); bust(c, CX, 540, 860, 1., k, 7, 1.)
    em(c, 'AFFECTS.', 100, 400, 250, t, ta - .05, rgb=WHITE, w_=790); em(c, 'FEELINGS.', 100, 1530, 250, t, tf - .05, gold=True, w_=790); return out(sf)


def s6e(t):
    sf, c = dark_bg(CX, 540, .9); tc, tt = w(6, "can't"), w(6, 'true'); bust(c, 1330, 540, 800, 1., .85, 7, 1.); ch = eio(prog(t, tt - .1, .4))
    em(c, 'a statue', 100, 134, 300, t, w(6, 'statue', 2) - .05, rgb=WHITE, w_=780, anchor='l'); em(c, "can't be hurt.", 100, 134, 430, t, w(6, 'hurt') - .1, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, "that's true.", 70, 134, 640, t, w(6, "that's") - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); check(c, 600, 640, ch, .6, GOLD2, 12); return out(sf)


def s6f(t):
    sf, c = dark_bg(1000, 420, .9); tb, th, tm = w(6, 'bed'), w(6, 'three'), w(6, 'morning'); window(c, 1500, 400, 380, 500, .7, True); u = eo(prog(t, w(6, 'also') - .5, 1.)); light(c, 1500, 400, 800, .35 * u, (210, 220, 255)); c.drawCircle(1500 + 50, 350, 60, P((248, 244, 228), u)); c.drawCircle(1500 + 50, 350, 60, stroke((250, 214, 130), u * .6, 3))
    chair(c, 880, 940, .8, 1., True, False); c.drawRect(skia.Rect(1160, 820, 1900, 880), P((60, 44, 24))); c.drawRect(skia.Rect(1160, 820, 1900, 880), stroke((226, 184, 96), .9, 4)); floor_dark(c, 940)
    em(c, 'it also', 66, 134, 250, t, w(6, 'also') - .05, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, "can't sit by a bed", 80, 134, 360, t, w(6, 'sit') - .1, rgb=WHITE, w_=700, anchor='l'); em(c, '3 A.M.', 190, 134, 620, t, th - .05, gold=True, w_=800, anchor='l'); dust(c, t, 50, 3, .7); return out(sf)


def s6g(t):
    sf, c = dark_bg(CX, 600, .9); th = w(6, 'hand'); k = eo(prog(t, th - 1.1, 1.0)); hand_cold(c, 650 + 40 * k, 600, 520, 0., 1., True, glow=1.); hand_small(c, 1500, 640, 200, 6., .9 + .1 * math.sin(t * 5), 1.)
    em(c, "it can't hold", 76, CX, 150, t, w(6, 'hold') - .1, rgb=LIGHT, w_='fell', it=True); em(c, 'a small hand.', 140, CX, 980, t, w(6, 'small') - .05, rgb=WHITE, w_=780); return out(sf)


def s6h(t):
    sf, c = dark_bg(CX, 540, .9); bust(c, CX, 560, 760, 1., 1., 7, 1.); ts, tf, tc = w(6, 'son'), w(6, 'father'), w(6, 'citizen')
    for s_, x, y, t0, an in (('SON', 330, 300, ts, 0), ('FATHER', 340, 820, tf, 1), ('CITIZEN', 1590, 560, tc, 2)):
        k = eo(prog(t, t0 - .15, .4)); q = along([(CX, 560), ((CX + x) / 2, y - 120 * (1 if an < 2 else 0)), (x, y)]); dashes(c, q, k, GOLD2, 7, 22, k)
        if k > 0: neon(c, text_path(s_, N(800, 100), x, y), k, math.exp(-max(0, t - t0) * 4) * .6, .9)
    em(c, 'as a', 56, 134, 140, t, w(6, 'maintain') + .2, rgb=LIGHT, w_='fell', it=True, anchor='l'); em(c, 'keep the relations', 66, CX, 1040, t, w(6, 'relations') - .1, rgb=LIGHT, w_='fell', it=True); return out(sf)


def s6i(t):
    sf, c = dark_bg(CX, 540, .95); tj, tn, tl = w(6, 'job'), w(6, 'not', 2), w(6, 'less'); f = N(800, 150); em(c, "that's the job.", 150, CX, 380, t, w(6, "that's", 2) - .05, rgb=WHITE, w_=780); s_ = 'not to feel less.'; a = eo(prog(t, tn - .1, .3)); fi = FL(120)
    if a > 0: line(c, s_, fi, CX, 700, LIGHT, a); strike(c, CX + 160, CX + fi.measureText(s_) / 2 + 10, 700 - 36, eio(prog(t, tl + .2, .3)), 12, GOLD2, 4)
    feeling(c, CX, 930, 60, .9, 1.); return out(sf)


def s6j(t):
    sf, c = dark_bg(CX, 540, 1.); ts = w(6, 'stay'); em(c, 'To', 80, 330, 470, t, ts - .2, rgb=LIGHT, w_='fell', it=True); em(c, 'STAY.', 460, CX, 760, t, ts - .02, gold=True, w_=800); hand_small(c, 1640, 930, 150, 4., .9 * eo(prog(t, ts + .3, .6)), 1.); dust(c, t, 70, 3, 1.); return out(sf)


def s6k(t):
    sf, c = sheet_bg(4); tc, tr, ts = w(6, 'cold'), w(6, 'runs'), w(6, 'same'); u = eio(prog(t, ts - .3, .9)); floor_ink(c, 900, 160, 1760)
    figure(c, lerp(620, 960, u), 900, 1.2, 0, 0, 1, False, False, False, True); figure(c, lerp(1320, 960, u), 900, 1.2, 1., -t * 6 * (1 - u), eo(prog(t, tr - .4, .4)), False, False, True, False)
    em(c, 'the cold man', 72, 620, 180, t, tc - .05, w_=700, out_=ts + .2); em(c, 'the man who runs', 72, 1320, 180, t, tr - .1, w_='fell', it=True, out_=ts + .2); f = N(790, 150); k = eio(prog(t, w(6, 'man', 3) - .1, .4)); (marker(c, CX - f.measureText('the same man') / 2 - 14, CX + f.measureText('the same man') / 2 + 14, 270 - 56, 150, k, 3) if k > 0 else None); em(c, 'the same man', 150, CX, 270, t, ts - .05, w_=790); return out(sf)


def s6l(t):
    sf, c = sheet_bg(5); tb, tp, tf = w(6, 'both'), w(6, 'protecting'), w(6, 'feeling'); floor_ink(c, 900, 160, 1760); figure(c, 640, 900, 1.2, 0, 0, 1, False, False, False, True)
    k = eo(prog(t, tp - .1, .6)); c.drawCircle(640, 600, 340 * k, stroke(INK, k, 10)); c.drawCircle(640, 600, 340 * k, P((250, 246, 232), .35 * k)); u = eio(prog(t, tp + .3, 1.2)); feeling(c, lerp(1700, 1040, u), 640, 100, 1., 1.)
    em(c, 'both are protecting themselves', 66, CX, 150, t, tb - .05, w_='fell', it=True); em(c, 'from a feeling.', 140, 1330, 960, t, tf - .1, w_=780); return out(sf)


EDIT += [(202.23, s6a, 0, None, 0, {}), (205.40, s6b, 1, None, 0, {}), (208.80, s6c, 0, None, 0, {}), (212.50, s6d, 0, None, 0, {}), (215.60, s6e, 0, None, 0, {}), (218.00, s6f, 0, candle_out, .9, dict(cx=1000, cy=700)), (221.20, s6g, 0, None, 0, {}), (224.80, s6h, 0, None, 0, {}), (230.50, s6i, 0, None, 0, {}), (233.40, s6j, 0, None, 0, {}), (235.00, s6k, 1, None, 0, {}), (238.90, s6l, 1, None, 0, {})]


# =============================================================== 7 · how to do it
def s7a(t):
    sf, c = sheet_bg(3); ta, ts = w(7, 'all'), w(7, 'stay'); mp = zplan(c, t, .9); x, y = mp(.16, .65); person_top(c, x, y, 2.4, 1., 1., rot=90); xf, yf = mp(.23, .60); person_top(c, xf, yf, 2.6, 1., 0.)
    k = eo(prog(t, ta - .3, .7)); feeling(c, xf, yf - 150, 42 * k, k, 1.); em(c, 'so how do you', 70, 134, 330, t, w(7, 'how') - .05, w_='fell', it=True, anchor='l'); em(c, 'feel all of it', 110, 130, 470, t, w(7, 'feel') - .05, w_=780, anchor='l'); em(c, 'and still', 70, 134, 650, t, w(7, 'still') - .1, w_='fell', it=True, anchor='l')
    f = N(790, 190); k2 = eio(prog(t, ts + .05, .4)); (marker(c, 120, 140 + f.measureText('stay?') + 20, 860 - 74, 180, k2, 4) if k2 > 0 else None); em(c, 'stay?', 190, 130, 860, t, ts - .05, w_=790, anchor='l'); return out(sf)


def s7b(t):
    sf, c = sheet_bg(2); k = eo(prog(t, w(7, 'handbook') - .4, .5)); c.save(); c.translate(1380, 540); c.rotate(-2.5 * k); c.drawRect(skia.Rect(-290 + 14, -380 + 24, 310 + 14, 380 + 24), P((40, 26, 10), .4 * k, MaskFilter=blur(22))); r = skia.Rect(-300, -380, 300, 380); c.drawRect(r, P((120, 76, 22), k)); c.drawRect(r, stroke((60, 36, 6), k, 8)); c.drawRect(skia.Rect(-262, -342, 262, 342), stroke((250, 214, 130), .8 * k, 3))
    line(c, 'ENCHIRIDION', N(700, 56), 0, -60, (250, 220, 150), k, 8); line(c, 'the handbook', FL(52), 0, 20, (250, 220, 150), k); line(c, 'EPICTETUS', N(700, 34), 0, 250, (250, 220, 150), .8 * k, 10); c.restore()
    em(c, 'in his handbook', 70, 134, 380, t, w(7, 'handbook') - .15, w_='fell', it=True, anchor='l'); em(c, 'he gives', 100, 130, 530, t, w(7, 'gives') - .05, w_=780, anchor='l'); em(c, 'the move.', 150, 130, 690, t, w(7, 'move') - .05, w_=790, anchor='l'); return out(sf)


def s7c(t):
    sf, c = sheet_bg(4); st = seq(7, 'do', 22, 2); x1, x2 = 560, 760; person_top(c, 560 - 0, 880, 2.6, 1., 0., rot=0); person_top(c, 760 + 40 * (1 - eo(prog(t, 252.95, 1.8))), 880, 2.6, 1., 0.)
    k = eo(prog(t, 250.9, .4)); em(c, 'when someone you love is grieving:', 66, CX, 150, t, w(7, 'someone') - .05, w_='fell', it=True, out_=252.9); sheet(c, CX + 200, 520, 1560, 560, -.8, eo(prog(t, st[0] - .4, .3)))
    quote(c, ('do not be unwilling to show him sympathy,', 'and even if it happens so,', 'to lament with him.'), 0, -130, 70, t, st, INK, ('sympathy', 'lament')); c.restore(); cite(c, 'EPICTETUS · ENCHIRIDION 16 · TR. GEORGE LONG', t, st[0] + 1.5, CX + 200, 940, size=22); return out(sf)


def s7d(t):
    sf, c = sheet_bg(5); st = seq(7, 'but', 10); sheet(c, CX, 500, 1500, 520, .8, 1.); quote(c, ('But take care that you do not', 'lament internally also.'), 0, -70, 98, t, st, INK, ('internally',)); c.restore()
    f = N(790, 110); ti = w(7, 'internally'); a = eio(prog(t, ti + .3, .5)); (c.drawOval(skia.Rect(CX - 60, 820, CX + 60 + 780 * a, 900), stroke(NEON, a, 8)) if a > 0 else None); person_top(c, CX - 500, 880, 2.6, 1., 0.); feeling(c, CX - 500, 880, 18, eo(prog(t, ti, .3)), 1.); return out(sf)


def s7e(t):
    sf, c = dark_bg(CX, 600, .95); tc, th = w(7, 'cry'), w(7, 'him', 3); person_top(c, CX - 90, 780, 3.4, 1., 1., True); person_top(c, CX + 90, 780, 3.4, 1., 0., True); light(c, CX, 780, 520, .35 * eo(prog(t, tc, .5)))
    em(c, 'CRY WITH HIM.', 170, CX, 330, t, tc - .05, gold=True, w_=800); em(c, 'out loud, if it comes.', 84, CX, 560, t, w(7, 'out') - .05, rgb=LIGHT, w_='fell', it=True); dust(c, t, 50, 3, .7); return out(sf)


def s7f(t):
    sf, c = sheet_bg(6); ts, tb, tk = w(7, 'storm'), w(7, 'become'), w(7, 'sky'); k = eo(prog(t, w(7, 'just') - .2, .5)); r = skia.Rect(260, 200, 1660, 900); c.drawRect(r, P((250, 244, 228), .6 * k)); c.drawRect(r, stroke(INK, k, 5)); [c.drawLine(300 + 260 * (i % 5), 280 + 120 * (i // 5), 300 + 260 * (i % 5) + 90, 270 + 120 * (i // 5), stroke(INK, .12 * k, 3)) for i in range(25)]
    ks = eo(prog(t, ts - .2, .4)); u = 1 + .1 * math.sin(t * 3); print_on(c, 'storm_pen.jpg', 600, 520, 520 * (.5 + .5 * ks) * 1., 1.5, ks, gamma=.95, clahe=1.8, size=1.6) if ks > 0 else None
    em(c, 'his storm', 80, 560, 960, t, ts - .05, w_='fell', it=True); em(c, 'your whole sky', 110, 1340, 640, t, w(7, 'whole') - .1, w_=780); em(c, "don't let it become", 62, 1340, 480, t, w(7, "don't") - .05, w_='fell', it=True); cite(c, 'STORM AT SEA · PEN AND INK, 1830–49 · ART INSTITUTE OF CHICAGO', t, ts + .4, 560, 1040, size=16); return out(sf)


def s7g(t):
    sf, c = sheet_bg(2); tn, tf = w(7, 'name'), w(7, 'feel', 2); fs = F(nr(800, 20), 76); xs = (360, 960, 1560)
    for x, n, t0 in zip(xs, ('NAME', 'FEEL', 'ACT'), (tn - .1, tf - .1, None)):
        if t0 is None or t < t0: c.drawRoundRect(skia.Rect(x - 230, 160, x + 230, 400), 24, 24, stroke(INK, .35, 4)); line(c, n, F(nr(700, 14), 50), x, 296, INK, .25, 6)
        else: wax_card(c, x, 280, 460, 240, n, fs, (x - 960) / 160., 1., eo(prog(t, t0, .35)))
    em(c, 'in practice,', 70, CX, 100, t, w(7, 'practice') - .05, w_='fell', it=True, out_=w(7, 'three') - .1); em(c, 'three steps.', 96, CX, 105, t, w(7, 'three') - .05, w_='fell', it=True, out_=tn + .5); em(c, 'this is fear.', 74, 360, 520, t, w(7, 'fear') - .2, w_='fell', it=True); em(c, 'without arguing', 74, 960, 520, t, w(7, 'arguing') - .1, w_='fell', it=True)
    ta = w(7, 'ask'); em(c, 'then ask: what would a', 70, CX, 700, t, ta - .05, w_='fell', it=True); k = eo(prog(t, w(7, 'father') - .1, .3)); (em(c, 'FATHER', 130, 460, 880, t, w(7, 'father') - .1, w_=790), em(c, 'SON', 130, 960, 880, t, w(7, 'son') - .1, w_=790), em(c, 'FRIEND', 130, 1470, 880, t, w(7, 'friend') - .1, w_=790)); return out(sf)


def s7h(t):
    sf, c = sheet_bg(3); tk = w(7, 'shaking'); k = eo(prog(t, w(7, 'do', 5) - .2, .35)); jit = (math.sin(t * 60) * 9 + math.sin(t * 37) * 6) * prog(t, tk - .1, .2) * (1 - prog(t, tk + 1.5, 1.5)); wax_card(c, CX + jit, 460, 900, 420, 'ACT', F(nr(800, 20), 190), 1.5 + jit * .1, 1., k)
    em(c, 'and do that.', 90, CX, 880, t, w(7, 'that', 2) - .4, w_=720); em(c, 'shaking, if you have to.', 84, CX, 1000, t, tk - .05, w_='fell', it=True); return out(sf)


EDIT += [(243.24, s7a, 1, None, 0, {}), (247.70, s7b, 1, None, 0, {}), (250.90, s7c, 1, None, 0, {}), (259.50, s7d, 1, None, 0, {}), (264.20, s7e, 0, None, 0, {}), (267.20, s7f, 1, None, 0, {}), (270.80, s7g, 1, None, 0, {}), (283.30, s7h, 1, None, 0, {})]


# =============================================================== 8 · you
def s8a(t):
    sf, c = sheet_bg(2); k = eo(prog(t, 286.8, .6)); hand_live(c, 560 - 200 * (1 - k), 760, 560, 6, k, False, 'hand_reach'); em(c, 'now', 80, 1380, 250, t, w(8, 'now') - .05, w_='fell', it=True); em(c, 'YOU.', 330, 1380, 620, t, w(8, 'you') - .06, w_=800); return out(sf)


def s8b(t):
    sf, c = sheet_bg(4); tl, th, ts = w(8, 'love'), w(8, 'hurting'), w(8, 'somewhere'); u = eio(prog(t, ts - .3, 1.4)); person_top(c, 620, 600, 3.4, 1., eo(prog(t, tl, .5))); person_top(c, lerp(1160, 1900, u), 600, 3.4, 1., 0.); k = eo(prog(t, tl, .5)); light(c, 620, 600, 340 * k, .5 * k)
    em(c, 'someone you love', 70, 620, 300, t, w(8, 'someone') - .05, w_='fell', it=True); em(c, 'was hurting', 90, 620, 860, t, th - .05, w_=740); em(c, 'and you found a reason', 62, 1300, 250, t, w(8, 'reason') - .8, w_='fell', it=True, out_=ts + .3); em(c, 'to be somewhere else.', 64, 1400, 880, t, w(8, 'be') - .05, w_=720); return out(sf)


def s8c(t):
    sf, c = sheet_bg(5); tv, tk, tc, tr = w(8, 'visit'), w(8, 'moving'), w(8, 'call'), w(8, 'ring'); k = eo(prog(t, tv - .1, .3)); sheet(c, 540, 520, 560, 640, -2., k)
    line(c, 'DECEMBER', N(700, 40), 0, -250, INK, k, 8)
    for i, d in enumerate(('THU 17', 'FRI 18', 'SAT 19', 'SUN 20')):
        y = -150 + 110 * i; f = N(700, 64); line(c, d, f, 0, y + 20, INK, k * (1 - .6 * (i < 3 and t > tk + i * .15 - .2)))
        if i < 3: strike(c, -150, 150, y, eio(prog(t, tk - .2 + i * .15, .25)), 9, INK, 2 + i)
    c.restore(); kp = eo(prog(t, tc - .2, .4)); wob = math.sin(t * 38) * 5 * (t > tr - .6) * (1 - prog(t, tr + 1.2, .5)); phone(c, 1400 + wob, 540, 760, 4. + wob * .3, 1.); fs = F(nr(700, 14), 48); line(c, 'incoming call', fs, 200, 250, INK, .8); c.drawCircle(200, 420, 80, P(GOLD2)); c.drawCircle(200, 420, 80, stroke(INK, 1, 5)); line(c, 'ringing...', F(fell(True), 52), 200, 650, INK, (.5 + .5 * math.sin(t * 6)) if t > tr - .8 else .0); c.restore()
    em(c, 'the visit you kept moving', 56, 540, 960, t, tv - .05, w_='fell', it=True); em(c, 'the call you let ring', 56, 1400, 960, t, tc - .05, w_='fell', it=True); return out(sf)


def s8d(t):
    sf, c = sheet_bg(6); tf, tg, ts = w(8, 'friend'), w(8, 'gave'), w(8, 'space'); person_top(c, 560 - 120 * eo(prog(t, tg, 1.8)), 560, 3.4, 1., 0.); person_top(c, 1360 + 120 * eo(prog(t, tg, 1.8)), 560, 3.4, 1., 0.); c.drawLine(760, 560, 1160, 560, stroke(INK, .5, 4))
    em(c, 'the friend you gave', 66, CX, 230, t, tf - .05, w_='fell', it=True); f = N(790, 150); k = eio(prog(t, ts + .2, .4)); (marker(c, CX - f.measureText('“space”') / 2 - 14, CX + f.measureText('“space”') / 2 + 14, 860 - 56, 150, k, 5) if k > 0 else None); em(c, '“space”', 150, CX, 860, t, ts - .05, w_=790); return out(sf)


def sentence_words():
    ws = X._w[8]; i0 = [j for j, q in enumerate(ws) if q[0] == "i'm"][0]; return [X.T0[8] + q[1] for q in ws[i0:i0 + 12]]


def s8e(t):
    sf, c = sheet_bg(2); tp = w(8, 'paper'); k = eo(prog(t, tp - .5, .4)); sheet(c, CX, 540, 1500, 880, -.4, k); quote(c, ('I’m not good at this.', 'He needs space.', 'It’s not my business.'), 0, -240, 86, t, sentence_words(), INK, ())
    for i in range(3): c.drawLine(-620, -222 + 105 * i + 6, 620, -222 + 105 * i + 6, stroke(INK, .18 * k, 2))
    c.restore(); em(c, 'take a sheet of paper', 62, CX, 130, t, w(8, 'take') - .05, w_='fell', it=True, out_=w(8, 'write') + .8); em(c, 'the sentence you told yourself', 62, CX, 130, t, w(8, 'write') + .9, w_='fell', it=True); return out(sf)


def s8f(t):
    sf, c = sheet_bg(2); sheet(c, CX, 540, 1500, 880, -.4, 1.); quote(c, ('I’m not good at this.', 'He needs space.', 'It’s not my business.'), 0, -240, 86, t, [0] * 12, INK, ()); c.drawLine(-620, 160, 620, 160, stroke(INK, .5, 3))
    for i in range(3): c.drawLine(-620, -222 + 105 * i + 6, 620, -222 + 105 * i + 6, stroke(INK, .18, 2))
    ws2 = X._w[8]; j0 = [j for j, q in enumerate(ws2) if q[0] == 'was'][1]; sq = [X.T0[8] + q[1] for q in ws2[j0:j0 + 8]]; quote(c, ('Was that love,', 'or was that about me?'), 0, 250, 80, t, sq, INK, ('me',)); c.restore()
    em(c, 'under it, write the question', 62, CX, 130, t, w(8, 'under') - .05, w_='fell', it=True); return out(sf)


def s8g(t):
    sf, c = sheet_bg(4); tb, tm, ts = w(8, 'back'), w(8, 'call', 2), w(8, 'sit'); phone(c, 1330, 560, 860, 3., 1.); fs = F(nr(700, 14), 48); u = prog(t, ts - .1, .3)
    line(c, 'calling...' if t < ts else '0:01', fs, 200, 250, INK, .9); c.drawCircle(200, 420, 80, P(GOLD2)); c.drawCircle(200, 420, 80, stroke(INK, 1, 5)); c.drawLine(200, 560, 200 + 0 * u, 560, stroke(INK, 1, 3)); c.restore()
    person_top(c, lerp(400, 560, eio(prog(t, tb, 1.2))), 680, 3., 1., 0.); em(c, 'then go back.', 90, 134, 330, t, tb - .1, w_=760, anchor='l'); em(c, 'make the call.', 76, 134, 470, t, tm - .15, w_='fell', it=True, anchor='l'); em(c, 'sit in the room.', 90, 134, 970, t, ts - .1, w_=760, anchor='l'); return out(sf)


def s8h(t):
    sf, c = sheet_bg(5); tf, tc = w(8, 'fix'), w(8, 'calm'); f = N(790, 130)
    for s_, y, t0, t1 in (('FIX ANYTHING', 380, tf - .5, tf + .9), ('BE CALM', 720, tc - .5, tc + .9)):
        a = eo(prog(t, t0, .25)); (line(c, s_, f, CX, y, INK, a) if a > 0 else None); (strike(c, CX - f.measureText(s_) / 2 - 12, CX + f.measureText(s_) / 2 + 12, y - 44, eio(prog(t, t1, .3)), 14, INK, 3) if a > 0 else None)
    em(c, "you don't have to", 66, CX, 230, t, w(8, "don't") - .2, w_='fell', it=True); em(c, "you don't have to", 66, CX, 570, t, w(8, "don't", 2) - .2, w_='fell', it=True); return out(sf)


def s8i(t):
    sf, c = dark_bg(CX, 600, .95); ts = w(8, 'stay'); k = eo(prog(t, ts - 1.4, 1.2)); hand_live(c, 760, 600, 600, -6, 1., True, 'hand_reach'); hand_small(c, 1060 - 40 * k + 40, 470, 170, 8., .9, 1.)
    em(c, 'you just have to', 70, CX, 230, t, w(8, 'just') - .05, rgb=LIGHT, w_='fell', it=True); em(c, 'STAY.', 330, CX + 330, 1000, t, ts - .02, gold=True, w_=800); dust(c, t, 60, 3, .8); return out(sf)


EDIT += [(286.87, s8a, 1, None, 0, {}), (290.50, s8b, 1, None, 0, {}), (294.40, s8c, 1, None, 0, {}), (297.90, s8d, 1, None, 0, {}), (300.60, s8e, 1, page_turn, .9, {}), (309.30, s8f, 1, None, 0, {}), (316.50, s8g, 1, None, 0, {}), (319.80, s8h, 1, None, 0, {}), (323.50, s8i, 0, None, 0, {})]


# =============================================================== 9 · send it, Friday, goodbye
def s9a(t):
    sf, c = sheet_bg(3); tm, td, th = w(9, 'mind'), w(9, 'disappears'), w(9, 'hard'); a = 1 - eio(prog(t, td - .1, 1.4)); person_top(c, 1360, 560, 4.4, a, 0.); k = eo(prog(t, tm - .5, .5)); person_top(c, 560, 560, 3., k, 0.)
    em(c, 'if someone came to mind,', 62, CX, 180, t, w(9, 'if') - .05, w_='fell', it=True); em(c, 'the man who', 86, 1360, 800, t, w(9, 'man') - .1, w_=740); em(c, 'disappears when it gets hard', 76, 1360, 920, t, td - .1, w_='fell', it=True); return out(sf)


def s9b(t):
    sf, c = sheet_bg(5); ts = w(9, 'send'); phone(c, 1400, 560, 900, 4., 1.); fs = F(nr(560, 14), 40); bubble(c, 'watch this', fs, 360, 380, eo(prog(t, ts + .2, .3)), (30, 22, 14), (250, 244, 228), True); line(c, 'Delivered', F(nr(600, 12), 26), 300, 520, INK, .6 * eo(prog(t, ts + .8, .3))); c.restore()
    em(c, 'send him', 150, 130, 420, t, ts - .05, w_=790, anchor='l'); em(c, 'this.', 150, 130, 590, t, w(9, 'this') - .05, w_=790, anchor='l'); return out(sf)


def s9c(t):
    sf, c = dark_bg(CX, 600, .95); tc, ts = w(9, 'cold'), w(9, 'scared'); hand_cold(c, 760, 620, 520, 0., 1., True, glow=1.); k = eo(prog(t, ts - .2, .6)); wob = math.sin(t * 40) * 6 * k * (1 - prog(t, ts + 1., .8)); hand_small(c, 1560 + wob, 640, 190, 6. + wob, k, 1.)
    em(c, "HE'S NOT COLD.", 140, CX, 220, t, w(9, "he's") - .05, rgb=WHITE, w_=790, out_=ts - .1); em(c, "HE'S SCARED.", 150, CX, 960, t, ts - .06, gold=True, w_=790); dust(c, t, 40, 3, .6); return out(sf)


def s9d(t):
    sf, c = sheet_bg(6); tp, tn, tl = w(9, 'pretend'), w(9, 'next'), w(9, 'longer'); mp = zplan(c, t, .9); x, y = mp(.16, .65); person_top(c, x, y, 2.2, 1., 1., rot=90); xf, yf = mp(.23, .60); person_top(c, xf, yf, 2.6, 1., 0.)
    n = 2 + (t > w(9, 'stay')) * 3 + (t > w(9, 'little')) * 5; counter(c, n, 1500, 1000, 1., 'MINUTES HE STAYED', INK, prog(t, w(9, 'stay') if t < w(9, 'little') else w(9, 'little'), .3))
    em(c, "he'll pretend", 70, 134, 280, t, tp - .05, w_='fell', it=True, anchor='l'); em(c, 'he never watched it', 76, 134, 390, t, w(9, 'watched') - .15, w_=700, anchor='l'); em(c, 'and next time', 70, 134, 640, t, tn - .05, w_='fell', it=True, anchor='l'); em(c, "he'll stay a little longer.", 76, 134, 760, t, w(9, 'stay') - .05, w_=720, anchor='l'); return out(sf)


def s9e(t):
    """The end screen: the Roman calendar with December lit; on the right, room for Friday's video (YouTube end screen)."""
    sf, c = sheet_bg(4); tf, tr, td, tse, ts = w(9, 'friday'), w(9, 'rome'), w(9, 'december'), w(9, 'seneca'), w(9, 'stay', 2); k = eo(prog(t, tf - .2, .7)); lit = prog(t, td - .3, .8)
    fasti(c, 530, 520, 900, 700, 11, k, k, t, None); light(c, 530 + 330 * math.sin(t * .6), 520, 520, .22 * k * (1 - .5 * lit))
    em(c, 'on Friday', 80, 530, 150, t, tf - .05, w_='fell', it=True); r = skia.Rect(1000, 250, 1840, 724); u = eo(prog(t, 343.0, .7))
    if u > 0:
        c.drawRect(r, P((18, 13, 8), u)); p = skia.Path(); p.addRect(r); m = skia.PathMeasure(p, False); d = skia.Path(); m.getSegment(0, m.getLength() * u, d, True); c.drawPath(d, stroke((250, 214, 130), 1, 6)); c.drawRect(r, P((255, 180, 60), (.28 + .3 * (.5 + .5 * math.sin(t * 2.4))) * u, Style=skia.Paint.kStroke_Style, StrokeWidth=20, MaskFilter=blur(14), BlendMode=skia.BlendMode.kPlus))
    em(c, 'Rome threw a party', 70, 1420, 170, t, tr - .05, w_=700, out_=tse - .1); em(c, 'Seneca', 84, 1420, 170, t, tse - .05, w_='fell', it=True); em(c, 'Friday', 70, 1420, 800, t, 343.3, w_='fell', it=True, rgb=INK)
    em(c, 'a very strange order', 68, 530, 960, t, w(9, 'strange') - .2, w_='fell', it=True); u2 = eo(prog(t, ts - .06, .4))
    if u2 > 0: line(c, 'Stay steadfast.', FL(92), 1420, 930, INK, u2); line(c, 'THE STEADFAST', N(560, 40), 1420, 1030, INK, u2, 12)
    e = prog(t, X.DUR - .8, .8); (c.drawRect(skia.Rect(0, 0, W, H), P((0, 0, 0), e)) if e > 0 else None); return out(sf)


EDIT += [(326.54, s9a, 1, None, 0, {}), (331.20, s9b, 1, None, 0, {}), (332.90, s9c, 0, None, 0, {}), (335.90, s9d, 1, None, 0, {}), (340.70, s9e, 1, None, 0, {})]
STILL += [s9e]


# =============================================================== the cues
X.start(sorted(EDIT, key=lambda r: r[0]), still=tuple(STILL)); ED = X.ED
q = X.cues(); A = q.add; T = X.T0
_W8 = X._w[8]; _i0 = [j for j, r_ in enumerate(_W8) if r_[0] == "i'm"][0]; _j0 = [j for j, r_ in enumerate(_W8) if r_[0] == 'was'][1]
# 1 · the father who left
q.big(.20, .8, 14, .55); A(.25, 'crack', .5, 1.1); A(w(1, 'control'), 'ink', .3); A(w(1, 'epictetus') - .1, 'paper', .4, .9); q.land(w(1, 'love') + .05, .8, .9); A(w(1, 'love') + .05, 'glass', .3, .8)
A(w(1, 'sick'), 'sub', .35); A(w(1, 'word'), 'snuff', .25); A(w(1, 'loud') + .35, 'whoosh_low', .25, .8); q.big(w(1, 'left') - .05, .9, 12, .6); A(w(1, 'left'), 'latch', .6); A(w(1, 'house'), 'whoosh_low', .3, .8); A(w(1, 'better'), 'shimmer', .3)
# 2 · the promise: wax cards, NATURALLY, two moves, the third way
for k_, n_ in enumerate(('child', 'brother', 'friend', 'marriage')): q.land(w(2, n_) + .05, .6, .9 - .04 * k_)
A(w(2, 'quiet'), 'snuff', .3); tn = w(2, 'naturally') - .1; A(tn, 'punch', .8); q.hit(tn, 9); A(tn + .02, 'paper_land', .7, .7); q.mark(w(2, 'epictetus', 2), .5)
A(51.35, 'tap', .6, .9); A(51.95, 'tap', .6, .8); q.tick(w(2, 'two') + .1, 2, .3, 'tick', .3, 1.1); q.ink(w(2, 'sentence') + .1, .6); A(w(2, 'changes'), 'shimmer', .3); A(w(2, 'excuse', 2), 'punch', .5, .8); q.land(w(2, 'excuse', 2) + .05, .6, .8)
A(w(2, 'losing') - .1, 'whoosh', .3, .9); q.star(w(2, 'subscribe'), .5); A(w(2, 'subscribe'), 'click', .6); q.land(w(2, 'third') - .1, .8, .9); A(w(2, 'way'), 'bell', .35); A(w(2, 'way') + .03, 'shimmer', .4)
# 3 · the first question
q.land(w(3, 'first') + .05, .8, .9); A(w(3, 'first') + .05, 'coin', .5, .85); q.ink(w(3, 'natural') + .05, .5); A(w(3, 'tumours'), 'hit_soft', .5, .8); A(w(3, 'good'), 'glass', .25, .8); q.ink(w(3, 'wrong') + .1, .6); q.ink(w(3, 'right') + .1, .6, 1.1)
q.big(w(3, 'trap'), .7, 10, .5); A(w(3, 'down'), 'suck', .3); q.land(w(3, 'natural', 3) + .05, .7, .9); A(w(3, 'door'), 'hit_soft', .9, .6); q.hit(w(3, 'door'), 11); A(w(3, 'door') + .02, 'latch', .6)
A(w(3, 'treatment') + .45, 'snuff', .3); A(w(3, 'text'), 'pop', .5, .9); A(w(3, 'midnight'), 'bell', .2, .7); q.ink(w(3, 'am') + .1, .5); q.big(110.05, .9, 12, .6); q.star(w(3, 'far'), .4)
# 4 · the second question
q.land(w(4, 'second') + .05, .7, .9); A(w(4, 'love'), 'glass', .3, .9); A(w(4, 'yes'), 'marker', .6, 1.1); A(w(4, 'no', 1), 'punch', .7, .8); A(w(4, 'no', 2), 'punch', .7, .8); A(w(4, 'servant') - .1, 'paper', .4)
q.tick(w(4, 'alone') - .1, 3, .25, 'tick', .3, 1.); q.big(w(4, 'much'), .8, 12, .6); A(w(4, 'bed'), 'creak', .4); q.land(w(4, 'affectionate') - .2, .8, .8); q.big(w(4, 'act'), 1., 16, .9); A(w(4, 'act'), 'crack', .5)
# 5 · the third question; the Gold Break
A(154.3, 'sub', .4); q.land(w(5, 'part') + .1, .5); A(w(5, 'never'), 'whoosh_low', .3); q.ink(w(5, 'less'), .5); A(w(5, 'nothing'), 'snuff', .3); q.big(w(5, 'moved') - .05, .8, 10, .6); A(w(5, 'you'), 'glass', .35); q.land(w(5, 'philosophy'), .6)
q.land(w(5, 'death') + .05, .6); q.land(w(5, 'exile') + .05, .6, .95); q.land(w(5, 'pain') + .05, .6, .9); q.mark(w(5, 'opinions'), .7); q.ink(w(5, 'fever'), .5); q.ink(w(5, 'danger'), .5); A(w(5, 'thought'), 'pop', .6, .8)
q.tick(w(5, 'handle') - .2, 8, .12, 'tick2', .2, 1.1, .03); tb = w(5, 'him', 3); A(tb - .8, 'riser', .5); q.tick(tb - .7, 6, .11, 'crack', .18, 1.3, .03); q.big(tb, 1.2, 28, 1.2); A(tb + .02, 'glass', .9); A(tb + .06, 'glass2', .85); A(tb + .05, 'crack', .9, .8); A(tb + .12, 'shimmer', .8); A(tb + 2.3, 'bell', .3)
q.ink(w(5, 'much') + .05, .5); q.land(w(5, 'sentence', 2) + .05, .6); A(w(5, 'door'), 'creak', .5); A(w(5, 'door') + .1, 'hit_soft', .5, .8); q.mark(w(5, 'control'), .6); q.land(w(5, 'lid') + .05, .6); A(w(5, 'hand'), 'tap', .5); q.star(w(5, 'thought', 3), .4)
# 6 · the statue and the man
q.land(w(6, 'stoic') + .05, .6); q.ink(w(6, 'plainly'), .5); q.ink(w(6, 'affects'), .6); A(w(6, 'statue'), 'hit_soft', .5, .7); q.land(w(6, 'feelings') + .05, .5); q.land(w(6, 'statue', 2) - .1, .5); A(w(6, 'hurt'), 'glass', .3, .9)
A(w(6, 'bed'), 'creak', .35); A(w(6, 'three'), 'bell', .2, .6); A(w(6, 'hand'), 'tap', .5, 1.2); q.ink(w(6, 'son') + .05, .5); q.ink(w(6, 'father') + .05, .5, 1.05); q.ink(w(6, 'citizen') + .05, .5, 1.1); q.land(w(6, 'job') + .05, .7, .9); q.ink(w(6, 'less'), .5, .8)
ts = w(6, 'stay'); A(ts - 1.0, 'riser2', .4); q.big(ts, 1., 18, .9); A(ts, 'bell', .5); A(ts + .05, 'shimmer', .6); q.star(ts, .5)
q.land(w(6, 'cold') + .05, .6); q.land(w(6, 'runs') + .05, .6, .95); q.mark(w(6, 'same'), .7); A(w(6, 'protecting'), 'latch', .5); A(w(6, 'feeling'), 'sub', .35)
# 7 · how to feel it and still stay
q.land(w(7, 'feel') + .05, .6); A(w(7, 'stay'), 'glass', .3); A(w(7, 'handbook'), 'paper_land', .7, .9); A(w(7, 'grieving'), 'snuff', .3); q.ink(w(7, 'sympathy'), .5); q.ink(w(7, 'lament') + .05, .5); q.land(w(7, 'internally') + .05, .8)
A(w(7, 'loud'), 'pop', .5, .9); A(w(7, 'storm'), 'whoosh_low', .5, .7); q.big(w(7, 'sky'), .8, 10, .6); q.land(w(7, 'three') + .05, .8, .9); A(w(7, 'three') + .05, 'coin', .5, .85)
A(w(7, 'name') + .05, 'paper_land', .7, .9); q.mark(w(7, 'fear'), .6); A(w(7, 'feel', 2) + .05, 'paper_land', .7, .85); A(w(7, 'ask') + .05, 'paper_land', .7, .8); q.ink(w(7, 'father') + .05, .5); q.tick(w(7, 'shaking') - .1, 5, .07, 'tap', .18, 1.4, .03)
# 8 · your letter
q.land(w(8, 'now') + .05, .5); A(w(8, 'hurting'), 'glass', .25, .8); q.land(w(8, 'else') + .05, .5); A(w(8, 'visit'), 'paper_land', .5); A(w(8, 'ring'), 'bell', .3, 1.4); A(w(8, 'space'), 'sand', .3)
A(w(8, 'paper') - .3, 'paper', .8); q.land(w(8, 'paper') - .1, .8, .9); [A(T[8] + r_[1], 'ink', .14, 1.1) for r_ in _W8[_i0:_i0 + 12]]; q.land(w(8, 'under'), .5); [A(T[8] + r_[1], 'ink', .14, 1.) for r_ in _W8[_j0:_j0 + 8]]; q.star(w(8, 'me'), .4)
A(w(8, 'back'), 'whoosh', .35, .9); A(w(8, 'call'), 'click', .5); A(w(8, 'room'), 'creak', .4); q.ink(w(8, 'fix') + .05, .5); q.ink(w(8, 'calm') + .05, .5); tsy = w(8, 'stay'); A(w(8, 'just') - .2, 'riser2', .4); q.big(tsy, 1., 20, .9); q.star(tsy, .5); A(tsy, 'bell', .5); A(tsy + .03, 'shimmer', .5)
# 9 · send it, Friday, goodbye
A(w(9, 'mind'), 'pop', .5, .9); A(w(9, 'disappears'), 'suck', .5); q.land(w(9, 'hard') + .05, .5); A(w(9, 'send'), 'route', .55); A(w(9, 'send') + .2, 'pop', .5, 1.1); A(w(9, 'send') + .8, 'tick', .4)
A(w(9, "he's"), 'hit_soft', .7, .7); q.hit(w(9, "he's"), 8); q.big(w(9, 'scared') + .05, 1., 14, .8); A(w(9, 'scared') + .1, 'glass', .3); A(w(9, 'scared') + .2, 'shimmer', .4); A(w(9, 'pretend'), 'snuff', .25)
A(w(9, 'stay'), 'tick', .5); A(w(9, 'stay'), 'coin', .4, 1.); A(w(9, 'little'), 'tick', .5, 1.2); A(w(9, 'little'), 'coin', .4, 1.2); A(w(9, 'friday'), 'paper_land', .6, .9); A(w(9, 'rome'), 'hit_soft', .4, 1.1); A(343.0, 'click', .4); A(343.05, 'shimmer', .3)
A(w(9, 'december'), 'glass', .35); A(w(9, 'seneca'), 'ink', .4); A(w(9, 'strange'), 'pop', .4, .9); A(w(9, 'stay', 2), 'bell', .5); A(w(9, 'stay', 2) + .05, 'shimmer', .6); q.star(w(9, 'steadfast'), .3)
CUES, HITS = q.done()
frame, DUR, OFF, T0 = X.frame, X.DUR, 0., X.T0
if 'mixer' in sys.modules: more_sounds(sys.modules['mixer'])

# =============================================================== the score: A minor, a string quartet and a heartbeat of timpani; no major chord until "to STAY"
#        bass     cello pair       viola pair       violin pair
CH = {'Am': ('A1', ('A2', 'E3'), ('C4', 'E4'), ('A4', 'C5')), 'A5': ('A1', ('A2', 'E3'), ('A3', 'E4'), ('E4', 'A4')), 'Dm': ('D2', ('D3', 'A3'), ('F3', 'A3'), ('D4', 'F4')), 'Em': ('E2', ('E3', 'B3'), ('G3', 'B3'), ('E4', 'G4')),
      'F5': ('F1', ('F2', 'C3'), ('C4', 'F4'), ('C5', 'F5')), 'C5': ('C2', ('C3', 'G3'), ('G3', 'C4'), ('G4', 'C5')), 'G5': ('G1', ('G2', 'D3'), ('D4', 'G4'), ('D5', 'G5')), 'Bdim': ('B1', ('B2', 'F3'), ('D4', 'F4'), ('B4', 'D5')),
      'A8': ('A1', ('A2', 'A3'), ('E4', 'A4'), ('C#5', 'E5'))}      # A8 is the one major chord: A, C#, E


def pad(s, t0, t1, chs, v=.2, lay='bcvl', v1=None, att=.9):
    """A slow string chord (bass, cello, viola, violin) for each chord in chs, shared out over [t0, t1]; v glides to v1."""
    n = len(chs); v1 = v if v1 is None else v1
    for i, ch in enumerate(chs):
        a, b = t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n; vv = v + (v1 - v) * i / max(1, n - 1); d = b - a + .45; bs, ce, va, vl = CH[ch]
        if 'b' in lay: s.play('bass', bs, a, d, vv * .8, att, 1.2)
        if 'c' in lay: [s.play('cello', nn, a, d, vv, att, 1.2) for nn in ce]
        if 'v' in lay: [s.play('viola', nn, a, d, vv * .85, att, 1.2) for nn in va]
        if 'l' in lay: [s.play('violin', nn, a, d, vv * .7, att + .2, 1.3) for nn in vl]


def vline(s, t, notes, v=.24, inst='vsolo', beat=.6):
    """One voice, low and close: [(note, beats)]; None is a rest."""
    for nn, d in notes:
        if nn: s.play(inst, nn, t, d * beat + .12, v * (1.7 if inst == 'vsolo' else 1.), .2, .6)
        t += d * beat


def heart(s, t0, t1, p0, p1, v0, v1):
    """A heartbeat on the timpani, quiet and a little uneven: two beats, a rest, from period p0 to period p1."""
    t = t0; r = np.random.default_rng(int(t0))
    while t < t1:
        k = (t - t0) / max(.1, t1 - t0); v = v0 + (v1 - v0) * k; s.timp(t, v, 'A1'); s.timp(t + .2 + r.uniform(-.015, .015), v * .72, 'A1'); t += (p0 + (p1 - p0) * k) * (1 + r.uniform(-.02, .02))


def score(s):
    # the heartbeat: it starts with the father, speeds up through the house, and stops just before "about HIM"
    heart(s, 7.0, 71.5, 1.35, 1.1, .16, .27); heart(s, 73.4, 110.0, 1.08, .96, .27, .31); heart(s, 112.4, 153.0, .95, .78, .3, .4); heart(s, 154.6, 185.4, .8, .62, .36, .44)
    # 1 · the father who left: a bare fifth, then Epictetus, then the walk out
    pad(s, .4, 4.3, ('A5',), .16, 'bc', None, 1.4); pad(s, 4.4, 10.2, ('Am', 'Dm'), .2, 'bcv'); vline(s, 5.0, (('E4', 3), ('D4', 1), ('C4', 2), ('B3', 2), ('A3', 4)), .2)
    pad(s, 10.3, 20.2, ('F5', 'Am', 'Em', 'Am'), .22, 'bcvl', .26); pad(s, 20.3, 23.0, ('Em',), .24, 'bcv')
    for i, nn in enumerate(('A1', 'E2', 'A1', 'E2')): s.play('bass_pizz', nn, 21.6 + i * .4, 1., .5)
    pad(s, 23.0, 26.8, ('Dm', 'Am'), .22, 'bcvl', .2)
    # 2 · maybe you've done it too: NATURALLY, the clearest lesson, two moves, the one sentence, the third way
    pad(s, 26.9, 36.0, ('Dm', 'Am', 'Dm'), .2, 'bcv'); vline(s, 31.0, (('A3', 3), ('C4', 2), ('B3', 3), ('A3', 4)), .18, 'cello'); pad(s, 36.1, 41.7, ('Am', 'Em'), .2, 'bcv')
    s.timp(w(2, 'naturally') - .1, .7, 'A1'); s.play('bass', 'A1', w(2, 'naturally') - .1, 2.4, .55, .02, 1.4); pad(s, 41.8, 45.5, ('Dm', 'Em'), .24); pad(s, 45.6, 50.0, ('F5', 'Am'), .24, 'bcvl')
    pad(s, 50.1, 54.3, ('Em', 'Am'), .22); [s.play('trem', nn, 51.2, 3., .22, .8, 1.) for nn in ('E3', 'B3')]; pad(s, 54.4, 58.5, ('Dm', 'F5'), .25, 'bcvl'); pad(s, 58.6, 62.0, ('Am',), .2, 'bcv'); pad(s, 62.1, 67.9, ('Dm', 'Am'), .22)
    pad(s, 68.0, 73.0, ('G5', 'Am'), .26, 'bcvl', .3, 1.2); vline(s, w(2, 'third') - .1, (('C5', 2), ('B4', 2), ('A4', 5)), .2)
    # 3 · the first question: the trap, the slammed door
    pad(s, 73.1, 79.6, ('Dm', 'Am'), .2); pad(s, 79.7, 85.4, ('Em', 'Dm'), .22); pad(s, 85.5, 90.6, ('Am', 'Bdim'), .22); pad(s, 90.7, 95.7, ('Dm', 'Am'), .26); pad(s, 95.8, 99.8, ('Em', 'Am'), .26)
    s.timp(w(3, 'door'), .75, 'D2'); s.play('bass', 'D2', w(3, 'door'), 2.5, .5, .02, 1.4); pad(s, 100.6, 104.6, ('Bdim', 'Am'), .22); pad(s, 104.7, 110.0, ('Em', 'Am', 'Dm'), .22)
    s.timp(110.1, .8, 'A1'); s.play('bass', 'A1', 110.1, 3., .6, .02, 1.5); pad(s, 110.1, 112.3, ('A5',), .26, 'bcv')
    # 4 · the second question: the same house, a darker chord each time
    pad(s, 112.1, 117.5, ('Am', 'Dm'), .2); pad(s, 117.6, 121.8, ('Dm', 'Em'), .22); pad(s, 122.0, 129.2, ('Am', 'Bdim', 'Am'), .24); pad(s, 129.4, 138.0, ('Dm', 'Em', 'Am'), .26)
    for t_ in (122.8, 128.3): s.play('cello', 'A2', t_ - .05, 1., .3, .05, .8); s.play('cello', 'C3', t_ + .35, 1., .3, .05, .8)
    pad(s, 138.2, 142.2, ('Em', 'Bdim'), .28); [s.play('trem', nn, 138.5, 4., .25, 1., 1.) for nn in ('E3', 'B3')]; pad(s, 142.4, 148.0, ('Am', 'Dm'), .2, 'bcv'); vline(s, 143.0, (('E4', 3), ('D4', 2), ('C4', 4)), .2)
    pad(s, 148.1, 152.2, ('Bdim',), .3, 'bcvl', None, .6); s.timp(152.3, .85, 'A1'); s.play('bass', 'A1', 152.3, 2.5, .6, .02, 1.5)
    # 5 · the third question: his answer, and the cold hand breaking
    pad(s, 154.2, 160.0, ('A5', 'F5'), .2, 'cvl', .22); pad(s, 160.1, 166.8, ('Dm', 'Em'), .22); pad(s, 166.9, 170.8, ('C5', 'G5'), .24, 'bcvl'); pad(s, 171.0, 181.0, ('Am', 'Dm', 'Am', 'Em'), .24, 'bcv', .3)
    pad(s, 181.6, 186.0, ('Em', 'Bdim'), .28, 'bcvl', .34, .7); [s.play('trem', nn, 181.7, 4.6, .22, 1.2, .5) for nn in ('E3', 'B3')]; s.timp(tb - 1.0, .55, 'A1', roll=.95)
    s.timp(tb, 1., 'A1'); s.play('bass', 'A1', tb, 5., .7, .02, 1.5); pad(s, tb, tb + 6.0, ('A5',), .3, 'bcvl', None, .08); vline(s, tb + 1.6, (('E5', 3), ('C5', 2), ('A4', 5)), .16, 'violin')
    pad(s, 194.8, 199.5, ('F5', 'C5', 'Am'), .24, 'bcvl', .28); pad(s, 199.6, 202.2, ('Em',), .2, 'bcv')
    # 6 · the statue and the man: cold fifths, then the first major chord of the film
    pad(s, 202.3, 205.4, ('Am',), .2); pad(s, 205.5, 208.8, ('Dm',), .2); pad(s, 208.9, 214.4, ('A5', 'A5'), .2, 'cvl'); pad(s, 214.5, 215.7, ('Dm',), .2); pad(s, 215.8, 217.9, ('A5',), .2, 'cvl'); pad(s, 218.0, 221.2, ('Am',), .2, 'bcv')
    vline(s, 218.3, (('E3', 3), ('A3', 3), ('C4', 4)), .2, 'cello'); vline(s, 221.4, (('E4', 4), ('D4', 2), ('C4', 4)), .18); pad(s, 222.6, 224.8, ('Dm',), .2); pad(s, 224.9, 230.5, ('F5', 'C5', 'G5'), .22, 'bcvl'); pad(s, 230.6, 233.0, ('Am',), .22, 'bcv'); s.timp(232.7, .55, 'A1', roll=.9)
    pad(s, ts - .05, ts + 3.6, ('A8',), .36, 'bcvl', None, .12); s.timp(ts, .9, 'A1'); [s.play('violin', nn, ts + .4, 3., .25, .3, 1.3) for nn in ('A5', 'E5')]; pad(s, ts + 3.7, 242.9, ('Am', 'Dm', 'Em'), .2, 'bcv', .24)
    # 7 · how to feel it and still stay: three steps
    pad(s, 243.2, 247.6, ('Am', 'F5'), .2); pad(s, 247.7, 250.8, ('Dm', 'Am'), .2); pad(s, 250.9, 259.0, ('F5', 'C5', 'G5', 'Am'), .22, 'bcvl'); pad(s, 259.1, 262.9, ('Em', 'Dm'), .24); pad(s, 263.0, 267.0, ('F5', 'C5'), .26, 'bcvl'); pad(s, 267.1, 271.0, ('Em', 'Am'), .28)
    pad(s, 271.1, 279.0, ('Dm', 'Am', 'Dm'), .18, 'bv', .2); [s.play('cello_spic', nn, t_, .6, .5) for nn, t_ in (('A2', w(7, 'name')), ('E3', w(7, 'feel', 2)), ('A3', w(7, 'ask')))]
    pad(s, 279.1, 285.8, ('F5', 'Dm', 'Em'), .24, 'bcvl', .34, .8); [s.play('trem', nn, 283.7, 2.6, .2, .5, 1.) for nn in ('E3', 'B3')]
    # 8 · your letter: quiet, a pen, then the second A major
    pad(s, 286.9, 293.8, ('Am', 'Dm', 'Am'), .18, 'bcv'); pad(s, 294.5, 300.4, ('Dm', 'Am', 'Em'), .18, 'bcv'); pad(s, 300.7, 309.0, ('A5',), .16, 'cv'); vline(s, 301.5, (('A3', 3), ('C4', 2), ('B3', 3), ('A3', 5), (None, 2), ('E4', 3), ('D4', 3), ('C4', 4)), .18, 'cello')
    pad(s, 309.4, 315.8, ('Em', 'Am', 'Dm'), .2, 'bcv', .26); pad(s, 316.6, 319.9, ('F5', 'C5'), .22, 'bcvl'); pad(s, 320.0, 323.0, ('Dm', 'Am'), .22, 'bcv'); s.timp(323.0, .5, 'A1', roll=1.7)
    pad(s, tsy, tsy + 5.6, ('A8',), .34, 'bcvl', None, .12); s.timp(tsy, .85, 'A1'); [s.play('violin', nn, tsy + .3, 4., .22, .3, 1.3) for nn in ('A5', 'E5')]
    # 9 · send it: fear in a minor key, then Friday, then the end of the film in A major
    pad(s, 330.6, 333.0, ('Dm',), .22, 'bcv', None, 1.2); pad(s, 333.0, 334.4, ('Em',), .26, 'bcv'); s.timp(333.0, .55, 'A1'); pad(s, 334.4, 335.9, ('Am',), .26, 'bcv'); s.timp(w(9, 'scared'), .6, 'A1')
    pad(s, 335.9, 337.7, ('Dm', 'Am'), .18, 'bcv'); pad(s, 337.7, 340.4, ('F5', 'C5', 'G5'), .22, 'bcvl', .26); pad(s, 340.5, 349.4, ('Am', 'F5', 'Dm', 'Em'), .2, 'bcvl', .24); vline(s, 342.0, (('E4', 3), ('D4', 3), ('C4', 4), ('B3', 3), ('A3', 6)), .2)
    tf = w(9, 'stay', 2); s.timp(tf - 1.0, .5, 'A1', roll=.95); s.timp(tf, .85, 'A1'); pad(s, tf - .05, DUR + .8, ('A8',), .38, 'bcvl', None, .12); [s.play('violin', nn, tf + .3, 4.6, .24, .3, 1.5) for nn in ('A5', 'E5')]


if __name__ == '__main__': X.main(globals())
