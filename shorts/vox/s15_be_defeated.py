"""Short 15: '...and after all this be defeated.' (Epictetus, Enchiridion 29, tr. George Long). Bridge Short for the long f13_price,
Friday 1 January 2027. Object: a Roman bronze strigil, 1st century AD (Metropolitan Museum of Art 74.51.5468, CC0), the scraper
athletes used to clean oil and dust off the skin; cut out of the Met photo. New transitions: blade_scrape (the strigil crosses the
frame like a scraper, the new scene is behind it and the old scene's dust piles up in front), dust_cloud (a rolling cloud of
arena dust hides the cut), footprints (bare footprints stamp up the frame and the dark opens round each one) and sandfall (gold
sand pours down in columns onto the paper). Font effect: the words of the price list are written in DUST (thousands of specks
that fly in and settle); the blade scrapes them away; on the gold word dust settles. Pattern: dust specks. Key: E minor, to E major."""
import vox as V
from vox import *

DUR = 18.6
TB, TC, TD, TE = 3.3, 7.5, 11.0, 16.0                     # price list, Epictetus' rule, dark quote, loop
TA = TD + 2.6                                              # the gold word lands
SX0 = -120                                                 # the blade's centre at frame 0 (half in view)
BL = 1250                                                  # blade length when it stands up to scrape
DUSTC = (118, 90, 54)


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


def fit(tf, size, s, maxw=930):
    f = F(tf, size)
    while f.measureText(s) > maxw: size -= 2; f = F(tf, size)
    return f


def strigilK(): return cut(A / 's15_strigil_cut_raw.webp', hatch=.5, contrast=1.05, gamma=.9, border=40)


def blade(c, x, y, rot=90., length=BL, sh=1.):
    K = strigilK(); put_cut(c, K, x, y, length * K[3] / K[2], rot, sh)


# ---------------------------------------------------------------- dust
def dustimg():
    """The arena floor: a speckled layer of dust (warm brown specks of every size), thick from y=720 to the bottom."""
    if 'dust15' in V._C: return V._C['dust15']
    r = np.random.default_rng(15); h, w = H // 3, W // 3
    n1 = cv2.GaussianBlur(r.random((h, w)).astype(np.float32), (0, 0), 2.0); n1 = (n1 - n1.min()) / (np.ptp(n1) + 1e-6)
    n2 = cv2.GaussianBlur(r.random((h, w)).astype(np.float32), (0, 0), 22); n2 = (n2 - n2.min()) / (np.ptp(n2) + 1e-6)
    g = r.random((H, W)).astype(np.float32); grit = np.clip((g - .80) * 6, 0, 1)
    a = np.clip((cv2.resize(n1, (W, H)) - .44) * 4.2, 0, 1) * (.45 + .55 * cv2.resize(n2, (W, H))) * .78 + grit * .8
    yy = np.arange(H, dtype=np.float32)[:, None]; ramp = np.clip((yy - 700) / 150, 0, 1); a = np.clip(a * ramp, 0, 1)
    rgb = np.dstack([np.full((H, W), c, np.float32) for c in (150, 120, 80)]) * (.82 + .3 * cv2.resize(n2, (W, H))[..., None])
    V._C['dust15'] = to_img(np.dstack([rgb, a * 255])); return V._C['dust15']


def dust_pile(c, bx, seed=3, n=90, y0=690, y1=1760, face=205):
    """Specks shoved ahead of the blade's face."""
    r = np.random.default_rng(seed)
    for i in range(n):
        y = r.uniform(y0, y1); x = bx + face + r.uniform(-10, 70) * (1 + .5 * math.sin(y / 90)); s = r.uniform(2.5, 10)
        c.drawCircle(x, y, s, P((140, 108, 66), .65)); c.drawCircle(x + 1, y - 1, s * .45, P((196, 164, 112), .5))


# ---------------------------------------------------------------- font effect: text made of dust specks
def glyph_pts(s, f, n, seed):
    k = ('gp15', s, f.getSize(), n)
    if k in V._C: return V._C[k]
    p = text_path(s, f, 0, 0); b = p.getBounds(); pad = 8; w, h = int(b.width()) + 2 * pad, int(b.height()) + 2 * pad
    sf = skia.Surface(w, h); cc = sf.getCanvas(); cc.translate(pad - b.left(), pad - b.top()); cc.drawPath(p, P((255, 255, 255)))
    al = sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., 3]; ys, xs = np.nonzero(al > 128)
    r = np.random.default_rng(seed); i = r.choice(len(xs), min(n, len(xs)), replace=False)
    pts = np.stack([xs[i] + b.left() - pad, ys[i] + b.top() - pad], 1).astype(np.float32); rr = r.random((len(i), 5)).astype(np.float32)
    V._C[k] = (pts, rr, p); return V._C[k]


def dust_text(c, s, f, cx, y, t, t0, rgb=DUSTC, d=.5, a=1., bx=None, n=2600, seed=1, base=True, face=205):
    """Text written in dust: specks fly in from below and settle; with `bx` (the blade's centre) every speck the blade has reached
    is carried along in front of it."""
    pts, rr, p = glyph_pts(s, f, n, seed)
    kk = np.clip((t - t0 - rr[:, 0] * .28) / d, 0, 1); kk = 1 - (1 - kk) ** 3
    x = cx + pts[:, 0] + (1 - kk) * (rr[:, 1] - .5) * 700; yy = y + pts[:, 1] + (1 - kk) * (160 + rr[:, 2] * 520)
    x = x + 1.6 * np.sin(t * 5 + rr[:, 3] * 6.28); yy = yy + 1.6 * np.cos(t * 4 + rr[:, 4] * 6.28)
    al = kk * a
    if bx is not None:
        hit = (cx + pts[:, 0]) < bx + face; x = np.where(hit, bx + face + rr[:, 1] * 60, x); yy = np.where(hit, yy + 18 * np.sin(rr[:, 2] * 20 + t * 9), yy)
    if base and kk.min() > .55:
        ab = clamp((float(kk.mean()) - .6) * 2.5) * a * .55
        c.save()
        if bx is not None: c.clipRect(skia.Rect(bx + face, 0, W + 400, H))
        c.translate(cx, y); c.drawPath(p, P(rgb, ab)); c.restore()
    for lo, hi, sz in ((0, .34, 3.6), (.34, .67, 5.2), (.67, 1.01, 7.0)):
        m = (rr[:, 3] >= lo) & (rr[:, 3] < hi) & (al > .02)
        if m.any():
            c.drawPoints(skia.Canvas.kPoints_PointMode, [skia.Point(float(u), float(v)) for u, v in zip(x[m], yy[m])],
                         skia.Paint(Color4f=C(rgb, .8 * float(al[m].mean())), AntiAlias=True, StrokeWidth=sz, StrokeCap=skia.Paint.kRound_Cap))


# ---------------------------------------------------------------- hook: the price of the games
def hook_text(c, a=1., dy=0.):
    f1 = fit(nr(640), 98, '“…and after all this'); line(c, '“…and after all this', f1, 540, 285 + dy, INK, a)
    f2 = fit(nr(800), 182, 'be defeated.”'); w0 = f2.measureText('be '); w1 = f2.measureText('defeated.”'); x = 540 - (w0 + w1) / 2
    marker(c, x + w0 - 12, x + w0 + w1 + 8, 468 + dy, 132, 1., 7, NEON, .82 * a); left(c, 'be ', f2, x, 520 + dy, INK, a); left(c, 'defeated.”', f2, x + w0, 520 + dy, INK, a)


def scene_hook(c, t, st=None, text=True):
    """st=0 draws the exact frame-0 state: the blade half in view at the left edge, dust everywhere."""
    c.drawImage(paper(5), 0, 0); live = st is None
    sx = lerp(SX0, 1010, eo(prog(t, 0, 1.1))) if live else SX0
    c.save(); c.clipRect(skia.Rect(sx, 0, W + 10, H)); c.drawImage(dustimg(), 0, 0); c.restore()    # everything the blade has passed is clean
    u = eio(prog(t, 1.1, .55)) if live else 0.                                                          # then the blade is laid down on the floor it cleaned
    if u <= 0:
        dust_pile(c, sx, 3); blade(c, sx, 1230, 90., BL)
        if live and 0 < t < 1.3:                              # specks thrown up by the blade
            r = np.random.default_rng(4)
            for i in range(40):
                q = t - i * .016
                if q > 0: c.drawCircle(sx + 240 + r.uniform(0, 60) + 160 * q * r.random(), r.uniform(700, 1700) - 220 * q * r.random() + 300 * q * q, r.uniform(2, 7) * (1 - .5 * q), P((150, 118, 74), clamp(1 - q * 1.4) * .8))
    else:
        K = strigilK(); L = lerp(BL, 1040, u); c.save(); c.translate(lerp(sx, 540, u), lerp(1230, 1420, u) + 40 * math.sin(math.pi * u))
        put_cut(c, K, 0, 0, L * K[3] / K[2], lerp(90, -7, u) + 2 * math.sin(t * 1.6) * u); c.restore()
    if text: hook_text(c)
    if live and t > 1.7: rise(c, 'Epictetus, on winning at Olympia:', fit(fell(True), 62, 'Epictetus, on winning at Olympia:', 900), 540, 1010, t, 1.7, (80, 64, 44), d=.35)
    if live: line(c, 'BRONZE STRIGIL, ROMAN, 1ST CENTURY AD', F(nr(600, 12), 28), 540, 1725, INK, .75 * prog(t, 1.9, .3), 4)


# ---------------------------------------------------------------- transition 1: the blade scrapes the old scene away
def blade_scrape(a, b, k):
    sf = surf(); c = sf.getCanvas(); e = eio(k); bx = lerp(-260, W + 260, e)
    c.drawImage(to_img(a), 0, 0); c.save(); c.clipRect(skia.Rect(-10, 0, bx, H)); c.drawImage(to_img(b), 0, 0); c.restore()
    c.drawRect(skia.Rect(bx - 40, 0, bx + 70, H), P(INK, .25, MaskFilter=blur(36))); dust_pile(c, bx, 7, 110, 150, 1820, 200); blade(c, bx, 1000, 90., 1950)
    return arr(sf)


# ---------------------------------------------------------------- transition 2: a cloud of arena dust
def dust_cloud(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a if k < .5 else b), 0, 0); env = math.sin(math.pi * k) ** .6; r = np.random.default_rng(9)
    for i in range(110):
        x0, y0, rad, v, dl = r.uniform(-120, W + 120), r.uniform(200, 2000), r.uniform(80, 250), r.uniform(.3, 1.4), r.uniform(0, .35)
        e = clamp(env * 1.6 - dl); x = x0 + (k - .5) * 520 * v + 40 * math.sin(k * 5 + i); y = y0 - k * 300 * v
        c.drawCircle(x, y, rad, P(mix((222, 198, 154), (150, 118, 78), r.random() ** 1.5), .5 * e, MaskFilter=blur(rad * .5)))
    return arr(sf)


# ---------------------------------------------------------------- transition 3: footprints
def foot(c, x, y, s, rot, left_foot, a=1., rgb=INK):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * (-1 if left_foot else 1), s)
    c.drawOval(skia.Rect(-40, 40, 40, 150), P(rgb, a)); c.drawOval(skia.Rect(-56, -70, 52, 70), P(rgb, a)); c.drawRect(skia.Rect(-26, 30, 24, 60), P(rgb, a))
    for i, (dx, dy, rr) in enumerate(((-46, -96, 17), (-22, -112, 15), (4, -116, 14), (28, -108, 13), (48, -90, 11))): c.drawCircle(dx, dy, rr, P(rgb, a))
    c.restore()


def footprints(a, b, k):
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); n = 9; spots = [(420 + 260 * (j % 2) + 20 * math.sin(j), 1660 - j * 168, 1 + .09 * j) for j in range(n)]
    def prints(rgb, al):
        for j, (x, y, s) in enumerate(spots):
            q = prog(k, j * .055, .07)
            if q > 0: foot(c, x, y, s * (1.6 - .6 * eo(q)), (-9 if j % 2 else 9), j % 2 == 0, clamp(q * 3) * al, rgb)
    prints(INK, 1.)
    p = skia.Path()
    for j, (x, y, s) in enumerate(spots):
        r = 2600 * prog(k, j * .055 + .12, .55) ** 1.4
        if r > 1: p.addCircle(x, y - 20, r)
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); prints(HI, .95); c.restore()
    return arr(sf)


# ---------------------------------------------------------------- transition 4: gold sand pours down
def sandfall(a, b, k):
    r = np.random.default_rng(11); cols = W // 6; dl = r.random(cols).astype(np.float32) * .55; dl = np.repeat(dl, 6)[:W]
    yc = np.clip((k * 1.75 - dl) * 1.0, 0, 1) * (H + 140) - 40; yy = np.arange(H, dtype=np.float32)[:, None]
    m = (yy < yc[None, :]).astype(np.float32)[..., None]; g = np.exp(-((yy - yc[None, :]) / 14) ** 2)[..., None] * (yc[None, :, None] > -30) * (1 - .6 * k)
    sand = np.array((255, 206, 96), np.float32); halo = np.exp(-np.clip(yy - yc[None, :], 0, None) / 90)[..., None] * (yy > yc[None, :])[..., None] * .35 * (1 - k)
    o = b.astype(np.float32) * m + a.astype(np.float32) * (1 - m); o = o + g * sand * .95 + halo * np.array((200, 130, 30), np.float32)
    return np.clip(o, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- the price list
def scene_list(c, t):
    c.drawImage(paper(9), 0, 0); push(c, t, TB, TC - TB, .03, 1000); tS = TC - 1.3
    rise(c, 'Epictetus’ price list:', fit(nr(800), 108, 'Epictetus’ price list:'), 540, 290, t, TB + .2)
    items = (('Abstain from delicacies.', 520, TB + .65), ('Swallow much dust.', 705, TB + 1.3), ('Sometimes be flogged.', 890, TB + 1.95))
    sw = prog(t, tS + .35, .75); bx = lerp(-330, 1540, eio(sw)) if 0 < sw < 1 else (-9999 if sw <= 0 else 9999)
    for i, (s, y, t0) in enumerate(items): dust_text(c, s, fit(nr(800), 104, s, 900), 540, y, t, t0, DUSTC, .5, 1., bx if 0 < sw <= 1 else (None if sw <= 0 else 1e5), 2300, 20 + i)
    k = spring(t - TB - .1, 10, .68); rest = 1 - eio(prog(t, tS, .35))
    if t < tS + .35:
        c.save(); c.translate(lerp(-330, 540, rest), lerp(740, 1420 + (1 - k) * 700, rest)); K = strigilK(); L = lerp(BL, 1040, rest)
        put_cut(c, K, 0, 0, L * K[3] / K[2], lerp(90, -7, rest) + 2.5 * math.sin(t * 1.6) * rest * prog(t, TB + 1.4, .5)); c.restore()
    elif sw < 1:
        dust_pile(c, bx, 17, 60, 440, 1050, 205); blade(c, bx, 740, 90., BL)
    line(c, 'BRONZE STRIGIL, ROMAN, 1ST CENTURY AD', F(nr(600, 12), 28), 540, 1725, INK, .75 * prog(t, TB + 1.0, .3) * (1 - prog(t, tS, .3)), 4)


# ---------------------------------------------------------------- Epictetus' rule
def epi():
    if 'epi15' not in V._C:
        from PIL import Image
        a = np.asarray(Image.open(A / 'epi_line.webp').convert('RGBA')); V._C['epi15'] = (to_img(a.astype(np.float32)), a.shape[1], a.shape[0])
    return V._C['epi15']


def scene_rule(c, t):
    c.drawImage(paper(13), 0, 0); push(c, t, TC, TD - TC, .03, 1200)
    rise(c, 'Epictetus’ rule:', F(nr(560), 92), 540, 290, t, TC + .2)
    fn = F(nr(600, 40), 80); drop_note(c, 'Consider it all first.', 540, 470, -2.5, fit(nr(600, 40), 80, 'Consider it all first.', 820), t, TC + .95, seed=61, h=124); drop_note(c, 'Then choose.', 560, 650, 3, fn, t, TC + 1.85, seed=63, h=124)
    img, w, h = epi(); ww = 1040; hh = ww * h / w; u = eio(prog(t, TC + .1, .55))
    c.save(); c.translate(0, (1 - u) * 600); c.drawOval(skia.Rect(70, 1560, 1010, 1700), P((40, 26, 10), .12, MaskFilter=blur(30))); put(c, img, 20, 810, ww, hh, clamp(u * 2)); c.restore()
    line(c, 'EPICTETUS, FROM AN 1889 EDITION', F(nr(600, 12), 28), 540, 1730, INK, .7 * prog(t, TC + .7, .3), 4)


# ---------------------------------------------------------------- the dark: the quote, dust and the gold word
def goldblade():
    if 'gblade' not in V._C:
        from PIL import Image
        q = np.asarray(Image.open(A / 's15_strigil_cut_raw.webp').convert('RGBA')).astype(np.float32); g = q[..., :3] @ np.array((.3, .59, .11), np.float32); v = np.clip((g - np.percentile(g, 3)) / (np.percentile(g, 99) - np.percentile(g, 3)), 0, 1)
        rgb = np.array((20, 12, 4)) + (np.array((250, 196, 90)) - np.array((20, 12, 4))) * v[..., None] ** 1.4; V._C['gblade'] = (to_img(np.dstack([rgb, q[..., 3]])), q.shape[1] / q.shape[0])
    return V._C['gblade']


def scene_dark(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 60, 33)
    L, ar = goldblade(); ww = 1500; hh = ww / ar; c.save(); c.translate(560, 1000); c.rotate(-24 + 3 * prog(t, TD, 5)); put(c, L, -ww / 2, -hh / 2, ww, hh, .13 * prog(t, TD + .4, .8) + .11 * eio(prog(t, TA, .6))); c.restore()
    f = F(fell(), 96); cl = (250, 244, 232); GD = (232, 190, 96)
    rise(c, '“…swallow much', f, 540, 480, t, TD + .85, cl); dust_text(c, 'dust,', f, 540, 590, t, TD + 1.05, GD, .5, 1., None, 1500, 31, False)
    rise(c, 'sometimes be flogged,', f, 540, 730, t, TD + 1.55, cl)
    sw = prog(t, TD + 2.05, .45)                              # the blade's edge goes across the line: a gold scrape of light
    if 0 < sw < 1: x = lerp(80, 1000, eio(sw)); c.drawLine(x - 70, 640, x + 70, 770, stroke(HI, .9 * math.sin(math.pi * sw), 6)); c.drawLine(x - 70, 640, x + 70, 770, P(NEON, .5 * math.sin(math.pi * sw), Style=skia.Paint.kStroke_Style, StrokeWidth=30, MaskFilter=blur(14), BlendMode=skia.BlendMode.kPlus))
    rise(c, 'and after all this be', f, 540, 870, t, TA - .75, cl)
    q = prog(t, TA, .16)
    if q > 0:
        hot = math.exp(-(t - TA) * 3.2); s = 1 + 1.1 * (1 - eo(q)); wf = fit(fell(), 232, 'defeated', 860); wp = text_path('defeated', wf, 505, 1130); bd = wp.getBounds()
        c.save(); c.translate(540, 1060); c.scale(s, s); c.translate(-540, -1060); light(c, 505, 1060, 800, .5 * hot); neon(c, wp, clamp(q * 2) * (1 - .12 * prog(t, TA + .8, 1.6)), hot, 1 + hot); c.restore()
        r = np.random.default_rng(5)                          # dust settles on the word and stays on it
        for i in range(110):
            t0 = TA + .15 + r.uniform(0, 1.6); fall = prog(t, t0, .55 + r.uniform(0, .5))
            if fall <= 0: continue
            x = r.uniform(bd.left(), bd.right()); yend = bd.top() + (bd.height() * (.35 + .6 * r.random()) if r.random() < .5 else r.uniform(-4, 8)); y = lerp(bd.top() - 330, yend, fall ** 1.6)
            c.drawCircle(x, y, r.uniform(2, 6), P((196, 150, 70), (.9 if fall >= 1 else .55) * (.45 + .55 * r.random())))
    fp = F(fell(), 112); rise(c, '.”', fp, 505 + (bd.right() - 505) + 12 + fp.measureText('.”') / 2 if q > 0 else 0, 1130, t, TA + .25, GD); tc = TA + .5; sparkle(c, 540, 1300, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'EPICTETUS, ENCHIRIDION 29', F(nr(600, 12), 33), 540, 1385, (226, 186, 92), a, 5); line(c, 'tr. George Long', F(fell(True), 40), 540, 1439, (190, 168, 128), a)


# ---------------------------------------------------------------- the loop: the question sits where the hook was, then rolls back into it
def scene_loop(c, t):
    roll = eio(prog(t, DUR - .5, .42)); scene_hook(c, 0., 0, text=False)
    c.save(); c.clipRect(skia.Rect(0, 150, W, 640))
    if roll < 1:
        a = eo(prog(t, TE + .35, .25)); dy = -480 * roll; fb = fit(nr(800), 170, 'Would you', 900); s = 1 + .5 * (1 - eo(prog(t, TE + .35, .16)))
        c.save(); c.translate(540, 300 + dy); c.scale(s, s); c.translate(-540, -300 - dy); line(c, 'Would you', fb, 540, 360 + dy, INK, a); c.restore()
        f2 = fit(nr(800), 176, 'still go?', 900); w = f2.measureText('still go?'); marker(c, 540 - w / 2 - 18, 540 + w / 2 + 18, 545 + dy, 130, eio(prog(t, TE + 1.05, .3)), 23, NEON, .85)
        line(c, 'still go?', f2, 540, 590 + dy + 30 * (1 - eo(prog(t, TE + .85, .25))), INK, eo(prog(t, TE + .85, .25)))
    if roll > 0: hook_text(c, 1., 480 * (1 - roll))
    c.restore()


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .62: a = blade_scrape(im(scene_hook, TB - .01), im(scene_list, t), (t - TB) / .62)
    elif t < TC: a = im(scene_list, t)
    elif t < TC + .6: a = dust_cloud(im(scene_list, TC), im(scene_rule, t), (t - TC) / .6)
    elif t < TD: a = im(scene_rule, t)
    elif t < TD + .8: a = footprints(im(scene_rule, TD), im(scene_dark, t), (t - TD) / .8)
    elif t < TE: a = im(scene_dark, t)
    elif t < TE + .55: a = sandfall(im(scene_dark, t), im(scene_loop, t), (t - TE) / .55)
    else: a = im(scene_loop, t)
    return shake(a, t, [(.02, 9), (TB + .62, 8), (TB + 2.9, 4), (TC + .6, 5), (TC + .95, 5), (TC + 1.85, 5), (TD + .8, 11), (TA, 18), (TE + .55, 7), (TE + .35, 5)])


def _scrape(): import mixer as M; return M.mixn((M.filt(M.pitch(M.load('whoosh/fs-169867-swoosh.ogg'), 1.25), 1800, 9500), 1., 0), (M.pitch(M.load('ding/kenney-interface-glass-001.ogg'), 2.7), .1, .04), (M.filt(M.pitch(M.load('transition/fs-816262-broomstick-whoosh-3-quiet-okm1.ogg'), .8), 900, 7000), .5, .0))


def _sand(): import mixer as M; return M.fade(M.filt(M.pitch(M.load('whoosh/fs-264777-swoosh.ogg'), 1.9), 3200, 11000), .02, .25)


def _foot(): import mixer as M; return M.mixn((M.filt(M.pitch(M.load('kit/impact.ogg'), .5), 70, 900), 1., 0), (M.filt(M.pitch(M.load('tick/fs721514.ogg'), .6), 1400, 7000), .55, .015))


def _thud(): import mixer as M; return M.filt(M.pitch(M.load('impact/kenney-impact-impactsoft-heavy-001.ogg'), .4), None, 260)


BANK_EXTRA = {'scrape': _scrape, 'sand': _sand, 'foot': _foot, 'thud': _thud}
Em, Cm, B7, EM = (41.2, 82.41, 123.47, 164.81, 196.), (65.41, 98., 130.81, 164.81, 196.), (61.74, 92.5, 110., 155.56, 185.), (41.2, 82.41, 123.47, 164.81, 207.65)
BED = [(0, TB, Em, .9), (TB, TC, Cm, 1.), (TC, TD, B7, 1.), (TD + .9, TA, Em, 1.05), (TA, TE, EM, 1.1), (TE, DUR, B7, .9)]
PULSE = [(0, TB, 4, .7), (TB, TC, 6, .7), (TC, TD, 4, .75), (TA, TE, 2, .4), (TE, DUR, 4, .6)]
CUES = [(0., 'thud', 1.0), (0., 'scrape', .85), (.05, 'hit_soft', .6), (.25, 'sand', .45), (.6, 'sand', .3, .8), (1.3, 'shimmer', .12, 1.3),
        (TB - .04, 'scrape', .8, .9), (TB + .06, 'sand', .45), (TB + .6, 'thud', .8), (TB + .62, 'hit_soft', .5),
        *[(TB + .65 + i * .65, 'sand', .32, .9 + .1 * i) for i in range(3)], *[(TB + .95 + i * .65, 'tick', .1, 1.1) for i in range(3)],
        (TC - 1.32, 'whoosh_low', .35, .8), (TC - .95, 'scrape', .9, .8), (TC - .9, 'sand', .45), (TC - .45, 'sand', .3, .8),
        (TC - .08, 'sand', .55, .7), (TC - .05, 'whoosh_low', .4, .6), (TC + .55, 'thud', .8), (TC + .95, 'paper_land', .5), (TC + 1.85, 'paper_land', .5, 1.1),
        *[(TD + j * .06 + .02, 'foot', .35 + .05 * j, .9 + .03 * (j % 2)) for j in range(9)], (TD + .7, 'sub', .8), (TD + .75, 'tap', .4, .6),
        (TD + 1.05, 'sand', .3, .8), (TD + 2.05, 'scrape', .5, 1.1), (TA - .75, 'tap', .2, .8),
        (TA - .01, 'boom', 1.2), (TA, 'hit_big', 1.2, .85), (TA + .01, 'bell', .45, .9), (TA + .1, 'shimmer', .16), (TA + .2, 'sand', .45, .8), (TA + .9, 'sand', .3, .7), (TA + 1.2, 'shimmer', .12),
        (TE - .08, 'riser2', .3), (TE, 'sand', .7, .7), (TE + .12, 'sand', .45, .9), (TE + .5, 'shimmer', .35, 1.2), (TE + .55, 'hit_soft', .7), (TE + .35, 'punch', .5), (TE + .85, 'tap', .4), (TE + 1.05, 'marker', .3),
        (DUR - .5, 'whoosh', .3, .9), (DUR - .4, 'click', .3, .5), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s15_be_defeated', frame, DUR, 's15_be_defeated')
