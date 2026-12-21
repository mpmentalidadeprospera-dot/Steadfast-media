"""Short 7: 'Christmas Eve. 1 call you keep not making.' (Epictetus, Discourses 3.2, tr. George Long).
Second bridge Short for the long f09_the-father, Thu 24/12. Objects: a marble youth from a funerary stele, about 380 BC
(Art Institute of Chicago 11625, CC0), the marble torso of a portrait statue, 2nd century (AIC 41506, CC0, cropped at
the chest) and a stone tablet with the quote carved in it.
New transitions: cube_turn (the camera turns round the statue), powder_wipe (marble dust sweeps the frame), crack_spread
(gold cracks run from the word and the frame goes dark piece by piece) and shatter (the dark breaks and falls away).
Font effect: letters chiselled into the stone, and the gold word gilded inside the cut. Pattern: the statue cracks on
the beat, gold light inside every crack."""
import vox as V
from vox import *

DUR = 18.3
TB, TC, TD, TE = 2.9, 5.9, 9.7, 15.6                  # the torso, the tablet, the dark quote, the loop
CRACKS = [.12, 1.15, 2.15]                             # the statue cracks on the beat
SX, STOP, SHH = 540, 560, 2300                         # the youth: centre x, top of the head, height


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def youthK(): return cut(A / 's07_youth_raw.webp', hatch=.5, contrast=1.05, gamma=.9)
def torsoK(): return cut(A / 's07_torso_raw.webp', hatch=.5, contrast=1.05, gamma=.9)


def crack_paths():
    """Three jagged cracks (screen coordinates on the youth) with a few branches."""
    if 'cracks' in V._C: return V._C['cracks']
    r = np.random.default_rng(24); out = []
    for (x0, y0), (x1, y1) in (((380, 1080), (720, 1560)), ((600, 930), (505, 690)), ((300, 1330), (430, 1880))):
        n = 22; pts = [(lerp(x0, x1, i / n) + r.normal(0, 13) * (0 < i < n), lerp(y0, y1, i / n) + r.normal(0, 9) * (0 < i < n)) for i in range(n + 1)]
        br = []
        for j in (7, 14):
            bx, by = pts[j]; an = math.atan2(y1 - y0, x1 - x0) + r.choice((-1, 1)) * r.uniform(.6, 1.1); L = r.uniform(70, 140)
            br.append([(bx + math.cos(an) * L * u + r.normal(0, 5) * (u > 0), by + math.sin(an) * L * u + r.normal(0, 5) * (u > 0)) for u in np.linspace(0, 1, 7)])
        out.append((pts, br))
    V._C['cracks'] = out; return out


def poly(c, pts, k, paint):
    if k <= 0 or len(pts) < 2: return
    n = (len(pts) - 1) * k; m = int(n); p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:m + 1]: p.lineTo(*q)
    if m < len(pts) - 1: (ax, ay), (bx, by) = pts[m], pts[m + 1]; f = n - m; p.lineTo(ax + (bx - ax) * f, ay + (by - ay) * f)
    c.drawPath(p, paint)


def cracks(c, t, heal=0.):
    for i, (pts, br) in enumerate(crack_paths()):
        k = eo(prog(t, CRACKS[i], .14)) * (1 - heal)
        if k <= 0: continue
        hot = math.exp(-(t - CRACKS[i]) * 4) if heal == 0 else 0
        for q, kk in [(pts, k)] + [(b, clamp(k * 2 - 1)) for b in br]:
            poly(c, q, kk, stroke((255, 170, 50), .55 + .4 * hot, 22, MaskFilter=blur(12), BlendMode=skia.BlendMode.kPlus)); poly(c, q, kk, stroke(INK, .95, 7)); poly(c, q, kk, stroke((255, 226, 140), 1, 2.6))
        x, y = pts[0]
        if 0 < t - CRACKS[i] < .6 and heal == 0:                                   # marble dust puff
            u = (t - CRACKS[i]) / .6; r = np.random.default_rng(i)
            for j in range(26): an = r.uniform(0, 6.28); d = r.uniform(30, 150) * eo(u); c.drawCircle(x + math.cos(an) * d, y + math.sin(an) * d - 40 * u, r.uniform(3, 9), P((250, 244, 228), .8 * (1 - u)))


def youth(c, t, heal=0., z=1.):
    b, s, w, h = youthK()[:4]; hh = SHH * z; ww = hh * w / h
    c.save(); c.translate(SX, STOP + hh / 2); put(c, s, -ww / 2 + 22, -hh / 2 + 30, ww, hh); put(c, b, -ww / 2, -hh / 2, ww, hh); c.restore()
    c.save(); c.translate(SX, STOP); c.scale(z, z); c.translate(-SX, -STOP); cracks(c, t, heal); c.restore()


def hook_text(c, a=1.):
    line(c, 'Christmas Eve.', F(nr(780), 114), 540, 230, INK, a)
    f = F(nr(540), 84); fb = F(nr(800), 84); s1, s2 = '1 call', ' you keep'; w1, w2 = fb.measureText(s1), f.measureText(s2); x = 540 - (w1 + w2) / 2
    marker(c, x - 14, x + w1 + 10, 336, 84, 1., 9, NEON, .85 * a); left(c, s1, fb, x, 364, INK, a); left(c, s2, f, x + w1, 364, INK, a)
    line(c, 'not making.', f, 540, 462, INK, a)


def scene_hook(c, t):
    c.drawImage(paper(31), 0, 0); z = 1 + .035 * eio(prog(t, .1, TB))
    youth(c, t, 0., z); hook_text(c)


def cube_turn(a, b, k):
    """The camera turns round the statue: the scene goes away on one face of a cube, the next comes in on the other."""
    sf = surf(); c = sf.getCanvas(); c.clear(skia.Color(*VOID, 255)); e = eio(k); xs = W * (1 - e); sm = .1 * math.sin(math.pi * e); sfar = .22 * math.sin(math.pi * e)
    src = [skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)]
    for img, pts, dk in ((a, [(0, H * sfar), (xs, -H * sm), (xs, H + H * sm), (0, H - H * sfar)], e), (b, [(xs, -H * sm), (W, H * sfar * (1 - e)), (W, H - H * sfar * (1 - e)), (xs, H + H * sm)], 1 - e)):
        m = skia.Matrix(); m.setPolyToPoly(src, [skia.Point(*p) for p in pts]); c.save(); c.concat(m); c.drawImage(to_img(img), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint()); c.drawRect(skia.Rect(0, 0, W, H), P((20, 12, 4), .6 * dk)); c.restore()
    return arr(sf)


# ---------------------------------------------------------------- they say a Stoic feels nothing
def scene_torso(c, t):
    c.drawImage(paper(32), 0, 0); k = spring(t - TB - .15, 11, .62); z = 1 + .04 * prog(t, TB, TC - TB)
    c.drawOval(skia.Rect(200, 1700, 880, 1790), P((40, 26, 10), .2 * clamp(k), MaskFilter=blur(26)))
    if t > TB + .1: put_cut(c, torsoK(), 540, 1240 + (1 - k) * 900, 1000 * z, (1 - k) * 12)
    line(c, 'MARBLE STATUE OF A MAN, 2ND CENTURY', F(nr(600, 12), 28), 540, 1840, INK, .7 * prog(t, TB + .6, .3), 4)
    rise(c, 'They say a Stoic', F(nr(540), 96), 540, 290, t, TB + .25); fb = F(nr(800), 132); q = prog(t, TB + .7, .14)
    if q > 0:
        s = 1 + .7 * (1 - eo(q)); w = fb.measureText('feels nothing.'); marker(c, 540 - w / 2 - 18, 540 + w / 2 + 18, 410, 106, eio(prog(t, TB + .85, .3)), 6, NEON, .85)
        c.save(); c.translate(540, 420); c.scale(s, s); c.translate(-540, -420); line(c, 'feels nothing.', fb, 540, 462, INK, clamp(q * 2)); c.restore()
    rise(c, 'Like a statue.', F(fell(True), 86), 540, 600, t, TB + 1.6, (80, 64, 44))


def powder_wipe(a, b, k):
    """Marble dust blows across on a diagonal; behind the cloud is the next scene."""
    yy, xx = np.mgrid[0:H // 2, 0:W // 2].astype(np.float32); d = (xx * 2 * .8 + (H - yy * 2) * .6) / (W * .8 + H * .6); r = np.random.default_rng(5)
    if 'pw' not in V._C: V._C['pw'] = (noise(H // 2, W // 2, 40, r) - .5) * .18 + (noise(H // 2, W // 2, 8, r) - .5) * .06
    e = lerp(-.25, 1.25, eio(k)); v = d + V._C['pw']; m = up2(np.clip((e - v) / .06, 0, 1)); band = up2(np.exp(-((v - e) / .07) ** 2))
    o = a.astype(np.float32) * (1 - m) + b.astype(np.float32) * m; o = o * (1 - band * .85) + np.array((250, 246, 236), np.float32) * band * .85
    return np.clip(o, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- the tablet: letters cut in stone, one gilded
def tablet_img():
    if 'tab' in V._C: return V._C['tab']
    r = np.random.default_rng(9); h, w = H, W; b = np.ones((h, w, 3), np.float32) * np.array((226, 220, 206), np.float32)
    b += ((noise(h, w, 200, r) - .5) * 22 + (noise(h, w, 30, r) - .5) * 8 + (r.random((h, w)) - .5) * 10)[..., None]
    for i in range(7):                                                             # grey veins in the marble
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); ph = r.uniform(0, 6); y0 = r.uniform(0, h); sl = r.uniform(-.8, .8)
        dv = np.abs(yy - (y0 + sl * xx + 60 * np.sin(xx / r.uniform(90, 200) + ph) + 30 * noise(h, w, 50, r))); b -= (np.exp(-(dv / r.uniform(1.5, 4)) ** 2) * r.uniform(18, 40))[..., None]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); v = np.clip((xx / w - .5) ** 2 * 1.4 + (yy / h - .45) ** 2 * 1.2 - .08, 0, 1); b -= v[..., None] * 90
    V._C['tab'] = to_img(np.clip(b, 0, 255)); return V._C['tab']


def carve(c, s, f, cx, y, t, t0, per=.045, gild=None):
    """Each letter is cut into the stone: chisel spark, dark inner cut, light lower lip. gild = time the cut fills with gold."""
    ws = [f.measureText(ch) for ch in s]; x = cx - sum(ws) / 2
    for i, (ch, w) in enumerate(zip(s, ws)):
        k = prog(t, t0 + i * per, .08)
        if k > 0 and ch != ' ':
            p = text_path(ch, f, x + w / 2, y); c.save(); c.translate(1.5, 2.5); c.drawPath(p, P((255, 252, 240), .8 * k)); c.restore()
            c.drawPath(p, P((58, 48, 36), k)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.translate(3, 4); c.drawPath(p, stroke((40, 30, 20), .8 * k, 6, MaskFilter=blur(2))); c.restore()
            g = prog(t, gild + i * .03, .2) if gild is not None else 0
            if g > 0: c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); b = p.getBounds(); c.drawRect(skia.Rect(b.left() - 4, b.bottom() - (b.height() + 8) * eo(g), b.right() + 4, b.bottom() + 4), skia.Paint(Shader=gold_shader(b.top(), b.bottom(), .3 * (1 - g)), AntiAlias=True)); c.restore(); c.drawPath(p, P((255, 190, 70), .35 * g, MaskFilter=blur(10), BlendMode=skia.BlendMode.kPlus))
            if 0 < t - t0 - i * per < .12: sparkle(c, x + w * .8, y - f.getSize() * .4, 16, 1 - (t - t0 - i * per) / .12, 0, (255, 250, 230))
        x += w


TAB = (90, 380, 990, 1560)                             # the tablet on the paper


def scene_tablet(c, t):
    c.drawImage(paper(33), 0, 0); z = 1 + .03 * prog(t, TC, TD - TC); c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-540, -960)
    x0, y0, x1, y1 = TAB; c.drawRect(skia.Rect(x0 + 18, y0 + 28, x1 + 18, y1 + 28), P((40, 26, 10), .35, MaskFilter=blur(26)))
    c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); c.drawImage(tablet_img(), 0, 0); c.restore(); c.drawRect(skia.Rect(x0, y0, x1, y1), stroke(INK, .8, 4)); c.drawRect(skia.Rect(x0 + 26, y0 + 26, x1 - 26, y1 - 26), stroke((90, 78, 60), .6, 3))
    line(c, 'EPICTETUS', F(nr(640, 12), 40), 540, y0 + 110, (90, 78, 60), .9, 14)
    fq = F(fell(), 104); carve(c, '“I ought not to be', fq, 540, 680, t, TC + .35, .04); carve(c, 'free from affects', fq, 540, 840, t, TC + 1.15, .04)
    carve(c, 'like a', fq, 540, 1000, t, TC + 1.9, .05); carve(c, 'statue,', F(fell(), 210), 540, 1260, t, TC + 2.3, .07, TC + 2.95); c.restore()
    if t > TC + 3.0: light(c, 540, 1180, 600, .35 * math.exp(-(t - TC - 3.0) * 3), (255, 200, 100))


def crack_net():
    if 'cnet' in V._C: return V._C['cnet']
    r = np.random.default_rng(12); out = []
    for i in range(14):
        an = i / 14 * 6.28 + r.uniform(-.2, .2); x, y = 540, 1180; pts = [(x, y)]; L = r.uniform(900, 1500)
        for j in range(16): an += r.normal(0, .25); x += math.cos(an) * L / 16; y += math.sin(an) * L / 16; pts.append((x, y))
        out.append((pts, r.uniform(0, .25)))
    h, w = H // 2, W // 2; seeds = r.uniform((0, 0), (w, h), (40, 2)); yy, xx = np.mgrid[0:h, 0:w]
    lab = np.argmin(((xx[..., None] - seeds[:, 0]) ** 2 + (yy[..., None] - seeds[:, 1]) ** 2), axis=2); dl = r.uniform(0, 1, 40)[lab].astype(np.float32)
    V._C['cnet'] = (out, dl); return V._C['cnet']


def crack_spread(a, b, k):
    """Gold cracks run out of the word across the stone; the pieces between them go dark one by one."""
    net, dl = crack_net(); sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0)
    for pts, d in net:
        kk = eo(clamp((k - d) / .45)); poly(c, pts, kk, stroke((255, 170, 50), .6, 20, MaskFilter=blur(12), BlendMode=skia.BlendMode.kPlus)); poly(c, pts, kk, stroke(INK, 1, 6)); poly(c, pts, kk, stroke((255, 226, 140), 1, 2.4))
    o = arr(sf).astype(np.float32); m = up2(np.clip((k - .35 - dl * .4) / .15, 0, 1)); o = o * (1 - m) + b.astype(np.float32) * m
    return np.clip(o, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- the dark: the relations
def youth_gold():
    if 'ygold' not in V._C:
        lum = youthK()[4]; g = np.array((22, 13, 4)) + (np.array((250, 200, 100)) - np.array((22, 13, 4))) * lum[..., None] ** 1.2
        from PIL import Image
        al = np.asarray(Image.open(A / 's07_youth_raw.webp'))[..., 3]; ys, xs = np.nonzero(al > 110); al = al[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.float32)
        V._C['ygold'] = (to_img(np.dstack([g, al])), lum.shape[1] / lum.shape[0])
    return V._C['ygold']


def scene_dark(c, t):
    c.drawImage(void(), 0, 0); L, ar = youth_gold(); hh = 2300 * (1 + .04 * prog(t, TD, 6)); ww = hh * ar; put(c, L, 540 - ww / 2, 380, ww, hh, .13 * prog(t, TD + .1, .8)); dust(c, t, 60, 37)
    f = F(fell(), 92); cw = (250, 244, 232); t0 = TD + .45
    words(c, '“…but I ought to maintain', F(fell(), 84), 540, 420, t, t0, .07, cw); words(c, 'the relations…', f, 540, 556, t, t0 + .75, .07, cw)
    words(c, 'as a', f, 540, 720, t, t0 + 1.4, .08, cw); ta = t0 + 1.65; q = prog(t, ta, .16)
    if q > 0:
        hot = math.exp(-(t - ta) * 3.2); s = 1 + 1.0 * (1 - eo(q)); c.save(); c.translate(540, 870); c.scale(s, s); c.translate(-540, -870); light(c, 540, 870, 640, .45 * hot); neon(c, text_path('son,', F(fell(), 200), 540, 920), clamp(q * 2), hot, 1 + hot); c.restore()
    words(c, 'as a father,', f, 540, 1080, t, ta + .7, .08, cw); words(c, 'as a citizen.”', f, 540, 1210, t, ta + 1.4, .08, cw)
    tc = ta + 2.1; sparkle(c, 540, 1300, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'EPICTETUS, DISCOURSES 3.2', F(nr(600, 12), 33), 540, 1384, (226, 186, 92), a, 5); line(c, 'tr. George Long', F(fell(True), 40), 540, 1438, (190, 168, 128), a)


def shards():
    if 'shd' in V._C: return V._C['shd']
    r = np.random.default_rng(3); g = 180; nx, ny = W // g + 2, H // g + 2; Pt = np.zeros((ny, nx, 2))
    for j in range(ny):
        for i in range(nx): Pt[j, i] = (i * g + (r.uniform(-60, 60) if 0 < i < nx - 1 else 0) - (g if i == nx - 1 and False else 0), j * g + (r.uniform(-60, 60) if 0 < j < ny - 1 else 0))
    out = []
    for j in range(ny - 1):
        for i in range(nx - 1):
            for tri in ((Pt[j, i], Pt[j, i + 1], Pt[j + 1, i]), (Pt[j, i + 1], Pt[j + 1, i + 1], Pt[j + 1, i])):
                cx, cy = np.mean(tri, 0); out.append((tri, cx, cy, r.uniform(-260, 260), r.uniform(-40, 40), r.uniform(0, .25) + (1 - cy / H) * .0 + abs(cx - 540) / 540 * .12))
    V._C['shd'] = out; return out


def shatter(a, b, k):
    """The dark breaks into pieces that fall away with gravity; the paper is behind."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); A_ = to_img(a)
    for tri, cx, cy, vx, rot, d in shards():
        u = clamp((k - d) / (1 - d)) if k > d else 0
        if u >= 1: continue
        dy = 2600 * u * u; dx = vx * u; p = skia.Path(); p.addPoly([skia.Point(float(x), float(y)) for x, y in tri], True)
        c.save(); c.translate(cx + dx, cy + dy); c.rotate(rot * u); c.translate(-cx, -cy); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(A_, 0, 0); c.restore()
        if u > 0: c.drawPath(p, stroke((255, 214, 130), .7 * (1 - u), 2.5))
        c.restore()
    return arr(sf)


# ---------------------------------------------------------------- the loop
def scene_loop(c, t):
    """'Call him?' over the cracked statue; the cracks close, he is stone again and the hook is back (frame 0)."""
    heal = eio(prog(t, DUR - .55, .45)); back = eio(prog(t, DUR - .38, .3)); out = eio(prog(t, DUR - .6, .2))
    c.drawImage(paper(31), 0, 0); z = lerp(1.035, 1., eio(prog(t, TE, DUR - TE - .1))); youth(c, 9., heal, z)
    if back > 0: hook_text(c, back)
    a = (1 - out) * eo(prog(t, TE + .3, .25))
    if a > 0:
        fb = F(nr(800), 190); line(c, 'Call', F(nr(560), 140), 540, 250 + 30 * (1 - a), INK, a)
        w = fb.measureText('him?'); marker(c, 540 - w / 2 - 22, 540 + w / 2 + 22, 384, 130, eio(prog(t, TE + .7, .3)) * (1 - out), 14, NEON, .82); line(c, 'him?', fb, 540, 450 + 30 * (1 - a), INK, a)


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .55: a = cube_turn(im(scene_hook, TB - .01), im(scene_torso, t), (t - TB) / .55)
    elif t < TC: a = im(scene_torso, t)
    elif t < TC + .5: a = powder_wipe(im(scene_torso, TC), im(scene_tablet, t), (t - TC) / .5)
    elif t < TD: a = im(scene_tablet, t)
    elif t < TD + .6: a = crack_spread(im(scene_tablet, TD), im(scene_dark, t), (t - TD) / .6)
    elif t < TE: a = im(scene_dark, t)
    elif t < TE + .6: a = shatter(im(scene_dark, TE), im(scene_loop, t), (t - TE) / .6)
    else: a = im(scene_loop, t)
    return shake(a, t, [*[(q + .06, 14 if i == 0 else 9) for i, q in enumerate(CRACKS)], (TB + .55, 6), (TB + .7, 9), (TC + .5, 4), (TC + 2.95, 10), (TD + .1, 8), (TD + 2.1, 16), (TE + .1, 10)])


Bm, G_, Em, D_, F7 = (61.74, 123.47, 185., 246.94, 293.66), (49., 98., 146.83, 196., 246.94), (41.2, 82.41, 123.47, 164.81, 196.), (73.42, 110., 146.83, 185., 220.), (46.25, 92.5, 116.54, 138.59, 164.81)
BED = [(0, TB, Bm, .9), (TB, TC, G_, 1.), (TC, TD, Em, 1.), (TD + .7, TE, D_, 1.), (TE, DUR, F7, .95)]
PULSE = [(0, TB, 4, .7), (TB, TC, 4, .7), (TC, TD, 4, .6), (TD + 2.2, TE, 4, .4), (TE, DUR, 2, .7)]
CHIS = [TC + .35 + i * .04 * 3 for i in range(6)] + [TC + 1.15 + i * .04 * 3 for i in range(6)] + [TC + 1.9 + i * .1 for i in range(3)] + [TC + 2.3 + i * .07 for i in range(7)]
CUES = [(0., 'hit_soft', 1.), (0., 'boom', .6), *[(q + .02, 'stone', 1.1 if i == 0 else .8, 1. - .06 * i) for i, q in enumerate(CRACKS)], *[(q + .04, 'crack', .45, .9) for q in CRACKS], (CRACKS[0] + .05, 'punch', .7),
        (1.9, 'ink', .25, .9), (TB - .05, 'sweep', .5, .9), (TB + .3, 'hit_soft', .9), (TB + .35, 'paper_land', .4, .6), (TB + .7, 'punch', .75), (TB + .85, 'marker', .3), (TB + 1.6, 'tap', .35),
        (TC - .05, 'whoosh', .45, .8), (TC + .1, 'whoosh_low', .3, 1.1), *[(q, 'chisel', .35, .9 + .06 * (i % 4)) for i, q in enumerate(CHIS)], (TC + 2.95, 'shimmer', .2), (TC + 2.95, 'hit_soft', .8), (TC + 3.0, 'bell', .3, 1.),
        (TD + .02, 'stone', .9, .8), *[(TD + .05 + j * .045, 'crack', .25, .8 + .03 * j) for j in range(8)], (TD + .4, 'whoosh_low', .35, .8), (TD + .6, 'sub', .5),
        (TD + .45, 'ink', .2, .8), (TD + 1.2, 'ink', .2, .9), (TD + 2.09, 'boom', 1.1), (TD + 2.1, 'hit_big', 1.2, .85), (TD + 2.11, 'bell', .45, .85), (TD + 2.2, 'shimmer', .15), (TD + 2.8, 'tap', .3), (TD + 3.5, 'tap', .3, .9), (TD + 3.8, 'glass2', .25, 1.2),
        (TE + .05, 'stone', 1., .9), *[(TE + .08 + j * .05, 'glass', .2, .7 + .08 * j) for j in range(6)], (TE + .3, 'paper_land', .4, .7), (TE + .7, 'marker', .3), (DUR - .55, 'chisel', .3, .8), (DUR - .2, 'whoosh', .3, .8), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s07_statue', frame, DUR, 's07_statue')
