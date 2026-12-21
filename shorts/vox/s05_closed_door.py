"""Short 5: 'Nero's teacher. 3 years, almost never seen in Rome.' (Seneca withdraws after AD 62; Tacitus, Annals 14.56;
the Letters to Lucilius, Letter 10). Bridge Short for the long f08_alone, Tue 22/12.
Object: Seneca's door, drawn in ink (double leaves, bronze studs, ring knockers), with the Rubens/Vorsterman Seneca
(Art Institute of Chicago 223289, CC0) inside and Nero's gold aureus (Art Institute of Chicago 4430, CC0).
New transitions: door_swing (the frame opens like a double door), coin_roll (a giant aureus rolls across and wipes),
slit_close (two dark leaves shut on a line of light) and slit_open (the dark opens on a crack of light).
Font effect: Tacitus' words come in on slips pushed under the door; the number 124 is built from 124 letters."""
import vox as V
from vox import *

DUR = 18.9
TB, TC, TD, TE, TF = 2.9, 6.5, 9.9, 12.3, 16.9        # Nero, Tacitus, the letters, the quote, the loop
KNOCK = [1.0, 1.45, 1.9]                              # three knocks nobody answers (the pattern)
DX, DY, DW, DH = 290, 900, 500, 860                   # the doorway (inside the stone frame)


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


# ---------------------------------------------------------------- the door, in ink
def leaf_img():
    """One door leaf: two sunk panels, rows of bronze studs, a ring knocker, wood grain hatched in ink."""
    if 'leaf' in V._C: return V._C['leaf']
    w, h = DW // 2, DH; sf = skia.Surface(w, h); c = sf.getCanvas(); c.drawImage(paper(17), -300, -700)
    c.drawRect(skia.Rect(0, 0, w, h), P((206, 190, 158), .55)); r = np.random.default_rng(3)
    for i in range(46):                                                    # grain
        x = r.uniform(6, w - 6); c.drawLine(x, 0, x + r.uniform(-6, 6), h, stroke(INK, r.uniform(.06, .16), r.uniform(1, 2.4)))
    for y0, y1 in ((70, 380), (470, 790)):                                 # sunk panels
        c.drawRect(skia.Rect(34, y0, w - 34, y1), stroke(INK, .85, 5)); c.drawRect(skia.Rect(50, y0 + 16, w - 50, y1 - 16), stroke(INK, .5, 2.5))
        for k in range(12): y = y0 + 22 + k * (y1 - y0 - 44) / 11; c.drawLine(52, y, 70, y + 18, stroke(INK, .35, 2))
    for y in (40, 425, 830):                                               # stud rows
        for k in range(5):
            x = 30 + k * (w - 60) / 4; c.drawCircle(x + 2, y + 3, 11, P((40, 26, 10), .35)); c.drawCircle(x, y, 10, P((196, 150, 60))); c.drawCircle(x, y, 10, stroke(INK, .9, 2.5)); c.drawCircle(x - 3, y - 3, 3, P((255, 236, 170), .9))
    c.drawRect(skia.Rect(1, 1, w - 1, h - 1), stroke(INK, 1, 6)); V._C['leaf'] = snap(sf); return V._C['leaf']


def ring(c, x, y, sw=0.):
    """A bronze ring knocker hanging from a boss; sw swings it."""
    c.drawCircle(x, y, 20, P((196, 150, 60))); c.drawCircle(x, y, 20, stroke(INK, 1, 3.5))
    c.save(); c.translate(x, y); c.rotate(sw); c.drawCircle(3, 62, 44, stroke((40, 26, 10), .35, 12)); c.drawCircle(0, 58, 44, stroke((196, 150, 60), 1, 11)); c.drawCircle(0, 58, 44, stroke(INK, 1, 2.5)); c.drawCircle(0, 58, 50, stroke(INK, .6, 1.5)); c.restore()


def quad(c, img, pts, a=1., shade=0.):
    iw, ih = img.width(), img.height(); src = [skia.Point(0, 0), skia.Point(iw, 0), skia.Point(iw, ih), skia.Point(0, ih)]
    m = skia.Matrix(); m.setPolyToPoly(src, [skia.Point(*p) for p in pts]); c.save(); c.concat(m); c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=a))
    if shade > 0: c.drawRect(skia.Rect(0, 0, iw, ih), P((20, 12, 4), shade))
    c.restore()


def sen_gold():
    if 'sgold' not in V._C:
        b, s, w, h, lum = seneca(); g = np.array((22, 13, 4)) + (np.array((252, 204, 104)) - np.array((22, 13, 4))) * lum[..., None] ** 1.2
        yy, xx = np.mgrid[0:lum.shape[0], 0:lum.shape[1]]; v = np.clip(1.25 - 1.9 * np.sqrt((xx / lum.shape[1] - .5) ** 2 + (yy / lum.shape[0] - .42) ** 2), 0, 1)
        V._C['sgold'] = (to_img(np.dstack([g, v * 255])), lum.shape[1] / lum.shape[0])
    return V._C['sgold']


def door(c, t, op=0., under=0., sw=(0., 0.), lintel=1.):
    """Seneca's door. op 0 = shut, 1 = open (leaves swung in); under = lamplight under a shut door."""
    x0, y0, w, h = DX, DY, DW, DH
    c.drawRect(skia.Rect(x0 - 70 + 16, y0 - 150 + 22, x0 + w + 70 + 16, y0 + h + 22), P((40, 26, 10), .3, MaskFilter=blur(26)))
    c.drawRect(skia.Rect(x0 - 70, y0 - 150, x0 + w + 70, y0 + h + 10), P((226, 214, 188)))         # stone frame
    for i in range(70): y = y0 - 140 + i * (h + 140) / 70; c.drawLine(x0 - 62, y, x0 - 40, y - 14, stroke(INK, .25, 2)); c.drawLine(x0 + w + 40, y, x0 + w + 62, y - 14, stroke(INK, .25, 2))
    c.drawRect(skia.Rect(x0 - 70, y0 - 150, x0 + w + 70, y0 + h + 10), stroke(INK, 1, 6)); c.drawRect(skia.Rect(x0 - 50, y0 - 132, x0 + w + 50, y0 - 30), stroke(INK, .8, 3))
    line(c, 'SENECA', F(nr(640, 12), 50), x0 + w / 2, y0 - 62, INK, .9 * lintel, 16)
    c.drawRect(skia.Rect(x0 - 100, y0 + h + 10, x0 + w + 100, y0 + h + 40), P(INK, .9))           # threshold
    if op > 0:                                                                                   # the room inside, lit by a lamp
        c.save(); c.clipRect(skia.Rect(x0, y0, x0 + w, y0 + h)); c.drawRect(skia.Rect(x0, y0, x0 + w, y0 + h), P((26, 18, 10)))
        light(c, x0 + w * .5, y0 + h * .42, 520, .55 * op, (255, 190, 90)); L, ar = sen_gold(); hh = 760; ww = hh * ar
        put(c, L, x0 + w / 2 - ww / 2, y0 + 70, ww, hh, .95 * op); c.restore()
    a = math.radians(78) * op; wl = w / 2 * math.cos(a); s = .1 * math.sin(a); lf = leaf_img()
    quad(c, lf, [(x0, y0), (x0 + wl, y0 + h * s / 2), (x0 + wl, y0 + h - h * s / 2), (x0, y0 + h)], 1, .45 * math.sin(a))
    quad(c, lf, [(x0 + w - wl, y0 + h * s / 2), (x0 + w, y0), (x0 + w, y0 + h), (x0 + w - wl, y0 + h - h * s / 2)], 1, .45 * math.sin(a))
    if op < .02:
        c.drawLine(x0 + w / 2, y0, x0 + w / 2, y0 + h, stroke(INK, 1, 5)); ring(c, x0 + w / 2 - 70, y0 + 470, sw[0]); ring(c, x0 + w / 2 + 70, y0 + 470, sw[1])
    if under > 0:
        c.drawRect(skia.Rect(x0 + 6, y0 + h - 4, x0 + w - 6, y0 + h + 8), P((255, 214, 120), under)); light(c, x0 + w / 2, y0 + h + 4, 360, .5 * under, (255, 190, 90))


def knocks(c, t):
    """Ink impact arcs around the knocker on each knock."""
    for q in KNOCK:
        u = t - q
        if 0 <= u < .35:
            a = 1 - u / .35; x, y = DX + DW / 2 - 70, DY + 560
            for j, r in enumerate((90, 130, 170)):
                p = skia.Path(); p.addArc(skia.Rect(x - r - 30 * u, y - r - 30 * u, x + r + 30 * u, y + r + 30 * u), 150 + j * 6, 60); c.drawPath(p, stroke(INK, .8 * a, 7 - 1.5 * j))
                p = skia.Path(); p.addArc(skia.Rect(x - r - 30 * u, y - r - 30 * u, x + r + 30 * u, y + r + 30 * u), -30 - j * 6, -60); c.drawPath(p, stroke(INK, .8 * a, 7 - 1.5 * j))


def slam(t): return 1 - ei(prog(t, .05, .14))            # door open on frame 0, shut by 0.19 s


def hook_text(c, a=1.):
    f = F(nr(760), 118); line(c, 'Nero’s teacher.', f, 540, 250, INK, a)
    f2 = F(nr(540), 84); fb = F(nr(780), 84); s1, s2 = '3 years,', ' almost never'; w1, w2 = fb.measureText(s1), f2.measureText(s2); x = 540 - (w1 + w2) / 2
    marker(c, x - 14, x + w1 + 8, 382, 84, 1., 7, NEON, .85 * a); left(c, s1, fb, x, 410, INK, a); left(c, s2, f2, x + w1, 410, INK, a)
    line(c, 'seen in Rome.', f2, 540, 512, INK, a)


def scene_hook(c, t):
    c.drawImage(paper(5), 0, 0); c.save(); push(c, t, .2, TB, .03, 1200)
    sw = [0., 0.]
    for q in KNOCK:
        if t > q: sw[0] += 22 * math.exp(-(t - q) * 5) * math.sin((t - q) * 26)
    door(c, t, slam(t), eo(prog(t, 2.25, .3)) * (.75 + .25 * math.sin(t * 9)), sw); knocks(c, t); c.restore()
    hook_text(c)


def door_swing(a, b, k):
    """The whole frame opens like a double door towards the lens; the next scene is behind it."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); an = math.radians(92) * eio(k); A_ = to_img(a)
    for side in (0, 1):
        wl = 540 * math.cos(an); s = .22 * math.sin(an)
        if wl < 2: continue
        sub = A_.makeSubset(skia.IRect.MakeXYWH(side * 540, 0, 540, H)) if hasattr(A_, 'makeSubset') else None
        src = skia.Rect(side * 540, 0, side * 540 + 540, H)
        pts = [(0, 0), (wl, -H * s / 2), (wl, H + H * s / 2), (0, H)] if side == 0 else [(W - wl, -H * s / 2), (W, 0), (W, H), (W - wl, H + H * s / 2)]
        m = skia.Matrix(); m.setPolyToPoly([skia.Point(0, 0), skia.Point(540, 0), skia.Point(540, H), skia.Point(0, H)], [skia.Point(*p) for p in pts])
        c.save(); c.concat(m); c.drawImageRect(A_, src, skia.Rect(0, 0, 540, H), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint()); c.drawRect(skia.Rect(0, 0, 540, H), P((20, 12, 4), .5 * math.sin(an) ** 1.5)); c.restore()
        ex = wl if side == 0 else W - wl; g = skia.GradientShader.MakeLinear([skia.Point(ex, 0), skia.Point(ex + (90 if side == 0 else -90), 0)], [C((20, 12, 4), .4 * (1 - k)).toColor(), C((20, 12, 4), 0).toColor()]); c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=g))
    return arr(sf)


# ---------------------------------------------------------------- AD 62: Nero and the wealth
def coin_gold():
    """Nero's aureus in the brand gold (the real coin's light and shade mapped from ink to gold)."""
    if 'cgold' not in V._C:
        from PIL import Image
        q = np.asarray(Image.open(A / 's05_aureus_raw.webp').convert('RGBA')).astype(np.float32); g = q[..., :3] @ np.array((.3, .59, .11), np.float32)
        v = np.clip((g - np.percentile(g, 2)) / (np.percentile(g, 99.5) - np.percentile(g, 2)), 0, 1)
        rgb = np.array((58, 34, 8)) + (np.array((255, 226, 140)) - np.array((58, 34, 8))) * v[..., None] ** 1.15; V._C['cgold'] = to_img(np.dstack([rgb, q[..., 3]]))
    return V._C['cgold']


def coin(c, x, y, d, rot=0., a=1., sh=True):
    img = coin_gold(); c.save(); c.translate(x, y); c.rotate(rot)
    if sh: c.drawCircle(10, 16, d / 2, P((40, 26, 10), .35 * a, MaskFilter=blur(d * .05 + 4)))
    put(c, img, -d / 2, -d / 2, d, d, a); c.drawCircle(0, 0, d / 2 - 1, stroke((120, 80, 16), .6 * a, 2.5)); c.restore()


PILE = [(-150, 40, 0), (-40, 60, 40), (70, 30, 75), (-95, -30, 120), (15, -10, 200), (125, -40, 260), (-30, -95, 310), (80, -110, 15), (-150, -120, 160)]


def scene_nero(c, t):
    c.drawImage(paper(6), 0, 0); c.save(); push(c, t, TB, TC - TB, .035, 1100)
    f = F(nr(780), 250); q = prog(t, TB + .12, .14)
    if q > 0:
        s = 1 + .6 * (1 - eo(q)); w = f.measureText('AD 62'); marker(c, 540 - w / 2 - 22, 540 + w / 2 + 22, 322, 132, eio(prog(t, TB + .3, .3)), 4, NEON, .88)
        c.save(); c.translate(540, 330); c.scale(s, s); c.translate(-540, -330); line(c, 'AD 62', f, 540, 400, INK, clamp(q * 2)); c.restore()
    fm = F(nr(540), 80); rise(c, 'He asks Nero', fm, 540, 560, t, TB + .55); rise(c, 'to take back his wealth.', fm, 540, 664, t, TB + .8)
    ks = spring(t - TB - .25, 12, .6)                                   # Nero's coin lands
    if t > TB + .25: coin(c, 700, 1230 - (1 - ks) * 1400, 470, (1 - ks) * 40)
    line(c, 'AUREUS OF NERO, AD 66–67', F(nr(600, 12), 30), 700, 1520, INK, .75 * prog(t, TB + .7, .3), 4)
    push_ = eio(prog(t, TB + 1.05, .45)); back = eio(prog(t, TB + 2.45, .3)); dx = lerp(-160, 70, push_) - 260 * back  # the pile goes to Nero... and comes back
    for i, (x, y, r) in enumerate(PILE):
        k = spring(t - TB - .35 - i * .04, 14, .6)
        if k > 0: coin(c, 400 + x + dx * (1 + .06 * i * back) - (1 - k) * 700, 1300 + y, 150, r + 30 * back * (i % 3 - 1) - (1 - k) * 200, 1)
    c.restore()
    tq = TB + 2.35; q = prog(t, tq, .12)                              # the stamp
    if q > 0:
        s = 1 + 1.4 * (1 - eo(q)); c.save(); c.translate(540, 900); c.rotate(-5); c.scale(s, s); fb = F(nr(800), 118); w = fb.measureText('Nero refuses.') + 70
        c.drawRect(skia.Rect(-w / 2, -86, w / 2, 70), P((252, 248, 238), .94 * clamp(q * 2))); c.drawRect(skia.Rect(-w / 2, -86, w / 2, 70), stroke(INK, clamp(q * 2), 9)); c.drawRect(skia.Rect(-w / 2 + 14, -72, w / 2 - 14, 56), stroke(INK, .7 * clamp(q * 2), 3))
        line(c, 'Nero refuses.', fb, 0, 30, INK, clamp(q * 2)); c.restore()


def coin_roll(a, b, k):
    """A giant aureus rolls in from the right; everything it has rolled over is the next scene."""
    sf = surf(); c = sf.getCanvas(); R = 640; e = eio(k); cx = lerp(W + R + 40, -R - 40, e)
    c.drawImage(to_img(a), 0, 0); c.save(); c.clipRect(skia.Rect(cx, 0, W + 10, H)); c.drawImage(to_img(b), 0, 0); c.restore()
    c.drawRect(skia.Rect(cx - 30, 0, cx + 30, H), P((40, 26, 10), .25, MaskFilter=blur(30))); coin(c, cx, 960, 2 * R, -math.degrees((cx - W) / R), 1, False)
    return arr(sf)


# ---------------------------------------------------------------- Tacitus: the slips under the door
def slip(c, s, cx, cy, rot, f, a=1., mk=0., seed=1, h=112, pad=40):
    w = f.measureText(s) + pad * 2; r = np.random.default_rng(seed); c.save(); c.translate(cx, cy); c.rotate(rot)
    p = skia.Path(); xs = np.linspace(-w / 2, w / 2, 24); p.moveTo(-w / 2, -h / 2)
    for x in xs: p.lineTo(x, -h / 2 + r.uniform(-2, 2))
    for x in xs[::-1]: p.lineTo(x, h / 2 + r.uniform(-3, 3))
    p.close(); c.save(); c.translate(5, 10); c.drawPath(p, P((40, 26, 10), .4 * a, MaskFilter=blur(10))); c.restore(); c.drawPath(p, P((252, 248, 238), a)); c.drawPath(p, stroke((200, 184, 150), .7 * a, 1.5))
    if mk > 0: marker(c, -w / 2 + pad - 10, w / 2 - pad + 10, 2, h * .58, mk, seed + 7, NEON, .82 * a)
    line(c, s, f, 0, f.getSize() * .3, INK, a); c.restore()


def slide_in(t, t0, side):
    """A slip pushed in from one edge: fast, then a little drag before it stops."""
    u = prog(t, t0, .34); return (1 - eo(u)) * 900 * side, clamp(u * 3)


def scene_tac(c, t):
    c.drawImage(paper(7), 0, 0); c.save(); push(c, t, TC, TD - TC, .03, 1300)
    sc = .62; c.translate(540, 1320); c.scale(sc, sc); c.translate(-540, -1320 - 420); door(c, t, 0., .5 + .3 * math.sin(t * 7)); c.restore()
    rise(c, 'He withdrew.', F(nr(760), 124), 540, 290, t, TC + .12)
    a = eo(prog(t, TC + .45, .3)); line(c, 'TACITUS, ANNALS 14.56', F(nr(600, 12), 34), 540, 380, INK, .85 * a, 5); line(c, 'tr. Church & Brodribb', F(fell(True), 40), 540, 432, (90, 72, 50), a)
    fq = F(fell(), 74)
    for i, (s, y, rot, side, t0) in enumerate((('“…as though weak health', 600, -2, -1, TC + .75), ('or philosophical studies', 740, 1.5, 1, TC + 1.45), ('detained him at home.”', 880, -1, -1, TC + 2.15))):
        dx, al = slide_in(t, t0, side)
        if al > 0: slip(c, s, 540 + dx, y, rot, fq, al, eio(prog(t, TC + 2.75, .35)) if i == 1 else 0, seed=60 + i)


def slit_close(a, b, k):
    """Two dark leaves shut on the scene; the seam glows, then the dark world comes up."""
    sf = surf(); c = sf.getCanvas(); e = ei(clamp(k / .5)); x = 540 * e
    c.drawImage(to_img(a), 0, 0); c.drawRect(skia.Rect(0, 0, x, H), P(VOID)); c.drawRect(skia.Rect(W - x, 0, W, H), P(VOID))
    for xx in (x, W - x): c.drawRect(skia.Rect(xx - 26, 0, xx + 26, H), P((20, 12, 4), .5 * (1 - e), MaskFilter=blur(16)))
    if k > .5: c.drawImage(to_img(b), 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=eio((k - .5) / .5)))
    g = math.sin(math.pi * clamp((k - .35) / .65)); w_ = 4 + 40 * g
    if g > 0: c.drawRect(skia.Rect(540 - w_, 0, 540 + w_, H), P((255, 206, 110), .7 * g, MaskFilter=blur(14 + 30 * g), BlendMode=skia.BlendMode.kPlus)); c.drawRect(skia.Rect(538, 0, 542, H), P((255, 244, 210), g))
    return arr(sf)


# ---------------------------------------------------------------- behind the door: 124 letters
def letter_spots():
    if 'lsp' not in V._C:
        p = text_path('124', F(nr(800), 440), 540, 1290); b = p.getBounds(); r = np.random.default_rng(124); pts = []
        g = 33
        cand = [(x, y) for y in np.arange(b.top() + g / 2, b.bottom(), g * .9) for x in np.arange(b.left() + g / 2, b.right(), g * .78) if p.contains(float(x), float(y))]
        idx = r.choice(len(cand), min(124, len(cand)), replace=False) if len(cand) >= 124 else np.arange(len(cand))
        for i in idx:
            x, y = cand[i]; an = r.uniform(0, 6.28); d = r.uniform(900, 1500)
            pts.append((x + r.uniform(-4, 4), y + r.uniform(-4, 4), r.uniform(-25, 25), 540 + math.cos(an) * d, 1000 + math.sin(an) * d, r.uniform(0, .6), r.uniform(-200, 200)))
        V._C['lsp'] = (p, pts, len(cand))
    return V._C['lsp']


def sheet(c, x, y, rot, s=1., a=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); r = skia.Rect(-19, -24, 19, 24)
    c.drawRect(r, P((252, 246, 230), a)); c.drawRect(r, stroke((120, 96, 60), .7 * a, 1.2))
    for j in range(5): c.drawLine(-12, -14 + j * 7, 12 - 6 * (j == 4), -14 + j * 7, stroke(INK, .5 * a, 1.6))
    c.restore()


def scene_letters(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 50, 31, .8)
    light(c, 540, 1100, 900, .18 + .1 * math.sin(t * 6))
    rise(c, 'Behind that door,', F(nr(540), 88), 540, 330, t, TD + .1, (232, 222, 200)); rise(c, 'he wrote letters.', F(nr(540), 88), 540, 436, t, TD + .3, (232, 222, 200))
    p, pts, n = letter_spots(); tl = TD + .45; tg = TD + 1.45
    for i, (x, y, r0, sx, sy, dl, spin) in enumerate(pts):          # 124 sheets fly in and become the number
        u = eo(prog(t, tl + dl * .7, .55)); g = prog(t, tg - .1, .25)
        if u > 0 and g < 1: sheet(c, lerp(sx, x, u), lerp(sy, y, u), r0 + spin * (1 - u), 1 + .5 * (1 - u), clamp(u * 3) * (1 - g))
    q = prog(t, tg, .16)
    if q > 0:
        hot = math.exp(-(t - tg) * 3.4); s = 1 + .25 * (1 - eo(q)); c.save(); c.translate(540, 1130); c.scale(s, s); c.translate(-540, -1130); light(c, 540, 1130, 760, .5 * hot); neon(c, p, clamp(q * 2), hot, 1 + hot); c.restore()
    rise(c, 'survive.', F(nr(700), 110), 540, 1510, t, tg + .35, (250, 244, 232))
    if t > tg + .1: sparkle(c, 760, 860, 30 * spring(t - tg - .1), 1, (t - tg) * .3)


# ---------------------------------------------------------------- Letter 10
def scene_quote(c, t):
    c.drawImage(void(), 0, 0); L, ar = sen_gold(); hh = 1500 * (1 + .04 * prog(t, TE, 5)); ww = hh * ar; put(c, L, 540 - ww / 2, 1000 - hh / 2, ww, hh, .14 * prog(t, TE + .1, .8)); dust(c, t, 60, 27)
    rise(c, 'To Lucilius:', F(nr(540), 80), 540, 420, t, TE + .15, (226, 214, 190))
    f = F(fell(), 88); t0 = TE + .5; cw = (250, 244, 232)
    words(c, '“…pray for a sound mind', f, 540, 620, t, t0, .07, cw); words(c, 'and for good health,', f, 540, 760, t, t0 + .75, .07, cw)
    words(c, 'first of', f, 540, 900, t, t0 + 1.4, .08, cw); ta = t0 + 1.75; q = prog(t, ta, .16)
    if q > 0:
        hot = math.exp(-(t - ta) * 3.2); s = 1 + 1.0 * (1 - eo(q)); c.save(); c.translate(540, 1040); c.scale(s, s); c.translate(-540, -1040); light(c, 540, 1040, 640, .45 * hot); neon(c, text_path('soul', F(fell(), 190), 540, 1090), clamp(q * 2), hot, 1 + hot); c.restore()
    words(c, 'and then of body.”', f, 540, 1230, t, ta + .55, .07, cw)
    tc = ta + 1.0; sparkle(c, 540, 1316, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'SENECA, LETTER 10', F(nr(600, 12), 33), 540, 1400, (226, 186, 92), a, 5); line(c, 'tr. Richard M. Gummere', F(fell(True), 40), 540, 1454, (190, 168, 128), a)


def slit_open(a, b, k):
    """The dark opens on a crack of light that widens like a door; the paper world is behind it."""
    sf = surf(); c = sf.getCanvas(); e = eio(k); x = 560 * e
    c.drawImage(to_img(b), 0, 0); c.save(); c.clipRect(skia.Rect(0, 0, 540 - x, H)); c.translate(-x * .3, 0); c.drawImage(to_img(a), 0, 0); c.restore()
    c.save(); c.clipRect(skia.Rect(540 + x, 0, W, H)); c.translate(x * .3, 0); c.drawImage(to_img(a), 0, 0); c.restore()
    g = math.sin(math.pi * min(1, k * 1.2))
    for xx in (540 - x, 540 + x): c.drawRect(skia.Rect(xx - 30, 0, xx + 30, H), P((255, 206, 110), .65 * g, MaskFilter=blur(26), BlendMode=skia.BlendMode.kPlus)); c.drawRect(skia.Rect(xx - 2, 0, xx + 2, H), P((255, 244, 210), g))
    return arr(sf)


# ---------------------------------------------------------------- the loop
def scene_loop(c, t):
    """'Resting, or hiding?' over the shut door; then the door opens on him again and the hook is back (frame 0)."""
    c.drawImage(paper(5), 0, 0); op = eio(prog(t, DUR - .5, .42)); back = eio(prog(t, DUR - .36, .3)); out = eio(prog(t, DUR - .6, .22))
    c.save(); push(c, t if op <= 0 else 0., .2, TB, .03, 1200); door(c, t, op, (1 - op) * (.8 + .2 * math.sin(t * 9))); c.restore()
    if back > 0: hook_text(c, back)
    a = (1 - out) * eo(prog(t, TF + .25, .25))
    if a > 0:
        f = F(nr(560), 130); fb = F(nr(800), 150); line(c, 'Resting,', f, 540, 270 + 30 * (1 - a), INK, a)
        w = fb.measureText('or hiding?'); marker(c, 540 - w / 2 - 20, 540 + w / 2 + 20, 412, 110, eio(prog(t, TF + .65, .3)) * (1 - out), 11, NEON, .82); line(c, 'or hiding?', fb, 540, 462 + 30 * (1 - a), INK, a)


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .5: a = door_swing(im(scene_hook, TB - .01), im(scene_nero, t), (t - TB) / .5)
    elif t < TC: a = im(scene_nero, t)
    elif t < TC + .5: a = coin_roll(im(scene_nero, TC), im(scene_tac, t), (t - TC) / .5)
    elif t < TD: a = im(scene_tac, t)
    elif t < TD + .45: a = slit_close(im(scene_tac, TD), im(scene_letters, t), (t - TD) / .45)
    elif t < TE: a = im(scene_letters, t)
    elif t < TE + .3:
        k = eio((t - TE) / .3); a = np.clip(im(scene_letters, t).astype(np.float32) * (1 - k) + im(scene_quote, t).astype(np.float32) * k, 0, 255).astype(np.uint8)
    elif t < TF: a = im(scene_quote, t)
    elif t < TF + .45: a = slit_open(im(scene_quote, TF), im(scene_loop, t), (t - TF) / .45)
    else: a = im(scene_loop, t)
    return shake(a, t, [(.19, 16), *[(q, 5) for q in KNOCK], (TB + .5, 6), (TB + .45, 8), (TB + 2.37, 12), (TC + .5, 6), (TC + .95, 3), (TC + 1.65, 3), (TC + 2.35, 3), (TD + .4, 7), (TD + 1.45, 16), (TE + 2.25, 14), (TF + .3, 6)])


Gm, Eb, Cm, D7, Bb = (49., 98., 146.83, 196., 233.08), (38.89, 77.78, 155.56, 196., 233.08), (65.41, 98., 130.81, 155.56, 196.), (73.42, 110., 146.83, 185., 261.63), (58.27, 116.54, 146.83, 174.61, 233.08)
BED = [(0, TB, Gm, .9), (TB, TC, Eb, 1.), (TC, TD, Cm, 1.), (TD + .5, TE, Bb, .9), (TE, TF, Gm, 1.05), (TF, DUR, D7, .95)]
PULSE = [(0, TB, 4, .7), (TB, TC, 4, .75), (TC, TD, 4, .7), (TE + 1.6, TF, 2, .45), (TF, DUR, 2, .7)]
CUES = [(0., 'hit_soft', 1.), (0., 'boom', .6), (.06, 'whoosh', .35, .7), (.19, 'slam', 1.25), (.21, 'bolt', .5),
        *[(q, 'knock', .9, .95 + .05 * i) for i, q in enumerate(KNOCK)], (2.25, 'flame', .3, .8), (2.3, 'shimmer', .1),
        (TB - .05, 'whoosh_low', .45, .8), (TB + .15, 'swing', .5), (TB + .12, 'punch', .7), (TB + .3, 'glass', .3, .8), (TB + .55, 'coin', .5, .7), (TB + .6, 'drop', .3, .7),
        *[(TB + .4 + i * .04, 'coin', .16, .9 + .05 * i) for i in range(9)], (TB + 1.05, 'paper', .3, .8), (TB + 1.15, 'roll', .35), (TB + 2.35, 'stamp', 1.1), (TB + 2.45, 'roll', .45, 1.2), (TB + 2.5, 'coin', .3, 1.3),
        (TC - .02, 'roll', .55, .8), (TC + .2, 'whoosh', .3, .7), (TC + .47, 'coin', .4, .6), (TC + .12, 'tap', .35),
        (TC + .75, 'slide', .6), (TC + 1.45, 'slide', .6, 1.1), (TC + 2.15, 'slide', .6, .95), (TC + 2.75, 'marker', .32), (TC + 1.0, 'knock', .25, .9),
        (TD + .05, 'whoosh_low', .5, .8), (TD + .22, 'slam', .8, .85), (TD + .3, 'shimmer', .12),
        *[(TD + .45 + j * .05, 'paper', .1 + .005 * j, .8 + .04 * j) for j in range(14)], (TD + 1.44, 'boom', 1.1), (TD + 1.45, 'hit_big', 1.2, .85), (TD + 1.46, 'bell', .45, .8), (TD + 1.55, 'shimmer', .16), (TD + 1.8, 'tap', .3),
        (TE + .05, 'whoosh_low', .25, .8), (TE + .5, 'ink', .25, .8), (TE + 1.25, 'ink', .22, .9), (TE + 2.24, 'boom', 1.1), (TE + 2.25, 'hit_soft', 1.1), (TE + 2.25, 'bell', .42, .95), (TE + 2.3, 'shimmer', .14), (TE + 3.25, 'glass2', .25, 1.2),
        (TF + .05, 'swing', .45, 1.1), (TF + .25, 'shimmer', .2), (TF + .65, 'marker', .3), (DUR - .5, 'swing', .4, .9), (DUR - .2, 'whoosh', .3, .8), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s05_closed_door', frame, DUR, 's05_closed_door')
