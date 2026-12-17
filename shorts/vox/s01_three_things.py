"""Short 1: 'This year took 3 things from you.' (Seneca, Corsica, AD 41)."""
import vox as V
from vox import *

DUR = 18.2
T3, T4, T5, T6 = 6.35, 9.15, 11.75, 16.05      # map, Seneca, quote, loop


def _grab(key, fn, *a):
    if key not in V._C: V._C[key] = arr_img(fn, *a)
    return V._C[key]


def arr_img(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def scene_map(c, t):
    m, im = get_map('m_main', 10.95, 42.25, 196, 540, 1190)
    z = 1 + .05 * eio(prog(t, T3, 3)); c.save(); c.translate(540, 1190); c.scale(z, z); c.translate(-540, -1190)
    c.drawImage(im, 0, 0)
    cor = m.path(CORSICA); x0, y0 = m.xy(12.35, 41.78); x1, y1 = m.xy(9.62, 42.1)
    ta = T3 + 1.55; kf = prog(t, ta, .3)
    if kf > 0:                                           # the island fills with gold from the landing point
        c.save(); c.clipPath(cor, skia.ClipOp.kIntersect, True); c.drawCircle(x1, y1, 420 * eo(kf), P(NEON, .85, BlendMode=skia.BlendMode.kMultiply)); c.restore(); c.drawPath(cor, stroke(INK, 1, 5))
    pts = []
    for i in range(61):
        u = i / 60; a, b, d, e = (1 - u) ** 3, 3 * (1 - u) ** 2 * u, 3 * (1 - u) * u * u, u ** 3
        pts.append((a * x0 + b * (x0 - 150) + d * (x1 + 190) + e * x1, a * y0 + b * (y0 + 190) + d * (y1 + 230) + e * y1))
    k = eio(prog(t, T3 + .72, .86)); n = int(60 * k)
    if n > 0:
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:n + 1]: p.lineTo(*q)
        c.drawPath(p, P(NEON, .5, Style=skia.Paint.kStroke_Style, StrokeWidth=26, MaskFilter=blur(14))); c.drawPath(p, stroke(INK, 1, 13)); c.drawPath(p, stroke(NEON, 1, 7))
        hx, hy = pts[n]; pul = 1 + .9 * math.exp(-max(0, t - ta) * 5) * (t >= ta)
        c.drawCircle(hx, hy, 46 * pul, P((255, 206, 90), .9, MaskFilter=blur(22))); sparkle(c, hx, hy, 62 * pul, 1, .2 + 2.4 * (1 - k), (255, 250, 226))
    xr, yr = m.xy(12.5, 41.9); kr = spring(t - T3 - .4)
    if kr > 0: c.drawCircle(xr, yr, 19 * kr, P(INK)); c.drawCircle(xr, yr, 9 * kr, P(CREAM))
    f = F(nr(700), 64); drop_note(c, 'Rome', xr + 20, yr - 92, 2, f, t, T3 + .42, pad=26, h=96, seed=31); drop_note(c, 'Corsica', m.xy(9.05, 43.35)[0] + 62, m.xy(9, 43.28)[1], -3, f, t, ta + .12, pad=26, h=96, seed=32)
    fi = F(fell(True), 50); c.save(); c.translate(560, 1560); c.rotate(-8); line(c, 'Tyrrhenian Sea', fi, 0, 0, INK, .62); c.restore(); c.restore()
    g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 820)], [C(CREAM, .97).toColor(), C(CREAM, .88).toColor(), C(CREAM, 0).toColor()], [0, .62, 1]); c.drawRect(skia.Rect(0, 0, W, 820), skia.Paint(Shader=g))
    fb = F(nr(760), 272); w = fb.measureText('AD 41'); marker(c, 540 - w / 2 - 20, 540 + w / 2 + 20, 466, 138, eio(prog(t, T3 + .3, .3)), 9, NEON, .88); line(c, 'AD 41', fb, 540, 528)
    rise(c, 'Exiled to an island.', F(nr(540), 74), 540, 660, t, T3 + .55)


def scene_sen(c, t):
    m, im = get_map('m_cor', 9.3, 42.0, 520, 430, 1180); z = 1.06 - .04 * eio(prog(t, T4 - .3, 2.8))
    c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-540, -960); c.drawImage(im, 0, 0); c.drawPath(m.path(CORSICA), P(NEON, .42, BlendMode=skia.BlendMode.kMultiply)); c.restore()
    c.drawRect(skia.Rect(0, 0, W, H), P(CREAM, .42))
    kd = spring(t - T4 - .0, 13, .7)
    if kd > .01: disc(c, 660, 1130, 430 * kd)
    ks = spring(t - T4 - .08, 11, .66); b, s, w, h, _ = seneca()
    if t > T4 + .08:
        c.save(); c.translate(0, (1 - ks) * 1300); hh = 1210; put_cut(c, (b, s, w, h), 250 + hh * w / h / 2, 690 + hh / 2, hh, (1 - ks) * 8 + .7 * math.sin((t - T4) * 1.5)); c.restore()
    f = F(nr(600, 40), 78)
    for i, (z_, xx, yy, ro) in enumerate((('wealth', 270, 372, -3), ('high office', 676, 412, 2.5), ('influence', 330, 552, 2))):
        drop_note(c, z_, xx, yy, ro, f, t, T4 + .55 + i * .2, strike_at=T4 + 1.3 + i * .27, pad=36, h=128, seed=40 + i)
    f3 = F(nr(760), 116); tn = T4 + .42
    drop_note(c, 'Seneca', 300, 1560, -3, f3, t, tn, pad=44, h=168, seed=50)
    k = eo(prog(t, tn + .2, .2))
    if k > 0:
        c.save(); c.translate(318, 1672); c.rotate(-3); fs = F(nr(600, 12), 33); wl = 470; c.clipRect(skia.Rect(-wl / 2, -40, -wl / 2 + wl * k, 30)); c.drawRect(skia.Rect(-wl / 2, -32, wl / 2, 22), P(INK)); line(c, 'STOIC PHILOSOPHER', fs, 0, 8, (240, 204, 110), 1, 3.2); c.restore()


def scene_quote(c, t):
    c.drawImage(void(), 0, 0)
    if 'qface' not in V._C:
        lum = seneca()[4]; h, w = lum.shape; cr = lum[int(h * .05):int(h * .62), int(w * .10):int(w * .86)]
        g = np.array((20, 12, 4)) + (np.array((236, 182, 80)) - np.array((20, 12, 4))) * cr[..., None] ** 1.25; yy, xx = np.mgrid[0:cr.shape[0], 0:cr.shape[1]]
        V._C['qface'] = (to_img(np.dstack([g, np.clip(1.15 - 2.1 * np.sqrt((xx / cr.shape[1] - .52) ** 2 + (yy / cr.shape[0] - .5) ** 2), 0, 1) * 255])), cr.shape[1] / cr.shape[0])
    im, ar = V._C['qface']; z = 1 + .06 * prog(t, T5, 5); hh = 1300 * z; ww = hh * ar; put(c, im, 540 - ww / 2, 980 - hh / 2, ww, hh, .30 * prog(t, T5 + .2, .8)); dust(c, t, 80, 9)
    t0 = T5 + .36; s1, s2 = 'He kept ', 'two.'; f0 = F(nr(560), 118); f1 = F(nr(760), 190); w1, w2 = f0.measureText(s1), f1.measureText(s2); x = 540 - (w1 + w2) / 2
    a = eo(prog(t, t0 - .2, .25)); left(c, s1, f0, x, 520 + 30 * (1 - a), LIGHT, a); q = prog(t, t0, .16)
    if q > 0:
        s = 1 + 1.5 * (1 - eo(q)); hot = math.exp(-(t - t0) * 4); cx = x + w1 + w2 / 2; light(c, cx, 470, 620, .5 * hot); c.save(); c.translate(cx, 470); c.scale(s, s); c.translate(-cx, -470); neon(c, text_path(s2, f1, cx, 520), clamp(q * 2), hot, 1 + hot); c.restore()
    fq = F(fell(), 92); tq = T5 + .85
    for i, (s, g) in enumerate((('“…two most', ()), ('excellent things', ()), ('will accompany us…”', ()))): words(c, s, fq, 540, 800 + i * 112, t, tq + i * .2, .075, (250, 244, 232), g)
    tc = tq + .8; sparkle(c, 540, 1128, 30 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .35))
    line(c, 'SENECA, TO HELVIA 8', F(nr(600, 12), 34), 540, 1222, (226, 186, 92), a, 6); line(c, 'tr. Aubrey Stewart', F(fell(True), 40), 540, 1276, (190, 168, 128), a)


def _cloud():
    if 'cloud' not in V._C:
        r = np.random.default_rng(15); p3 = text_path('3', F(nr(760), 560), 540, 1420); b = p3.getBounds(); w = word(); bw = w.getBounds(); A, B = [], []
        while len(A) < 1400:
            x, y = r.uniform(b.left(), b.right()), r.uniform(b.top(), b.bottom())
            if p3.contains(x, y): u = r.random() ** 2.6; an = r.uniform(0, 6.28); A.append((x + math.cos(an) * u * 300, y + math.sin(an) * u * 240))
        while len(B) < 1400:
            x, y = r.uniform(bw.left(), bw.right()), r.uniform(bw.top(), bw.bottom())
            if w.contains(x, y): B.append((x, y))
        V._C['cloud'] = (np.array(A), np.array(B), r.uniform(1.8, 5.4, 1400), r.random(1400), r.uniform(0, 6.28, 1400))
    return V._C['cloud']


def scene_loop(c, t):
    """'Count what's left.' The gold dust draws a 3, then flies up and writes the hook again (last frame = frame 0)."""
    te = DUR - .62; k = eio(prog(t, te, .5)); c.drawImage(paper(1), 0, 0); _, im = get_map('m_ghost', 10.5, 42.0, 150, 540, 1000); put(c, im, 0, 0, W, H, .20, skia.BlendMode.kMultiply)
    a = 1 - prog(t, te - .05, .25); f = F(nr(540), 132); rise(c, 'Count what’s', f, 540, 560 - 60 * (1 - a), t, T6 + .12, out=te - .05)
    fb = F(nr(760), WORD_S); w = fb.measureText('left.'); q = prog(t, T6 + .3, .15)
    if q > 0 and a > 0:
        marker(c, 540 - w / 2 - 24, 540 + w / 2 + 24, WORD_Y - 58, 138, eio(prog(t, T6 + .42, .25)), 7, NEON, .88 * a); s = 1 + .8 * (1 - eo(q)); c.save(); c.translate(540, WORD_Y - 60); c.scale(s, s); c.translate(-540, -(WORD_Y - 60)); line(c, 'left.', fb, 540, WORD_Y, INK, clamp(q * 2) * a); c.restore()
    A, B, S, U, Ph = _cloud(); gat = prog(t, T6 + .25, .8)
    if gat > 0 and k < 1:
        for i in range(len(A)):
            g = eo(clamp(gat * 1.6 - U[i] * .6)); kk = clamp(k * 1.5 - U[i] * .5); kk = kk * kk * (3 - 2 * kk)
            ex, ey = 540 + math.cos(Ph[i]) * 900, 1230 + math.sin(Ph[i]) * 900; x = lerp(lerp(ex, A[i, 0], g), B[i, 0], kk); y = lerp(lerp(ey, A[i, 1], g), B[i, 1], kk) - 150 * math.sin(math.pi * kk)
            x += 5 * math.sin(t * 3 + Ph[i]); c.drawCircle(x, y, S[i], P(mix(mix((176, 116, 14), (236, 186, 50), U[i]), INK, kk ** 3), .92 * g * (1 - .3 * U[i])))
    b = prog(t, DUR - .3, .24)
    if b > 0:
        sf = surf(); scene_hook(sf.getCanvas(), 0.); c.drawImage(snap(sf), 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=eio(b)))


def frame(t):
    if t < T3: a = frame_open(t)
    if T3 <= t < T3 + .34:
        a = sheet_drop(_grab('himlast', scene_him, T3), arr_img(scene_map, t), (t - T3) / .34)
    elif T3 + .34 <= t < T4 - .3: a = arr_img(scene_map, t)
    elif T4 - .3 <= t < T4 + .02: a = zoom_into(arr_img(scene_map, t), arr_img(scene_sen, t), (t - T4 + .3) / .32, 245, 1150, 4.5)
    elif T4 + .02 <= t < T5: a = arr_img(scene_sen, t)
    elif T5 <= t < T5 + .5: a = ink_mix(arr_img(scene_sen, t), arr_img(scene_quote, t), (t - T5) / .5, 330, 552)
    elif T5 + .5 <= t < T6: a = arr_img(scene_quote, t)
    elif T6 <= t < T6 + .42: a = bloom(arr_img(scene_quote, t), arr_img(scene_loop, t), (t - T6) / .42, 820, 470)
    elif t >= T6 + .42: a = arr_img(scene_loop, min(t, DUR))
    return shake(a, t, [(T3 + .24, 16), (T3 + 1.55, 7), (T4 + .62, 5), (T5 + .46, 18), (T6 + .42, 7)]) if t > T3 else a


CUES = [  # time of the hit, sound, gain, pitch. Impacts ~1, paper ~.6, ink and whooshes ~.3: what matters is loudest
    (0.0, 'hit_soft', 1.25), (.0, 'boom', .8), (.02, 'paper_land', .6), (.04, 'bell', .3, 1.2),
    (.5, 'ink', .34), (.68, 'tap', .55), (.95, 'ink', .34, 1.08), (1.13, 'tap', .55, .94), (1.4, 'ink', .36, .94), (1.58, 'tap', .62, .88),
    (2.74, 'riser', .8), (2.22, 'shimmer', .12), (2.79, 'hit_big', 1.7), (2.75, 'boom', 1.5), (2.76, 'crack', .6), (2.8, 'glass', .4), (2.9, 'glass', .26, .8), (3.02, 'glass2', .24, 1.2), (3.2, 'glass', .14, 1.4), (2.85, 'shimmer', .2),
    (3.78, 'suck', .6), (3.8, 'boom', 1.1), (3.8, 'hit_soft', 1.1), (3.8, 'bell', .42), (3.86, 'shimmer', .16, .75), (4.0, 'tap', .3),
    (T3 + .16, 'whoosh', .32), (T3 + .25, 'paper_land', .85), (T3 + .4, 'marker', .26), (T3 + .6, 'tap', .5), (T3 + 1.1, 'route', .26), (T3 + 1.55, 'hit_soft', .8), (T3 + 1.55, 'bell', .3, 1.5), (T3 + 1.86, 'tap', .5, 1.1),
    (T4, 'dive', .34), (T4 + .06, 'paper_land', .6, .85), (T4 + .26, 'whoosh_low', .3), (T4 + .62, 'tap', .75, .8), *[(T4 + .73 + i * .2, 'tap', .5, 1 + .07 * i) for i in range(3)],
    *[(T4 + 1.3 + i * .27, 'ink', .34, 1 - .07 * i) for i in range(3)], *[(T4 + 1.47 + i * .27, 'tap', .5, .95 - .05 * i) for i in range(3)],
    (T5 + .22, 'whoosh_low', .3, .8), (T5 + .36, 'boom', 1.0), (T5 + .36, 'hit_soft', 1.1), (T5 + .37, 'bell', .42, .75), (T5 + 1.7, 'shimmer', .12, 1.2),
    (T6 + .2, 'whoosh', .3, .8), (T6 + .32, 'hit_soft', .85), (T6 + .5, 'marker', .26, 1.1), (T6 + .9, 'shimmer', .12, .9), (DUR - .02, 'suck', .45)]
Dm, Bb, Gm, A, F_ = (73.42, 110., 146.83, 174.61, 220.), (58.27, 116.54, 146.83, 174.61, 233.08), (49., 98., 146.83, 196., 233.08), (55., 110., 138.59, 164.81, 220.), (87.31, 130.81, 174.61, 220., 261.63)
BED = [(0, 2.75, Dm, .9), (3.8, T3, Bb, 1.1), (T3, T4, Gm, .95), (T4, T5, Dm, 1.), (T5 + .3, T6, Bb, 1.1), (T6, DUR, A, .95)]
PULSE = [(0, 2.75, 4, .6), (3.8, T3 + .25, 4, .75), (T3 + .25, T4, 4, .75), (T4, T5 + .36, 4, .8), (T5 + .36, T6 + .32, 4, .45), (T6 + .32, DUR, 3, .6)]

if __name__ == '__main__': run('s01_three_things', frame, DUR, 's01_three_things')
