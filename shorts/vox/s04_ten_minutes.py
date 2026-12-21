"""Short 4: 'Alone for 10 minutes. Phone out by minute 1.' (Crates and the young man on the road, Seneca, Letter 10.1).
Bridge Short for the long f08_alone. Object: a bronze hand mirror, 470-450 BC (Art Institute of Chicago 103304, CC0).
New transitions for the Shorts: screen_fill (the phone screen grows into the next scene), mirror_iris (the next scene
opens inside the mirror's disc), pull_down (the page is yanked down) and flare (the gold mirror flashes back to paper)."""
import vox as V
from vox import *

DUR = 18.6
TB, TC, TD, TE, TF = 3.4, 7.1, 10.6, 12.0, 16.3          # road, dialogue, dark, quote, loop
PHX, PHY, PW, PH_ = 540, 1060, 430, 820                    # the phone
SCR = (PHX - PW / 2 + 26, PHY - PH_ / 2 + 70, PHX + PW / 2 - 26, PHY + PH_ / 2 - 70)
NOTI = [.55, .9, 1.25, 1.6, 1.95, 2.3, 2.65]               # one more notification each beat (the pattern)


def im(fn, *a):
    sf = surf(); fn(sf.getCanvas(), *a); return arr(sf)


def push(c, t, t0, d, z=.04, cy=960):
    k = 1 + z * eio(prog(t, t0, d)); c.translate(540, cy); c.scale(k, k); c.translate(-540, -cy)


def phone(c, t, on):
    """An ink-drawn phone. Lit, its screen is warm gold with a clock that counts the minutes alone and notifications
    that pile up on the beat."""
    x0, y0, x1, y1 = PHX - PW / 2, PHY - PH_ / 2, PHX + PW / 2, PHY + PH_ / 2
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 14, y0 + 26, x1 + 14, y1 + 26), 64, 64), P((40, 26, 10), .34, MaskFilter=blur(30)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 64, 64), P(INK))
    s = skia.Rect(*SCR); rr = skia.RRect.MakeRectXY(s, 30, 30)
    c.drawRRect(rr, P((34, 27, 20)))
    if on > 0:
        g = skia.GradientShader.MakeLinear([skia.Point(0, s.top()), skia.Point(0, s.bottom())], [C((255, 226, 150), on).toColor(), C((232, 172, 60), on).toColor(), C((150, 92, 20), on).toColor()], [0, .45, 1])
        c.drawRRect(rr, skia.Paint(Shader=g, AntiAlias=True)); light(c, PHX, PHY - 120, 700, .32 * on)
        sec = int(min(59, max(0, (t - .2) * 17)))                     # the clock of the time alone: 0:00 -> 0:5x
        line(c, f'0:{sec:02d}', F(nr(300, 72), 150), PHX, s.top() + 190, INK, .92 * on)
        line(c, 'alone', F(fell(True), 46), PHX, s.top() + 250, INK, .7 * on)
        n = sum(t > q for q in NOTI)
        for i in range(n):                                            # newest on top, each lands with a little drop
            k = eo(prog(t, NOTI[n - 1 - i], .16)) if i == 0 else 1; y = s.top() + 300 + i * 92 - (1 - k) * 40
            if y > s.bottom() - 70: break
            r = skia.RRect.MakeRectXY(skia.Rect(s.left() + 22, y, s.right() - 22, y + 76), 18, 18); c.drawRRect(r, P((252, 246, 230), .9 * on * k))
            c.drawCircle(s.left() + 62, y + 38, 18, P(INK, .8 * on * k)); c.drawRoundRect(skia.Rect(s.left() + 96, y + 22, s.right() - 70 - 40 * (i % 3), y + 34), 6, 6, P(INK, .55 * on * k)); c.drawRoundRect(skia.Rect(s.left() + 96, y + 46, s.right() - 140 - 30 * (i % 2), y + 56), 5, 5, P(INK, .3 * on * k))
        if n:                                                         # badge
            b = spring(t - NOTI[n - 1], 18, .5); c.drawCircle(x1 - 18, y0 + 18, 44 * (.8 + .2 * b), P(NEON)); c.drawCircle(x1 - 18, y0 + 18, 44 * (.8 + .2 * b), stroke(INK, .9, 4)); line(c, str(n), F(nr(780), 54), x1 - 18, y0 + 37, INK)
    c.drawRoundRect(skia.Rect(PHX - 60, y0 + 30, PHX + 60, y0 + 44), 7, 7, P((60, 50, 40)))


def scene_hook(c, t, on=None):
    c.drawImage(paper(4), 0, 0); push(c, t, 0, TB, .03, 900)
    on = (eo(prog(t, .16, .06)) if t < 9 else 1.) if on is None else on
    f = F(nr(560), 84); fb = F(nr(800), 84)
    s1, s2 = 'Alone for ', '10 minutes.'; w1, w2 = f.measureText(s1), fb.measureText(s2); x = 540 - (w1 + w2) / 2
    marker(c, x + w1 - 14, x + w1 + w2 + 10, 268, 86, 1., 7, NEON, .82); left(c, s1, f, x, 296, INK); left(c, s2, fb, x + w1, 296, INK)
    s3, s4 = 'Phone out by ', 'minute 1.'; w3, w4 = f.measureText(s3), fb.measureText(s4); x = 540 - (w3 + w4) / 2
    left(c, s3, f, x, 410, INK); left(c, s4, fb, x + w3, 410, INK)
    phone(c, t, on)


def screen_fill(a, b, k):
    """The phone screen grows until it is the whole frame, and the next scene is inside it."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); e = eio(k); x0, y0, x1, y1 = SCR
    r = skia.Rect(lerp(x0, -40, e), lerp(y0, -40, e), lerp(x1, W + 40, e), lerp(y1, H + 40, e)); rr = skia.RRect.MakeRectXY(r, 30 * (1 - e), 30 * (1 - e))
    c.drawRRect(rr, P((255, 236, 180), 1)); c.save(); c.clipRRect(rr, True); z = .6 + .4 * e; c.translate(540, 960); c.scale(z, z); c.translate(-540, -960)
    c.drawImage(to_img(b), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=clamp(k * 1.8))); c.restore(); light(c, r.centerX(), r.centerY(), 900, .45 * math.sin(math.pi * k))
    return arr(sf)


def mirrorK(): return cut(A / 'mirror_cut_raw.webp', hatch=.45, contrast=1.05, gamma=.85)


MX, MY, MH = 540, 1180, 760                                # where the mirror lands


def road(c, t, a=1.):
    """An empty road drawn in ink: two edges running to a vanishing point, milestones on the side."""
    vx, vy = 540, 820
    for sx in (-260, 1340):
        p = skia.Path(); p.moveTo(sx, 1920); p.lineTo(vx + (sx - 540) * .02, vy); c.drawPath(p, stroke(INK, .7 * a, 5))
    for i in range(7):
        u = (i / 7 + (t * .08) % (1 / 7)) ** 1.8; y = lerp(vy, 1920, u); w = lerp(4, 70, u); c.drawLine(540 - w * .1, y, 540 + w * .1, y + w * .9, stroke(INK, .35 * a, 2 + 6 * u))
    c.drawLine(80, vy, 1000, vy, stroke(INK, .3 * a, 2))


def scene_road(c, t):
    c.drawImage(paper(11), 0, 0); push(c, t, TB, TC - TB, .04, 1100); road(c, t, .5)
    line(c, 'BRONZE HAND MIRROR, 470–450 BC', F(nr(600, 12), 30), 540, 1720, INK, .75 * prog(t, TB + .9, .3), 4)
    ks = spring(t - TB - .35, 11, .62); c.drawOval(skia.Rect(MX - 330, MY + 330, MX + 330, MY + 400), P((40, 26, 10), .2 * clamp(ks), MaskFilter=blur(26)))
    if t > TB + .35: put_cut(c, mirrorK(), MX, MY - (1 - ks) * 1500, MH, (1 - ks) * 18 + .7 * math.sin(t * 1.3))
    f = F(nr(540), 78); rise(c, 'c. 300 BC. An empty road.', f, 540, 330, t, TB + .1)
    rise(c, 'A philosopher, Crates,', f, 540, 440, t, TB + .5); rise(c, 'sees a young man', f, 540, 540, t, TB + 1.0)
    fb = F(nr(800), 140); q = prog(t, TB + 1.4, .15)
    if q > 0:
        s = 1 + .7 * (1 - eo(q)); w = fb.measureText('alone.'); marker(c, 540 - w / 2 - 18, 540 + w / 2 + 18, 650, 96, eio(prog(t, TB + 1.55, .25)), 9, NEON, .85)
        c.save(); c.translate(540, 650); c.scale(s, s); c.translate(-540, -650); line(c, 'alone.', fb, 540, 696, INK, clamp(q * 2)); c.restore()


def mirror_iris(a, b, k):
    """The next scene opens inside the mirror's disc, which grows past the frame."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); e = ei(k) if k < .5 else eio(k); r = lerp(MH * .42, 1300, e); cy = lerp(MY - 40, 960, e)
    c.drawCircle(MX, cy, r + 14, P((255, 230, 160), .9 * (1 - e))); c.save(); p = skia.Path(); p.addCircle(MX, cy, r); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); c.restore()
    return arr(sf)


def scene_talk(c, t):
    c.drawImage(paper(13), 0, 0); push(c, t, TC, TD - TC, .035, 900)
    f = F(nr(560), 96); rise(c, 'He asks what he is', f, 540, 300, t, TC + .1); rise(c, 'doing all alone.', f, 540, 410, t, TC + .25)
    fq = F(fell(), 92); drop_note(c, '“I am communing', 540, 760, -3, fq, t, TC + .85, seed=4, h=124); drop_note(c, 'with myself.”', 560, 900, 2, fq, t, TC + 1.15, seed=6, h=124)
    rise(c, 'says the young man.', F(fell(True), 70), 540, 1070, t, TC + 1.5, (90, 72, 50))
    if t > TC + 1.9:                                                   # Crates looks at him: the mirror, small, turning on its stand
        k = spring(t - TC - 1.9, 12, .7); put_cut(c, mirrorK(), 540, 1430 + (1 - k) * 300, 420 * clamp(k), 3 * math.sin(t * 1.1))
    rise(c, 'A long look.', F(nr(560), 80), 540, 1760, t, TC + 2.4, INK)


def pull_down(a, b, k):
    """The page is yanked down out of the frame; the dark is underneath."""
    sf = surf(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); e = ei(k) if k < .6 else 1 - (1 - k) * .4 / .4 * 0
    y = (H + 200) * ei(k); c.save(); c.translate(0, y); c.rotate(2.5 * k); c.drawRect(skia.Rect(-20, -40, W + 20, 20), P((10, 6, 2), .6, MaskFilter=blur(30))); c.drawImage(to_img(a), 0, 0); c.restore()
    return arr(sf)


def goldmirror():
    if 'gmirror' not in V._C:
        from PIL import Image
        q = np.asarray(Image.open(A / 'mirror_cut_raw.webp').convert('RGBA')).astype(np.float32); g = q[..., :3] @ np.array((.3, .59, .11), np.float32); v = np.clip((g - np.percentile(g, 3)) / (np.percentile(g, 99) - np.percentile(g, 3)), 0, 1)
        rgb = np.array((20, 12, 4)) + (np.array((250, 196, 90)) - np.array((20, 12, 4))) * v[..., None] ** 1.3; V._C['gmirror'] = (to_img(np.dstack([rgb, q[..., 3]])), q.shape[1] / q.shape[0])
    return V._C['gmirror']


def scene_dark(c, t):
    c.drawImage(void(), 0, 0); dust(c, t, 60, 24)
    L, ar = goldmirror(); hh = 1100 * (1 + .04 * prog(t, TD, 6)); ww = hh * ar; put(c, L, 540 - ww / 2, 1010 - hh / 2, ww, hh, .16 * prog(t, TD + .1, .8) + .22 * eio(prog(t, TD + 3.4, .8)))
    sw = prog(t, TD + 3.4, .9)
    if 0 < sw < 1: c.save(); c.rotate(-18); g = skia.GradientShader.MakeLinear([skia.Point(-300 + 1700 * sw, 0), skia.Point(-60 + 1700 * sw, 0)], [C((255, 220, 140), 0).toColor(), C((255, 220, 140), .22).toColor(), C((255, 220, 140), 0).toColor()]); c.drawRect(skia.Rect(-600, -400, 1700, 2400), skia.Paint(Shader=g, BlendMode=skia.BlendMode.kPlus)); c.restore()
    for i, ts in enumerate((TD + 4.4, TD + 4.9)): sparkle(c, (380, 720)[i], (1500, 1560)[i], 26 * spring(t - ts), clamp((t - ts) * 5), (t - ts) * .3)
    rise(c, 'Crates answers:', F(nr(540), 86), 540, 420, t, TD + .2, (226, 214, 190))
    f = F(fell(), 100); t0 = TD + .7
    words(c, '“Pray be careful, then…', f, 540, 640, t, t0, .08, (250, 244, 232)); words(c, 'you are communing', f, 540, 800, t, t0 + .5, .08, (250, 244, 232))
    words(c, 'with a', f, 540, 960, t, t0 + .85, .08, (250, 244, 232)); ta = t0 + 1.05; q = prog(t, ta, .16)
    if q > 0:
        hot = math.exp(-(t - ta) * 3.2); s = 1 + 1.1 * (1 - eo(q)); c.save(); c.translate(540, 1110); c.scale(s, s); c.translate(-540, -1110); light(c, 540, 1100, 800, .5 * hot); neon(c, text_path('bad man!”', F(fell(), 196), 540, 1170), clamp(q * 2), hot, 1 + hot); c.restore()
    tc = ta + .55; sparkle(c, 540, 1300, 28 * spring(t - tc), clamp((t - tc) * 5), (t - tc) * .25); a = eo(prog(t, tc + .05, .3))
    line(c, 'CRATES, IN SENECA, LETTER 10', F(nr(600, 12), 33), 540, 1386, (226, 186, 92), a, 5); line(c, 'tr. Richard M. Gummere', F(fell(True), 40), 540, 1440, (190, 168, 128), a)


def scene_loop(c, t):
    """'Who's in the room with you?' over the hook; the phone goes dark again and the timer resets: frame 0."""
    back = eio(prog(t, DUR - .5, .45)); scene_hook(c, 0., on=0.)
    if back < 1:
        a = (1 - back) * eo(prog(t, TF + .3, .25)); c.drawRect(skia.Rect(0, 0, W, H), P(CREAM, .86 * a))
        line(c, 'Who’s in the room', F(nr(700), 116), 540, 820 + 30 * (1 - a), INK, a); line(c, 'with you?', F(nr(800), 150), 540, 990 + 30 * (1 - a), INK, a)
        w = F(nr(800), 150).measureText('with you?'); marker(c, 540 - w / 2 - 20, 540 + w / 2 + 20, 944, 110, eio(prog(t, TF + .7, .3)) * (1 - back), 11, NEON, .8)


def flare(a, b, k):
    """The gold mirror flashes and the paper comes back."""
    w = math.sin(math.pi * k) ** 1.5; m = eio(k)
    return np.clip(a.astype(np.float32) * (1 - m) + b.astype(np.float32) * m + w * np.array((255, 220, 150), np.float32) * .85, 0, 255).astype(np.uint8)


def frame(t):
    t = min(t, DUR)
    if t < TB: a = im(scene_hook, t)
    elif t < TB + .45: a = screen_fill(im(scene_hook, TB - .01), im(scene_road, t), (t - TB) / .45)
    elif t < TC: a = im(scene_road, t)
    elif t < TC + .5: a = mirror_iris(im(scene_road, TC), im(scene_talk, t), (t - TC) / .5)
    elif t < TD: a = im(scene_talk, t)
    elif t < TD + .35: a = pull_down(im(scene_talk, TD), im(scene_dark, t), (t - TD) / .35)
    elif t < TF: a = im(scene_dark, t)
    elif t < TF + .4: a = flare(im(scene_dark, t), im(scene_loop, t), (t - TF) / .4)
    else: a = im(scene_loop, t)
    return shake(a, t, [(.17, 7), *[(q, 3) for q in NOTI], (1.95, 4), (TB + .42, 10), (TB + 1.42, 9), (TC + .85, 6), (TC + 1.15, 6), (TD + .32, 9), (TD + 1.75, 18), (TF + .2, 8)])


Fm, Db, Bbm, C7, Ab = (43.65, 87.31, 130.81, 174.61, 207.65), (69.30, 103.83, 138.59, 174.61, 207.65), (58.27, 116.54, 138.59, 174.61, 233.08), (65.41, 98., 130.81, 164.81, 233.08), (51.91, 103.83, 130.81, 155.56, 207.65)
BED = [(0, TB, Fm, .9), (TB, TC, Db, 1.), (TC, TD, Bbm, 1.), (TD + .9, TF, Fm, 1.05), (TF, DUR, C7, .95)]
PULSE = [(0, TB, 4, .7), (TB, TC, 4, .7), (TC, TD, 4, .75), (TD + 1.8, TF, 4, .4), (TF, DUR, 2, .7)]
CUES = [(0., 'hit_soft', 1.2), (0., 'boom', .7), (.16, 'toggle', .7, .8), (.17, 'glass', .5, 1.3), *[(q, 'pop', .45, 1. + .05 * i) for i, q in enumerate(NOTI)], *[(q + .02, 'tick2', .3, 1.1) for q in NOTI],
        (1.9, 'ink', .4, .9), (2.05, 'tap', .4), (TB - .05, 'riser2', .3), (TB + .1, 'whoosh', .4, .9), (TB + .2, 'glass2', .3, .8), (TB + .42, 'hit_soft', 1.), (TB + .44, 'paper_land', .6, .7), (TB + .4, 'drop', .4, .8),
        (TB + 1.42, 'punch', .8), (TB + 1.55, 'marker', .3), (TC + .05, 'route', .3, .9), (TC + .3, 'glass', .3, .7), (TC + .85, 'paper_land', .55), (TC + 1.15, 'paper_land', .5, 1.1), (TC + 1.9, 'drop', .3, .7), (TC + 2.4, 'tap', .35),
        (TD + .02, 'whoosh_low', .5, .8), (TD + .3, 'paper_land', .4, .6), (TD + .7, 'tap', .3, .8), (TD + 1.74, 'boom', 1.2), (TD + 1.75, 'hit_big', 1.2, .85), (TD + 1.76, 'bell', .45, .8), (TD + 1.85, 'shimmer', .16),
        (TD + 2.3, 'tap', .35), (TD + 3.4, 'whoosh_low', .25, .8), (TD + 3.5, 'shimmer', .12), (TD + 4.4, 'glass2', .25, 1.2), (TD + 4.9, 'glass2', .22, 1.4), (TF + .05, 'glass', .45, .9), (TF + .2, 'hit_soft', .8), (TF + .7, 'marker', .3), (DUR - .5, 'whoosh', .3, .9), (DUR - .02, 'suck', .4)]

if __name__ == '__main__': run('s04_ten_minutes', frame, DUR, 's04_ten_minutes')
