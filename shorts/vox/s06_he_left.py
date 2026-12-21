"""Short 6: 'His daughter was sick. He left the house.' (Epictetus, Discourses 1.11, tr. George Long).
Bridge Short for the long f09_the-father, Wed 23/12. Object: the plan of a Roman house drawn in ink, one room lit
(hers). Epictetus from an 1889 edition (the line engraving already in assets).
New transitions: scroll_up (the scene rolls up like a plan), into_room (the scene shrinks into a room of the house),
rooms_out (the house goes dark room by room) and rooms_on (the paper comes back room by room).
Font effect: lamp-lit words: the gold word lights letter by letter like lamps, and a name goes out letter by letter
when its owner leaves the house. Pattern: a room lights, footsteps, the room goes dark (three times)."""
import vox as V
from vox import *

DUR = 18.2
TB, TC, TD, TE = 2.9, 5.7, 11.3, 15.6                 # Epictetus, the house, the dark quote, the loop
X0, X1, Y0, Y1 = 60, 1020, 640, 1780                   # the house
XL, XR = 330, 750                                      # left and right wings
HER = (X0, 900, XL, 1160)                              # her room (lit)
ROOMS = {'L1': (X0, Y0, XL, 900), 'L2': HER, 'L3': (X0, 1160, XL, 1420), 'L4': (X0, 1420, XL, Y1), 'R1': (XR, Y0, X1, 900), 'R2': (XR, 900, X1, 1160),
         'R3': (XR, 1160, X1, 1420), 'R4': (XR, 1420, X1, Y1), 'T': (XL, Y0, XR, 960), 'AT': (XL, 960, XR, 1560), 'S1': (XL, 1560, 480, Y1), 'F': (480, 1560, 600, Y1), 'S2': (600, 1560, XR, Y1)}
DOOR_Y = {'L1': 770, 'L2': 1030, 'L3': 1290, 'L4': 1600, 'R1': 770, 'R2': 1030, 'R3': 1290, 'R4': 1600}
WHO = [('MOTHER', 'R2', None), ('NURSE', 'L3', None), ('PAEDAGOGUE', 'R3', 'kept her from harm')]
LIT = [TC + .9, TC + 1.4, TC + 1.9]                    # each one lights up in a room
GO = [TC + 3.0, TC + 3.45, TC + 3.9]                   # ...and leaves the house (the pattern)


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def cam(c, z, cx=540, cy=1210):
    c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


# ---------------------------------------------------------------- lamp-lit words
def name_plate(c, s, f, cx, y, t, t0, off, per=.035, track=3.):
    """A room's name in ink while its lamp burns; when the owner leaves, the letters go out one by one."""
    ws = [f.measureText(ch) for ch in s]; x = cx - (sum(ws) + track * (len(s) - 1)) / 2
    for i, (ch, w) in enumerate(zip(s, ws)):
        k = prog(t, t0 + i * per, .08); o = prog(t, off + i * per * 1.6, .1); fl = .6 + .4 * math.sin(t * 70 + i * 2) if 0 < o < 1 else 1
        a = k * (1 - .8 * o) * fl
        if a > 0: c.drawString(ch, x, y, f, P(INK, a))
        x += w + track


def lamp_word(c, s, f, cx, y, t, t0, per=.06, off=None, rgb=INK, track=0., a=1.):
    """Each letter is ink until its lamp lights (gold, a short flicker); with off, they go out again in order."""
    ws = [f.measureText(ch) for ch in s]; x = cx - (sum(ws) + track * (len(s) - 1)) / 2
    for i, (ch, w) in enumerate(zip(s, ws)):
        k = prog(t, t0 + i * per, .1); o = prog(t, off + i * per * .8, .12) if off is not None else 0; g = k * (1 - o)
        fl = 1 - .35 * math.exp(-(t - t0 - i * per) * 9) * (.5 + .5 * math.sin(t * 90 + i)) if k > 0 else 1
        if g < 1: c.drawString(ch, x, y, f, P(rgb, a * (1 - g * .9)))
        if g > 0: neon(c, text_path(ch, f, x + w / 2, y), a * g * fl, .4 * math.exp(-(t - t0 - i * per) * 5), .55 * g)
        x += w + track


# ---------------------------------------------------------------- the house, in ink
def walls():
    if 'walls' in V._C: return V._C['walls']
    g = 36; W_ = []                                                    # (x0, y0, x1, y1, width)
    W_ += [(X0, Y0, X1, Y0, 16), (X0, Y0, X0, Y1, 16), (X1, Y0, X1, Y1, 16), (X0, Y1, 500, Y1, 16), (580, Y1, X1, Y1, 16)]
    for x, side in ((XL, 'L'), (XR, 'R')):
        ys = sorted(DOOR_Y[side + str(i)] for i in range(1, 5)); y = Y0
        for d in ys: W_.append((x, y, x, d - g, 10)); y = d + g
        W_.append((x, y, x, Y1, 10))
        x0, x1 = (X0, XL) if side == 'L' else (XR, X1)
        for yy in (900, 1160, 1420): W_.append((x0, yy, x1, yy, 10))
    W_ += [(XL, 960, 440, 960, 10), (640, 960, XR, 960, 10), (XL, 1560, 480, 1560, 10), (600, 1560, XR, 1560, 10), (480, 1560, 480, Y1, 10), (600, 1560, 600, Y1, 10)]
    V._C['walls'] = W_; return W_


def bed(c, x, y, a=1.):
    c.drawRoundRect(skia.Rect(x - 44, y - 82, x + 44, y + 82), 10, 10, P((252, 246, 230), a)); c.drawRoundRect(skia.Rect(x - 44, y - 82, x + 44, y + 82), 10, 10, stroke(INK, a, 4))
    c.drawRoundRect(skia.Rect(x - 32, y - 72, x + 32, y - 38), 10, 10, stroke(INK, .8 * a, 3)); c.drawCircle(x, y - 14, 15, P(INK, .85 * a))
    p = skia.Path(); p.moveTo(x - 40, y + 4); p.cubicTo(x - 20, y - 6, x + 20, y + 10, x + 40, y); c.drawPath(p, stroke(INK, .7 * a, 3))
    for k in range(5): c.drawLine(x - 36, y + 18 + k * 12, x + 36, y + 14 + k * 12, stroke(INK, .35 * a, 2))


def lit_room(c, r, a, flick=0.):
    if a <= 0: return
    x0, y0, x1, y1 = r; f = a * (1 - flick)
    c.drawRect(skia.Rect(x0 + 6, y0 + 6, x1 - 6, y1 - 6), P((246, 196, 84), .62 * f, BlendMode=skia.BlendMode.kMultiply)); light(c, (x0 + x1) / 2, (y0 + y1) / 2, 300, .3 * f, (255, 200, 100))


def house(c, t, lit_her=1., flick=0.):
    """Floor plan of a Roman house: wings of small rooms, atrium with its pool, the entrance passage at the bottom."""
    c.drawRect(skia.Rect(X0 + 18, Y0 + 26, X1 + 18, Y1 + 26), P((40, 26, 10), .18, MaskFilter=blur(24))); c.drawRect(skia.Rect(X0, Y0, X1, Y1), P((246, 240, 224), .9))
    for i in range(-40, 60):                                                  # floor hatching
        x = X0 + i * 28; c.save(); c.clipRect(skia.Rect(X0, Y0, X1, Y1)); c.drawLine(x, Y0, x + 600, Y1, stroke(INK, .05, 2)); c.restore()
    c.drawRect(skia.Rect(440, 1160, 640, 1360), P((214, 200, 170), .6)); c.drawRect(skia.Rect(440, 1160, 640, 1360), stroke(INK, .8, 5))   # impluvium
    for k in range(6): y = 1185 + k * 30; p = skia.Path(); p.moveTo(456, y); [p.lineTo(456 + j * 21, y + 6 * math.sin(j * 1.3 + t * 6 * math.pi / DUR + k)) for j in range(9)]; c.drawPath(p, stroke(INK, .35, 2))
    for x, y in ((395, 1050), (685, 1050), (395, 1470), (685, 1470)): c.drawCircle(x, y, 14, P(INK, .8))           # columns
    lit_room(c, HER, lit_her, flick)
    if lit_her > 0: light(c, 195, 1030, 420, .35 * lit_her * (1 - flick), (255, 196, 90))
    for x0, y0, x1, y1, w in walls(): c.drawLine(x0, y0, x1, y1, stroke(INK, .95, w))
    bed(c, 170, 1035); f = F(fell(True), 34); line(c, 'atrium', f, 540, 1520, INK, .55); line(c, 'her room', f, 250, 1135, INK, .75)


def foot(c, x, y, ang, s=1., a=1., left_=True):
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang) + 90); c.translate(12 * s * (-1 if left_ else 1), 0); c.scale(s, s)
    c.drawOval(skia.Rect(-9, -22, 9, 6), P(INK, a)); c.drawOval(skia.Rect(-7, 9, 7, 24), P(INK, a)); c.restore()


def trail(c, pts, t, t0, step=.11, dist=46, s=1., fade=None, a=1.):
    """Footprints printed along a path, one every `step` seconds."""
    seg = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; L = [math.dist(p, q) for p, q in seg]; tot = sum(L); n = int(tot / dist)
    for i in range(n + 1):
        ti = t0 + i * step
        if t < ti: break
        d = i * dist; j = 0
        while j < len(L) - 1 and d > L[j]: d -= L[j]; j += 1
        (x0, y0), (x1, y1) = seg[j]; u = min(1, d / L[j]); ang = math.atan2(y1 - y0, x1 - x0)
        al = a * (1 - prog(t, fade + i * .03, .3) if fade is not None else 1) * min(1, (t - ti) / .05)
        if al > 0: foot(c, lerp(x0, x1, u), lerp(y0, y1, u), ang, s, al, i % 2 == 0)


def along(pts, u):
    seg = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; L = [math.dist(p, q) for p, q in seg]; d = u * sum(L); j = 0
    while j < len(L) - 1 and d > L[j]: d -= L[j]; j += 1
    (x0, y0), (x1, y1) = seg[j]; k = min(1, d / L[j]); return lerp(x0, x1, k), lerp(y0, y1, k)


def token(c, x, y, a=1., r=24):
    light(c, x, y, 110, .4 * a, (255, 200, 100)); c.drawCircle(x, y, r, P((236, 186, 70), a)); c.drawCircle(x, y, r, stroke(INK, a, 4)); c.drawCircle(x - 7, y - 7, 6, P((255, 244, 200), a))


OUT_HIM = [(330, 1030), (420, 1100), (500, 1420), (540, 1560), (540, 1700)]          # her door -> the entrance
OUT_DOOR = [(540, 1700), (540, 1790), (540, 2100)]


def entrance(c, k):
    """Door leaf at the entrance, drawn as an architect's swing; k 0 shut, 1 flung open."""
    an = math.radians(-92 * k); c.save(); c.translate(500, Y1); c.rotate(math.degrees(an)); c.drawLine(0, 0, 80, 0, stroke(INK, 1, 9)); c.restore()
    if k > .05: p = skia.Path(); p.addArc(skia.Rect(420, Y1 - 80, 580, Y1 + 80), 0, -92 * k); c.drawPath(p, stroke(INK, .5, 2, PathEffect=skia.DashPathEffect.Make([8, 8], 0)))


def hook_text(c, a=1.):
    f = F(nr(560), 90); fb = F(nr(800), 104); line(c, 'His daughter was sick.', f, 540, 250, INK, a)
    s1, s2 = 'He ', 'left the house.'; w1, w2 = fb.measureText(s1), fb.measureText(s2); x = 540 - (w1 + w2) / 2
    marker(c, x + w1 - 12, x + w1 + fb.measureText('left') + 12, 366, 92, 1., 5, NEON, .85 * a); left(c, s1, fb, x, 400, INK, a); left(c, s2, fb, x + w1, 400, INK, a)


def zhook(t): return 1 + .08 * eo(prog(t, .07, .13)) + .02 * prog(t, .2, TB)


def scene_hook(c, t, z=None):
    c.drawImage(paper(21), 0, 0); c.save(); cam(c, zhook(t) if z is None else z, 540, 1300)
    fl = .25 * math.exp(-max(0, t - 1.5) * 4) * (t > 1.5) * (.5 + .5 * math.sin(t * 60))
    house(c, t, 1., fl); trail(c, OUT_HIM, 9., 0., 0., 46, .9, a=.55); entrance(c, eo(prog(t, .07, .1)))
    k = eio(prog(t, .1, .5)); x, y = along(OUT_DOOR, k)
    trail(c, OUT_DOOR, t, .12, .18, 52, 1.2)
    if y < 1960: token(c, x, y, 1.)
    c.restore(); hook_text(c)
    if t > 1.9: rise(c, 'He stayed away.', F(fell(True), 64), 540, 520, t, 1.9, (80, 64, 44))


# ---------------------------------------------------------------- Epictetus
def epi():
    if 'epi' not in V._C:
        from PIL import Image
        a = np.asarray(Image.open(A / 'epi_line.webp').convert('RGBA')); V._C['epi'] = (to_img(a.astype(np.float32)), a.shape[1], a.shape[0])
    return V._C['epi']


def scene_epi(c, t):
    c.drawImage(paper(22), 0, 0); img, w, h = epi(); ww = 980; hh = ww * h / w; z = 1 + .04 * prog(t, TB, TC - TB); u = eio(prog(t, TB + .1, .5))
    c.save(); c.translate(540, 1300); c.scale(z, z); c.translate(-540, -1300)
    c.drawOval(skia.Rect(70, 1320, 1010, 1700), P((40, 26, 10), .12, MaskFilter=blur(30)))
    c.save(); c.clipRect(skia.Rect(0, 0, W, 900 + 1100 * u)); put(c, img, 540 - ww / 2, 1290 - hh / 2, ww, hh); c.restore(); c.restore()
    line(c, 'EPICTETUS, FROM AN 1889 EDITION', F(nr(600, 12), 28), 540, 1820, INK, .7 * prog(t, TB + .6, .3), 4)
    rise(c, 'He tells Epictetus:', F(nr(540), 84), 540, 270, t, TB + .15)
    rise(c, '“I acted', F(fell(), 130), 540, 470, t, TB + .5); f = F(fell(), 170); tq = TB + .85
    if t > tq - .1: lamp_word(c, 'naturally.”', f, 540, 660, t, tq, .07, a=eo(prog(t, tq - .1, .15)))


def scroll_up(a, b, k):
    """The scene rolls up from the bottom like a plan on a roller; the next scene is underneath."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); e = eio(k); yb = H * (1 - e) + 40 * math.sin(math.pi * k); R = 70
    c.save(); c.clipRect(skia.Rect(0, 0, W, yb)); c.drawImage(to_img(a), 0, 0); c.restore()
    c.drawRect(skia.Rect(0, yb - 10, W, yb + R * 2 + 30), P((20, 12, 4), .35, MaskFilter=blur(24)))
    g = skia.GradientShader.MakeLinear([skia.Point(0, yb), skia.Point(0, yb + 2 * R)], [C((150, 128, 92)).toColor(), C((252, 246, 230)).toColor(), C((214, 196, 160)).toColor(), C((120, 96, 60)).toColor()], [0, .35, .6, 1])
    c.drawRect(skia.Rect(-10, yb, W + 10, yb + 2 * R), skia.Paint(Shader=g)); c.drawLine(0, yb + 2 * R, W, yb + 2 * R, stroke(INK, .6, 2))
    for i in range(18): x = (i * 61 + 900 * e) % (W + 40) - 20; c.drawLine(x, yb + 8, x + 4, yb + 2 * R - 8, stroke(INK, .18, 2))
    return arr(sf)


# ---------------------------------------------------------------- the house again: who else loves her?
def path_out(room):
    x0, y0, x1, y1 = ROOMS[room]; dy = DOOR_Y[room]; cx = (x0 + x1) / 2; dx = XL if room[0] == 'L' else XR; ix = dx + (70 if room[0] == 'L' else -70)
    return [(cx, (y0 + y1) / 2 + 40), (dx, dy), (ix, dy), (ix, 1500), (540, 1560), (540, 1700), (540, 1790), (540, 2050)]


def scene_house(c, t):
    c.drawImage(paper(23), 0, 0); c.save(); cam(c, 1 + .04 * prog(t, TC, TD - TC), 540, 1210); house(c, t, 1., 0.)
    for i, (name, room, sub) in enumerate(WHO):
        x0, y0, x1, y1 = ROOMS[room]; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; on = eo(prog(t, LIT[i], .15)); off = eio(prog(t, GO[i], .3))
        lit_room(c, ROOMS[room], on * (1 - off))
        if t > LIT[i] - .05: name_plate(c, name, F(nr(760, 12), 40 if len(name) < 9 else 28), cx, cy - 46, t, LIT[i], GO[i], track=3 if len(name) < 9 else 1.5)
        if sub and t > LIT[i] + .2: rise(c, sub, F(fell(True), 32), cx, cy + 96, t, LIT[i] + .2, INK, GO[i] + .3, 16)
        pth = path_out(room); u = eio(prog(t, GO[i], .9)); x, y = along(pth, u)
        if t > GO[i]: trail(c, pth, t, GO[i], .9 / 24, 44, .9, GO[i] + 1.4)
        if on > 0 and y < 1960: token(c, x, y + (1 - on) * -20, on)
    c.restore()
    a = eo(prog(t, TC + .15, .3)); line(c, 'EPICTETUS ASKS', F(nr(600, 12), 32), 540, 200, INK, .8 * a, 6)
    rise(c, 'Who else loves her?', F(nr(700), 94), 540, 340, t, TC + .25, INK, TC + 2.45)
    rise(c, 'Should they leave too?', F(nr(700), 84), 540, 340, t, TC + 2.65, INK)
    rise(c, 'Left alone?', F(fell(True), 78), 540, 480, t, GO[2] + .75, (80, 64, 44))


def into_room(a, b, k, r=ROOMS['T']):
    """The camera pulls back: the scene shrinks into a room of the house, which is all around it."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); e = eio(k); x0, y0, x1, y1 = r
    rr = skia.Rect(lerp(0, x0 + 8, e), lerp(0, y0 + 8, e), lerp(W, x1 - 8, e), lerp(H, y1 - 8, e))
    c.drawRect(skia.Rect(rr.left() + 10, rr.top() + 20, rr.right() + 10, rr.bottom() + 20), P((20, 12, 4), .3 * (1 - e), MaskFilter=blur(20)))
    c.drawImageRect(to_img(a), rr, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(Alphaf=1 - prog(k, .7, .3)))
    c.drawRect(rr, stroke(INK, .9 * e, 10 * e + 1))
    return arr(sf)


def rooms_order():
    return ['R1', 'R4', 'L1', 'S2', 'T', 'R3', 'L4', 'AT', 'R2', 'S1', 'L3', 'F']


def rooms_out(a, b, k):
    """The house goes dark one room at a time; only her room stays lit, then the dark world comes up."""
    o = rooms_order(); n = len(o); m = np.zeros((H // 2, W // 2), np.float32); z = 1 + .04
    for i, rm in enumerate(o):
        q = clamp((k * 1.35 - i / n * .9) * 6)
        if q <= 0: continue
        x0, y0, x1, y1 = ROOMS[rm]; X = lambda v: (540 + (v - 540) * z) / 2; Y = lambda v: (1210 + (v - 1210) * z) / 2
        m[int(Y(y0)):int(Y(y1)), int(X(x0)):int(X(x1))] = q
    out = clamp((k - .55) / .3); m = np.maximum(m, out); x0, y0, x1, y1 = HER; hm = np.zeros_like(m); hm[int((1210 + (y0 - 1210) * z) / 2):int((1210 + (y1 - 1210) * z) / 2), int((540 + (x0 - 540) * z) / 2):int((540 + (x1 - 540) * z) / 2)] = 1
    m = m * (1 - hm * (1 - clamp((k - .75) / .25)))
    M = up2(cv2.GaussianBlur(m, (0, 0), 1.2)); dark = np.array(VOID, np.float32) + 6
    o_ = a.astype(np.float32) * (1 - M) + dark * M; kk = clamp((k - .7) / .3)
    return np.clip(o_ * (1 - kk) + b.astype(np.float32) * kk, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- the dark: Epictetus answers
def scene_dark(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 50, 41, .8)
    c.save(); c.translate(540, 1560); c.scale(.42, .42); c.translate(-540, -1210)          # the house, far away, only her room lit
    for x0, y0, x1, y1, w in walls(): c.drawLine(x0, y0, x1, y1, stroke((226, 186, 92), .16, w))
    x0, y0, x1, y1 = HER; c.drawRect(skia.Rect(x0 + 6, y0 + 6, x1 - 6, y1 - 6), P((240, 186, 80), .75 + .08 * math.sin(t * 7))); light(c, (x0 + x1) / 2, (y0 + y1) / 2, 520, .5, (255, 190, 90))
    bed(c, 170, 1035, .9); c.restore()
    rise(c, 'Epictetus answers:', F(nr(540), 80), 540, 330, t, TD + .2, (226, 214, 190))
    f = F(fell(), 104); t0 = TD + .6; cw = (250, 244, 232)
    words(c, '“…your behaviour', f, 540, 540, t, t0, .08, cw); words(c, 'was not at all an', f, 540, 680, t, t0 + .55, .08, cw)
    ta = t0 + 1.25; q = prog(t, ta, .16)
    if q > 0:
        hot = math.exp(-(t - ta) * 3.2); s = 1 + 1.0 * (1 - eo(q)); c.save(); c.translate(540, 820); c.scale(s, s); c.translate(-540, -820); light(c, 540, 820, 700, .45 * hot); neon(c, text_path('affectionate', F(fell(), 150), 540, 862), clamp(q * 2), hot, 1 + hot); c.restore()
    words(c, 'act.”', f, 540, 990, t, ta + .45, .08, cw)
    tc = ta + .9; sparkle(c, 540, 1070, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'EPICTETUS, DISCOURSES 1.11', F(nr(600, 12), 33), 540, 1150, (226, 186, 92), a, 5); line(c, 'tr. George Long', F(fell(True), 40), 540, 1204, (190, 168, 128), a)


def rooms_on(a, b, k):
    """The paper comes back room by room, from her room outwards."""
    o = ['L2', 'L1', 'L3', 'T', 'AT', 'L4', 'R1', 'R2', 'R3', 'S1', 'F', 'S2', 'R4']; n = len(o); m = np.zeros((H // 2, W // 2), np.float32); z = zhook(9.) if False else 1.
    for i, rm in enumerate(o):
        q = clamp((k * 1.4 - i / n * .9) * 6)
        if q <= 0: continue
        x0, y0, x1, y1 = ROOMS[rm]; m[int(y0 / 2):int(y1 / 2), int(x0 / 2):int(x1 / 2)] = q
    m = np.maximum(m, clamp((k - .6) / .3)); M = up2(cv2.GaussianBlur(m, (0, 0), 1.2))
    return np.clip(a.astype(np.float32) * (1 - M) + b.astype(np.float32) * M, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- the loop
def scene_loop(c, t):
    """'Was it love?' over the house; he walks back to the entrance and the hook is back (frame 0)."""
    back = eio(prog(t, DUR - .4, .32)); out = eio(prog(t, DUR - .62, .2)); z = lerp(1.04, 1., eio(prog(t, TE, DUR - TE - .1)))
    c.drawImage(paper(21), 0, 0); c.save(); cam(c, z, 540, 1300); house(c, t, 1., 0.); trail(c, OUT_HIM, t, DUR - 1.2, .073, 46, .9, a=.55)
    k = eio(prog(t, DUR - 1.2, 1.1)); x, y = along(OUT_HIM, k)
    if t > DUR - 1.2: token(c, x, y, clamp((t - DUR + 1.2) * 5))
    entrance(c, 0.); c.restore()
    if back > 0: hook_text(c, back)
    a = (1 - out) * eo(prog(t, TE + .3, .25))
    if a > 0:
        fb = F(nr(800), 170); line(c, 'Was it', F(nr(560), 130), 540, 260 + 30 * (1 - a), INK, a)
        w = fb.measureText('love?'); marker(c, 540 - w / 2 - 22, 540 + w / 2 + 22, 380, 120, eio(prog(t, TE + .7, .3)) * (1 - out), 13, NEON, .82); line(c, 'love?', fb, 540, 440 + 30 * (1 - a), INK, a)


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .5: a = scroll_up(im(scene_hook, TB - .01), im(scene_epi, t), (t - TB) / .5)
    elif t < TC: a = im(scene_epi, t)
    elif t < TC + .55: a = into_room(im(scene_epi, TC), im(scene_house, t), (t - TC) / .55)
    elif t < TD: a = im(scene_house, t)
    elif t < TD + .6: a = rooms_out(im(scene_house, TD), im(scene_dark, t), (t - TD) / .6)
    elif t < TE: a = im(scene_dark, t)
    elif t < TE + .5: a = rooms_on(im(scene_dark, TE), im(scene_loop, t), (t - TE) / .5)
    else: a = im(scene_loop, t)
    return shake(a, t, [(.12, 14), (.3, 4), (.48, 4), (TB + .5, 5), (TB + .86, 9), (TC + .55, 6), *[(q, 4) for q in LIT], *[(q + .05, 3) for q in GO], (TD + .6, 6), (TD + 1.86, 16), (TE + .5, 6)])


Am, F_, Dm, E7, C_ = (55., 110., 164.81, 220., 261.63), (43.65, 87.31, 130.81, 174.61, 220.), (73.42, 110., 146.83, 174.61, 220.), (41.2, 82.41, 123.47, 164.81, 207.65), (65.41, 98., 130.81, 164.81, 196.)
BED = [(0, TB, Am, .9), (TB, TC, F_, 1.), (TC, TD, Dm, 1.), (TD + .6, TE, Am, 1.05), (TE, DUR, E7, .95)]
PULSE = [(0, TB, 4, .6), (TB, TC, 4, .7), (TD + 1.9, TE, 2, .4), (TE, DUR, 2, .65)]
HEART = [TC + .2 + i * .62 for i in range(9)]           # a heartbeat under the walk through the house
CUES = [(0., 'hit_soft', 1.1), (0., 'boom', .6), (.1, 'swing', .45, .8), (.12, 'punch', .9), (.13, 'knock', .6, .7),
        *[(.12 + i * .18, 'step', .7 - .05 * i, .95 + .04 * (i % 2)) for i in range(5)], (1.5, 'lamp', .35, .8), (1.9, 'ink', .3, .9),
        (TB - .02, 'sweep', .5), (TB + .3, 'paper', .3, .8), (TB + .5, 'tap', .35), (TB + .85, 'lamp', .4), *[(TB + .85 + j * .07, 'tick', .16, 1.2 + .03 * j) for j in range(10)], (TB + .9, 'hit_soft', .7),
        (TC + .02, 'whoosh_low', .4, .8), (TC + .5, 'paper_land', .5, .8), *[(h, 'heart', .55, 1.) for h in HEART],
        *[(q, 'lamp', .5, .9 + .08 * i) for i, q in enumerate(LIT)], *[(q, 'glass2', .2, .9 + .1 * i) for i, q in enumerate(LIT)], (TC + 2.6, 'tap', .35),
        *[(q + j * .0375 * 4, 'step', .42, 1.05 + .03 * i) for i, q in enumerate(GO) for j in range(6)], *[(q, 'toggle', .35, .6) for q in GO],
        (TD + .02, 'whoosh_low', .3, .7), *[(TD + .05 + j * .04, 'toggle', .22, .5 + .02 * j) for j in range(10)], (TD + .6, 'sub', .6),
        (TD + .6, 'ink', .2, .8), (TD + 1.15, 'ink', .2, .9), (TD + 1.84, 'boom', 1.1), (TD + 1.85, 'hit_big', 1.2, .85), (TD + 1.86, 'bell', .42, .85), (TD + 1.95, 'shimmer', .15), (TD + 2.8, 'glass2', .25, 1.2),
        (TE + .05, 'sweep', .3, 1.1), *[(TE + .05 + j * .035, 'lamp', .12, 1.2) for j in range(5)], (TE + .7, 'marker', .3),
        *[(DUR - 1.2 + i * .2, 'step', .35, 1.) for i in range(5)], (DUR - .2, 'whoosh', .3, .8), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s06_he_left', frame, DUR, 's06_he_left')
