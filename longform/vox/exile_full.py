"""'Rome Took Everything From Seneca. Except Two Things.' · the full film (17/12/2026), 16:9, narrated by Jett.
The approved 47 s opening (exile.py) runs untouched; every later gesture is pinned to the word it belongs to.
python3 exile_full.py 0 2 & python3 exile_full.py 1 2"""
import json, math, sys
from pathlib import Path
from kit import *
from voxh import _K
import exile as E
from exile import em as _em, big, spark, reed
HERE = Path(__file__).resolve().parent
AUDIO = 'full'; T0 = {1: 46.70, 2: 73.30, 3: 113.50, 4: 164.60, 5: 213.30, 6: 249.90, 7: 299.30, 8: 341.00, 9: 385.20}; LEN = {1: 23.39, 2: 39.53, 3: 49.84, 4: 47.71, 5: 35.33, 6: 47.99, 7: 40.23, 8: 43.19, 9: 19.51}; OFF = 0.; DUR = 414.0
_w = {k: json.load(open(HERE / f'audio/full_p{k}.json')) for k in T0}


def w(k, s, n=1):
    """Time on the film clock of the n-th time the narrator says s in part k."""
    c_ = 0
    for a, b, _ in _w[k]:
        if a == s: c_ += 1
        if a == s and c_ == n: return T0[k] + b
    raise KeyError((k, s, n))


N = lambda q, s: F(nr(q), s)
def em(c, s, *a, **k): return _em(c, s.replace("'", '’'), *a, **k)
SEN = lambda: E.seneca()
def hole(c, K, x, y, hh, rgb=(14, 9, 5), a=1.):
    """The silhouette somebody leaves in the paper."""
    b, _, wd, h = K[:4]; ww = hh * wd / h; r = skia.Rect(x - ww / 2, y - hh / 2, x + ww / 2, y + hh / 2); tint(c, b, r, (255, 250, 238), .9 * a); tint(c, b, skia.Rect(r.left() + 5, r.top() + 9, r.right() + 5, r.bottom() + 9), rgb, a)


def floor_dark(c, y=860): c.drawLine(120, y, W - 120, y, stroke((226, 178, 70), .45, 3)); [c.drawLine(x, y + 8, x - 60, y + 44, stroke((226, 178, 70), .10, 2)) for x in range(160, W - 60, 34)]
def floor_ink(c, y=860, x0=140, x1=W - 140): c.drawLine(x0, y, x1, y, stroke(INK, .9, 5)); [c.drawLine(x, y + 6, x - 46, y + 38, stroke(INK, .22, 2.4)) for x in range(int(x0) + 50, int(x1), 30)]


# =============================================================== 1 · the promise
def p1a(t):
    sf, c = dark_bg(1250, 480); q = t - w(1, 'both'); a0 = 1 - eio(prog(t, 46.55, .3)); m = eio(prog(t, 46.9, .9)); cx = lerp(CX, 1330, m); cy = lerp(390, 500, m)
    k = eio(prog(t, 46.95, 1.9)) * .999
    if m > 0: r = 330; c.drawCircle(cx, cy, r, stroke((226, 178, 70), .22 * m, 5)); [c.drawLine(cx + r * .93 * math.cos(z), cy + r * .93 * math.sin(z), cx + r * math.cos(z), cy + r * math.sin(z), stroke((226, 178, 70), .5 * m, 4)) for z in np.arange(0, 6.28, math.pi / 6)]; p = skia.Path(); p.addArc(skia.Rect(cx - r, cy - r, cx + r, cy + r), -90, 360 * k); c.drawPath(p, P((255, 190, 70), .5, Style=skia.Paint.kStroke_Style, StrokeWidth=26, MaskFilter=blur(14))); c.drawPath(p, stroke((255, 236, 170), 1, 9))
    for j in (0, 1): br = 1 + .06 * math.sin(t * 5 + j * 2) + (.8 * math.exp(-q * 4) if q > 0 else 0); dstar(c, cx + (j * 2 - 1) * 120, cy, 66 * br, 1, .06 * math.sin(t * 1.7 + j))
    if a0 > 0: line(c, 'Which two?', F(fell(True), 190), CX, 700, LIGHT, a0); line(c, 'SENECA, TO HELVIA 8', F(nr(600, 12), 32), CX, 820, (226, 186, 92), a0, 8)
    em(c, 'six', 250, 150, 470, t, w(1, 'six'), rgb=LIGHT, w_=780, anchor='l'); em(c, 'minutes', 150, 158, 630, t, w(1, 'minutes'), rgb=LIGHT, w_=560, anchor='l'); em(c, 'both', 250, 150, 880, t, w(1, 'both'), gold=True, anchor='l', d=.12); dust(c, t, 60, 3, .9); return out(sf)


def p1b(t):
    sf, c = sheet_bg(1); t1 = w(1, 'nothing'); sw = 7 * math.exp(-(t - 49.6) * .7) * math.sin((t - 49.6) * 3.4) if t > 49.6 else 0; y = 560 - (1 - spring(t - 49.55, 9, .7)) * 900; tagcard(c, 1500, y, 540, 760, 4 + sw, 1, (1470, -40)); pstar(c, 0, -150, 100, 1, .1 * math.sin(t * 2)); k = eo(prog(t, t1 - .06, .14)); z = 1.5 - .5 * k
    if k > 0: c.save(); c.translate(0, 170); c.scale(z, z); line(c, '0', N(800, 400), 0, 140, INK, k); c.restore()
    c.restore(); em(c, 'The first', 170, 130, 330, t, w(1, 'first'), w_=760, anchor='l'); a = eio(prog(t, t1, .2)); marker(c, 120, 130 + N(760, 150).measureText('costs nothing') + 20, 560 - 46, 110, a, 6); em(c, 'costs nothing', 150, 130, 560, t, w(1, 'costs'), w_=760, anchor='l'); em(c, 'already yours', 96, 134, 730, t, w(1, 'already'), w_='fell', it=True, anchor='l'); return out(sf)


def p1c(t):
    sf, c = sheet_bg(2); td = w(1, 'drop'); q = t - td; fy = 900; floor_ink(c, fy); y0 = 470; fall = clamp((t - td + .34) / .34) ** 2; y = lerp(y0, fy, fall) if q < 0 else fy; jit = 5 * prog(t, td - 1.0, .7) * (q < -.34); k = spring(t - 53.45, 9, .75); rot = 3 * math.sin(t * 2.4) * (1 - fall)
    if fall <= 0: yl = max(-20, y - 262 - (1 - k) * 800); c.drawLine(1330, -20, 1330, yl, stroke(INK, .9, 7)); c.drawLine(1330, -20, 1330, yl, stroke(GOLD2, .9, 3))
    else: c.save(); c.translate(0, -900 * clamp((t - td + .34) * 1.6)); c.drawLine(1330, -20, 1330, 210, stroke(INK, .9, 7)); c.restore()
    weight(c, 1330 + jit * math.sin(t * 90), y - (1 - k) * 800, 1.25, rot if q < 0 else -5, 1 if q < 0 else .35 + .65 * math.exp(-q * 3)); impact(c, 1330, fy, q, 1.25); em(c, 'The second', 170, 130, 330, t, w(1, 'second'), w_=760, anchor='l')
    if q > -.05: a = eo(prog(t, td - .04, .10)); z = 1.6 - .6 * a; c.save(); c.translate(590, 610); c.scale(z, z); line(c, 'dropped', N(800, 215), 0, 70, INK, a); c.restore()
    return out(sf)


def p1d(t):
    tw = w(1, 'writing'); m = big('cor')
    if t < tw - .30:
        sf = S(); c = sf.getCanvas(); x0, y0 = m.m.xy(9.1, 42.2); u = t - 56.0; m.view(c, x0 + 190 - 20 * u, y0 + 20, 1.15 + .05 * u, 1.5); m.enter(c); rockshape(c, m); c.restore(); x, y = m.scr(9.08, 41.98); weight(c, x, y, .62, -5, .35); em(c, 'on that', 120, 1400, 480, t, w(1, 'that') - .1, w_=560); em(c, 'rock', 230, 1400, 690, t, w(1, 'rock') - .32, w_=800); return out(sf)
    sf, c = sheet_bg(4); z = math.exp(lerp(math.log(1.02), math.log(.155), eio(prog(t, w(1, 'whole') - .35, 2.3)))); im, iw, ih, _ = engraving('letter_c90inf.jpg', gamma=.8, lo=2, hi=72); s = 900 / iw; cw, ch = 1010, 1010 * ih / iw; c.save(); c.translate(CX, CY); c.rotate(-2.5); c.scale(z, z); sh = 260 * (1 - clamp((1.02 - z) / .5)); r = 4 if z < .55 else 1
    for j in range(-r, r + 1):
        for i in range(-r * 2, r * 2 + 1):
            if not (abs(i * cw * z) < W * .75 and abs(j * ch * z) < H * .85): continue
            x, y = i * cw, j * ch + sh; kk = 1 if (i, j) == (0, 0) else eo(prog(t, w(1, 'whole') - .1 + .05 * (abs(i) + abs(j)), .25))
            if kk <= 0: continue
            c.drawRect(skia.Rect(x - 450 + 10, y - 450 * ih / iw + 18, x + 462, y + 450 * ih / iw + 24), P((40, 26, 10), .35 * kk)); c.drawImageRect(im, skia.Rect(x - 450, y - 450 * ih / iw, x + 450, y + 450 * ih / iw), LIN, skia.Paint(Alphaf=kk)); c.drawRect(skia.Rect(x - 450, y - 450 * ih / iw, x + 450, y + 450 * ih / iw), P((236, 214, 168), kk, BlendMode=skia.BlendMode.kMultiply))
    [marker(c, -390, 200, sh - 290 + i * 33, 25, clamp(prog(t, tw - .1 + i * .13, .16)), 20 + i) for i in range(5)]; c.restore(); o = w(1, 'whole') - .2; drop_note(c, 'in writing', 1490, 330, 3, N(760, 110), t, tw - .12, pad=46, h=178, seed=61); a = eo(prog(t, w(1, 'whole') + .5, .3))
    if a > 0: f = N(780, 150); s_ = 'still readable'; ww = f.measureText(s_); c.drawRect(skia.Rect(CX - ww / 2 - 60, 800, CX + ww / 2 + 60, 985), P((250, 245, 232), a)); c.drawRect(skia.Rect(CX - ww / 2 - 60, 800, CX + ww / 2 + 60, 985), stroke(INK, a, 4)); line(c, s_, f, CX, 942, INK, a)
    return out(sf)


def rockshape(c, m):
    if 'corp' not in _K: _K['corp'] = m.m.path(V.CORSICA)
    p = _K['corp']; im, iw, ih, _ = engraving('rock.jpg', gamma=.92, clahe=2.6, hatch=.5); b = p.getBounds(); sh = skia.Path(p); sh.offset(12, 18); c.drawPath(sh, P((30, 18, 6), .55, MaskFilter=blur(16))); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); hh = b.height() * 1.06; ww = hh * iw / ih; c.drawImageRect(im, skia.Rect(b.centerX() - ww / 2 - 60, b.top() - 20, b.centerX() + ww / 2 - 60, b.top() - 20 + hh), LIN, skia.Paint()); c.restore(); c.drawPath(p, stroke(INK, 1, 7))


def p1e(t):
    sf, c = sheet_bg(3); u = eio(prog(t, 61.2, 3.3)); y = 900; c.drawLine(150, y, 1770, y, stroke(INK, 1, 6)); f = N(650, 40)
    for i in range(23):
        x = 200 + i * 68; big_ = i in (0, 22); c.drawLine(x, y - (34 if big_ else 18), x, y + (34 if big_ else 18), stroke(INK, .9, 5 if big_ else 3))
    line(c, 'AD 43', f, 200, y + 92, INK); line(c, 'AD 65', f, 200 + 22 * 68, y + 92, INK); pa = along([(200, y - 12), (640, 820), (1150, 560), (200 + 22 * 68, 330)]); x, yy = at(pa, u); dashes(c, pa, u, INK, 7, 26, .85); c.drawLine(x, -20, x, yy - 190, stroke(INK, .9, 6)); c.drawLine(x, -20, x, yy - 190, stroke(GOLD2, .9, 2.6)); weight(c, x, yy, .72, 5 * math.sin(t * 5) * (1 - u), .3 + .7 * u); c.drawCircle(lerp(200, 200 + 22 * 68, u), y, 15, P(INK)); c.drawCircle(lerp(200, 200 + 22 * 68, u), y, 8, P(NEON))
    em(c, 'the rest of', 110, 150, 250, t, w(1, 'rest'), w_=560, anchor='l'); em(c, 'his life', 200, 146, 440, t, w(1, 'life') - .12, w_=790, anchor='l'); return out(sf)


def star_shards():
    def mk():
        r = np.random.default_rng(21); R = 330; pts = []; o = []
        for i in range(4): an = i * math.pi / 2; m_ = an + math.pi / 4; pts += [(R * math.sin(an), -R * math.cos(an)), (R * .13 * 1.5 * math.sin(m_), -R * .13 * 1.5 * math.cos(m_))]
        star = skia.Path(); star.addPoly([skia.Point(*q) for q in pts], True); g = 60
        for j in range(-6, 6):
            for i in range(-6, 6):
                for tri in (((0, 0), (1, 0), (0, 1)), ((1, 0), (1, 1), (0, 1))):
                    z = np.array([((i + a + .5 * (j % 2)) * g, (j + b) * g) for a, b in tri]); m_ = z.mean(0); cell = skia.Path(); cell.addPoly([skia.Point(*map(float, q)) for q in z], True); s = skia.Op(star, cell, skia.PathOp.kIntersect_PathOp)
                    if s.isEmpty(): continue
                    an = r.uniform(0, 6.28); d = r.uniform(700, 1500); o.append((s, m_, d * math.cos(an), d * math.sin(an) * .7, r.uniform(-400, 400), r.uniform(0, .5)))
        return star, o
    return cached('sshards', mk)


def p1f(t):
    sf, c = dark_bg(CX, 430); star, sh = star_shards(); t1 = w(1, 'subscribe'); done = t1 - .25; cy = 400
    if t < done + .05:
        for s, m_, dx, dy, ro, dl in sh:
            k = eio(prog(t, 64.6 + dl * 2, done - 64.6 - 1.0)); k = k ** 1.6; e = 1 - k; c.save(); c.translate(CX + m_[0] + dx * e, cy + m_[1] + dy * e + 30 * e * math.sin(t * 1.3 + ro)); c.rotate(ro * e); c.translate(-m_[0], -m_[1]); c.drawPath(s, P(mix((150, 100, 34), (246, 206, 110), k))); c.drawPath(s, stroke((255, 236, 176), .9, 2)); c.restore()
    q = t - done
    if q > -.05: light(c, CX, cy, 900, .5 * math.exp(-max(0, q) * 2.5) + .10); dstar(c, CX, cy, 330 * (1 + .08 * math.exp(-max(0, q) * 6) + .025 * math.sin(q * 2.6)), clamp((q + .05) * 12), .03 * math.sin(q * 1.6) * clamp(q))
    em(c, 'rebuilding?', 130, CX, 900, t, w(1, 'rebuilding'), rgb=LIGHT, w_='fell', it=True, out_=t1 - .3); k = spring(t - t1 + .08, 13, .62)
    if k > 0:
        f = N(700, 78); ww = f.measureText('Subscribe') + 130; on = eio(prog(t, t1 + .62, .12)); c.save(); c.translate(CX, 880); z = k * (1 - .07 * math.sin(math.pi * prog(t, t1 + .52, .24))); c.scale(z, z); r = skia.RRect.MakeRectXY(skia.Rect(-ww / 2, -74, ww / 2, 74), 74, 74); c.drawRRect(r, P((222, 142, 30), .5 * on, MaskFilter=blur(34), BlendMode=skia.BlendMode.kPlus)); c.drawRRect(r, P(mix((28, 20, 12), (240, 196, 86), on))); c.drawRRect(r, stroke((246, 206, 110), 1, 5)); line(c, 'Subscribe', f, 0, 26, mix(LIGHT, INK, on)); c.restore()
        cu = prog(t, t1 + .1, .45)
        if cu > 0: x, y = lerp(1500, CX + 170, eo(cu)), lerp(1100, 925, eo(cu)); p = skia.Path(); [p.moveTo(x, y) if i == 0 else p.lineTo(x + a, y + b) for i, (a, b) in enumerate(((0, 0), (0, 62), (15, 48), (26, 74), (37, 69), (26, 44), (46, 44)))]; p.close(); c.drawPath(p, P((250, 244, 228))); c.drawPath(p, stroke(INK, 1, 4))
    dust(c, t, 70, 3, .9); return out(sf)


def signature(t, t0, sub=None):
    """Our mark, always the same: the light draws the star, then THE STEADFAST."""
    sf, c = dark_bg(CX, 430); q = t - t0; r = lerp(330, 150, eio(prog(q, 0, .55))); y = lerp(400, 400, 1); dstar(c, CX, y, r * (1 + .04 * math.sin(q * 5)), 1, 0); f = F(nr(560), 118); s = 'THE STEADFAST'; tr = 22; tot = sum(f.measureText(ch) + tr for ch in s) - tr; x = CX - tot / 2
    for i, ch in enumerate(s):
        k = eo(prog(q, .28 + i * .035, .35))
        if k > 0: p = skia.Path(); g = text_path(ch, f, x + f.measureText(ch) / 2, 760 + (1 - k) * 26); c.drawPath(g, skia.Paint(Shader=V.gold_shader(660, 780, math.exp(-max(0, q - .5 - i * .035) * 3) * .8), AntiAlias=True, Alphaf=k))
        x += f.measureText(ch) + tr
    k = eio(prog(q, .75, .5)); c.drawLine(CX - 300 * k, 820, CX + 300 * k, 820, stroke((226, 178, 70), .8, 3)); (line(c, sub, F(fell(True), 52), CX, 900, (226, 186, 92), eo(prog(q, 1.0, .4))) if sub else None); dust(c, t, 70, 3, .9); return out(sf)


def sig1(t): return signature(t, 70.35, 'real men, real letters, two thousand years later')


# =============================================================== 2 · the mother, and what Fortune took
def p2a(t):
    sf, c = sheet_bg(5); k = spring(t - 73.45, 9, .78); cam(c, 1.0 + .012 * (t - 73)); disc(c, 1330, 560, 400); put_cut(c, sticker('helvia'), 1330, 590 + (1 - k) * 900, 960, .6 * math.sin(t * .9)); em(c, 'the mother', 168, 120, 420, t, w(2, 'mother') - .1, w_=780, anchor='l'); drop_note(c, 'Helvia', 420, 640, -3, N(760, 170), t, w(2, 'helvia') - .16, pad=60, h=240, seed=71); cite(c, 'ROMAN, 2ND CENTURY · ART INSTITUTE OF CHICAGO', t, 74.6, 500, 985, size=20); return out(sf)


def p2b(t):
    """Three graves, one woman. The camera walks past them."""
    sf, c = sheet_bg(1); t1, t2, t3, t4 = w(2, 'mother', 2), w(2, 'husband'), w(2, 'boy'), w(2, 'arms'); cx, cy, z = key(t, [(76.7, 620, 540, 1.0), (t1 + 1.5, 660, 540, 1.0), (t2 - .5, 1560, 540, 1.0), (t2 + .95, 1640, 540, 1.0), (t3 - 1.35, 1660, 540, 1.0), (t3 - .45, 2680, 540, 1.0), (t3 + .9, 2690, 540, 1.0), (t4 - .85, 2700, 540, 1.01), (t4 - .05, 2790, 520, 1.5), (t4 + 1.2, 2800, 525, 1.58)]); c.save(); cam(c, z, cx, cy); floor_ink(c, 930, -700, 4200)
    stele(c, 460, 930, 400, 560, 'her|mother', F(fell(), 92), t, t1 - .5); em(c, 'the day she', 100, 1120, 480, t, w(2, 'day'), w_=600, out_=t2 - .45); em(c, 'was born', 150, 1120, 630, t, w(2, 'born') - .1, w_=780, out_=t2 - .45)
    k = spring(t - t2 + .5, 10, .75)
    if k > 0: put_cut(c, sticker('urn', hatch=.2), 1140, 700 + (1 - k) * 500, 560, 0); f = N(760, 150); em(c, 'her', 110, 2060, 470, t, t2 - .3, w_=600, out_=t3 - .5); em(c, 'husband', 190, 2060, 650, t, t2 - .05, w_=780, out_=t3 - .5)
    k = spring(t - t3 + .55, 10, .78)
    if k > 0:
        c.save(); c.clipRect(skia.Rect(2300, -200, 3400, 934)); im, iw, ih, _ = engraving('stele.jpg', gamma=.85, clahe=2.2, hatch=.3, crop=(0, 0, 10000, 10000)); hh = 880; ww = hh * iw / ih; y = 930 - hh + (1 - k) * 1000; c.drawRect(skia.Rect(2790 - ww / 2 + 14, y + 10, 2790 + ww / 2 + 18, 940), P((40, 26, 10), .45, MaskFilter=blur(16))); c.drawImageRect(im, skia.Rect(2790 - ww / 2, y, 2790 + ww / 2, y + hh), LIN, skia.Paint()); c.drawRect(skia.Rect(2790 - ww / 2, y, 2790 + ww / 2, y + hh), stroke(INK, 1, 4)); c.restore(); o = t4 - .85; em(c, 'a little boy', 116, 2110, 470, t, t3 - .28, w_=760, out_=o); em(c, "Seneca's son", 106, 2110, 640, t, w(2, "seneca's"), w_='fell', it=True, out_=o)
    c.restore()
    if t > t4 - .5: em(c, 'in her', 120, 60, 520, t, t4 - .3, w_=600, anchor='l'); marker(c, 40, 64 + N(790, 160).measureText('arms') + 14, 690 - 46, 112, eio(prog(t, t4, .25)), 8); em(c, 'arms', 160, 56, 690, t, t4, w_=790, anchor='l')
    return out(sf)


def p2c(t):
    sf, c = sheet_bg(2); tt = w(2, 'took'); q = t - tt; n = round(19 * clamp(prog(t, w(2, 'twenty') - .15, .95))); tally(c, 170, 520, 19, prog(t, w(2, 'less') - .1, 1.25), .92, INK, NEON); em(c, 'less than', 96, 160, 310, t, w(2, 'less'), w_=560, anchor='l'); em(c, '20 days', 230, 150, 800, t, w(2, 'twenty'), w_=790, anchor='l'); x, y, h = 1440, 600, 900
    if q < -.06: put_cut(c, SEN(), x, y, h, .5 * math.sin(t * 1.3))
    else: hole(c, SEN(), x, y, h); u = ei(prog(t, tt - .06, .55)); (put_cut(c, SEN(), x + 260 * u, y - 1500 * u, h, 24 * u) if u < 1 else None)
    return out(sf)


def p2d(t):
    m = big('west'); sf = S(); c = sf.getCanvas(); Ro, Co = m.m.xy(12.48, 41.9), m.m.xy(9.15, 42.1); cx, cy = (Ro[0] + Co[0]) / 2, Ro[1] + 10; m.view(c, cx, cy + 6 * (t - 92), 1.62 + .015 * (t - 92), -1); m.enter(c); s = .62; c.drawPath(m.m.path(V.CORSICA), P(NEON, .7, BlendMode=skia.BlendMode.kMultiply)); up = along([(Co[0] + 40, Co[1] - 30), (cx - 60, Co[1] - 170), (cx + 110, Co[1] - 150), (Ro[0] - 40, Ro[1] - 40)]); dn = along([(Co[0] + 40, Co[1] + 60), (cx - 60, Co[1] + 190), (cx + 110, Co[1] + 170), (Ro[0] - 40, Ro[1] + 40)]); c.drawCircle(*Ro, 12, P(INK)); c.drawCircle(*Ro, 6, P(CREAM))
    tm, tg = w(2, 'money'), w(2, 'news'); k1, k2 = eio(prog(t, w(2, 'so') - .1, tm - w(2, 'so') + .1)) * .62, eio(prog(t, w(2, "can't", 2) - .2, tg - w(2, "can't", 2) + .2)) * .62; dashes(c, up, k1, INK, 7, 20); dashes(c, dn, k2, INK, 7, 20); a1, a2 = at(up, k1), at(dn, k2); d1, d2 = max(0, t - tm - .34), max(0, t - tg - .34)
    if t > w(2, 'so') - .1: coin(c, 'coin_a', a1[0], a1[1] + 900 * d1 * d1, 110, 60 * d1, math.cos(6 * k1 * 3))
    if t > w(2, "can't", 2) - .2: envelope(c, a2[0], a2[1] + 900 * d2 * d2, 150, -8 - 60 * d2)
    for (x, y), t1 in ((a1, tm), (a2, tg)):
        for i in (0, 1):
            u = eio(prog(t, t1 + .08 + i * .09, .1)); g = 1 if i == 0 else -1
            if u > 0: [c.drawLine(x - 52 * g, y - 52, x - 52 * g + 104 * g * u, y - 52 + 104 * u, stroke(col, 1, ww)) for col, ww in ((INK, 20), (NEON, 9))]
    c.restore(); x, y = m.scr(9.1, 42.1); k = spring(t - 92.2, 11, .75); (put_cut(c, SEN(), x - 120, y + 20, 420 * max(.05, k), 0) if k > 0 else None); x, y = m.scr(12.48, 41.9); k = spring(t - 92.35, 11, .75); (put_cut(c, sticker('helvia'), x + 140, y + 60, 400 * max(.05, k), 0) if k > 0 else None)
    em(c, 'no money', 112, 1560, 160, t, tm - .06, w_=780); em(c, 'no good news', 120, CX, 1000, t, tg - .3, w_=780); return out(sf)


def p2e(t):
    sf, c = sheet_bg(4); ta = w(2, 'argument'); k = eo(prog(t, 95.75, .35)); z = 1.5 - .5 * k; c.save(); c.translate(CX, 560); c.scale(z, z); c.translate(-CX, -560); q = t - ta; envelope(c, CX, 560 + (1 - k) * 100, 1120, -3 + 1.2 * math.sin(t), k, sealed=False); c.restore(); p = skia.Path(); c.save(); c.translate(CX, 560); c.rotate(-3); p.moveTo(-560, -336); p.lineTo(0, 40); p.lineTo(560, -336); c.drawPath(p, stroke(INK, .8 * k, 5)); [c.drawLine(g * 560, 336, g * 60, 6, stroke(INK, .35 * k, 4)) for g in (-1, 1)]
    if q > -.12: u = eo(prog(t, ta - .12, .12)); seal(c, 0, 30, 130 * (2.2 - 1.2 * u), u)
    c.restore(); f = N(790, 190); a = eo(prog(t, ta - .06, .15))
    if a > 0: s = 'an argument'; ww = f.measureText(s); c.save(); c.translate(CX, 905); z = 1.3 - .3 * a; c.scale(z, z); marker(c, -ww / 2 - 20, ww / 2 + 20, -20, 130, eio(prog(t, ta + .05, .25)), 9); line(c, s, f, 0, 40, INK, a); c.restore()
    em(c, 'he sends her', 100, CX, 170, t, w(2, 'sends'), w_='fell', it=True); return out(sf)


def p2f(t):
    sf, c = sheet_bg(6); an = .9 * (t - 98) * (.5 + .5 * eio(prog(t, w(2, 'kind') - .4, 1.))); wheel(c, 1480, 560, 560, an); sheet(c, 620, 530, 1040, 720, -1.4, eo(prog(t, 98.2, .3))); st = [w(2, 'i'), w(2, 'never'), w(2, 'never') + .18, w(2, 'trusted'), w(2, 'trusted') + .3, w(2, 'fortune'), w(2, 'even'), w(2, 'when'), w(2, 'she', 4), w(2, 'was', 2), w(2, 'being'), w(2, 'kind'), w(2, 'kind') + .25]
    quote(c, ('“I never have trusted', 'in Fortune, even when', 'she seemed most', 'peaceful.”'), 0, -200, 104, t, st, gold=('fortune',)); cite(c, 'SENECA, TO HELVIA 5 · TR. AUBREY STEWART', t, w(2, 'trusted'), 0, 300, size=26); c.restore(); return out(sf)


def p2g(t):
    sf, c = sheet_bg(3); tc, tt, te = w(2, 'came'), w(2, 'took', 2), w(2, 'tear'); up = ei(prog(t, tt - .05, .7)); x = [1010, 1330, 1650]; put_cut(c, SEN(), 330, 560, 760, .5 * math.sin(t)); k = eio(prog(t, w(2, 'kept') - .15, .5)); dim_line(c, 560, 880, 520, k, None); (line(c, 'distance', F(fell(True), 84), 720, 480, INK, eo(prog(t, w(2, 'distance') - .1, .2))) if k else None)
    for i, (s, t1) in enumerate((('money', w(2, 'money', 2)), ('office', w(2, 'office')), ('influence', w(2, 'influence')))):
        yy = 500 - 1000 * ei(clamp(up * 1.5 - i * .22)); sx = x[i]; (c.drawLine(sx, -60, sx, yy - 120, stroke(INK, .8 * prog(t, tc - .1, .2), 4)) if t > tc - .1 else None); kk = spring(t - t1 + .12, 13, .65)
        if kk <= 0: continue
        if i == 0: coin(c, 'coin_a', sx, yy, 230 * kk, 0, math.cos(.5 * math.sin(t * 2)))
        elif i == 1: c.save(); c.translate(sx, yy); c.scale(kk, kk); laurel(c, 0, 0, 120); c.restore()
        else: c.save(); c.translate(sx, yy); c.scale(kk, kk); megaph(c, t); c.restore()
        line(c, s, N(760, 74), sx, yy + 210, INK, clamp(kk))
    em(c, 'she took them', 150, 1190, 900, t, tt, w_=790, out_=te - .5)
    if t > te - .5:
        f = N(790, 170); s = 'torn from him'; line(c, s, f, 1190, 900, INK, eo(prog(t, te - .35, .15))); hw = f.measureText(s) / 2 + 24; strike(c, 1190 - hw, 1190 + hw, 846, eio(prog(t, te - .02, .22)), 26, INK, 3); strike(c, 1190 - hw, 1190 + hw, 846, eio(prog(t, te, .22)), 11, NEON, 3)
    return out(sf)


def laurel(c, x, y, r, rgb=INK):
    """Two branches tied at the foot, open at the top."""
    for g in (-1, 1):
        c.save(); c.translate(x, y); c.scale(g, 1); p = skia.Path(); p.addArc(skia.Rect(-r, -r, r, r), 84, -150); c.drawPath(p, stroke(rgb, 1, 5))
        for i in range(10):
            z = math.radians(76 - i * 14.5); cx, cy = r * math.cos(z), r * math.sin(z)
            for o in (-40, 40): c.save(); c.translate(cx, cy); c.rotate(math.degrees(z) - 90 + o); q = skia.Path(); q.moveTo(0, 0); q.quadTo(r * .20, -r * .12, r * .42, 0); q.quadTo(r * .20, r * .12, 0, 0); c.drawPath(q, P(GOLD2)); c.drawPath(q, stroke(rgb, 1, 2.6)); c.drawLine(4, 0, r * .36, 0, stroke(rgb, .7, 1.6)); c.restore()
        c.restore()


def megaph(c, t):
    """Influence: one voice and the rings it makes."""
    c.drawCircle(0, 0, 30, P(GOLD2)); c.drawCircle(0, 0, 30, stroke(INK, 1, 5)); [c.drawCircle(0, 0, 30 + ((i * 34 + t * 40) % 102) + 8, stroke(INK, .9 * (1 - ((i * 34 + t * 40) % 102) / 110), 4)) for i in range(3)]


# =============================================================== 3 · the two things
def chart(c, x, y, hh, rot, a=1., z=1.):
    G = goldpic('sky_north.jpg', gamma=.9, clahe=0, crop=(.04, .115, .95, .825), size=1.6, vignette=0, invert=True, disc_=(.5, .497, .478, .05)); lay(c, G, x, y, hh * z, rot, a, 1., skia.BlendMode.kPlus)


def p3a(t):
    sf, c = dark_bg(CX, 300); tu = w(3, 'up'); u = eio(prog(t, tu - .75, 1.5)); chart(c, CX, lerp(-500, 520, u), 1500, 4 * (t - 113), .25 + .65 * u); dust(c, t, 60, 3, u); gy = lerp(0, 1150, u); c.save(); c.translate(0, gy); c.drawImageRect(cached(('pi', 1), lambda: to_img(paper_h(1))), skia.Rect(0, 0, W, H), LIN, skia.Paint()); c.drawRect(skia.Rect(0, -26, W, 4), P((252, 248, 238))); im, iw, ih, _ = engraving('rock.jpg', gamma=.92, clahe=2.6, hatch=.5); p = skia.Path(); r = np.random.default_rng(2); xs = np.linspace(-20, 1150, 26); p.moveTo(-20, H + 10)
    for i, x in enumerate(xs): p.lineTo(float(x), float(lerp(700, 1130, eio(clamp((x - 640) / 520))) - 60 * math.exp(-((x - 560) / 240) ** 2) + r.normal(0, 13)))
    p.lineTo(1150, H + 10); p.close(); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImageRect(im, skia.Rect(-40, 420, 1240, 420 + 1280 * ih / iw), LIN, skia.Paint()); c.restore(); c.drawPath(p, stroke(INK, 1, 6)); put_cut(c, SEN(), 560, 400, 560, -7 * u); c.restore(); em(c, 'then he tells her', 110, 1370, 330, t, w(3, 'tells') - .2, w_='fell', it=True, out_=tu - .1); em(c, 'look', 260, 1370, 620, t, w(3, 'look') - .05, w_=780, out_=tu - .1)
    if t > tu - .1: k = eo(prog(t, tu - .06, .2)); p = text_path('up', N(800, 520), CX, 700 - 60 * prog(t, tu, 1.2)); neon(c, p, k * (1 - .0 * u), math.exp(-max(0, t - tu) * 3) * .8, .8)
    return out(sf)


def p3b(t):
    """One sun, two places."""
    sf, c = sheet_bg(2); ts = w(3, 'sun'); hy = 640; k = eio(prog(t, ts - .3, 3.0)); sy = hy + 130 - 430 * k; c.drawLine(0, hy, W, hy, stroke(INK, .9, 5)); c.save(); c.clipRect(skia.Rect(0, 0, W, hy))
    for i in range(48): z = i * 2 * math.pi / 48 + .06 * t; c.drawLine(CX + 250 * math.cos(z), sy + 250 * math.sin(z), CX + (1500 if i % 2 else 1250) * math.cos(z), sy + (1500 if i % 2 else 1250) * math.sin(z), stroke(INK if i % 2 else (206, 146, 28), .16 if i % 2 else .42, 4 if i % 2 else 10))
    c.drawCircle(CX + 8, sy + 14, 216, P((40, 26, 10), .3, MaskFilter=blur(18))); c.drawCircle(CX, sy, 212, P(GOLD2)); [c.drawCircle(CX, sy, 212 - j * 20, stroke(INK, .5 - .08 * j, 3)) for j in range(5)]; c.restore()
    for s, path, x0, t1, pth in (('Rome', 'forum_1636.jpg', 0, w(3, 'rome'), dict(gamma=.85, clahe=1.6, size=2.4)), ('this rock', 'rock.jpg', CX, w(3, 'rock'), dict(gamma=.92, clahe=2.6, hatch=.5))):
        im, iw, ih, _ = engraving(path, **pth); u = eo(prog(t, t1 - .9, .45)); y = hy + (1 - u) * 460; c.save(); c.clipRect(skia.Rect(x0, y, x0 + CX, H)); hh = CX * 1.06 * ih / iw; c.drawImageRect(im, skia.Rect(x0 - 20, y - (hh - (H - hy)) * .42, x0 - 20 + CX * 1.06, y - (hh - (H - hy)) * .42 + hh), LIN, skia.Paint()); c.drawRect(skia.Rect(x0, y, x0 + CX, H), P((240, 222, 180), 1, BlendMode=skia.BlendMode.kMultiply)); c.restore(); c.drawRect(skia.Rect(x0 + 2, y, x0 + CX - 2, H), stroke(INK, u, 6)); drop_note(c, s, x0 + CX / 2, 560, -2.5 if x0 == 0 else 2.5, N(760, 110), t, t1 - .14, pad=44, h=170, seed=81 + int(x0))
    em(c, 'the same sun', 100, CX, 130, t, w(3, 'rises', 2), w_='fell', it=True); return out(sf)


def p3c(t):
    tm, ts = w(3, 'moon'), w(3, 'stars'); sf, c = dark_bg(CX, CY, .7); G = goldpic('moon.jpg', gamma=1.2, clahe=1.2, crop=(.30, .20, .72, .78), vignette=0, lo=20); u = eio(prog(t, ts - .55, .6)); a = eo(prog(t, tm - .7, .5)); x = lerp(CX, 380, u); hh = lerp(860, 460, u) * (1 + .02 * (t - 121)); light(c, x, 500, hh * 1.1, .22 * a); lay(c, G, x, 500, hh, 3 * (t - 121), a, 1., skia.BlendMode.kPlus)
    if u > 0: c.save(); chart(c, 1370, 560, 1180, 3 * (t - 121), u * .95); c.restore()
    r = np.random.default_rng(3); [sparkle(c, r.uniform(850, 1850), r.uniform(60, 1000), r.uniform(8, 26) * (1 + .3 * math.sin(t * 4 + i)), u * r.uniform(.4, 1), 0) for i in range(34)]; em(c, 'the same moon', 130, CX, 1010, t, w(3, 'same'), rgb=LIGHT, w_='fell', it=True, out_=ts - .45); em(c, 'the same stars', 104, 400, 900, t, w(3, 'same', 2), rgb=LIGHT, w_='fell', it=True); dust(c, t, 60, 3, .9); return out(sf)


def p3d(t):
    """The map is a sheet of paper, and it has an edge."""
    sf, c = dark_bg(400, 500, .8); m = big('west'); te = w(3, 'edge'); u = eio(prog(t, w(3, 'push') - .2, te - w(3, 'push') + .35)); c.save(); cam(c, 1 + .03 * (t - 124)); c.save(); c.translate(1120, 560); c.rotate(-4); sw, sh_ = 1500, 1000; c.drawRect(skia.Rect(-sw / 2 + 10, -sh_ / 2 + 26, sw / 2 + 26, sh_ / 2 + 50), P((0, 0, 0), .7, MaskFilter=blur(30))); c.save(); c.clipRect(skia.Rect(-sw / 2, -sh_ / 2, sw / 2, sh_ / 2)); z = .56; c.scale(z, z); c.translate(-1840, -1010); c.drawImage(m.img, 0, 0, LIN); c.restore(); c.drawRect(skia.Rect(-sw / 2, -sh_ / 2, sw / 2, sh_ / 2), stroke((252, 248, 238), 1, 7)); c.restore()
    tip = eio(prog(t, te - .05, .5)); x = lerp(1250, 400, u); y = 520 + 40 * u; rot = -3 * math.sin(math.pi * u) - 13 * tip + 2.2 * tip * math.sin(t * 6); put_cut(c, SEN(), x, y, 480, rot); r = np.random.default_rng(1)
    for i in range(3): c.drawLine(x + 250 + i * 30, y - 80 + i * 70, x + 250 + i * 30 + 150 * math.sin(math.pi * u), y - 86 + i * 70, stroke(INK, .9 * math.sin(math.pi * u), 8))
    c.restore(); marker(c, 1210 - N(790, 190).measureText('the edge') / 2 - 16, 1210 + N(790, 190).measureText('the edge') / 2 + 16, 872, 130, eio(prog(t, te + .02, .25)), 9); em(c, 'the edge', 190, 1210, 930, t, te, w_=790); return out(sf)


def p3e(t):
    sf, c = dark_bg(CX, CY, .9); tn = w(3, 'not'); q = t - tn; chart(c, CX, 560, 1650, 3.2 * (t - 127), .95); r = np.random.default_rng(3); [sparkle(c, r.uniform(80, 1850), r.uniform(60, 1000), r.uniform(8, 22) * (1 + .3 * math.sin(t * 4 + i)), r.uniform(.4, 1), 0) for i in range(24)]
    st = eio(prog(t, 127.35, .7)); pull = 10 * math.sin(t * 38) * prog(t, 127.9, .4) * (1 - prog(t, tn + .2, .3)); snapk = ei(prog(t, tn - .02, .5))
    for i, x in enumerate((330, 700, 1220, 1590)):                                          # four ropes hooked on the sky, and the sky does not care
        y1 = lerp(1100, 300 + 60 * (i % 2), st) + 1300 * snapk; p = skia.Path(); p.moveTo(x + (60 if i < 2 else -60) * .2, 1120 + 1300 * snapk); p.quadTo(x + pull * 2, (1120 + y1) / 2, x + (CX - x) * .18, y1); c.drawPath(p, stroke((60, 42, 18), 1, 13)); c.drawPath(p, stroke((232, 188, 96), 1, 5))
    k = eo(prog(t, tn - .05, .12))
    if k > 0: z = 1.4 - .4 * k; c.save(); c.translate(CX, 520); c.scale(z, z); c.drawRect(skia.Rect(-900, -230, 900, 230), P((8, 5, 2), .55 * k, MaskFilter=blur(80))); neon(c, text_path('not', N(800, 420), 0, 120), k, math.exp(-max(0, q) * 4) * .8, .9 + .7 * math.exp(-max(0, q) * 5)); c.restore()
    em(c, 'the sky', 150, CX, 860, t, w(3, 'sky'), rgb=LIGHT, w_=640); return out(sf)


def two(c, t, act, y=200, a=1.): [dstar(c, CX + g * 70, y, (38 if act == j else 24) * a, a, 0, 1 if act == j else .18) for j, g in ((0, -1), (1, 1))]


def p3f(t):
    sf, c = dark_bg(CX, 470); chart(c, CX, 560, 1900, 2 * (t - 130), .24); tn = w(3, 'nature'); two(c, t, 0, 210, eo(prog(t, w(3, 'first') - .2, .3))); em(c, 'the first thing', 84, CX, 380, t, w(3, 'first'), rgb=LIGHT, w_=560); f = F(fell(True), 230); k1 = eo(prog(t, w(3, 'common') - .06, .25))
    c.drawRect(skia.Rect(250, 480, 1670, 940), P((8, 5, 2), .66 * k1, MaskFilter=blur(90)))
    if k1 > 0: s = 'a common Nature'; x0 = CX - f.measureText(s) / 2; a_ = f.measureText('a common '); neon(c, text_path('a common', f, x0 + f.measureText('a common') / 2, 690 + 24 * (1 - k1)), k1, .3 * math.exp(-max(0, t - w(3, 'common')) * 3), .8); k2 = eo(prog(t, tn - .06, .25)); (neon(c, text_path('Nature', f, x0 + a_ + f.measureText('Nature') / 2, 690 + 24 * (1 - k2)), k2, .6 * math.exp(-max(0, t - tn) * 3), .8 + .6 * math.exp(-max(0, t - tn) * 4)) if k2 > 0 else None)
    cite(c, 'SENECA, TO HELVIA 8 · TR. AUBREY STEWART', t, tn + .3, CX, 900, True, 28); dust(c, t, 70, 3, .9); return out(sf)


def p3g1(t):
    """The world you knew: the city, on one sheet."""
    sf, c = sheet_bg(1); print_on(c, 'forum_1636.jpg', CX, 520, 1340 + 14 * (t - 134), -1.2, gamma=.85, clahe=1.6, size=2.4); k = w(3, 'knew'); drop_note(c, 'the world you knew', CX, 950, -1.5, N(760, 92), t, k - .4, pad=44, h=150, seed=91); return out(sf)


def p3g2(t):
    sf, c = dark_bg(CX, 400); chart(c, CX, 560, 1700, 3 * (t - 134), .9); r = np.random.default_rng(3); [sparkle(c, r.uniform(80, 1850), r.uniform(60, 1000), r.uniform(8, 26) * (1 + .3 * math.sin(t * 4 + i)), r.uniform(.4, 1), 0) for i in range(30)]; f = F(fell(True), 150); k = eo(prog(t, 138.15, .3)); c.drawRect(skia.Rect(300, 400, 1620, 700), P((8, 5, 2), .82 * k, MaskFilter=blur(80))); line(c, 'you still belong', f, CX, 600, LIGHT, k); dust(c, t, 60, 3, .9); return out(sf)


def p3h(t):
    sf, c = dark_bg(CX, 520); th, tv = w(3, 'harder'), w(3, 'virtue'); floor_dark(c, 930); u = clamp((t - th + .36) / .36) ** 2; y = lerp(-260, 930, u); q = t - th; mv = eio(prog(t, w(3, 'calls', 2) - .3, .6)); x = lerp(CX, 420, mv); light(c, x, 500, 900, .4 * math.exp(-max(0, q) * 4) if q > 0 else 0)
    if u > 0: weight(c, x, y, lerp(1.6, 1.15, mv), -3 * (q < 0), 1, True)
    impact(c, CX, 930, q, 1.5, True); two(c, t, 1, 130, eo(prog(t, w(3, 'second') - .2, .3))); em(c, 'the second thing', 84, CX, 300, t, w(3, 'second'), rgb=LIGHT, w_=560, out_=w(3, 'calls', 2) - .2); f = F(fell(True), 170)
    for i, (s, t1, yy) in enumerate((('our own', w(3, 'our'), 430), ('especial', w(3, 'especial'), 610), ('virtue', tv, 800))):
        k = eo(prog(t, t1 - .06, .25)); ff = F(fell(True), 170 if i < 2 else 230)
        if k > 0: neon(c, text_path(s, ff, 1230, yy + 24 * (1 - k)), k, .5 * math.exp(-max(0, t - t1) * 3), .75 + .6 * math.exp(-max(0, t - t1) * 4))
    cite(c, 'TO HELVIA 8', t, tv + .2, 1230, 1010, True, 28); dust(c, t, 70, 3, .9); return out(sf)


def p3i(t):
    sf, c = sheet_bg(5); f = F(fell(True), 110); s = 'our own especial virtue'; hw = f.measureText(s) / 2; line(c, s, f, CX, 210, INK, 1); strike(c, CX - hw - 20, CX + hw + 20, 176, eio(prog(t, w(3, 'plain') - .1, .35)), 12, INK, 4); em(c, 'in plain English', 64, CX, 330, t, w(3, 'plain'), w_=560); G = engraving('rock.jpg', gamma=.92, clahe=2.6, hatch=.5); tp = w(3, 'paying'); k = eo(prog(t, w(3, 'who') - .06, .16)); z = (1.25 - .25 * k) * (1 + .010 * max(0, t - w(3, 'who'))); c.save(); c.translate(CX, 600); c.scale(z, z); c.translate(-CX, -600)
    if k > 0: cutword(c, 'who you are', N(800, 262), CX, 690, (cached('senpic', lambda: _senpic())), t - w(3, 'who'), .30, 8, -24, 1.05, 130)
    c.restore(); r = np.random.default_rng(8)
    for i in range(12):
        x0, d, dl = r.uniform(240, 1680), r.uniform(100, 150), r.uniform(0, .3); g = t - tp + .45 - dl; off = max(0, t - tp - .35 - dl * .6)
        if g > 0: y = 900 - 1100 * (1 - eo(clamp(g / .3))) + 2200 * off ** 2; (coin(c, 'coin_a' if i % 3 else 'coin_b', x0, y, d, 400 * off, math.cos(r.uniform(-.4, .4) + 10 * off)) if y < 1200 else None)
    em(c, 'when nobody is paying', 92, CX, 1005, t, w(3, 'nobody'), w_=640); return out(sf)


def _senpic():
    g = cv2.imread(str(V.A / 'aic-223289.jpg'), 0); h, wd = g.shape; g = g[int(h * .06):int(h * .50), int(wd * .12):int(wd * .88)]; g = cv2.createCLAHE(2.5, (6, 6)).apply(g).astype(np.float32); lo, hi = np.percentile(g, (2, 98)); v = np.clip((g - lo) / (hi - lo), 0, 1); rgb = np.array(INK, np.float32) + (np.array((250, 243, 226), np.float32) - np.array(INK, np.float32)) * v[..., None]; return to_img(rgb).withDefaultMipmaps(), g.shape[1], g.shape[0]


def card(c, x, y, wd, h, u, front, back, rot=0.):
    """A card that turns over: u 0 = front, 1 = back."""
    a = math.cos(math.pi * u); c.save(); c.translate(x, y - 60 * math.sin(math.pi * u)); c.rotate(rot); c.scale(max(.02, abs(a)), 1 + .06 * math.sin(math.pi * u)); c.translate(0, 0); sheet(c, 0, 0, wd, h); (front if a > 0 else back)(c); c.restore(); c.restore()


def p3j(t):
    sf, c = sheet_bg(2); f1 = N(780, 120)
    def contract(c_): line(c_, 'CONTRACT', F(nr(700, 12), 46), 0, -230, INK, 1, 12); [c_.drawLine(-250, -150 + i * 46, 250 - (110 if i == 5 else 0), -150 + i * 46, stroke(INK, .35, 4)) for i in range(6)]; c_.drawLine(-250, 220, 120, 220, stroke(INK, .9, 4)); p = skia.Path(); p.moveTo(-230, 205); [p.lineTo(-230 + i * 7, 196 - 32 * abs(math.sin(i * .62)) * (1 - i / 56)) for i in range(44)]; c_.drawPath(p, stroke(INK, .95, 4.5)); seal(c_, 200, 210, 56)
    def address(c_): line(c_, 'ADDRESS', F(nr(700, 12), 46), 0, -230, INK, 1, 12); q = skia.Path(); q.moveTo(0, 190); q.cubicTo(-170, -10, -130, -150, 0, -150); q.cubicTo(130, -150, 170, -10, 0, 190); c_.drawPath(q, P(GOLD2)); c_.drawPath(q, stroke(INK, 1, 7)); c_.drawCircle(0, -35, 52, P((250, 245, 232))); c_.drawCircle(0, -35, 52, stroke(INK, 1, 6)); c_.drawOval(skia.Rect(-90, 190, 90, 222), stroke(INK, .6, 4))
    for x, s, t1, t2, fn, rot in ((560, 'your|job', w(3, 'your'), w(3, 'contract'), contract, -2.2), (1360, 'your|house', w(3, 'your', 2), w(3, 'address'), address, 1.8)):
        k = eo(prog(t, t1 - .35, .3))
        if k > 0: c.save(); c.translate(0, -900 * (1 - k)); card(c, x, 500, 620, 700, eio(prog(t, t2 - .22, .34)), lambda c_, s=s: [line(c_, q, N(780, 170), 0, -10 + i * 170, INK) for i, q in enumerate(s.split('|'))], fn, rot); c.restore()
    em(c, "that's a contract", 76, 560, 985, t, w(3, 'contract'), w_='fell', it=True); em(c, "that's an address", 76, 1360, 985, t, w(3, 'address'), w_='fell', it=True); return out(sf)


def p3k(t):
    tw = w(3, 'word'); tt = w(3, 'treat')
    if t < tt - .55:
        sf, c = sheet_bg(3); u = t - 154.4; im, iw, ih, _ = engraving('lek.webp', gamma=.95, clahe=2.6, hatch=.34, crop=(0, 180, 691, 800)); ww = 1080 + 60 * u; hh = ww * ih / iw; c.save(); c.translate(1300, 560); c.rotate(1.5); r = skia.Rect(-520, -430, 520, 430); c.drawRect(skia.Rect(-514, -410, 536, 462), P((40, 26, 10), .45, MaskFilter=blur(18))); c.save(); c.clipRect(r); c.drawImageRect(im, skia.Rect(-ww / 2 - 60, -hh * .52, ww / 2 - 60, hh * .48), LIN, skia.Paint()); c.drawRect(r, P((240, 222, 180), 1, BlendMode=skia.BlendMode.kMultiply)); c.restore(); c.drawRect(r, stroke(INK, 1, 6)); k = eio(prog(t, tw - .05, .35)); z = 1 + .4 * (1 - k); (c.drawOval(skia.Rect(100 - 190 * z, -178 - 100 * z, 100 + 190 * z, -178 + 100 * z), stroke(NEON, k, 13)) if k > 0 else None); c.restore(); em(c, 'the way you', 90, 130, 380, t, w(3, 'way'), w_=560, anchor='l'); a = eio(prog(t, tw, .25)); em(c, 'keep your', 126, 128, 560, t, w(3, 'keep'), w_=780, anchor='l'); marker(c, 116, 130 + N(780, 200).measureText('word') + 20, 750 - 60, 140, a, 4); em(c, 'word', 200, 126, 750, t, tw, w_=790, anchor='l'); cite(c, 'ATHENS, 4TH C. BC · CLEVELAND MUSEUM', t, 155.2, 410, 985, size=18); return out(sf)
    sf, c = sheet_bg(4); u = t - tt; im, iw, ih, _ = engraving('stranger.jpg', gamma=.9, clahe=1.6, crop=(90, 80, 790, 1000), size=1.5); hh = 1010 * (1 + .012 * (u + .5)); ww = hh * iw / ih; c.save(); c.translate(560, 540); c.rotate(-1.6); c.drawRect(skia.Rect(-ww / 2 + 8, -hh / 2 + 18, ww / 2 + 18, hh / 2 + 36), P((40, 26, 10), .45, MaskFilter=blur(18))); c.drawRect(skia.Rect(-ww / 2 - 16, -hh / 2 - 16, ww / 2 + 16, hh / 2 + 16), P((251, 246, 234))); c.drawImageRect(im, skia.Rect(-ww / 2, -hh / 2, ww / 2, hh / 2), LIN, skia.Paint()); c.drawRect(skia.Rect(-ww / 2, -hh / 2, ww / 2, hh / 2), P((240, 222, 180), 1, BlendMode=skia.BlendMode.kMultiply)); c.restore(); em(c, 'the way you treat', 96, 1090, 400, t, tt - .3, w_=560, anchor='l'); em(c, 'a man who can do', 96, 1090, 530, t, w(3, 'man', 2), w_=560, anchor='l'); tn = w(3, 'nothing'); marker(c, 1076, 1090 + N(790, 190).measureText('nothing') + 16, 722 - 58, 140, eio(prog(t, tn, .25)), 7); em(c, 'nothing', 190, 1086, 722, t, tn, w_=790, anchor='l'); em(c, 'for you', 120, 1090, 880, t, w(3, 'for'), w_=640, anchor='l'); cite(c, 'REMBRANDT, 1641', t, tt + .3, 1330, 1000, size=24); return out(sf)


def p3l(t):
    sf, c = dark_bg(620, 500); G = goldcut('head', hatch=.34, foot=.12); k = eo(prog(t, 160.0, .5)); lay(c, G, 560, 560, 1040 * (1 + .012 * (t - 160)), 0, k); tb = w(3, 'back'); br = 1 + .7 * math.exp(-max(0, t - w(3, 'take')) * 3) * (t > w(3, 'take')); dstar(c, 1520, 250, 78 * br, eo(prog(t, 160.3, .3)), .05 * math.sin(t * 2)); em(c, 'nobody', 190, 1060, 540, t, w(3, 'nobody', 2), rgb=LIGHT, w_=780, anchor='l', out_=w(3, 'so') - .05); em(c, 'gave you that', 120, 1064, 690, t, w(3, 'gave'), rgb=LIGHT, w_=520, anchor='l', out_=w(3, 'so') - .05); em(c, 'nobody', 190, 1060, 540, t, w(3, 'nobody', 3), gold=True, anchor='l'); em(c, 'can take it', 130, 1064, 700, t, w(3, 'take'), rgb=LIGHT, w_=640, anchor='l'); dust(c, t, 70, 3, .9); return out(sf)


# =============================================================== 4 · the second letter
def p4a(t):
    """Where most people stop: the last page of the book."""
    sf, c = sheet_bg(6); cam(c, 1.0 + .02 * (t - 164), CX, CY, -.6); c.drawRect(skia.Rect(360, 70, 1560, 1010), stroke(INK, .8, 4)); c.drawRect(skia.Rect(378, 88, 1542, 992), stroke(INK, .5, 2)); q = 'two things that no emperor has ever managed to exile'; f = F(fell(), 50); line(c, 'two things that no emperor', f, CX, 260, INK, .8); line(c, 'has ever managed to exile.', f, CX, 330, INK, .8); ts = w(4, 'stop'); k = eo(prog(t, ts - .06, .18)); z = 1.35 - .35 * k
    if k > 0: c.save(); c.translate(CX, 590); c.scale(z, z); line(c, 'FINIS', F(fell(), 300), 0, 100, INK, k, 26); c.restore(); kk = eio(prog(t, ts + .2, .5)); c.drawLine(CX - 300 * kk, 780, CX + 300 * kk, 780, stroke(INK, .8, 4)); pstar(c, CX, 780, 44 * kk, kk, 0, 1, False)
    if t < ts: em(c, 'Beautiful, right?', 150, CX, 640, t, w(4, 'beautiful'), w_='fell', it=True, out_=w(4, 'most') - .1)
    em(c, 'most people stop here', 64, CX, 900, t, w(4, 'telling'), w_=560); return out(sf)


def p4b(t):
    """The storm (Andreas Achenbach, 1837), as ink. Years go by."""
    sf = S(); c = sf.getCanvas(); im, iw, ih, _ = engraving('storm.jpg', gamma=.82, clahe=2.6, hatch=.38); u = (t - 170) / 10; hh = 1390 + 170 * u; ww = hh * iw / ih; x = CX + 70 * u; c.drawImageRect(im, skia.Rect(x - ww * .5, CY - hh * .46, x + ww * .5, CY + hh * .54), LIN, skia.Paint()); c.drawRect(skia.Rect(0, 0, W, H), P((236, 214, 168), 1, BlendMode=skia.BlendMode.kMultiply)); r = np.random.default_rng(4); wk = prog(t, w(4, 'wind') - .5, .6)
    for i in range(34): y = r.uniform(40, 1040); l = r.uniform(260, 700); v = r.uniform(900, 1900); xx = (r.uniform(0, W + 900) - t * v) % (W + 900) - 500; c.drawLine(xx, y, xx + l, y - l * .10, stroke((252, 247, 234), (.15 + .5 * wk) * r.uniform(.3, 1), r.uniform(1.6, 4.5)))
    k = eo(prog(t, 170.9, .3)); g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 520)], [C((246, 238, 220), .92 * k).toColor(), C((246, 238, 220), 0).toColor()]); c.drawRect(skia.Rect(0, 0, W, 520), skia.Paint(Shader=g)); y0 = w(4, 'years'); o = w(4, 'just') - .1; em(c, "didn't stop there", 150, CX, 230, t, w(4, "didn't"), w_=780, out_=y0 - .25)
    if t > y0 - .2: n = min(44, 41 + int(prog(t, y0 - .1, 4.4) * 3.99)); line(c, f'AD {n}', N(790, 190), 330, 250, INK, eo(prog(t, y0 - .15, .2)))
    for s, t1, xx, sd in (('no ship', w(4, 'ship'), 930, 101), ('no pardon', w(4, 'pardon'), 1490, 102)): drop_note(c, s, xx, 190, -2 if sd == 101 else 2.5, N(760, 96), t, t1 - .14, pad=42, h=154, seed=sd)
    tr, tw = w(4, 'rock'), w(4, 'wind'); f = N(800, 230); k = eo(prog(t, tr - .05, .14))
    if k > 0: p = text_path('rock', f, 470, 930); c.drawPath(p, P((250, 245, 232), k)); c.drawPath(p, stroke(INK, k, 7))
    k = eo(prog(t, tw - .05, .2))
    if k > 0: p = text_path('and wind', F(fell(True), 200), 1270, 930); c.drawPath(p, stroke(INK, k, 16)); c.drawPath(p, P((250, 245, 232), k))
    return out(sf)


def p4c(t):
    sf, c = dark_bg(900, 620); G = goldpic('hands_write.jpg', gamma=1.25, clahe=2.2, vignette=.72); u = t - 179.6; lay(c, G, CX + 60 - 14 * u, 640 + 6 * u, 1640 + 30 * u, 0, eo(prog(t, 179.5, .4))); c.drawRect(skia.Rect(0, 760, W, H), P((6, 4, 2), .55, MaskFilter=blur(60))); em(c, 'another one', 210, CX, 940, t, w(4, 'another'), gold=True, d=.16); dust(c, t, 70, 3, .9); return out(sf)


def p4d(t):
    tp = w(4, 'polybius'); t1 = w(4, 'one', 3); sf, c = sheet_bg(1); u = eio(prog(t, t1 - .35, .5)); f = F(fell(True), 130); envelope(c, lerp(CX, 390, u), lerp(540, 640, u), lerp(1120, 600, u), -2.5, eo(prog(t, 183.2, .3)), 'to Helvia', F(fell(True), lerp(150, 84, u)), False, eio(prog(t, w(4, 'mother') - .05, .25)), 'to Polybius', eo(prog(t, tp - .06, .2)))
    if u > 0:                                                                              # the palace: one emperor, then the men at his ear
        K = sticker('claudius_coin', hatch=.12, border=17); x = 1370; kk = spring(t - t1 + .1, 11, .75); (disc(c, x, 300, 205 * kk), put_cut(c, K, x, 300, 400 * kk)) if kk > .05 else None; f2 = N(760, 80); line(c, 'the emperor', N(700, 58), x, 560, INK, clamp(kk)); ts = w(4, 'secretaries')
        for i, s in enumerate(('treasury', 'Polybius', 'petitions')): k = eio(prog(t, ts - .5 + i * .16, .3)); xx = x + (i - 1) * 372; c.drawLine(x, 585, lerp(x, xx, k), lerp(585, 730, k), stroke(INK, .9, 5)); drop_note(c, s, xx, 790, (i - 1) * 2, N(780 if i == 1 else 560, 70), t, ts - .35 + i * .16, pad=30, h=126, seed=111 + i); (marker(c, xx - 160, xx + 160, 792, 92, eio(prog(t, ts + .3, .25)), 5) if i == 1 else None)
        line(c, "the emperor's secretaries", F(fell(True), 64), x, 975, INK, eo(prog(t, ts + .1, .3)))
    return out(sf)


def p4e(t):
    """A letter of comfort, as far as the fold."""
    sf, c = sheet_bg(4); tc = w(4, 'comfort'); u = eo(prog(t, 189.6, .4)); c.save(); cam(c, 1.02 + .012 * (t - 190)); sheet(c, CX, 600 + 900 * (1 - u), 1180, 1100, -1.6); f = F(fell(), 54)
    for i, s in enumerate(('To Polybius, on Consolation', '', 'grief for a brother,', 'the same road for all,', 'nothing lasts,', 'nothing was promised…')): line(c, s, F(fell(i == 0), 76 if i == 0 else 60), 0, -400 + i * 92, INK, .9 * eo(prog(t, 190.0 + i * .22, .3)))
    c.restore(); k = eo(prog(t, tc - .08, .16))
    if k > 0: c.save(); c.translate(CX, 800); c.rotate(-4); z = 1.5 - .5 * k; c.scale(z, z); c.drawRect(skia.Rect(-470, -112, 470, 112), P((40, 26, 10), .4 * k, MaskFilter=blur(14))); c.drawRect(skia.Rect(-470, -120, 470, 100), P(GOLD2, k)); c.drawRect(skia.Rect(-450, -100, 450, 80), stroke(INK, k, 5)); line(c, 'comfort', N(800, 190), 0, 46, INK, k); c.restore()
    c.restore(); return out(sf)


def p4f(t):
    """Under the comfort, the emperor."""
    sf, c = sheet_bg(3); ts = w(4, 'starts'); te = w(4, 'emperor'); t2 = w(4, 'same'); kk = eo(prog(t, 193.25, ts - 193.25 + .1)); x, y = key(t, [(193.0, CX, 520), (t2 - .4, CX, 520), (t2 + .5, 560, 470)]); z = key(t, [(193., 1.), (t2 - .4, 1.06), (t2 + .5, .78)])[0]
    for i in range(40): a = i * 2 * math.pi / 40 + .10 * t; c.drawLine(x + 420 * z * math.cos(a), y + 420 * z * math.sin(a), x + (620 if i % 2 else 760) * z * kk * math.cos(a), y + (620 if i % 2 else 760) * z * kk * math.sin(a), stroke((206, 146, 28) if i % 2 else INK, .75 if i % 2 else .3, 11 if i % 2 else 4))
    disc(c, x, y + (1 - kk) * 900, 400 * z); put_cut(c, sticker('claudius_coin', hatch=.12, border=17), x, y + (1 - kk) * 900, 760 * z, 0); em(c, 'praise', 200, CX, 1010, t, w(4, 'praising'), w_=790, out_=t2 - .35)
    if t > t2 - .2:
        m = big('cor'); k = eo(prog(t, t2 + .2, .4)); c.save(); c.translate(1420, 560 + 700 * (1 - k)); c.scale(.62, .62); if_ = _K.get('corp') or m.m.path(V.CORSICA); b = if_.getBounds(); c.translate(-b.centerX(), -b.centerY()); rockshape(c, m); c.restore(); pa = along([(820, 360), (1060, 250), (1290, 300), (1400, 470)]); u = eio(prog(t, w(4, 'put') - .1, .7)); dashes(c, pa, u, INK, 8, 27); bx, by = at(pa, u); (put_cut(c, SEN(), bx, by + 20, 250, 0) if u > 0 else None); em(c, 'the same man', 130, 560, 960, t, t2, w_=790); em(c, 'this rock', 100, 1420, 1000, t, w(4, 'rock', 2), w_=640)
    return out(sf)


def p4g(t):
    ta, tb, tc = w(4, 'star'), w(4, 'prays'), w(4, 'praises'); sf, c = dark_bg(CX, 480, .9)
    if t < tb - .30:
        G = goldcut('claudius_coin', hatch=.16, clahe=2.); k = eo(prog(t, 201.2, .4)); lay(c, G, 560, 560, 760, 0, k); q = t - ta; a = eo(prog(t, ta - .05, .2)); (light(c, 1330, 420, 800, .5 * math.exp(-max(0, q) * 3)), dstar(c, 1330, 400, 230 * a, a, .04 * math.sin(t * 2))) if a > 0 else None; em(c, 'a star', 210, 1330, 860, t, ta, gold=True)
    elif t < tc - .30:
        G = goldpic('hands_pray.jpg', gamma=1.15, clahe=2., vignette=1.27, crop=(.0, .0, 1., 1.)); lay(c, G, 560, 560, 1080 + 20 * (t - tb), 0, 1); em(c, 'a prayer', 170, 1430, 480, t, tb, rgb=LIGHT, w_=780); em(c, 'for his long life', 100, 1430, 640, t, w(4, 'long'), rgb=LIGHT, w_='fell', it=True)
    else:
        G = goldcut('claudius_coin', hatch=.16, clahe=2.); lay(c, G, CX, 560, 1500, 2 * (t - tc), .16); f_ = w(4, 'mercy'); st = [tc - .1, tc, tc + .1, tc + .2, tc + .32, f_, f_ + .25, f_ + .5, f_ + .75, w(4, 'exiles') - .1, w(4, 'exiles') + .1, w(4, 'exiles') + .3, w(4, 'exiles') + .45]; quote(c, ('“O how blessed is your', 'clemency, Caesar, which', 'makes exiles live', 'more peacefully…”'), CX, 330, 128, t, st, LIGHT, ('clemency', 'exiles'), dark=True); cite(c, 'SENECA, TO POLYBIUS 13 · TR. AUBREY STEWART', t, tc + .4, CX, 960, True, 28)
    dust(c, t, 60, 3, .8); return out(sf)


def p4h(t):
    sf, c = dark_bg(CX, 480, .6); tb = w(4, 'begging'); G = goldcut('head', hatch=.34, foot=.10); u = t - 209.4; k = eo(prog(t, 209.3, .5)) * (1 - .62 * eio(prog(t, tb - .2, .6))); lay(c, G, CX, 560 + 6 * u, 1180 * (1 + .02 * u), 0, k); c.drawRect(skia.Rect(420, 860, 1500, 1080), P((4, 2, 1), .7 * (1 - prog(t, tb - .4, .3)), MaskFilter=blur(70))); em(c, 'Read it slowly.', 120, CX, 1000, t, w(4, 'read'), rgb=LIGHT, w_='fell', it=True, out_=tb - .35); a = eo(prog(t, tb - .06, .5))
    if a > 0: c.drawRect(skia.Rect(420, 430, 1500, 700), P((4, 2, 1), .55 * a, MaskFilter=blur(90))); line(c, "He's begging.", F(fell(True), 190), CX, 620, LIGHT, a)
    return out(sf)


# =============================================================== 5 · what the second thing really is
def p5a(t):
    sf, c = dark_bg(CX, 640, .9); fy = 850; floor_dark(c, fy); th = w(5, 'himself'); tp = w(5, 'put'); u = clamp((t - tp - .30) / .34) ** 2; y = lerp(640, fy, u); q = t - tp - .64; life = 1 - .94 * eio(prog(t, tp + .5, 1.2)); weight(c, CX, y, 1.35, 0 if u < 1 else -4, life, True); impact(c, CX, fy, q, 1.2, True)
    if t < tp: light(c, CX, 520, 800, .20)
    em(c, 'nobody took it', 130, CX, 170, t, w(5, 'nobody') + .1, rgb=LIGHT, w_=640, out_=w(5, 'emperor') - .3); em(c, 'no emperor', 150, CX, 180, t, w(5, 'emperor'), rgb=LIGHT, w_=700, out_=tp - .2); em(c, 'he put it down', 110, CX, 170, t, tp, rgb=LIGHT, w_=560); em(c, 'himself', 250, CX, 410, t, th, rgb=LIGHT, w_=800, d=.12); dust(c, t, 70, 3, .7); return out(sf)


def p5b(t):
    """The sea, the horizon, and no ship on it."""
    sf, c = sheet_bg(2); hy = 560; c.drawLine(0, hy, W, hy, stroke(INK, 1, 5)); r = np.random.default_rng(5)
    for i in range(90): d = (i / 90) ** 1.6; y = hy + 14 + d * 500; x = (r.uniform(-200, W) + t * (10 + 50 * d)) % (W + 300) - 200; l = 40 + 220 * d; p = skia.Path(); p.moveTo(x, y); p.quadTo(x + l * .25, y - 10 - 12 * d, x + l * .5, y); p.quadTo(x + l * .75, y + 10 + 12 * d, x + l, y); c.drawPath(p, stroke(INK, .25 + .5 * d, 2 + 3 * d))
    k = eio(prog(t, w(5, 'ship') - .2, 1.)); p = skia.Path(); q = along([(150, 780), (620, 700), (1120, 600), (1500, hy - 4)]); dashes(c, q, k, INK, 8, 30, .9)
    kk = eo(prog(t, w(5, 'still') - .1, .3)); (c.drawCircle(1500, hy - 60, 96 * kk, stroke(NEON, kk, 12)), c.drawCircle(1500, hy - 60, 96 * kk, stroke(INK, kk * .8, 3))) if kk > 0 else None
    if t > w(5, "didn't") - .05: pass
    put_cut(c, SEN(), 230, 730, 460, .5 * math.sin(t)); em(c, 'no ship', 220, 900, 350, t, w(5, "didn't") - .1, w_=790); return out(sf)


def p5c(t):
    """Two thousand years later, the same letter."""
    sf, c = dark_bg(1250, 520, .9); tt, ta, ty, tn = w(5, 'text'), w(5, 'apology'), w(5, 'yes'), w(5, 'no', 2); k = eo(prog(t, 223.2, .5)); u = t - 223.2; phone(c, 1400, 560 + 500 * (1 - k), 980, 4 - .25 * u); f = F(nr(560, 14), 44); fs = F(nr(650, 12), 30); c.drawString('2:07', 34, 46, fs, P(INK)); c.drawString('AM', 100, 46, F(nr(500, 12), 22), P(INK)); c.drawLine(0, 72, 400, 72, stroke(INK, .25, 2)); sc = 0
    bubble(c, 'you up?', f, 376, 120, spring(t - tt - .55, 14, .62)); bubble(c, 'I’m sorry.', f, 376, 232, spring(t - ta - .1, 14, .62)); bubble(c, 'it was my fault', f, 376, 344, spring(t - w(5, 'owe') + .25, 14, .62)); bubble(c, 'yes', F(nr(800), 92), 376, 480, spring(t - ty, 13, .6), gold=True)
    if t > ta - .9 and t < ta + .1 or t > ty - .7 and t < ty: [c.drawCircle(40 + i * 26, 770, 8 + 3 * math.sin(t * 10 - i), P(INK, .7)) for i in range(3)]
    s_ = eio(prog(t, tn - .02, .18))
    if s_ > 0: c.drawLine(196, 590, lerp(196, 372, s_), lerp(590, 510, s_), stroke(INK, 1, 14))
    c.restore(); em(c, 'you know', 110, 130, 360, t, w(5, 'know'), rgb=LIGHT, w_=560, anchor='l', out_=tt - .25); em(c, 'that letter', 170, 124, 530, t, w(5, 'letter') - .1, rgb=LIGHT, w_=780, anchor='l', out_=tt - .25); em(c, "you've written one", 96, 130, 700, t, w(5, 'written'), gold=True, w_=640, anchor='l', out_=tt - .25)
    em(c, '2 a.m.', 260, 120, 520, t, w(5, 'two'), rgb=LIGHT, w_=790, anchor='l', out_=ta - .25); em(c, 'the apology', 130, 124, 440, t, ta, rgb=LIGHT, w_=780, anchor='l', out_=ty - .25); em(c, "you didn't owe", 104, 126, 590, t, w(5, 'owe') - .3, rgb=LIGHT, w_='fell', it=True, anchor='l', out_=ty - .25); em(c, 'the yes', 130, 124, 400, t, ty, rgb=LIGHT, w_=640, anchor='l')
    if t > tn - .05: em(c, 'NO', 340, 116, 760, t, tn, gold=True, w_=800, anchor='l', d=.1)
    dust(c, t, 60, 3, .8); return out(sf)


def p5d(t):
    sf, c = sheet_bg(5); tm, to = w(5, 'medal'), w(5, 'once'); tn = w(5, 'not'); sw = 10 * math.exp(-max(0, t - tm) * 1.2) * math.sin((t - tm) * 4); k = spring(t - tm + .35, 9, .72); em(c, 'the second thing', 110, 150, 300, t, w(5, 'second'), w_=780, anchor='l')
    pa = eo(prog(t, 232.6, .4)) * (1 - ei(prog(t, tm - .5, .3))); (disc(c, 1380, 560, 330 * pa), pstar(c, 1380, 560, 210 * pa * (1 + .03 * math.sin(t * 4)), pa, .05 * math.sin(t * 2), 1, False)) if pa > .12 else None
    if k > 0:
        c.save(); c.translate(1380, -60 - 900 * (1 - k)); c.rotate(sw)
        for g in (-1, 1): p = skia.Path(); p.moveTo(g * 130, 0); p.lineTo(g * 210, 0); p.lineTo(g * 30 + 20 * g, 420); p.lineTo(g * -18, 420); p.close(); c.drawPath(p, P(INK if g < 0 else (60, 46, 30))); c.drawPath(p, stroke((250, 245, 232), .8, 3)); [c.drawLine(g * (140 + 14 * j), 4, g * (4 + 12 * j), 416, stroke((226, 178, 52), .5, 3)) for j in (1, 3)]
        coin(c, 'coin_a', 0, 610, 420); laurel(c, 0, 610, 236); c.restore()
    if t > tn - .05: a = eo(prog(t, tn - .05, .15)); f = N(780, 170); s = 'a medal'; left(c, s, f, 150, 560, INK, eo(prog(t, tm - .06, .2))); strike(c, 130, 150 + f.measureText(s) + 20, 510, eio(prog(t, tm + .30, .2)), 24, INK, 5); strike(c, 130, 150 + f.measureText(s) + 20, 510, eio(prog(t, tm + .32, .2)), 10, NEON, 5)
    em(c, 'you win once', 96, 154, 730, t, w(5, 'win'), w_='fell', it=True, anchor='l'); return out(sf)


LIFT = lambda t: max((math.sin(math.pi * clamp((t - t1 + .25) / .95)) ** .8) * a for t1, a in ((w(5, 'every'), .7), (w(5, 'single'), .85), (w(5, 'day'), 1.)))
def p5e(t):
    sf, c = sheet_bg(1); fy = 900; floor_ink(c, fy); y = fy - 360 * LIFT(t); k = spring(t - 238.25, 9, .8); weight(c, 1330, y - 900 * (1 - k), 1.5, 2 * math.sin(t * 3) * LIFT(t), 1); yl = max(-20, y - 395 - 900 * (1 - k)); (c.drawLine(1330, -20, 1330, yl, stroke(INK, .9, 8)), c.drawLine(1330, -20, 1330, yl, stroke(GOLD2, .9, 3)))
    if t > w(5, 'weight') - .1: pass
    for t1 in (w(5, 'every') + .70, w(5, 'single') + .70, w(5, 'day') + .70): impact(c, 1330, fy, t - t1, .7) if t1 < t < t1 + .7 else None
    em(c, 'a weight', 170, 150, 300, t, w(5, 'weight'), w_=790, anchor='l')
    for s, t1, yy in (('every', w(5, 'every'), 500), ('single', w(5, 'single'), 660), ('day', w(5, 'day'), 860)): (marker(c, 130, 160 + N(790, 230).measureText('day') + 16, yy - 62, 150, eio(prog(t, t1, .25)), 11) if s == 'day' else None); em(c, s, 130 if s != 'day' else 230, 154, yy, t, t1, w_=640 if s != 'day' else 800, anchor='l')
    for i, t1 in enumerate((w(5, 'every'), w(5, 'single'), w(5, 'day'))): k = eio(prog(t, t1, .12)); (c.drawLine(800 + i * 50, 560, 800 + i * 50 - 6, lerp(560, 410, k), stroke(INK, 1, 14)) if k > 0 else None)
    return out(sf)


def p5f(t):
    sf, c = dark_bg(CX, 640, .9); fy = 880; tf, tn, ty = w(5, 'floor'), w(5, 'name'), w(5, 'yesterday'); z = key(t, [(242.7, 1.0), (tf - .3, 1.02), (tn - .2, 1.32)])[0]; c.save(); cam(c, z, CX, lerp(CY, 700, (z - 1) / .32)); floor_dark(c, fy); lf = .06 + .6 * eio(prog(t, w(5, 'still', 2) - .2, 1.2)) + .34 * eio(prog(t, tn - .2, .6)); impact(c, CX, fy, 9, 1.2, True); weight(c, CX, fy, 1.35, -5, lf, True)
    k = spring(t - tn + .6, 9, .7)
    if k > 0:                                                                             # the tag hangs from the ring, and the name is the viewer's
        tagcard(c, CX + 330, 570 + 60 * (1 - k), 420, 270, 8 + 5 * math.exp(-max(0, t - tn) * 1.5) * math.sin(t * 5), clamp(k), (CX + 40, fy - 350)); kk = eio(prog(t, tn - .15, .55)); f = F(fell(True), 84); c.save(); c.clipRect(skia.Rect(-200, -60, -200 + 400 * kk, 120)); line(c, 'your name', f, 0, 50, INK, 1); c.restore(); c.drawLine(-120, 74, -120 + 240 * kk, 74, stroke(INK, .6, 3)); c.restore()
    c.restore(); em(c, 'dropped it yesterday?', 130, CX, 230, t, w(5, 'dropped'), rgb=LIGHT, w_='fell', it=True, out_=w(5, 'still', 2) - .2); em(c, "it's still there", 170, CX, 240, t, w(5, 'still', 2), rgb=LIGHT, w_=780, out_=tn - .35); dust(c, t, 70, 3, .8); return out(sf)


# =============================================================== 6 · the return
def p6a(t):
    m = big('west'); sf = S(); c = sf.getCanvas(); Ro, Co = m.m.xy(12.25, 41.75), m.m.xy(9.62, 42.1); cx, cy = (Ro[0] + Co[0]) / 2 - 70, Ro[1] - 10; u = t - 249.6; m.view(c, cx, cy, 1.5 + .02 * u, 1); m.enter(c); c.drawPath(m.m.path(V.CORSICA), P(NEON, .7, BlendMode=skia.BlendMode.kMultiply)); q = along([Ro, (Ro[0] - 120, Ro[1] + 80), (Co[0] + 220, Co[1] + 100), Co]); k = eio(prog(t, w(6, 'ship') - .6, 2.4)); route(c, q, k, .8, 5); x, y = at(q, k); boat(c, x, y - 8, .9, t, True); c.drawCircle(*m.m.xy(12.48, 41.9), 13, P(INK)); c.drawCircle(*m.m.xy(12.48, 41.9), 6, P(CREAM)); c.restore(); x, y = m.scr(9.1, 42.1); put_cut(c, SEN(), x - 170, y + 30, 430, 0); tn = w(6, 'nine'); n = round(lerp(41, 49, eio(prog(t, w(6, 'year') - .1, tn - w(6, 'year') + .25)))); f = N(790, 220); left(c, f'AD {n}', f, 760, 960, INK, eo(prog(t, 249.7, .2))); marker(c, 740, 770 + f.measureText('AD 49') + 20, 900, 130, eio(prog(t, tn, .25)), 5); em(c, 'the ship', 150, 1240, 170, t, w(6, 'ship') - .05, w_=780); return out(sf)


def p6b(t):
    te, tb, tn, t11 = w(6, 'empress'), w(6, 'boy'), w(6, 'nero'), w(6, 'eleven')
    if t < tn - .42:
        sf, c = sheet_bg(3); k = spring(t - te + .6, 9, .78); u = eio(prog(t, tb - .45, .6)); x = lerp(1250, 480, u); (disc(c, x, 520 + 900 * (1 - k), 330), put_cut(c, sticker('agrippina'), x, 540 + 900 * (1 - k), 800, .5 * math.sin(t))) if k > 0 else None; em(c, 'a new', 110, 150, 400, t, w(6, 'new'), w_=560, anchor='l', out_=tb - .4); em(c, 'empress', 176, 120, 570, t, te, w_=790, anchor='l', out_=tb - .4); em(c, 'wants a teacher', 92, 150, 740, t, w(6, 'teacher') - .2, w_='fell', it=True, anchor='l', out_=tb - .4); cite(c, 'AGRIPPINA THE YOUNGER · GETTY MUSEUM', t, te + .4, x, 1030, size=24)
        if u > .3: em(c, 'her son', 110, 1330, 250, t, tb, w_=560); kk = eo(prog(t, t11 - .1, .2)); z = 1.4 - .4 * kk; (c.save(), c.translate(1330, 590), c.scale(z, z), line(c, '11', N(800, 480), 0, 160, INK, kk), c.restore()) if kk > 0 else None; em(c, 'years old', 130, 1330, 920, t, w(6, 'years'), w_=640)
        return out(sf)
    sf, c = dark_bg(CX, 470); q = t - tn; G = goldcut('nero_coin', hatch=.12, clahe=2.); k = eo(prog(t, tn - .35, .4)); sp = math.cos(math.pi * 2 * (1 - eo(prog(t, tn - .4, .75)))); light(c, CX, 470, 1000, .22 * k + .5 * math.exp(-max(0, q) * 4)); lay(c, G, CX, 460, 820 * (1 + .03 * max(0, q)), 0, k, max(.04, abs(sp))); kk = eo(prog(t, tn - .04, .12))
    if kk > 0: z = 1.4 - .4 * kk; c.save(); c.translate(CX, 930); c.scale(z, z); c.drawRect(skia.Rect(-560, -200, 560, 100), P((6, 4, 2), .7 * kk, MaskFilter=blur(60))); neon(c, text_path('NERO', N(800, 330), 0, 60), kk, math.exp(-max(0, q) * 4) * .8, .9 + .7 * math.exp(-max(0, q) * 5)); c.restore()
    dust(c, t, 60, 3, .9); return out(sf)


def p6c(t):
    """The opening, played backwards: everything they took flies back."""
    sf, c = sheet_bg(1); t1, t2, t3, tm, th = w(6, 'title'), w(6, 'power'), w(6, 'money'), w(6, 'million'), w(6, 'three'); m = big('lat'); c.saveLayer(None, skia.Paint(Alphaf=.16, BlendMode=skia.BlendMode.kMultiply)); m.view(c, 1200 - t * 4 % 400 + 200, 700, 1.5); c.restore(); up = .33 * eio(prog(t, t1, .4)) + .33 * eio(prog(t, t2, .4)) + .34 * eio(prog(t, t3, .6)); x, y, r = 1456, 560, 430; c.drawCircle(x + 8, y + 14, r, P((40, 26, 10), .30, MaskFilter=blur(22))); c.drawCircle(x, y, r, P((214, 200, 170))); c.save(); c.clipRect(skia.Rect(x - r, y + r - 2 * r * up, x + r, y + r)); c.drawCircle(x, y, r, P((226, 178, 52))); c.restore(); c.drawCircle(x, y, r, stroke(INK, .5, 3)); c.drawCircle(x, y, r - 24, stroke(INK, .3, 2.5)); ly = y + r - 2 * r * up
    if 0 < up < 1: hw = math.sqrt(max(0, r * r - (ly - y) ** 2)); c.drawLine(x - hw, ly, x + hw, ly, stroke((255, 226, 130), .95, 6))
    put_cut(c, SEN(), x + 4, y + 40, 970, .8 * math.sin(t * 1.1)); r_ = np.random.default_rng(6); o = eio(prog(t, th - .35, .35))
    em(c, 'everything', 156, 128, 300, t, w(6, 'everything'), w_=790, anchor='l', out_=t1 - .2); em(c, 'back', 190, 128, 500, t, w(6, 'back'), w_=560, anchor='l', out_=t1 - .2)
    for s, ta, yy in (('title', t1, 330), ('power', t2, 560), ('money', t3, 790)):
        k = eo(prog(t, ta - .22, .3))
        if k > 0 and o < 1: c.save(); c.translate(-1100 * o, 1500 * (1 - k)); c.rotate(10 * (1 - k)); left(c, s, N(780, 200), 128, yy, INK, 1); marker(c, 110, 128 + N(780, 200).measureText(s) + 20, yy - 58, 120, eio(prog(t, ta + .12, .25)), 7 + int(yy)); c.restore()
    for i in range(26):                                                                    # coins rain in and stay
        x0, d, ph, ro = r_.uniform(60, 1000), r_.uniform(110, 170), r_.uniform(-.5, .5), r_.uniform(-20, 20); row = i // 7; y0 = 1020 - row * 86 + r_.uniform(-20, 20); ta = t3 - .1 + i * .085; k = clamp((t - ta) / .32)
        if k > 0: coin(c, 'coin_a' if i % 3 else 'coin_b', x0, lerp(-200, y0, k * k), d, ro, math.cos(ph + 8 * (1 - k)))
    if o > 0:
        n = int(300e6 * eo(prog(t, th - .2, tm - th + .35))); f = N(800, 132); s = f'{n:,}'; c.save(); c.translate(0, -60 * (1 - o)); left(c, s, f, 110, 360, INK, o); marker(c, 90, 130 + f.measureText('300,000,000'), 305, 120, eio(prog(t, tm + .1, .3)), 8); left(c, 'sesterces', F(fell(True), 96), 116, 480, INK, o); left(c, 'his enemies say', N(560, 60), 118, 580, INK, eo(prog(t, w(6, 'enemies') - .1, .25))); c.restore()
    return out(sf)


def box(c, x, y, s, k_, t): c.drawRect(skia.Rect(x, y - s, x + s, y), P((250, 245, 232))); c.drawRect(skia.Rect(x, y - s, x + s, y), stroke(INK, 1, 9)); p = skia.Path(); p.moveTo(x + s * .18, y - s * .5); p.lineTo(x + s * .42, y - s * .22); p.lineTo(x + s * 1.02, y - s * 1.05); m = skia.PathMeasure(p, False); d = skia.Path(); m.getSegment(0, m.getLength() * k_, d, True); (c.drawPath(d, stroke(INK, 1, 24)), c.drawPath(d, stroke(NEON, 1, 12))) if k_ > 0 else None


def p6d(t):
    sf, c = sheet_bg(2); tr, tl, td = w(6, 'real'), w(6, 'lose'), w(6, 'done'); em(c, 'the real test', 150, CX, 230, t, w(6, 'now') - .1, w_='fell', it=True); k = eo(prog(t, tr - .2, .3)); sheet(c, CX, 590 + 900 * (1 - k), 1300, 560, -.8, 1); box(c, -540, -40, 130, eio(prog(t, td - .05, .28)), t); left(c, 'lose it all', N(780, 150), -340, -46, INK, eo(prog(t, tl - .1, .2))); k2 = eo(prog(t, w(6, 'that') + .35, .3)); (box(c, -540, 200, 130, 0, t), left(c, 'hold it all', N(780, 150), -340, 194, INK, k2)) if k2 > 0 else None; c.restore(); return out(sf)


def p6e(t):
    th, tb = w(6, 'hold'), w(6, 'belong'); sf, c = dark_bg(CX, 420); r = np.random.default_rng(3); n = int(26 * prog(t, 276.5, 1.8)); an = .30 * eio(prog(t, 276.6, 1.6)) - .30 * eio(prog(t, tb - .2, 1.1)); an += .02 * math.sin(t * 2.6); spots = [(r.uniform(-.75, .75), j) for j in range(26)]
    def gold_pile(c_, x, y, pw):
        for i, (u, j) in enumerate(spots[:n]): row = i // 7; coin(c_, 'coin_a' if i % 3 else 'coin_b', x + u * pw * (1 - .18 * row), y + 18 - row * 34, 96, 30 * u, .96)
    def star_pan(c_, x, y, pw): dstar(c_, x, y - 90, 82 * (1 + .5 * eio(prog(t, tb - .1, .6))), 1, 0, 1)
    k = eo(prog(t, 276.4, .5)); balance(c, CX, 390 - 40 * (1 - k), 560, an, True, star_pan, gold_pile, k); em(c, 'hold it all', 140, CX, 160, t, th, rgb=LIGHT, w_=780, out_=tb - .35); em(c, 'belong to none of it', 130, CX, 160, t, tb, gold=True, w_=700); dust(c, t, 60, 3, .9); return out(sf)


def p6f(t):
    """AD 62. Seneca pushes it all back across the table."""
    sf, c = sheet_bg(4); t13, tn, ta, te, tg = w(6, 'thirteen'), w(6, 'nero', 2), w(6, 'all', 3), w(6, 'estates'), w(6, 'gold'); n = round(lerp(49, 62, eio(prog(t, t13 - .1, .9)))); left(c, f'AD {n}', N(790, 130), 100, 160, INK, eo(prog(t, 280.9, .2))); k = spring(t - tn + .4, 9, .78); (disc(c, 1560, 440 + 900 * (1 - k), 270), put_cut(c, sticker('nero_coin', hatch=.10, border=17), 1560, 440 + 900 * (1 - k), 500, 0)) if k > 0 else None; u = eio(prog(t, w(6, 'walks') - .1, 1.)); put_cut(c, SEN(), lerp(-300, 360, u), 560, 720, 1.5 * math.sin(t * 5) * (1 - u)); push = eio(prog(t, ta - .25, 1.5)); floor_ink(c, 930, 80, 1840); k = eo(prog(t, te - 1.35, .3))
    if k > 0: x = lerp(740, 1130, push); print_on(c, 'villa.jpg', x, 690, 560, -3 + 3 * push, k, gamma=.85, clahe=1.6, size=1.4); r = np.random.default_rng(6); [coin(c, 'coin_a' if i % 3 else 'coin_b', x - 250 + r.uniform(0, 520), 880 - (i // 6) * 50 + r.uniform(-10, 10), 118, r.uniform(-20, 20), .96) for i in range(16)]
    c.save(); em(c, 'all of it', 170, 1010, 250, t, ta, w_=800, out_=te - .2); em(c, 'the estates', 120, 1010, 250, t, te, w_=760, out_=tg - .15); em(c, 'the gold', 150, 1010, 250, t, tg, w_=790); c.restore(); cite(c, 'TACITUS, ANNALS 14.54', t, te, 360, 1010, size=26); return out(sf)


def p6g(t):
    """What he asks for: time."""
    sf, c = sheet_bg(5); tt, tm = w(6, 'time'), w(6, 'mind'); x, y, r = 1340, 560, 390; c.drawCircle(x + 10, y + 18, r, P((40, 26, 10), .35, MaskFilter=blur(22))); c.drawCircle(x, y, r, P((246, 238, 220))); c.drawCircle(x, y, r, stroke(INK, 1, 8)); c.drawCircle(x, y, r * .80, stroke(INK, .7, 3)); f = F(nr(700, 12), 44)
    for i, s in enumerate(('VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'I', 'II', 'III', 'IV', 'V', 'VI')): z = math.pi + i * math.pi / 12; c.drawLine(x + r * .80 * math.cos(z), y + r * .80 * math.sin(z) + 60, x + r * .16 * math.cos(z), y + r * .16 * math.sin(z) + 60, stroke(INK, .35, 2.4)); line(c, s, f, x + r * .89 * math.cos(z), y + r * .89 * math.sin(z) + 74, INK, 1) if abs(y + r * .89 * math.sin(z) + 74 - y) < r * .97 else None
    z = math.pi + math.pi * (.12 + .76 * eio(prog(t, 288.4, 3.6))); L = r * .74; p = skia.Path(); p.moveTo(x - 16, y + 60); p.lineTo(x + L * math.cos(z), y + 60 + L * math.sin(z)); p.lineTo(x + 16, y + 60); p.close(); c.drawPath(p, P(INK, .55)); p = skia.Path(); p.moveTo(x - 30, y + 66); p.lineTo(x, y - 150); p.lineTo(x + 30, y + 66); p.close(); c.drawPath(p, P(GOLD2)); c.drawPath(p, stroke(INK, 1, 6)); pstar(c, x, y + 240, 46, 1, 0, 1, False); em(c, 'his', 120, 160, 330, t, w(6, 'his', 3), w_=560, anchor='l'); em(c, 'time', 290, 150, 570, t, tt, w_=800, anchor='l'); em(c, '& his mind', 150, 156, 780, t, tm - .1, w_='fell', it=True, anchor='l'); return out(sf)


def p6h(t):
    sf, c = dark_bg(700, 480); t1, t2, t3, tn = w(6, 'nero', 3), w(6, 'nero', 4), w(6, 'nero', 5), w(6, 'no'); G = goldcut('nero_coin', hatch=.12, clahe=2.); q = t - tn; z = key(t, [(292.2, 900), (t3 - .1, 960), (t3 + .7, 1200), (tn, 1320)])[0]; x = key(t, [(292.2, 520), (t3 - .1, 540), (t3 + .7, CX), (tn, CX)])[0]; dk = 1 - .66 * eio(prog(t, tn - .05, .15)); lay(c, G, x, 540, z, 0, eo(prog(t, 292.1, .4)) * dk); em(c, 'embraces him', 124, 1450, 480, t, w(6, 'embraces'), rgb=LIGHT, w_=640, out_=t3 - .1); em(c, 'kisses him', 150, 1450, 660, t, w(6, 'kisses'), rgb=LIGHT, w_='fell', it=True, out_=t3 - .1); k = eo(prog(t, tn - .04, .1))
    if k > 0: zz = 1.5 - .5 * k; c.save(); c.translate(CX, 540); c.scale(zz, zz); neon(c, text_path('NO', N(800, 640), 0, 220), k, math.exp(-max(0, q) * 4) * .8, .9 + .8 * math.exp(-max(0, q) * 5)); c.restore()
    dust(c, t, 60, 3, .9); return out(sf)


# =============================================================== 7 · the last day
def p7a(t):
    """The house from above, and the ring that closes."""
    sf, c = sheet_bg(1); ts, th, to = w(7, 'soldiers'), w(7, 'house'), w(7, 'order'); cam(c, 1 + .012 * (t - 299)); hx, hy = 1290, 540; k = eo(prog(t, 299.2, .4)); c.save(); c.translate(hx, hy); c.drawRect(skia.Rect(-250, -190, 262, 214), P((40, 26, 10), .4 * k, MaskFilter=blur(16))); c.drawRect(skia.Rect(-256, -196, 256, 196), P((250, 245, 232), k)); ws = [(-256, -196, 256, -196), (256, -196, 256, 196), (256, 196, 40, 196), (-40, 196, -256, 196), (-256, 196, -256, -196), (-90, -196, -90, -60), (-90, 10, -90, 196), (110, -196, 110, 196), (-256, 60, -90, 60), (110, 40, 256, 40), (-90, -60, 110, -60)]
    [c.drawLine(*map(float, q), stroke(INK, k, 11)) for q in ws]; c.drawRect(skia.Rect(-40, -20, 60, 110), stroke(INK, .7 * k, 4)); pstar(c, 10, 45, 34, k, 0, 1, False); c.restore(); n = 26; close = eio(prog(t, ts - .3, 1.8))
    for i in range(n):
        a = i * 2 * math.pi / n; R_ = lerp(1500, 390, close); x, y = hx + R_ * 1.12 * math.cos(a), hy + R_ * .94 * math.sin(a); c.save(); c.translate(x, y); c.rotate(math.degrees(a) + 90); p = skia.Path(); p.moveTo(-17, -24); p.lineTo(17, -24); p.lineTo(17, 8); p.quadTo(14, 26, 0, 34); p.quadTo(-14, 26, -17, 8); p.close(); c.drawPath(p, P(GOLD2)); c.drawPath(p, stroke(INK, 1, 5)); c.drawLine(26, -44, 26, 74, stroke(INK, 1, 5)); c.drawPath(skia.Path().moveTo(18, 74).lineTo(26, 98).lineTo(34, 74).close(), P(INK)); c.restore()
    em(c, 'AD 65', 190, 120, 260, t, w(7, 'sixty'), w_=790, anchor='l'); marker(c, 100, 120 + N(790, 190).measureText('AD 65') + 18, 206, 120, eio(prog(t, w(7, 'five'), .25)), 5); k = spring(t - to + .55, 10, .72); em(c, 'soldiers', 170, 122, 560, t, ts, w_=640, anchor='l', out_=to - .6); em(c, 'around the house', 90, 130, 690, t, th - .5, w_='fell', it=True, anchor='l', out_=to - .6)
    if k > 0: c.save(); c.translate(440, 680 - 800 * (1 - k)); c.rotate(-5); sheet(c, 0, 0, 520, 440); line(c, 'the final', F(fell(True), 76), 0, -90, INK); line(c, 'order', N(800, 150), 0, 50, INK); seal(c, 0, 170, 62, 1); c.restore(); c.restore()
    return out(sf)


def p7b(t):
    sf, c = sheet_bg(6); tw, tl, tr = w(7, 'will'), w(7, 'leave'), w(7, 'refuses'); q = t - tr; k = eo(prog(t, 305.9, .4)); c.save(); c.translate(1350, 550 + 600 * (1 - k)); c.scale(.86, .86); sh = 7 * math.exp(-max(0, q) * 9) * math.sin(q * 90) if q > 0 else 0; c.translate(sh, 0); c.rotate(2.4)
    for g in (-1, 1):                                                                     # a wax tablet, two leaves on a cord
        f_ = 1 if g > 0 else lerp(1, -1, eio(prog(t, tr - .10, .22))); c.save(); c.translate(0, 0); c.scale(f_, 1); x0 = 8 if g > 0 else -548; r = skia.Rect(x0, -350, x0 + 540, 350); c.drawRect(skia.Rect(x0 + 8, -330, x0 + 556, 380), P((40, 26, 10), .35, MaskFilter=blur(16))); c.drawRRect(skia.RRect.MakeRectXY(r, 16, 16), P((118, 84, 44))); c.drawRRect(skia.RRect.MakeRectXY(r, 16, 16), stroke(INK, 1, 7)); [c.drawLine(x0 + 10, -340 + i * 34, x0 + 530, -334 + i * 34, stroke(INK, .18, 3)) for i in range(21)]; (c.drawRect(skia.Rect(x0 + 48, -302, x0 + 492, 302), P((42, 32, 22))), c.drawRect(skia.Rect(x0 + 48, -302, x0 + 492, 302), stroke(INK, 1, 5))) if f_ > 0 else None
        if f_ > 0 and q < 0:
            fw = F(fell(True), 92); s = 'my will' if g < 0 else 'to my friends'; kk = eio(prog(t, (tw if g < 0 else tl) - .1, .7)); fw = F(fell(True), 110 if g < 0 else 74); c.save(); c.clipRect(skia.Rect(x0 + 48, -300, x0 + 48 + 444 * kk, 300)); line(c, s, fw, x0 + 270, -140, (246, 222, 150), 1); [c.drawLine(x0 + 100, -60 + i * 62, x0 + 430, -60 + i * 62, stroke((246, 222, 150), .28, 3)) for i in range(5)]; c.restore()
        c.restore()
    c.restore(); em(c, 'one thing', 146, 120, 340, t, w(7, 'one'), w_=780, anchor='l', out_=tr - .2); em(c, 'his will', 130, 134, 520, t, tw, w_='fell', it=True, anchor='l', out_=tr - .2)
    if q > -.05: a = eo(prog(t, tr - .05, .1)); z = 1.5 - .5 * a; c.save(); c.translate(450, 560); c.rotate(-7); c.scale(z, z); r = skia.Rect(-372, -112, 372, 100); c.drawRect(r, P((250, 245, 232), .9 * a)); c.drawRect(r, stroke(INK, a, 13)); line(c, 'refused', N(800, 180), 0, 48, INK, a); c.restore()
    return out(sf)


def p7d(t):
    """No gold, no house. Then the paper itself goes."""
    sf, c = sheet_bg(2); tg, th = w(7, 'gold'), w(7, 'house', 2); u1, u2 = ei(prog(t, tg + .12, .5)), ei(prog(t, th + .12, .5)); put_cut(c, SEN(), CX, 490, 820, .6 * math.sin(t)); r = np.random.default_rng(6)
    for i in range(18): x, y = 130 + r.uniform(0, 460), 900 - (i // 5) * 70 + r.uniform(-16, 16); coin(c, 'coin_a' if i % 3 else 'coin_b', x - 1200 * u1, y - 200 * u1, 140, r.uniform(-20, 20) + 300 * u1, .96) if u1 < 1 else None
    if u2 < 1: print_on(c, 'villa.jpg', 1530 + 1300 * u2, 640, 620, 3 + 20 * u2, 1, gamma=.85, clahe=1.6, size=1.4)
    for s, t1, x in (('no gold', tg, 350), ('no house', th, 1540)): em(c, s, 130, x, 300, t, t1 - .12, w_=790)
    em(c, 'not even paper', 130, CX, 1020, t, w(7, 'even'), w_='fell', it=True); return out(sf)


def p7e(t):
    """The harbor again: the first scene of the film, drawn in light."""
    sf, c = dark_bg(CX, 620, 1.); fy = 760; th = w(7, 'harbor'); k = eio(prog(t, 320.2, .9)); u = t - 320.2; gl = lambda p, wd, a=1.: (c.drawPath(p, P((255, 180, 60), .45 * a, Style=skia.Paint.kStroke_Style, StrokeWidth=wd * 4, MaskFilter=blur(wd * 2.4), BlendMode=skia.BlendMode.kPlus)), c.drawPath(p, stroke((250, 214, 130), a, wd)))
    p = skia.Path(); p.moveTo(0, fy); p.lineTo(1120 * k, fy); gl(p, 5); [gl(skia.Path().moveTo(x, fy).lineTo(x, fy + 150), 4, .6) for x in range(160, 1110, 150) if x < 1120 * k]; r = np.random.default_rng(5)
    for i in range(44): d = (i / 44) ** 1.4; y = fy + 40 + d * 270; x = (r.uniform(-200, W) + t * (12 + 46 * d)) % (W + 300) - 200; c.drawLine(x, y, x + 50 + 190 * d, y, stroke((226, 178, 70), (.12 + .3 * d) * k, 2 + 2.6 * d))
    c.save(); c.translate(1500 + 8 * u, fy + 20); c.scale(2.6, 2.6); c.saveLayer(None, skia.Paint(Alphaf=k, ColorFilter=skia.ColorFilters.Matrix([-.9, 0, 0, 0, .98, 0, -.75, 0, 0, .80, 0, 0, -.45, 0, .42, 0, 0, 0, 1, 0]))); boat(c, 0, 0, 1., t, True); c.restore(); c.restore(); G = goldcut('statue_sen', hatch=.3); lay(c, G, 440, fy - 300, 620, 0, k); em(c, 'the harbor', 190, 1200, 230, t, th - .05, rgb=LIGHT, w_=780); em(c, 'all over again', 110, 1200, 370, t, w(7, 'all'), rgb=LIGHT, w_='fell', it=True); dust(c, t, 60, 3, .9); return out(sf)


def p7f(t):
    sf, c = dark_bg(CX, 480); tn, tb = w(7, 'not', 2), w(7, 'beg'); G = goldcut('head', hatch=.34, foot=.10); u = t - 322.8; lay(c, G, CX, 560, 1160 * (1 + .03 * u), 0, .22 + .55 * eio(prog(t, tn - .1, .5))); k = eo(prog(t, tn - .05, .1))
    if k > 0: q = t - tn; z = 1.4 - .4 * k; c.drawRect(skia.Rect(280, 720, 1640, 1010), P((4, 2, 1), .6 * k, MaskFilter=blur(80))); c.save(); c.translate(680, 930); c.scale(z, z); neon(c, text_path('not', N(800, 270), 0, 0), k, math.exp(-max(0, q) * 4) * .8, .9 + .7 * math.exp(-max(0, q) * 5)); c.restore(); em(c, 'beg', 270, 1210, 930, t, tb, rgb=LIGHT, w_=800)
    em(c, 'this time', 120, 330, 470, t, w(7, 'time'), rgb=LIGHT, w_='fell', it=True); dust(c, t, 60, 3, .9); return out(sf)


def p7g(t):
    sf, c = dark_bg(CX, 520, .9); tf, to, tm = w(7, 'friends', 2), w(7, 'only'), w(7, 'beautiful'); u = eio(prog(t, 325.3, 6.6)); G = goldpic('last_day.jpg', gamma=.9, clahe=0, size=2., vignette=.82, invert=True, crop=(.01, .02, .985, .93)); lay(c, G, CX, 540, lerp(1180, 1420, u), 0, eo(prog(t, 325.2, .5)) * (1 - .55 * eio(prog(t, tm - .2, .5)))); pts = [(410, 560), (600, 720), (1290, 470), (1450, 610), (1600, 520), (1230, 760), (330, 730)]
    for i, (x, y) in enumerate(pts): k = eo(prog(t, tf + i * .12, .4)); light(c, lerp(CX, x, 1 + .12 * u), y, 170, .34 * k)
    light(c, CX, 420, 420, .18 + .12 * math.sin(t * 2)); g = skia.GradientShader.MakeLinear([skia.Point(0, 700), skia.Point(0, 1080)], [C((6, 4, 2), 0).toColor(), C((6, 4, 2), .92).toColor()]); c.drawRect(skia.Rect(0, 700, W, H), skia.Paint(Shader=g)); em(c, 'his friends', 130, CX, 980, t, tf - .1, rgb=LIGHT, w_=640, out_=to - .3); em(c, 'the only thing he still has', 110, CX, 980, t, to, rgb=LIGHT, w_=640, out_=tm - .5)
    em(c, 'and the most beautiful', 130, CX, 980, t, tm - .25, rgb=LIGHT, w_='fell', it=True); cite(c, 'DEATH OF SENECA, DRAWING · ART INSTITUTE OF CHICAGO', t, 326., CX, 60, True, 24); dust(c, t, 60, 3, .9); return out(sf)


LIFE = [(250, 330), (400, 680), (760, 860), (1180, 860), (1540, 680), (1670, 330), (1330, 170), (960, 150)]
def p7h(t):
    """The pattern of his life: every place we have been, joined up."""
    sf, c = dark_bg(CX, 520, 1.1); tp, tl = w(7, 'pattern'), w(7, 'life'); chart(c, CX, 560, 1800, 2 * (t - 332), .20); q = along(LIFE, 240); k = eio(prog(t, 332.2, tl - 332.2 + .1)); p = skia.Path(); p.moveTo(*at(q, 0)); [p.lineTo(*at(q, k * i / 120)) for i in range(1, 121)]; fl = 1 + 1.2 * math.exp(-max(0, t - tl) * 3) * (t >= tl); c.drawPath(p, P((255, 190, 70), .5 * fl, Style=skia.Paint.kStroke_Style, StrokeWidth=30, MaskFilter=blur(18), BlendMode=skia.BlendMode.kPlus)); c.drawPath(p, stroke((255, 232, 160), 1, 6)); f = F(nr(600, 12), 30)
    for i, ((x, y), s) in enumerate(zip(LIFE, ('ROME', 'CORSICA', 'THE LETTER', 'NERO', 'AD 62', '', '', 'AD 65'))):
        u = i / (len(LIFE) - 1); a = eo(prog(t, 332.2 + (tl - 332.1) * u - .05, .25)); (dstar(c, x, y, (0 if not s else 34 + 40 * (i == 7)) * a * fl ** .5, a, 0, 1), line(c, s, f, x + {1: -40, 4: 30}.get(i, 0), y + {7: 92, 1: 78, 2: 74, 3: 74, 4: 78}.get(i, -56), (226, 186, 92), a, 6)) if a > 0 and s else None
    c.drawRect(skia.Rect(480, 320, 1440, 740), P((6, 4, 2), .7 * eo(prog(t, tp - .1, .3)), MaskFilter=blur(80))); em(c, 'the pattern', 150, CX, 450, t, tp, rgb=LIGHT, w_='fell', it=True); kk = eo(prog(t, tl - .55, .2)); (neon(c, text_path('of his life', F(fell(True), 230), CX, 670), kk, .7 * math.exp(-max(0, t - tl) * 3) * (t > tl), .8 + .6 * math.exp(-max(0, t - tl) * 3) * (t > tl)) if kk > 0 else None); cite(c, 'TACITUS, ANNALS 15.62 · TR. CHURCH & BRODRIBB', t, tl + .25, CX, 1010, True, 26); dust(c, t, 70, 3, .9); return out(sf)


def p7i(t):
    sf, c = sheet_bg(1); fy = 900; floor_ink(c, fy); ty, tu = w(7, 'years'), w(7, 'up'); u = eio(prog(t, w(7, 'picked') - .2, 1.2)); y = fy - 330 * u; lf = .12 + .88 * u; weight(c, 1420, y, 1.5, 2 * math.sin(t * 3) * u, lf); (c.drawLine(1420, lerp(-400, -20, u), 1420, y - 395, stroke(INK, .9 * (u > 0), 8)), c.drawLine(1420, lerp(-400, -20, u), 1420, y - 395, stroke(GOLD2, .9 * (u > 0), 3))) if u > 0 else None; em(c, 'the second thing', 120, 140, 260, t, w(7, 'second'), w_=780, anchor='l'); tally(c, 150, 560, 24, prog(t, w(7, 'took') - .1, 1.2), .86, INK, NEON, 40); em(c, '24 years', 190, 136, 800, t, w(7, 'twenty'), w_=790, anchor='l'); return out(sf)


# =============================================================== 8 · you
def you_path(c, x, y, s, fill, a=1.):
    """Head and shoulders of anybody."""
    p = skia.Path(); p.addOval(skia.Rect(-105, -330, 105, -70)); q = skia.Path(); q.moveTo(-60, -110); q.lineTo(60, -110); q.cubicTo(60, -30, 110, -14, 190, 12); q.cubicTo(290, 46, 320, 140, 330, 330); q.lineTo(-330, 330); q.cubicTo(-320, 140, -290, 46, -190, 12); q.cubicTo(-110, -14, -60, -30, -60, -110); q.close(); r = skia.Op(p, q, skia.PathOp.kUnion_PathOp); c.save(); c.translate(x, y); c.scale(s, s); fill(r); c.restore()


def p8a(t):
    sf, c = sheet_bg(3); ty = w(8, 'you'); k = eo(prog(t, ty - .05, .3)); you_path(c, CX + 420, 620, 1.25, lambda p: (c.drawPath(p, P((255, 250, 238), k)), c.save(), c.translate(5, 9), c.drawPath(p, P((14, 9, 5), k)), c.restore(), dstar(c, 0, 90, 56, eo(prog(t, w(8, 'left') - .1, .3)), 0, 1))); p = skia.Path(); em(c, 'now', 170, 160, 400, t, w(8, 'now'), w_=560, anchor='l'); em(c, 'you', 380, 146, 720, t, ty, w_=800, anchor='l', d=.12); em(c, 'this year', 100, 166, 900, t, w(8, 'this') - .05, w_='fell', it=True, anchor='l'); return out(sf)


def p8b(t):
    """Three things on the wall, and the marks they leave."""
    sf, c = sheet_bg(5); xs = (370, 960, 1550); its = (('a job', w(8, 'job')), ('a person', w(8, 'person')), ('who you|planned to be', w(8, 'man')))
    for x, (s, t1), i in zip(xs, its, range(3)):
        k = eo(prog(t, 343.95 + i * .12, .3)); g = ei(prog(t, t1 + (.30 if i < 2 else 1.1), .6)); c.drawRect(skia.Rect(x - 235, 190, x + 235, 800), P((252, 247, 236), .9 * k)); c.drawRect(skia.Rect(x - 235, 190, x + 235, 800), stroke(INK, .28 * k, 3)); [c.drawRect(skia.Rect(x + dx - 34, 176, x + dx + 34, 206), P(GOLD2, .75 * k)) for dx in (-170, 170)]
        if g < 1:
            sheet(c, x - 90 * g, 495 + 1100 * g, 470, 610, (-22 if i % 2 else 20) * g, k); c.drawRect(skia.Rect(-205, -275, 205, 175), P((232, 222, 198), k)); c.drawRect(skia.Rect(-205, -275, 205, 175), stroke(INK, .8 * k, 4)); c.save(); c.clipRect(skia.Rect(-205, -275, 205, 175))
            if i == 0: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-125, -90, 125, 95), 18, 18), P(GOLD2)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-125, -90, 125, 95), 18, 18), stroke(INK, 1, 8)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-48, -136, 48, -90), 12, 12), stroke(INK, 1, 9)); c.drawLine(-125, -8, 125, -8, stroke(INK, 1, 6)); c.drawRect(skia.Rect(-18, -26, 18, 12), P(INK))
            elif i == 1: you_path(c, -70, 60, .62, lambda p: (c.drawPath(p, P(INK)))); you_path(c, 92, 84, .56, lambda p: (c.drawPath(p, P(GOLD2)), c.drawPath(p, stroke(INK, 1, 9))))
            else: you_path(c, 0, 70, .78, lambda p: (c.drawPath(p, P((250, 245, 232))), c.drawPath(p, stroke(INK, 1, 8, PathEffect=skia.DashPathEffect.Make([24, 18], 0)))))
            c.restore(); [line(c, q, N(760, 66 if '|' not in s else 46), 0, (256 if '|' not in s else 226) + j * 48, INK, k) for j, q in enumerate(s.split('|'))]; c.restore()
        if g > .6 and i < 3: line(c, 'gone', F(fell(True), 110), x, 530, INK, .5 * eo(prog(g, .6, .4)))
    em(c, 'what left?', 120, CX, 980, t, 344.1, w_=780); return out(sf)


LOAN = (('the title', 'title'), ('the number', 'number'), ('what they say', 'people')); MINE = (('your word', 'word', 1), ('your effort', 'effort', 1), ('how you treat|your people', 'treat', 1))
def page8(c, t, side=0, la=1., ra=1.):
    """The sheet of paper the viewer is asked to take. side: -1 only left, 1 only right, 0 both."""
    if side <= 0:
        line(c, 'on loan', F(fell(True), 120), -330, -330, INK, la * eo(prog(t, w(8, 'loan') - .06, .25))); k = eio(prog(t, w(8, 'loan') + .1, .3)); c.drawLine(-330 - 190 * k, -300, -330 + 190 * k, -300, stroke(INK, .8, 4)) if k > 0 else None
        for i, (s, q) in enumerate(LOAN): line(c, s, N(640, 80), -330, -150 + i * 150, INK, la * eo(prog(t, w(8, q) - .08, .25)))
    if side >= 0:
        marker(c, 330 - 190, 330 + 190, -362, 100, eio(prog(t, w(8, 'yours') + .05, .3)), 6); line(c, 'yours', F(fell(True), 130), 330, -330, INK, ra * eo(prog(t, w(8, 'yours') - .06, .25)))
        for i, (s, q, n_) in enumerate(MINE): [line(c, r, N(780, 80 if '|' not in s else 68), 330, -150 + i * 150 + j * 74, INK, ra * eo(prog(t, w(8, q, n_) - .08, .25))) for j, r in enumerate(s.split('|'))]


def p8c(t):
    sf, c = sheet_bg(2); c.drawImage(cached('wood', lambda: _wood()), 0, 0); ts = w(8, 'sheet'); k = eo(prog(t, ts - .3, .4)); z = key(t, [(349.5, 1.0), (w(8, 'left', 2) - .4, 1.0), (w(8, 'left', 2) + .4, 1.22), (w(8, 'right') - .6, 1.22), (w(8, 'right') + .2, 1.22), (w(8, 'look') - .4, 1.22), (w(8, 'look') + .4, 1.0)])[0]; x = key(t, [(w(8, 'left', 2) - .4, CX), (w(8, 'left', 2) + .4, CX - 240), (w(8, 'right') - .6, CX - 240), (w(8, 'right') + .2, CX + 240), (w(8, 'look') - .4, CX + 240), (w(8, 'look') + .4, CX)])[0]; cam(c, z, x, CY + 10 * (z - 1)); sheet(c, CX, CY - 1100 * (1 - k), 1500, 980, -1.2 + 6 * (1 - k), 1, (252, 248, 238)); kl = eio(prog(t, w(8, 'one') - .1, 1.1)); p = skia.Path(); n = 60; p.moveTo(0, -450); r = np.random.default_rng(4)
    for i in range(1, int(n * kl) + 1): p.lineTo(3 * math.sin(i * .5), -450 + 900 * i / n)
    if kl > 0: c.drawPath(p, stroke(INK, 1, 8)); (reed(c, 0, -450 + 900 * kl, .62, -42, 1, False) if kl < 1 else None)
    page8(c, t, 0, 1 - .75 * eio(prog(t, w(8, 'right') - .5, .5)) * (1 - eio(prog(t, w(8, 'look') - .3, .5)))); tq = w(8, 'look'); q = t - w(8, 'side')
    if t > tq: u = math.sin((t - tq) * 2.1) * (1 - .0); xx = 330 * u; kk = eo(prog(t, tq, .3)); pstar(c, xx, 405, 52 * kk, kk, 0, 1); (line(c, '?', N(800, 200), 0, -330 + 60, INK, 0))
    if q > -.05: a = eo(prog(t, w(8, 'side') - .05, .15)); sparkle(c, 0, 0, 1, 0); c.drawCircle(0, -350, 92 * a, P(NEON, a)); c.drawCircle(0, -350, 92 * a, stroke(INK, a, 7)); line(c, '?', N(800, 146), 0, -300, INK, a)
    c.restore(); return out(sf)


def _wood():
    r = np.random.default_rng(7); g = noise(H, W, 420, r) * .5 + cv2.resize(r.random((H, 14), np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * .12; yy = np.mgrid[0:H, 0:W][0].astype(np.float32); ln = .5 + .5 * np.sin(yy / 7 + g * 26); v = .62 + .16 * g + .10 * ln; return to_img(np.clip(v[..., None] * np.array((150, 112, 66), np.float32), 0, 255))


def half(c, t, side, dx=0, dy=0, rot=0., a=1.):
    """One half of the torn sheet."""
    r = np.random.default_rng(8); ys = np.linspace(-490, 490, 40); xs = np.cumsum(r.normal(0, 7, 40)); xs -= np.linspace(xs[0], xs[-1], 40); c.save(); c.translate(CX + dx, CY + dy); c.rotate(-1.2 + rot); p = skia.Path(); p.moveTo(side * 750, -490); p.lineTo(side * 750, 490); [p.lineTo(float(x), float(y)) for x, y in zip(xs[::-1], ys[::-1])]; p.close(); s = skia.Path(p); s.offset(8, 20); c.drawPath(s, P((30, 18, 6), .45 * a, MaskFilter=blur(18))); c.drawPath(p, P((252, 248, 238), a)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); page8(c, t, side); c.restore(); c.restore()


def p8e(t):
    """The left half goes. The right half is still on the table."""
    sf, c = sheet_bg(2); c.drawImage(cached('wood', _wood), 0, 0); th, ty = w(8, 'hurts'), w(8, 'you', 6); u = ei(prog(t, th - .12, 1.1)); v = eio(prog(t, th - .1, .7)); half(c, t, 1, 60 * v, 0, .8 * v); (half(c, t, -1, -60 * v - 1500 * u, 260 * u, -16 * u) if u < 1 else None); k = eo(prog(t, ty - .06, .2))
    if t > ty - .1:
        you_path(c, 480, 560, .98, lambda p: (c.drawPath(p, P((40, 26, 10), .4 * k, MaskFilter=blur(18))), c.drawPath(p, P((250, 245, 232), k)), c.drawPath(p, stroke(INK, k, 8)), pstar(c, 0, 110, 76 * k, k, 0, 1, False))); drop_note(c, 'still here', 480, 960, -2.5, N(790, 120), t, w(8, 'still') - .12, pad=46, h=180, seed=141)
    return out(sf)


def p8f(t):
    sf, c = dark_bg(CX, 640, .9); fy = 900; floor_dark(c, fy); tn, tp = w(8, 'nobody'), w(8, 'you', 7) + .33; weight(c, CX, fy, 1.45, -5, .14 + .06 * math.sin(t * 3), True); impact(c, CX, fy, 9, 1.2, True); light(c, CX, 600, 700, .10); em(c, 'nobody took it.', 170, CX, 300, t, tn, rgb=LIGHT, w_=780, out_=tp - .55); em(c, 'You put it down.', 190, CX, 320, t, w(8, 'you', 7), rgb=LIGHT, w_='fell', it=True); dust(c, t, 60, 3, .8); return out(sf)


def p8g(t):
    sf, c = dark_bg(CX, 520, 1.1); fy = 900; floor_dark(c, fy); tu, td = w(8, 'up'), w(8, 'today'); u = eio(prog(t, w(8, 'pick') - .05, 1.2)); y = fy - 300 * u; q = t - tu; impact(c, CX, fy, 9, 1.2, True); light(c, CX, y - 130, 1100, .42 * u + .4 * math.exp(-max(0, q - .3) * 3) * (q > .3)); weight(c, CX, y, 1.45, -5 * (1 - u) + 1.5 * math.sin(t * 3) * u, .15 + .85 * u, True); k = eo(prog(t, td - .05, .12)); em(c, 'pick it', 150, 330, 480, t, w(8, 'pick'), rgb=LIGHT, w_=640); em(c, 'up', 320, 330, 760, t, tu, rgb=LIGHT, w_=800, d=.12)
    if k > 0: z = 1.3 - .3 * k; c.save(); c.translate(1560, 600); c.scale(z, z); neon(c, text_path('today', N(800, 200), 0, 60), k, math.exp(-max(0, t - td) * 4) * .8, .9 + .7 * math.exp(-max(0, t - td) * 5)); c.restore()
    dust(c, t, 70, 3, .9); return out(sf)


# =============================================================== 9 · send it, next, goodbye
def p9a(t):
    """Somebody else's harbor, tonight."""
    sf, c = dark_bg(1180, 560, 1.); fy = 800; u = t - 385; tb, tf, th = w(9, 'brother'), w(9, 'friend'), w(9, 'harbor'); G = goldpic('moon.jpg', gamma=1.3, clahe=1.2, crop=(.30, .20, .72, .78), vignette=0, lo=20); lay(c, G, 1480, 260, 250, 0, .9, 1., skia.BlendMode.kPlus); light(c, 1480, 260, 520, .22); r = np.random.default_rng(5); [c.drawLine(1480 + r.normal(0, 60 + 1.1 * i), fy + 30 + i * 6, 1480 + r.normal(0, 60 + 1.1 * i) + r.uniform(30, 130), fy + 30 + i * 6, stroke((240, 196, 96), .5 * (.5 + .5 * math.sin(t * 3 + i)), 3.4)) for i in range(46)]
    c.drawRect(skia.Rect(0, fy, 1160, fy + 26), P((10, 7, 4))); c.drawLine(0, fy, 1160, fy, stroke((226, 178, 70), .9, 4)); [c.drawLine(x, fy + 26, x, H, stroke((60, 44, 20), 1, 20)) for x in range(120, 1160, 210)]; k = eo(prog(t, w(9, 'man') - .6, .8)); you_man(c, 940, fy, 1.12, .25 + .75 * k); em(c, 'a brother', 130, 420, 260, t, tb, rgb=LIGHT, w_=640, out_=w(9, 'man') - .25); em(c, 'a friend', 130, 420, 420, t, tf, rgb=LIGHT, w_=640, out_=w(9, 'man') - .25); em(c, 'at his own harbor', 120, 520, 330, t, th - .35, rgb=LIGHT, w_='fell', it=True); dust(c, t, 60, 3, .9); return out(sf)


def you_man(c, x, y, s, a=1., star=0.):
    """A man seen from behind, in a coat, at the end of the pier."""
    p = skia.Path(); p.addOval(skia.Rect(-22, -404, 22, -346)); q = skia.Path(); q.moveTo(-11, -358); q.lineTo(11, -358); q.cubicTo(13, -338, 40, -334, 54, -322); q.cubicTo(66, -300, 68, -246, 66, -188); q.lineTo(62, -176); q.lineTo(50, -180); q.lineTo(47, -262); q.cubicTo(48, -210, 52, -160, 50, -120); q.lineTo(34, -116); q.lineTo(27, -16); q.lineTo(34, 0); q.lineTo(5, 0); q.lineTo(2, -114); q.lineTo(-2, -114); q.lineTo(-5, 0); q.lineTo(-34, 0); q.lineTo(-27, -16); q.lineTo(-34, -116); q.lineTo(-50, -120); q.cubicTo(-52, -160, -48, -210, -47, -262); q.lineTo(-50, -180); q.lineTo(-62, -176); q.lineTo(-66, -188); q.cubicTo(-68, -246, -66, -300, -54, -322); q.cubicTo(-40, -334, -13, -338, -11, -358); q.close(); r = skia.Op(p, q, skia.PathOp.kUnion_PathOp); c.save(); c.translate(x, y); c.scale(s, s); c.drawPath(r, P((255, 180, 60), .5 * a, Style=skia.Paint.kStroke_Style, StrokeWidth=14, MaskFilter=blur(9), BlendMode=skia.BlendMode.kPlus)); c.drawPath(r, P((14, 10, 6))); c.drawPath(r, stroke((250, 214, 130), a, 3.4)); (dstar(c, 0, -230, 40 * star, star, 0, 1) if star > 0 else None); c.restore()


def p9b(t):
    sf, c = sheet_bg(4); ts = w(9, 'send'); ta = w(9, 'ask'); q = along([(260, 860), (640, 420), (1120, 380), (1560, 600)]); k = eio(prog(t, ts - .1, 1.5)); dashes(c, q, k, INK, 9, 32, .9); kk = spring(t - 392.0, 10, .75); c.save(); c.translate(1600, 940); c.restore(); you_path(c, 1600, 760, .72 * max(.05, kk), lambda p: (c.drawPath(p, P((40, 26, 10), .35, MaskFilter=blur(18))), c.drawPath(p, P((14, 9, 5))), pstar(c, 0, 90, 84 * eo(prog(t, ts + 1.35, .3)), 1, 0, 1, False))); x, y = at(q, k); (envelope(c, x, y - 20, 250, -12 + 14 * k, 1 - prog(t, ts + 1.3, .2)) if k < 1 or t < ts + 1.5 else None); em(c, 'send him this', 190, 130, 250, t, ts, w_=790, anchor='l'); em(c, "he won't ask for it", 100, 140, 980, t, w(9, "won't"), w_='fell', it=True, anchor='l'); return out(sf)


def p9c(t):
    """Room for the next video (right) and the subscribe button (left): YouTube's end screen sits on these."""
    sf, c = dark_bg(1280, 470); ta, tn, tr = w(9, 'after'), w(9, 'next'), w(9, 'here'); sd = w(9, 'stay'); k = eo(prog(t, tn - .5, .5)); r = skia.Rect(920, 250, 1800, 745); G = goldcut('head', hatch=.34, foot=.12); a = 1 - .0 * k; lay(c, G, 440, 560, 980, 0, eo(prog(t, 395.4, .5)) * (1 - eio(prog(t, sd - .4, .5)))); em(c, 'what he wrote', 120, 1340, 440, t, w(9, 'wrote'), rgb=LIGHT, w_=640, out_=tn - .45); em(c, 'after Nero', 180, 1340, 630, t, ta, gold=True, w_=780, out_=tn - .45)
    if k > 0:
        c.drawRect(r, P((255, 180, 60), .5 * k, Style=skia.Paint.kStroke_Style, StrokeWidth=22, MaskFilter=blur(16), BlendMode=skia.BlendMode.kPlus)); c.drawRect(r, P((18, 13, 8), k)); p = skia.Path(); p.addRect(r); m = skia.PathMeasure(p, False); d = skia.Path(); m.getSegment(0, m.getLength() * k, d, True); c.drawPath(d, stroke((250, 214, 130), 1, 6)); em(c, 'next letter', 92, 1360, 190, t, tn, rgb=LIGHT, w_='fell', it=True); kk = eo(prog(t, tr - .05, .2)) * (.82 + .18 * math.sin(t * 3)); tri = skia.Path(); tri.moveTo(1315, 430); tri.lineTo(1425, 497); tri.lineTo(1315, 565); tri.close(); (c.drawPath(tri, P((250, 214, 130), kk)) if kk > 0 else None)
    if t > sd - .1:
        f = N(640, 96); s = 'Stay steadfast.'; q = eo(prog(t, sd - .06, .3)); c.save(); line(c, s, F(fell(True), 120), 1360, 930, (246, 206, 110), q); c.restore(); u = eo(prog(t, sd + .1, .5)); dstar(c, 440, 420, 170 * u * (1 + .03 * math.sin(t * 3)), u, 0, 1); fs = N(560, 62); tr_ = 12; st = 'THE STEADFAST'; tot = sum(fs.measureText(ch) + tr_ for ch in st) - tr_; line(c, st, fs, 440, 700, (246, 206, 110), u, tr_)
    dust(c, t, 70, 3, .9); e = prog(t, DUR - .8, .8); (c.drawRect(skia.Rect(0, 0, W, H), P((0, 0, 0), e)) if e > 0 else None); return out(sf)


# =============================================================== the edit: (start, scene, on paper?, transition, seconds, args)
def edit():
    W_ = w; X = lambda f, **k: (f, k)
    return [(46.50, p1a, 0, None, 0, {}), (49.45, p1b, 1, bloom, .50, dict(cx=1210, cy=500)), (53.25, p1c, 1, flip, .42, {}), (56.00, p1d, 1, slices, .40, {}), (60.55, p1e, 1, pan, .36, dict(dx=-1)), (64.45, p1f, 0, ink_mix, .50, dict(cx=1600, cy=330)), (70.35, sig1, 0, None, 0, {}),
            (72.95, p2a, 1, star_iris, .55, dict(cx=CX, cy=400)), (76.70, p2b, 1, pan, .40, dict(dx=-1)), (88.20, p2c, 1, sheet_drop, .34, {}), (91.80, p2d, 1, dive, .42, dict(cx=1440, cy=520)), (95.60, p2e, 1, tear_open, .50, {}), (98.10, p2f, 1, flip, .42, {}), (103.35, p2g, 1, pan, .36, dict(dx=0, dy=-1)),
            (113.00, p3a, 1, sheet_drop, .34, {}), (116.45, p3b, 1, bloom, .50, dict(cx=CX, cy=640)), (121.05, p3c, 0, ink_mix, .48, dict(cx=CX, cy=260)), (123.85, p3d, 0, pan, .38, dict(dx=1)), (127.15, p3e, 0, dive, .42, dict(cx=400, cy=200)), (130.10, p3f, 0, cross, .40, {}), (134.15, p3g1, 1, sheet_drop, .34, {}), (W_(3, 'gone') - .10, p3g2, 0, fall_away, .80, {}), (139.25, p3h, 0, cross, .35, {}), (144.80, p3i, 1, bloom, .45, dict(cx=1230, cy=760)), (149.65, p3j, 1, slices, .40, {}), (154.25, p3k, 1, pan, .36, dict(dx=-1)), (159.95, p3l, 0, burn, .60, dict(cx=1300, cy=700)),
            (164.35, p4a, 1, star_iris, .55, dict(cx=1520, cy=250)), (170.35, p4b, 1, tear_open, .52, {}), (179.40, p4c, 0, ink_mix, .48, dict(cx=1270, cy=860)), (183.10, p4d, 1, bloom, .48, dict(cx=900, cy=620)), (189.55, p4e, 1, sheet_drop, .34, {}), (192.95, p4f, 1, yank, .60, {}), (201.15, p4g, 0, ink_mix, .48, dict(cx=560, cy=470)), (209.30, p4h, 0, cross, .60, {}),
            (213.00, p5a, 0, cross, .45, {}), (220.30, p5b, 1, sheet_drop, .34, {}), (223.10, p5c, 0, dive, .42, dict(cx=1500, cy=500)), (232.20, p5d, 1, star_iris, .50, dict(cx=1300, cy=560)), (238.15, p5e, 1, flip, .40, {}), (242.70, p5f, 0, ink_mix, .48, dict(cx=1330, cy=820)),
            (249.45, p6a, 1, bloom, .50, dict(cx=1230, cy=620)), (253.80, p6b, 1, pan, .38, dict(dx=-1)), (262.15, p6c, 1, bloom, .48, dict(cx=CX, cy=470)), (271.80, p6d, 1, flip, .42, {}), (276.35, p6e, 0, ink_mix, .48, dict(cx=480, cy=820)), (280.80, p6f, 1, sheet_drop, .34, {}), (288.30, p6g, 1, pan, .36, dict(dx=0, dy=-1)), (292.15, p6h, 0, burn, .60, dict(cx=1340, cy=560)),
            (298.95, p7a, 1, slices, .42, {}), (305.85, p7b, 1, pan, .36, dict(dx=-1)), (313.95, p7d, 1, flip, .42, {}), (W_(7, 'paper') + .18, p7e, 0, yank, .62, {}), (322.80, p7f, 0, cross, .40, {}), (325.20, p7g, 0, cross, .50, {}), (332.15, p7h, 0, dive, .42, dict(cx=CX, cy=420)), (334.75, p7i, 1, bloom, .50, dict(cx=1600, cy=420)),
            (340.70, p8a, 1, sheet_drop, .34, {}), (343.85, p8b, 1, dive, .42, dict(cx=1380, cy=700)), (349.55, p8c, 1, pan, .38, dict(dx=0, dy=-1)), (371.25, p8e, 1, None, 0, {}), (376.45, p8f, 0, ink_mix, .48, dict(cx=480, cy=640)), (381.95, p8g, 0, None, 0, {}),
            (384.95, p9a, 0, cross, .50, {}), (391.95, p9b, 1, star_iris, .50, dict(cx=940, cy=570)), (395.40, p9c, 0, ink_mix, .48, dict(cx=1600, cy=800))]


ED = edit()
def paper_at(fn, t): return fn not in (p3a,) and not (fn is p6b and t >= w(6, 'nero') - .42)
STILL = (sig1, p8c, p8e, p8f, p8g, p9c)                                                  # these match the next or previous shot, or carry the end screen
def scene(i, t):
    """One scene with the slow push of a camera that never stops (in on even shots, out on odd ones)."""
    s, fn = ED[i][:2]; f = fn(t)
    if fn in STILL: return f
    e = ED[i + 1][0] + ED[i + 1][4] if i + 1 < len(ED) else DUR; u = clamp((t - s) / max(.1, e - s)); z = 1 + .034 * (u if i % 2 == 0 else 1 - u)
    if z < 1.0008: return f
    return cv2.warpAffine(np.ascontiguousarray(f), np.float32([[z, 0, CX - CX * z], [0, z, CY - CY * z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def base(t):
    if t < ED[0][0]: return E.base(t)
    i = max(j for j, e in enumerate(ED) if t >= e[0]); s, fn, pap, tr, d, kw = ED[i]; b = scene(i, t); pb = pap and paper_at(fn, t)
    if tr and t < s + d:
        a = scene(i - 1, t); pa = ED[i - 1][2] and paper_at(ED[i - 1][1], t); a = vign(np.ascontiguousarray(a)) if pa else np.ascontiguousarray(a); b = vign(np.ascontiguousarray(b)) if pb else np.ascontiguousarray(b); return tr(a, b, prog(t, s, d), **kw), 0
    return b, pb


def frame(t):
    a, p = base(t); a = np.ascontiguousarray(a); a = vign(a) if p else a; return grain(shake(a, t, HITS), t)


import exile_full_cues as _Q                                                           # noqa: E402
CUES, HITS = _Q.make(w, ED)
if __name__ == '__main__': H_.render(sys.modules['__main__'], int(sys.argv[1]), int(sys.argv[2]), 'exile_full')
