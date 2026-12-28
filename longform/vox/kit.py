"""Props, worlds and transitions for the Vox x Steadfast long videos (16:9). Every prop is drawn once here and reused by
any film: the stone weight (the thing you carry), the gold star, the wheel of Fortune, the balance, stelae, envelopes,
tags, the phone, museum cut-outs on paper or in gold."""
import math
import cv2, numpy as np, skia
import voxh as H_
from voxh import *
from voxh import _K
from vox import cut as _cut
STONE = (206, 192, 164); GOLD2 = (226, 178, 52); DIM = (150, 144, 138); BLK = (12, 8, 4)


def cached(k, f):
    if k not in _K: _K[k] = f()
    return _K[k]


def sheet_bg(seed=1): sf = S(); c = sf.getCanvas(); c.drawImage(cached(('pi', seed), lambda: to_img(paper_h(seed))), 0, 0); return sf, c
def dark_bg(cx=CX, cy=CY, warm=1.): sf = S(); c = sf.getCanvas(); c.drawImage(void_h(cx, cy, warm), 0, 0); return sf, c
def cam(c, z=1., x=CX, y=CY, rot=0.): c.translate(CX, CY); c.rotate(rot); c.scale(z, z); c.translate(-x, -y)


def sticker(name, gamma=.95, hatch=.28, contrast=1., border=25): return _cut(A2 / f'{name}.webp', gamma=gamma, hatch=hatch, contrast=contrast, border=border)


def goldcut(name, gamma=1.12, hatch=.36, foot=0., crop=1., clahe=3.):
    """A museum object as gold light on black, with alpha."""
    def mk():
        from PIL import Image
        im = np.asarray(Image.open(A2 / f'{name}.webp').convert('RGBA')).astype(np.float32); im = im[:int(im.shape[0] * crop)]; g = im[..., :3] @ np.array((.3, .59, .11), np.float32); al = im[..., 3] / 255; g8 = cv2.createCLAHE(clahe, (6, 6)).apply(np.clip(g, 0, 255).astype(np.uint8)).astype(np.float32); lo, hi = np.percentile(g8[al > .5], (2, 99.3)); v = np.clip((g8 - lo) / (hi - lo), 0, 1) ** gamma; h, w = v.shape
        if hatch: yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); s = cv2.GaussianBlur(v, (0, 0), 8); ln = .5 + .5 * np.sin((yy * .92 + xx * .38) * 2 * math.pi / 8 + s * 22); ink = np.clip((np.clip(1.1 - v * 1.25, 0, 1) - ln) * 4 + .5, 0, 1); v = np.clip(v * (1 - hatch) + (1 - ink) * hatch * (.3 + .7 * v), 0, 1)
        col = golden(v)
        if foot: yy = np.mgrid[0:h, 0:w][0]; al = al * np.clip((h - yy) / (h * foot), 0, 1)
        return to_img(np.dstack([col, al * 255])).withDefaultMipmaps(), w, h
    return cached(('gold', name, hatch, crop), mk)


def golden(v):
    g = np.clip(v, 0, 1)[..., None]; return np.where(g < .55, np.array((16, 10, 4)) + (np.array((176, 116, 34)) - np.array((16, 10, 4))) * (g / .55), np.array((176, 116, 34)) + (np.array((255, 240, 196)) - np.array((176, 116, 34))) * ((g - .55) / .45))


def goldpic(path, gamma=1.1, clahe=2., crop=None, size=None, vignette=.9, lo=1, hi=99.3, invert=False, disc_=None):
    """A painting or print as gold light on black; line prints can be inverted (gold lines)."""
    def mk():
        g = cv2.imread(str(A2 / path), 0)
        if crop: h, w = g.shape; g = g[int(crop[1] * h):int(crop[3] * h), int(crop[0] * w):int(crop[2] * w)]
        if size: g = cv2.resize(g, None, fx=size, fy=size, interpolation=cv2.INTER_CUBIC)
        if clahe: g = cv2.createCLAHE(clahe, (8, 8)).apply(g)
        g = g.astype(np.float32); a, b = np.percentile(g, (lo, hi)); v = np.clip((g - a) / (b - a), 0, 1); v = (1 - v) if invert else v; v = v ** gamma; h, w = v.shape; al = np.ones_like(v)
        if vignette: yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); al = np.clip(1.35 - vignette * 2.1 * np.sqrt((xx / w - .5) ** 2 + (yy / h - .5) ** 2), 0, 1) ** 1.3
        if disc_: yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); al = al * np.clip((disc_[2] * w - np.hypot(xx - disc_[0] * w, yy - disc_[1] * h)) / (disc_[3] * w), 0, 1)
        return to_img(np.dstack([golden(v), (al * (np.clip(v * 1.6, 0, 1) if invert else np.clip(v * 9, 0, 1))) * 255])).withDefaultMipmaps(), w, h
    return cached(('gp', path, gamma, crop, invert, vignette), mk)


def lay(c, G, x, y, hh, rot=0., a=1., sx=1., blend=None):
    im, w, h = G[:3]; ww = hh * w / h; p = skia.Paint(Alphaf=clamp(a))
    if blend: p.setBlendMode(blend)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sx, 1); c.drawImageRect(im, skia.Rect(-ww / 2, -hh / 2, ww / 2, hh / 2), LIN, p); c.restore(); return ww


def print_on(c, path, x, y, ww, rot=0., a=1., frame=16, **k):
    """An etching lying on the table: print paper, shadow, plate line."""
    im, iw, ih, _ = engraving(path, **k); hh = ww * ih / iw; c.save(); c.translate(x, y); c.rotate(rot); r = skia.Rect(-ww / 2, -hh / 2, ww / 2, hh / 2); c.drawRect(skia.Rect(-ww / 2 + 4, -hh / 2 + 16, ww / 2 + 16, hh / 2 + 32), P((40, 26, 10), .45 * a, MaskFilter=blur(17))); c.drawRect(skia.Rect(-ww / 2 - frame, -hh / 2 - frame, ww / 2 + frame, hh / 2 + frame), P((251, 246, 234), a)); c.drawImageRect(im, r, LIN, skia.Paint(Alphaf=a)); c.drawRect(r, P((240, 222, 180), a, BlendMode=skia.BlendMode.kMultiply)); c.drawRect(r, stroke(INK, .9 * a, 2.4)); c.restore(); return hh


def inkart(path, crop=None, size=1., gain=3.2, floor=.10, sig=30):
    """The lines of an old drawing, lifted off their toned paper (ink with alpha)."""
    def mk():
        g = cv2.imread(str(A2 / path), 0); h, w = g.shape
        if crop: g = g[int(crop[1] * h):int(crop[3] * h), int(crop[0] * w):int(crop[2] * w)]
        if size != 1: g = cv2.resize(g, None, fx=size, fy=size, interpolation=cv2.INTER_CUBIC)
        g = g.astype(np.float32); r = g / (cv2.GaussianBlur(g, (0, 0), sig) + 1); a = np.clip((1 - r - floor) * gain, 0, 1); h, w = a.shape; return to_img(np.dstack([np.full((h, w, 3), INK, np.float32), a * 255])).withDefaultMipmaps(), w, h
    return cached(('ia', path, crop, size), mk)


def tint(c, img, rect, rgb, a=1.): c.drawImageRect(img, rect, LIN, skia.Paint(ColorFilter=skia.ColorFilters.Blend(C(rgb, 1).toColor(), skia.BlendMode.kSrcIn), Alphaf=a))


def sheet(c, x, y, w, h, rot=0., a=1., rgb=(250, 245, 232), edge=True, sh=1.):
    """A sheet centred on (x, y). Leaves the canvas inside its own coordinates: call c.restore() when done."""
    c.save(); c.translate(x, y); c.rotate(rot); c.drawRect(skia.Rect(-w / 2 + 6, -h / 2 + 18, w / 2 + 14, h / 2 + 30), P((40, 26, 10), .42 * a * sh, MaskFilter=blur(20))); c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), P(rgb, a))
    if edge: c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), stroke((206, 190, 160), .7 * a, 1.6))


def pstar(c, x, y, r, a=1., rot=0., life=1., sh=True):
    """The star on paper: ink edge, gold body, hot heart. life 0 = cold stone."""
    if a <= 0 or r <= 0: return
    if sh: sparkle(c, x + r * .06, y + r * .12, r * 1.15, .35 * a, rot, (40, 26, 10), False)
    if life > .05: c.drawCircle(x, y, r * .95, P((236, 170, 40), .55 * a * life, MaskFilter=blur(r * .38)))
    for q, col in ((1.16, INK), (1., mix((170, 158, 134), (232, 172, 36), life)), (.5, mix((206, 196, 172), (255, 246, 212), life))): sparkle(c, x, y, r * q, a, rot, col, False)


def dstar(c, x, y, r, a=1., rot=0., life=1.):
    if a <= 0 or r <= 0: return
    light(c, x, y, r * 5.2, .5 * life * a); sparkle(c, x, y, r, a, rot, mix((92, 80, 62), HI, life), life > .25)
    if life > .4: c.drawCircle(x, y, r * .16, P((255, 255, 246), a * life))


def weight(c, x, y, s=1., rot=0., life=1., dark=False, a=1., tag=None):
    """A Roman market weight: a stone with an iron ring, our star cut into it. (x, y) is where it stands."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    b = skia.Path(); b.moveTo(-86, 0); b.cubicTo(-150, -34, -146, -150, -84, -176); b.cubicTo(-50, -190, 50, -190, 84, -176); b.cubicTo(146, -150, 150, -34, 86, 0); b.close(); ln, body = ((232, 184, 84), (30, 22, 13)) if dark else (INK, (232, 222, 198))
    if not dark: c.drawOval(skia.Rect(-128, -16, 152, 30), P((40, 26, 10), .5, MaskFilter=blur(12)))
    elif life > .02: light(c, 0, -90, 330, .34 * life)
    h = skia.Path(); h.addArc(skia.Rect(-62, -268, 62, -144), 152, 236); c.drawPath(h, stroke(ln, 1, 25)); c.drawPath(h, stroke((70, 52, 24) if dark else (120, 108, 90), 1, 15)); c.drawPath(h, stroke((255, 226, 150) if dark else (236, 226, 204), .55, 3)); c.drawPath(b, P(body)); c.save(); c.clipPath(b, skia.ClipOp.kIntersect, True)
    for i in range(15): u = i / 14; c.drawLine(40 + 110 * u, -190, 4 + 160 * u, 6, stroke(ln, (.08 + .42 * u) * (.7 if dark else 1), 2.1))
    for i in range(8): y0 = -6 - i * 7; c.drawLine(-120, y0, 130, y0 + 2, stroke(ln, .34 - .035 * i, 2))
    c.restore(); c.drawPath(b, stroke(ln, 1, 5)); r = 58
    if dark: dstar(c, -8, -92, r, 1, 0, life)
    else: sparkle(c, -8, -92, r * 1.18, 1, 0, INK, False); sparkle(c, -8, -92, r, 1, 0, mix((176, 166, 144), (232, 172, 36), life), False); sparkle(c, -8, -92, r * .5, 1, 0, mix((206, 196, 172), (255, 246, 212), life), False)
    if a < 1: c.restore()
    c.restore()


def impact(c, x, y, q, s=1., dark=False, seed=3):
    """What a heavy thing does to the floor: cracks, ring, grit. q = seconds since it landed."""
    if q < 0: return
    r = np.random.default_rng(seed); ln = (226, 178, 70) if dark else INK; k = eo(clamp(q / .22)); hold = 1 if not dark else 1 - .55 * clamp(q / 4)
    for i in range(9):
        an = math.pi * (i + .5) / 9 + r.normal(0, .1); L = r.uniform(120, 300) * s; p = skia.Path(); x0, y0 = x + 100 * s * math.cos(an), y + 12 * s * math.sin(an); p.moveTo(x0, y0)
        for j in range(4): x0 += L / 4 * math.cos(an) * k; y0 += L / 4 * math.sin(an) * .34 * k + r.normal(0, 5) * k; p.lineTo(x0 + r.normal(0, 8) * k, y0)
        c.drawPath(p, stroke(ln, .75 * hold, 3.4 * s))
    if q < .6: u = q / .6; c.drawOval(skia.Rect(x - 130 * s - 420 * s * eo(u), y - 18 - 60 * s * eo(u), x + 130 * s + 420 * s * eo(u), y + 18 + 60 * s * eo(u)), stroke(ln if not dark else (255, 220, 130), .6 * (1 - u), 5))
    if q < 1.1:
        for _ in range(40):
            an, v, z = r.uniform(math.pi * 1.04, math.pi * 1.96), r.uniform(120, 620) * s, r.uniform(2, 6.5); xx, yy = x + math.cos(an) * (80 * s + v * q), y + math.sin(an) * v * q * .8 + 700 * q * q
            if yy < y + 30: c.drawCircle(xx, yy, z, P(ln if not dark else (255, 214, 120), (1 - q / 1.1)))


def stele(c, x, y, w, h, name, f, t, t0, sub=None):
    """A gravestone that rises out of the ground at t0, (x, y) is the middle of its foot."""
    k = spring(t - t0, 11, .78) if t > t0 else 0
    if k <= 0: return
    c.save(); c.clipRect(skia.Rect(x - w, y - h * 1.7, x + w, y + 6)); c.translate(x, y + (1 - min(k, 1.04)) * h * 1.3); p = skia.Path(); p.moveTo(-w / 2, 0); p.lineTo(-w / 2, -h); p.lineTo(-w * .56, -h); p.lineTo(-w * .56, -h - 22); p.lineTo(0, -h - w * .30); p.lineTo(w * .56, -h - 22); p.lineTo(w * .56, -h); p.lineTo(w / 2, -h); p.lineTo(w / 2, 0); p.close(); sh = skia.Path(p); sh.offset(16, 8); c.drawPath(sh, P((40, 26, 10), .45, MaskFilter=blur(14))); c.drawPath(p, P((236, 227, 206))); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for i in range(18): u = i / 17; c.drawLine(w * (.18 + .42 * u), -h * 1.4, w * (.02 + .52 * u), 4, stroke(INK, .05 + .36 * u, 2))
    for i in range(7): c.drawLine(-w, -4 - i * 8, w, -2 - i * 8, stroke(INK, .34 - .045 * i, 2))
    c.restore(); c.drawPath(p, stroke(INK, 1, 5)); c.drawLine(-w * .5, -h, w * .5, -h, stroke(INK, .9, 3)); c.drawRect(skia.Rect(-w * .39, -h * .9, w * .39, -h * .30), stroke(INK, .6, 2.4)); pstar(c, 0, -h - w * .10, 17, 1, 0, 0, False)
    for i, s_ in enumerate(name.split('|')): line(c, s_, f, 0, -h * .64 + i * f.getSize() * 1.06, INK, 1)
    c.restore()


def wheel(c, x, y, r, an, a=1., rgb=INK, gold=0.):
    """The wheel of Fortune: rim, eight spokes, hub, engraver's ticks."""
    c.save(); c.translate(x, y); c.rotate(math.degrees(an)); c.drawCircle(8, 16, r, P((40, 26, 10), .16 * a, Style=skia.Paint.kStroke_Style, StrokeWidth=r * .17, MaskFilter=blur(12)))
    c.drawCircle(0, 0, r * .93, P(mix((236, 227, 206), GOLD2, gold), a, Style=skia.Paint.kStroke_Style, StrokeWidth=r * .14)); [c.drawCircle(0, 0, q * r, stroke(rgb, a, 5 if q > .9 else 3.4)) for q in (1., .86, .2)]
    for i in range(96): z = i * 2 * math.pi / 96; c.drawLine(r * .87 * math.cos(z), r * .87 * math.sin(z), r * (.99 if i % 12 == 0 else .93) * math.cos(z), r * (.99 if i % 12 == 0 else .93) * math.sin(z), stroke(rgb, .7 * a, 2.6))
    for i in range(8):
        z = i * math.pi / 4; c.save(); c.rotate(i * 45); p = skia.Path(); p.moveTo(r * .2, -r * .03); p.cubicTo(r * .4, -r * .075, r * .6, -r * .02, r * .86, -r * .045); p.lineTo(r * .86, r * .045); p.cubicTo(r * .6, r * .02, r * .4, r * .075, r * .2, r * .03); p.close(); c.drawPath(p, P(mix((236, 227, 206), GOLD2, gold), a)); c.drawPath(p, stroke(rgb, a, 3.4)); c.drawLine(r * .24, r * .018, r * .82, r * .024, stroke(rgb, .5 * a, 2)); c.restore()
    c.drawCircle(0, 0, r * .2, P(GOLD2, a)); c.drawCircle(0, 0, r * .2, stroke(rgb, a, 5)); c.restore()


def balance(c, x, y, w, an, dark=False, left=None, right=None, a=1.):
    """Scales. an > 0 = right side heavier. left/right draw what lies on each pan (pan centre, pan width)."""
    ln = (232, 188, 96) if dark else INK; c.drawLine(x, y, x, y + 560, stroke(ln, a, 15)); c.drawLine(x, y, x, y + 560, stroke((120, 84, 30) if dark else (214, 200, 170), a, 6)); c.drawLine(x - 150, y + 566, x + 150, y + 566, stroke(ln, a, 20)); ends = []
    for g in (-1, 1): ends.append((x + g * w * math.cos(an), y + g * w * math.sin(an)))
    c.drawLine(*ends[0], *ends[1], stroke(ln, a, 17)); c.drawLine(*ends[0], *ends[1], stroke((120, 84, 30) if dark else (214, 200, 170), a, 7)); c.drawCircle(x, y, 26, P(GOLD2, a)); c.drawCircle(x, y, 26, stroke(ln, a, 5))
    for (ex, ey), fn in zip(ends, (left, right)):
        pw = w * .40; py = ey + 270
        for d in (-pw, 0, pw): c.drawLine(ex, ey, ex + d, py, stroke(ln, .85 * a, 3))
        if fn: fn(c, ex, py, pw)
        p = skia.Path(); p.moveTo(ex - pw - 14, py); p.quadTo(ex, py + 92, ex + pw + 14, py); p.close(); c.drawPath(p, P((60, 42, 18) if dark else (236, 227, 206), a)); c.drawPath(p, stroke(ln, a, 5)); c.drawCircle(ex, ey, 10, P(ln, a))


def seal(c, x, y, r, a=1., rot=0.):
    """Gold wax with the star pressed into it."""
    g = np.random.default_rng(4); p = skia.Path(); n = 40
    for i in range(n): z = i * 2 * math.pi / n; q = r * (1 + .05 * math.sin(3 * z + 1) + g.uniform(-.025, .025)); p.moveTo(x + q * math.cos(z), y + q * math.sin(z)) if i == 0 else p.lineTo(x + q * math.cos(z), y + q * math.sin(z))
    p.close(); sh = skia.Path(p); sh.offset(5, 10); c.drawPath(sh, P((40, 26, 10), .5 * a, MaskFilter=blur(8))); gr = skia.GradientShader.MakeRadial(skia.Point(x - r * .3, y - r * .4), r * 1.6, [C((252, 222, 130)).toColor(), C((214, 158, 40)).toColor(), C((150, 98, 18)).toColor()], [0, .5, 1]); c.drawPath(p, skia.Paint(Shader=gr, AntiAlias=True, Alphaf=a)); c.drawPath(p, stroke((92, 58, 8), .9 * a, 3.5)); c.drawCircle(x, y, r * .72, stroke((120, 76, 12), .8 * a, 4)); sparkle(c, x + 2, y + 3, r * .58, a, rot, (110, 68, 8), False); sparkle(c, x, y, r * .55, a, rot, (255, 236, 170), False)


def envelope(c, x, y, w, rot=0., a=1., address=None, f=None, sealed=True, strike_k=0., second=None, k2=0.):
    h = w * .60; sheet(c, x, y, w, h, rot, a, (247, 240, 222)); p = skia.Path(); p.moveTo(-w / 2, -h / 2); p.lineTo(0, h * .10); p.lineTo(w / 2, -h / 2)
    if sealed: c.drawPath(p, P((40, 26, 10), .22 * a, Style=skia.Paint.kStroke_Style, StrokeWidth=10, MaskFilter=blur(6))); c.drawPath(p, stroke(INK, .8 * a, 3)); [c.drawLine(g * w / 2, h / 2, g * w * .07, h * .03, stroke(INK, .35 * a, 2.4)) for g in (-1, 1)]; seal(c, 0, h * .08, w * .085, a)
    if address: line(c, address, f, 0, h * .06 if not second else -h * .06, INK, a); strike(c, -f.measureText(address) / 2 - 24, f.measureText(address) / 2 + 24, (h * .06 if not second else -h * .06) - f.getSize() * .30, strike_k, 13, INK, 4)
    if second and k2 > 0: line(c, second, f, 0, h * .30, INK, a * k2)
    c.restore()


def tagcard(c, x, y, w, h, rot, a=1., string=None):
    """A luggage tag, hole at the top. string = (x, y) where it hangs from."""
    if string: hx, hy = x + (h / 2 - 40) * math.sin(math.radians(rot)), y - (h / 2 - 40) * math.cos(math.radians(rot)); p = skia.Path(); p.moveTo(*string); p.quadTo((string[0] + hx) / 2 + 14, (string[1] + hy) / 2, hx, hy); c.drawPath(p, stroke(INK, a, 5)); c.drawPath(p, stroke(GOLD2, a, 2))
    c.save(); c.translate(x, y); c.rotate(rot); p = skia.Path(); u = 46; p.moveTo(-w / 2 + u, -h / 2); p.lineTo(w / 2 - u, -h / 2); p.lineTo(w / 2, -h / 2 + u); p.lineTo(w / 2, h / 2); p.lineTo(-w / 2, h / 2); p.lineTo(-w / 2, -h / 2 + u); p.close(); s = skia.Path(p); s.offset(10, 20); c.drawPath(s, P((40, 26, 10), .42 * a, MaskFilter=blur(15))); c.drawPath(p, P((250, 244, 228), a)); c.drawPath(p, stroke(INK, .85 * a, 3.4)); c.drawCircle(0, -h / 2 + 40, 20, P(GOLD2, a)); c.drawCircle(0, -h / 2 + 40, 10, P(INK, a))


def phone(c, x, y, h, rot=0., on=1.):
    """A present-day phone, engraved like everything else. Leaves the canvas in screen space: origin top-left, width 400, height 820."""
    s = h / 880; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); r = skia.RRect.MakeRectXY(skia.Rect(-222, -440, 222, 440), 62, 62); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-214, -424, 238, 466), 62, 62), P((0, 0, 0), .6, MaskFilter=blur(26))); c.drawRRect(r, P((24, 18, 11))); c.drawRRect(r, stroke((226, 184, 96), .95, 5)); q = skia.RRect.MakeRectXY(skia.Rect(-200, -418, 200, 418), 44, 44); c.drawRRect(q, P(mix((14, 10, 6), (240, 232, 214), on))); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-54, -404, 54, -376), 14, 14), P((14, 10, 6))); c.clipRRect(q, skia.ClipOp.kIntersect, True); c.translate(-200, -410)


def bubble(c, s, f, x1, y, k, rgb=INK, tx=(250, 244, 228), gold=False):
    """A sent message, right-aligned at x1."""
    if k <= 0: return
    w = f.measureText(s) + 52; h = f.getSize() * 1.9; c.save(); c.translate(x1, y + h); z = .4 + .6 * k; c.scale(z, z); c.translate(-x1, -y - h); r = skia.RRect.MakeRectXY(skia.Rect(x1 - w, y, x1, y + h), 28, 28); c.drawRRect(r, P(GOLD2 if gold else rgb, clamp(k * 1.5))); c.drawString(s, x1 - w + 26, y + h * .66, f, P(INK if gold else tx, clamp(k * 1.5))); c.restore()


def tally(c, x, y, n, k, s=1., rgb=INK, hot=None, gap=44, seed=9):
    """n strokes in fives, drawn one by one; k 0..1."""
    r = np.random.default_rng(seed); u = k * n; gx = x
    for i in range(n):
        v = eio(clamp(u - i)); jit = r.uniform(-6, 6, 3)
        if i % 5 == 4: x0, y0, x1, y1 = gx - 4.6 * gap * s, y - 8 * s, gx - .3 * gap * s, y - 128 * s; gx += .55 * gap * s
        else: x0 = x1 = gx; y0, y1 = y - (140 + jit[0]) * s, y + jit[1] * s; x1 += jit[2] * s; gx += gap * s
        if v > 0: c.drawLine(x0, y0, lerp(x0, x1, v), lerp(y0, y1, v), stroke(rgb, 1, 11 * s)); (c.drawLine(x0, y0, lerp(x0, x1, v), lerp(y0, y1, v), stroke(hot, .95, 4.6 * s)) if hot else None)
    return gx


def dim_line(c, x0, x1, y, k, s=None, f=None, rgb=INK):
    """A draughtsman's dimension line."""
    if k <= 0: return
    m = (x0 + x1) / 2; a, b = lerp(m, x0, k), lerp(m, x1, k); c.drawLine(a, y, b, y, stroke(rgb, 1, 5))
    for x, g in ((a, 1), (b, -1)): c.drawLine(x, y, x + 30 * g, y - 16, stroke(rgb, 1, 5)); c.drawLine(x, y, x + 30 * g, y + 16, stroke(rgb, 1, 5)); c.drawLine(x, y - 46, x, y + 46, stroke(rgb, .9, 4))
    if s: w = f.measureText(s); c.drawRect(skia.Rect(m - w / 2 - 26, y - 40, m + w / 2 + 26, y + 40), P((242, 234, 217), clamp(k * 2 - 1))); line(c, s, f, m, y + f.getSize() * .30, rgb, clamp(k * 2 - 1))


def cutword(c, s, f, cx, y, G, t=0., shade=.30, ow=8, pan=-50, zoom=1.15, yoff=0., rgb=GOLD2):
    """A word cut out of an engraving."""
    p = text_path(s, f, cx, y); b = p.getBounds(); sh = skia.Path(p); sh.offset(9, 16); c.drawPath(sh, P((40, 26, 10), .5, MaskFilter=blur(14))); im, iw, ih = G[:3]; ww = b.width() * zoom; hh = ww * ih / iw; c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawRect(b, P((246, 238, 220))); c.drawImageRect(im, skia.Rect(b.centerX() - ww / 2 + pan * t, b.centerY() - hh / 2 + yoff, b.centerX() + ww / 2 + pan * t, b.centerY() + hh / 2 + yoff), LIN, skia.Paint()); c.drawRect(b, P(rgb, shade, BlendMode=skia.BlendMode.kMultiply)); c.restore(); c.drawPath(p, stroke(INK, 1, ow)); return b


def quote(c, rows, cx, y, size, t, starts, rgb=INK, gold=(), lead=1.22, dark=False, dim=1.):
    """A quotation in IM Fell, each word on the voice. rows = list of strings, starts = one time per word, in order."""
    f = F(fell(), size); i = 0; sp = f.measureText(' ')
    for j, r in enumerate(rows):
        ws = r.split(' '); wd = [f.measureText(q) for q in ws]; x = cx - (sum(wd) + sp * (len(ws) - 1)) / 2; yy = y + j * size * lead
        for q, l in zip(ws, wd):
            k = eo(prog(t, starts[min(i, len(starts) - 1)] - .08, .26)); key_ = q.strip('.,;“”…').lower() in gold; i += 1
            if k > 0:
                if key_ and dark: neon(c, text_path(q, f, x + l / 2, yy + (1 - k) * 22), k * dim, .2, .8)
                elif key_: marker(c, x - 8, x + l + 8, yy - size * .27, size * .62, k, 5 + i, NEON, .9 * dim); c.drawString(q, x, yy + (1 - k) * 22, f, P(rgb, k * dim))
                else: c.drawString(q, x, yy + (1 - k) * 22, f, P(rgb, k * dim))
            x += l + sp


def cite(c, s, t, t0, x=CX, y=980, dark=False, size=34):
    a = eo(prog(t, t0, .35)); f = F(nr(600, 12), size)
    if a > 0: line(c, s, f, x, y, (226, 186, 92) if dark else INK, (.95 if dark else .75) * a, 7)


# ---------------------------------------------------------------- transitions (uint8 RGB in, uint8 RGB out)
def mixf(a, b, k): return cv2.addWeighted(a, 1 - k, b, k, 0)
def cross(a, b, k): return mixf(a, b, eio(k))


def burn(a, b, k, cx=CX, cy=CY, seed=21):
    """a burns open from a point and shows b."""
    d = field(cx, cy, seed, 1.); rad = -60 + 1380 * (1 - (1 - k) ** 1.7); m = up2(np.clip((rad - d) / 5, 0, 1)); rim = np.exp(-((d - rad - 2) / 7) ** 2); o_ = np.clip(d - rad, 0, None); ot = d > rad; o = a.astype(np.float32) * (1 - .82 * up2((np.exp(-o_ / 24) * (d > rad - 4)).astype(np.float32))); o = o * (1 - m) + b.astype(np.float32) * m
    f = 1 - clamp((k - .86) / .14); o += up2(rim) * np.array((255, 206, 100), np.float32) * 1.05 * f + up2((np.exp(-o_ / 46) * ot).astype(np.float32)) * np.array((190, 112, 24), np.float32) * .42 * f; return np.clip(o, 0, 255).astype(np.uint8)


def star_iris(a, b, k, cx=CX, cy=CY, rot=.6):
    """b opens through the shape of our star."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); r = 30 + 9000 * ei(clamp(k)) ** 1.15; p = skia.Path()
    for i in range(4):
        an = rot * (1 - k) + i * math.pi / 2; p_ = (cx + r * math.sin(an), cy - r * math.cos(an)); m = an + math.pi / 4; q = (cx + r * .2 * math.sin(m), cy - r * .2 * math.cos(m)); p.moveTo(*p_) if i == 0 else p.lineTo(*p_); p.lineTo(*q)
    p.close(); c.drawPath(p, P((255, 190, 70), .7, Style=skia.Paint.kStroke_Style, StrokeWidth=60, MaskFilter=blur(30))); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); c.restore(); c.drawPath(p, stroke((255, 236, 170), 1 - .6 * k, 8)); return out(sf)


def pan(a, b, k, dx=-1, dy=0):
    """The camera whips across the table to the next sheet."""
    e = eio(eio(k)); v = math.sin(math.pi * k); ox, oy = dx * W * e, dy * H * e; o = np.zeros_like(a); x, y = int(round(ox)), int(round(oy))
    def put_(src, X, Y):
        x0, x1, y0, y1 = max(0, X), min(W, X + W), max(0, Y), min(H, Y + H)
        if x1 > x0 and y1 > y0: o[y0:y1, x0:x1] = src[y0 - Y:y1 - Y, x0 - X:x1 - X]
    put_(a, x, y); put_(b, x - dx * W, y - dy * H); n = int(110 * v) | 1
    return cv2.blur(o, (n, 1) if dx else (1, n)) if n > 2 else o


def flip(a, b, k, left=True):
    """A page turns over its spine, b is on the next page."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); an = eio(k) * math.pi * .62; w = W * math.cos(an); c.drawRect(skia.Rect(0, 0, W, H), P((20, 12, 4), .45 * (1 - k)))
    if w > 4:
        z = 1 + .36 * math.sin(an); src = [skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)]; dst = [skia.Point(0, 0), skia.Point(w, CY - CY * z), skia.Point(w, CY + CY * z), skia.Point(0, H)]; m = skia.Matrix(); m.setPolyToPoly(src, dst); c.save(); c.concat(m); c.drawImage(to_img(a), 0, 0, LIN, skia.Paint()); g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(W, 0)], [C((20, 12, 4), .10 * math.sin(an)).toColor(), C((20, 12, 4), .75 * math.sin(an)).toColor()]); c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=g)); c.restore(); g = skia.GradientShader.MakeLinear([skia.Point(w, 0), skia.Point(w + 160, 0)], [C((20, 12, 4), .5).toColor(), C((20, 12, 4), 0).toColor()]); c.drawRect(skia.Rect(w, 0, w + 160, H), skia.Paint(Shader=g))
    return out(sf)


def yank(a, b, k, rot=-11.):
    """The sheet is pulled off the table and b was underneath all along."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); e = ei(k) * .82 + .18 * k; c.drawRect(skia.Rect(0, 0, W, H), P((10, 6, 2), .5 * (1 - k))); c.translate(CX - 2500 * e, CY + 420 * e); c.rotate(rot * e * 1.6); c.translate(-CX, -CY); c.drawRect(skia.Rect(0, 20, W + 20, H + 44), P((10, 6, 2), .6, MaskFilter=blur(36))); c.drawImage(to_img(a), 0, 0, LIN, skia.Paint()); return out(sf)


def fall_away(a, b, k):
    """The picture comes off the wall and falls towards us."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); e = ei(k); c.drawRect(skia.Rect(0, 0, W, H), P((10, 6, 2), .45 * (1 - k))); c.translate(CX * .12, 0); c.rotate(26 * e); c.translate(-CX * .12, 1500 * e * e); z = 1 + .12 * e; c.scale(z, z); c.drawRect(skia.Rect(8, 24, W + 24, H + 46), P((10, 6, 2), .6, MaskFilter=blur(36))); c.drawImage(to_img(a), 0, 0, LIN, skia.Paint()); return out(sf)


def slices(a, b, k, n=7):
    """The frame is cut in strips that leave one after the other."""
    o = b.copy()
    for i in range(n):
        u = ei(clamp(k * 1.9 - .9 * i / (n - 1))); x0, x1 = W * i // n, W * (i + 1) // n; d = int(H * u * 1.02) * (1 if i % 2 else -1)
        if abs(d) < H: s = a[:, x0:x1]; (o.__setitem__((slice(d, H), slice(x0, x1)), s[:H - d]) if d >= 0 else o.__setitem__((slice(0, H + d), slice(x0, x1)), s[-d:]))
    return o


# ================================================================ f08 · Alone (21/12/2026): the mirror, the door, keys, the hourglass,
# windows of an insula, bolts, thought bubbles, a guardrail, a chair, bronze tokens; transitions door_swing, keyhole, mirror_wipe,
# hourglass_drain, window_split, lamp_out
WOOD, WOODK = (228, 214, 184), (30, 22, 13)


def _mg():
    """Where the disc sits inside assets/mirror.webp (Art Institute of Chicago 103304, a bronze hand mirror, 470-450 BC)."""
    def mk():
        from PIL import Image
        al = np.asarray(Image.open(A2 / 'mirror.webp').convert('RGBA'))[..., 3]; ys, xs = np.nonzero(al > 110); return xs.min(), ys.min(), al.shape[1], al.shape[0]
    return cached('mg', mk)


def _patina():
    def mk():
        r = np.random.default_rng(11); n = 600; g = noise(n, n, 70, r) * .55 + noise(n, n, 16, r) * .3 + noise(n, n, 4, r) * .15; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n - .5; d = np.sqrt(xx ** 2 + yy ** 2) * 2
        v = np.clip(.07 + .22 * g + .05 * (1 - d) + .05 * (r.random((n, n)) > .985), 0, 1); return to_img(golden(v)).withDefaultMipmaps()
    return cached('patina', mk)


def mirror(c, x, y, r, clear=0., dark=False, a=1., rot=0., show=None, glint=-1., ring=None):
    """Our symbol in f08: the bronze hand mirror, disc centred at (x, y), radius r. clear 0 = dull patina that shows nothing;
    0.2-0.7 = the patina thins from the middle out, question by question; 1 = polished bronze that reflects.
    show(c, r) draws what the mirror shows, centred on (0, 0). glint 0..1 sweeps a highlight across."""
    if a <= 0: return
    x0, y0, iw, ih = _mg(); s = r / 338.
    c.save(); c.translate(x, y); c.rotate(rot)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    if dark: G = goldcut('mirror', hatch=.3, clahe=2.4); light(c, 0, 0, r * 2.2, .22); lay(c, G, (iw / 2 - 343) * s, (ih / 2 - 341) * s, ih * s)
    else:
        K = sticker('mirror', hatch=.24, border=21); b, sh_, w_, h_ = K[:4]; cx_, cy_ = 343 - x0 + 60, 341 - y0 + 60; c.save(); c.scale(s, s); c.translate(-cx_, -cy_); put(c, sh_, 18 / s, 26 / s, w_, h_); put(c, b, 0, 0, w_, h_); c.restore()
    R = r * .93; p = skia.Path(); p.addCircle(0, 0, R); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    g = skia.GradientShader.MakeRadial(skia.Point(-R * .25, -R * .3), R * 1.5, [C((255, 240, 196)).toColor(), C((236, 186, 80)).toColor(), C((168, 110, 30)).toColor()], [0, .45, 1]); c.drawCircle(0, 0, R, skia.Paint(Shader=g, AntiAlias=True))
    ref = clamp((clear - .72) / .28)
    if show and ref > 0: c.saveLayer(None, skia.Paint(Alphaf=ref)); show(c, R); c.restore()
    if clear < 1:
        c.saveLayer(); c.drawImageRect(_patina(), skia.Rect(-R, -R, R, R), LIN, skia.Paint()); rr = R * 1.25 * clear
        if rr > 1: gm = skia.GradientShader.MakeRadial(skia.Point(0, 0), rr, [C((0, 0, 0), .92).toColor(), C((0, 0, 0), .8).toColor(), C((0, 0, 0), 0).toColor()], [0, .7, 1]); c.drawCircle(0, 0, rr, skia.Paint(Shader=gm, BlendMode=skia.BlendMode.kDstOut))
        c.restore(); c.saveLayer(None, skia.Paint(Alphaf=1 - clear)); c.drawImageRect(_patina(), skia.Rect(-R, -R, R, R), LIN, skia.Paint(Alphaf=.35 * (1 - clear))); c.restore()
        if .05 < clear < .98: [c.drawCircle(0, 0, R * 1.25 * clear * q, stroke((255, 226, 150), .35 * (1 - clear) * (1.2 - q), 3)) for q in (.72, .86, 1.)]
    if glint >= 0: gx = lerp(-R * 1.6, R * 1.6, glint); gl = skia.GradientShader.MakeLinear([skia.Point(gx - 120, 0), skia.Point(gx + 120, 0)], [C((255, 250, 230), 0).toColor(), C((255, 250, 230), .55 * (.25 + .75 * clear)).toColor(), C((255, 250, 230), 0).toColor()]); c.save(); c.rotate(-28); c.drawRect(skia.Rect(-R * 2, -R * 2, R * 2, R * 2), skia.Paint(Shader=gl, BlendMode=skia.BlendMode.kPlus)); c.restore()
    c.restore(); c.drawCircle(0, 0, R, stroke((92, 58, 8) if not dark else (255, 214, 120), .9, 5))
    if ring: c.drawCircle(0, 0, R + 18, stroke(ring, .8, 4))
    if a < 1: c.restore()
    c.restore()


def door_panel(c, w, h, dark=False, heavy=0., studs=True):
    """The face of a plank door in its own coordinates (0,0)-(w,h): planks, battens, iron studs, a ring and a lock plate."""
    ln = (232, 184, 84) if dark else INK; c.drawRect(skia.Rect(0, 0, w, h), P(mix(WOODK, (14, 10, 6), heavy) if dark else mix(WOOD, (196, 176, 140), heavy)))
    n = max(4, int(w / 120))
    for i in range(1, n): c.drawLine(w * i / n, 0, w * i / n, h, stroke(ln, .75, 3.2))
    r = np.random.default_rng(3)
    for i in range(n):
        for j in range(7): yy = r.uniform(0, h); xx = w * (i + r.uniform(.2, .8)) / n; c.drawLine(xx, yy, xx + r.uniform(-4, 4), yy + r.uniform(60, 220), stroke(ln, .16, 1.6))
    for yy in (h * .16, h * .5, h * .84):
        c.drawRect(skia.Rect(0, yy - h * .035, w, yy + h * .035), P(mix(WOODK, (40, 30, 16), .5) if dark else (214, 198, 164))); c.drawRect(skia.Rect(0, yy - h * .035, w, yy + h * .035), stroke(ln, .85, 3))
        if studs: [c.drawCircle(w * (i + .5) / n, yy, 7, P(GOLD2 if dark else INK)) for i in range(n)]
    if heavy > 0:
        for yy in (h * .3, h * .66):
            hk = clamp(heavy * 2 - (0 if yy < h * .5 else .5)); bw = w * hk
            if hk > 0: c.drawRect(skia.Rect(0, yy - 18, bw, yy + 18), P((24, 18, 11) if not dark else (60, 44, 20))); c.drawRect(skia.Rect(0, yy - 18, bw, yy + 18), stroke((226, 178, 70) if dark else INK, 1, 3)); [c.drawCircle(xx, yy, 6, P(GOLD2)) for xx in np.arange(30, bw - 10, 70)]
        hk = clamp(heavy * 2 - 1)
        if hk > 0: c.save(); c.translate(w / 2, h / 2); c.rotate(-math.degrees(math.atan2(h * .62, w)) * hk); c.drawRect(skia.Rect(-w * .62, -16, w * .62, 16), P((24, 18, 11) if not dark else (60, 44, 20), hk)); c.drawRect(skia.Rect(-w * .62, -16, w * .62, 16), stroke((226, 178, 70) if dark else INK, hk, 3)); c.restore()
    c.drawRoundRect(skia.Rect(w * .78, h * .52, w * .9, h * .66), 8, 8, P(GOLD2)); c.drawRoundRect(skia.Rect(w * .78, h * .52, w * .9, h * .66), 8, 8, stroke(ln if dark else INK, 1, 3)); kx, ky = w * .84, h * .575
    c.drawCircle(kx, ky, 9, P(INK)); c.drawRect(skia.Rect(kx - 4, ky, kx + 4, ky + 22), P(INK)); c.drawCircle(w * .84, h * .47, 26, stroke(ln if dark else INK, 1, 7)); c.drawCircle(w * .84, h * .47, 26, stroke(GOLD2, 1, 3)); c.drawRect(skia.Rect(0, 0, w, h), stroke(ln, 1, 5))


def door(c, x, y, w, h, open_=0., dark=False, a=1., heavy=0., glow=1., frame=True, inside=None):
    """A plank door in its frame, (x, y) = middle of the threshold. open_ 0..1 swings it toward us on its left hinge;
    behind it the light (gold), or inside(c, rect) if given."""
    c.save()
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    L, T = x - w / 2, y - h; R_ = skia.Rect(L, T, L + w, y); ln = (232, 184, 84) if dark else INK
    if frame:
        c.drawRect(skia.Rect(L - 54 + 10, T - 60 + 20, L + w + 64, y + 20), P((40, 26, 10), .4 if not dark else .7, MaskFilter=blur(22))); c.drawRect(skia.Rect(L - 54, T - 60, L + w + 54, y), P((236, 226, 202) if not dark else (36, 28, 18)))
        for i in range(9): yy = T - 60 + (h + 60) * i / 9; c.drawLine(L - 54, yy, L, yy, stroke(ln, .4, 2)); c.drawLine(L + w, yy, L + w + 54, yy, stroke(ln, .4, 2))
        c.drawRect(skia.Rect(L - 54, T - 60, L + w + 54, y), stroke(ln, 1, 5)); c.drawRect(R_, stroke(ln, 1, 5))
    if open_ > 0:
        if inside: c.save(); c.clipRect(R_); inside(c, R_); c.restore()
        else:
            g = skia.GradientShader.MakeLinear([skia.Point(L, 0), skia.Point(L + w, 0)], [C((255, 244, 206)).toColor(), C((240, 190, 80)).toColor()]); c.drawRect(R_, skia.Paint(Shader=g, Alphaf=glow))
            if dark: light(c, x, y - h * .5, h * 1.1, .55 * glow * open_)
            else: light(c, x, y - h * .5, h * .9, .30 * glow * open_)
    an = eio(clamp(open_)) * math.radians(78); fw = w * math.cos(an); z = 1 + .22 * math.sin(an)
    if fw > 2:
        m = skia.Matrix(); m.setPolyToPoly([skia.Point(0, 0), skia.Point(w, 0), skia.Point(w, h), skia.Point(0, h)], [skia.Point(L, T), skia.Point(L + fw, T - h * (z - 1) * .5), skia.Point(L + fw, y + h * (z - 1) * .5), skia.Point(L, y)])
        c.save(); c.concat(m); door_panel(c, w, h, dark, heavy); (c.drawRect(skia.Rect(0, 0, w, h), P((10, 6, 2), .55 * math.sin(an))) if open_ > 0 else None); c.restore()
        if open_ > 0: c.drawLine(L + fw, T - h * (z - 1) * .5, L + fw, y + h * (z - 1) * .5, stroke(ln, 1, 10 + 30 * math.sin(an)))
    if a < 1: c.restore()
    c.restore()


def keys(c, x, y, s=1., rot=0., a=1., dark=False, swing=0.):
    """A ring of three Roman keys (drawn from the bronze ones in the museums): ring bows, square bits with wards."""
    ln = (250, 214, 130) if dark else INK; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawCircle(6, 12, 70, P((40, 26, 10), .0 if dark else .3, Style=skia.Paint.kStroke_Style, StrokeWidth=14, MaskFilter=blur(8))); c.drawCircle(0, 0, 70, stroke(ln, 1, 15)); c.drawCircle(0, 0, 70, stroke(GOLD2, 1, 7))
    for i, (an, L) in enumerate(((-30, 230), (4, 280), (36, 200))):
        c.save(); c.rotate(an + swing * (8 - 6 * i)); c.translate(0, 70)
        c.drawCircle(0, 34, 34, P(GOLD2)); c.drawCircle(0, 34, 34, stroke(ln, 1, 7)); c.drawCircle(0, 34, 15, P((250, 245, 232) if not dark else (14, 10, 6))); c.drawCircle(0, 34, 15, stroke(ln, 1, 5))
        r_ = skia.Rect(-12, 64, 12, 64 + L); c.drawRect(r_, P(GOLD2)); c.drawRect(r_, stroke(ln, 1, 5)); [c.drawLine(-12, 64 + q, 12, 64 + q, stroke(ln, .5, 3)) for q in (20, 32)]
        b = skia.Path(); b.moveTo(10, 64 + L - 64); b.lineTo(64, 64 + L - 64); b.lineTo(64, 64 + L); b.lineTo(10, 64 + L); b.close(); c.drawPath(b, P(GOLD2)); c.drawPath(b, stroke(ln, 1, 5))
        for j in range(3): c.drawRect(skia.Rect(22 + j * 14, 64 + L - 52, 28 + j * 14, 64 + L - 12), P((250, 245, 232) if not dark else (14, 10, 6)))
        c.restore()
    if a < 1: c.restore()
    c.restore()


def hourglass(c, x, y, h, k, rot=0., a=1., dark=False, t=0.):
    """An hourglass centred on (x, y), h tall; k 0..1 = how much sand has run."""
    ln = (250, 214, 130) if dark else INK; c.save(); c.translate(x, y); c.rotate(rot); s = h / 1000; c.scale(s, s)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    if not dark: c.drawOval(skia.Rect(-300, 470, 330, 540), P((40, 26, 10), .4, MaskFilter=blur(20)))
    gl = skia.Path(); gl.moveTo(-200, -430); gl.cubicTo(-220, -170, -40, -90, -22, 0); gl.cubicTo(-40, 90, -220, 170, -200, 430); gl.lineTo(200, 430); gl.cubicTo(220, 170, 40, 90, 22, 0); gl.cubicTo(40, -90, 220, -170, 200, -430); gl.close()
    c.drawPath(gl, P((255, 250, 236) if not dark else (40, 30, 18), .55)); c.save(); c.clipPath(gl, skia.ClipOp.kIntersect, True); top = 1 - clamp(k); sand = GOLD2
    if top > 0: lv = -24 - 380 * top ** .8; dip = 60 * clamp(k * 6) * top; q = skia.Path(); q.moveTo(-260, lv); q.quadTo(0, lv + dip * 2, 260, lv); q.lineTo(260, 0); q.lineTo(-260, 0); q.close(); c.drawPath(q, P(sand)); c.drawPath(q, stroke(ln, .5, 3))
    hb = 380 * clamp(k) ** .85
    if hb > 2: q = skia.Path(); q.moveTo(-260, 432); q.lineTo(-260, 432 - hb * .45); q.quadTo(0, 432 - hb * 1.5, 260, 432 - hb * .45); q.lineTo(260, 432); q.close(); c.drawPath(q, P(sand)); c.drawPath(q, stroke(ln, .5, 3))
    if 0 < k < 1: c.drawLine(0, 0, 0, 432 - hb * .95, stroke(sand, 1, 7)); [c.drawCircle(3 * math.sin(t * 40 + i), (t * 900 + i * 47) % max(1, 432 - hb) , 3, P((255, 236, 170))) for i in range(9)]
    c.restore(); c.drawPath(gl, stroke(ln, 1, 7)); c.drawLine(-150, -380, -60, -140, stroke((255, 255, 255), .5 if not dark else .25, 6))
    for yy in (-470, 470):
        r_ = skia.RRect.MakeRectXY(skia.Rect(-290, yy - 40, 290, yy + 40), 16, 16); c.drawRRect(r_, P(GOLD2 if not dark else (120, 84, 30))); c.drawRRect(r_, stroke(ln, 1, 6)); c.drawLine(-270, yy, 270, yy, stroke(ln, .4, 3))
    for xx in (-260, 260):
        c.drawRect(skia.Rect(xx - 13, -430, xx + 13, 430), P(GOLD2 if not dark else (120, 84, 30))); c.drawRect(skia.Rect(xx - 13, -430, xx + 13, 430), stroke(ln, 1, 5)); [c.drawOval(skia.Rect(xx - 22, q - 12, xx + 22, q + 12), stroke(ln, 1, 5)) for q in (-300, 0, 300)]
    if a < 1: c.restore()
    c.restore()


def window(c, x, y, w, h, lit=0., dark=False, a=1., shutters=0., arch=False):
    """One window of an apartment block, centred on (x, y): the frame, the dark room or a warm lamp inside, a cross bar, a sill."""
    ln = (250, 214, 130) if dark else INK; r_ = skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2); c.save()
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawRect(r_, P(mix((26, 19, 12), (250, 214, 120), lit * .85)))
    if lit > 0: g = skia.GradientShader.MakeRadial(skia.Point(x, y + h * .15), h * .8, [C((255, 246, 214), lit).toColor(), C((240, 180, 60), lit * .7).toColor(), C((120, 70, 10), lit * .2).toColor()], [0, .5, 1]); c.drawRect(r_, skia.Paint(Shader=g)); light(c, x, y, w * 1.6, (.30 if dark else .16) * lit)
    c.drawLine(x, y - h / 2, x, y + h / 2, stroke(ln, 1, 6)); c.drawLine(x - w / 2, y - h * .1, x + w / 2, y - h * .1, stroke(ln, 1, 6)); c.drawRect(r_, stroke(ln, 1, 7))
    c.drawRect(skia.Rect(x - w / 2 - 18, y + h / 2, x + w / 2 + 18, y + h / 2 + 18), P(GOLD2 if dark else (236, 226, 202))); c.drawRect(skia.Rect(x - w / 2 - 18, y + h / 2, x + w / 2 + 18, y + h / 2 + 18), stroke(ln, 1, 4))
    if shutters > 0:
        for g_ in (-1, 1):
            sw = w / 2 * shutters
            rr =skia.Rect(x - w / 2, y - h / 2, x - w / 2 + sw, y + h / 2) if g_ < 0 else skia.Rect(x + w / 2 - sw, y - h / 2, x + w / 2, y + h / 2); c.drawRect(rr, P(WOOD if not dark else WOODK)); [c.drawLine(rr.left(), rr.top() + q, rr.right(), rr.top() + q, stroke(ln, .6, 3)) for q in np.arange(18, h, 26)]; c.drawRect(rr, stroke(ln, 1, 5))
    if a < 1: c.restore()
    c.restore()


def insula(c, x, y, w, h, cols, rows, lit, dark=False, a=1., win=(.42, .5)):
    """The face of a Roman apartment block, (x, y) = middle of its foot. lit(i, j) -> 0..1 for each window."""
    ln = (250, 214, 130) if dark else INK; L, T = x - w / 2, y - h; c.save()
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    if not dark: c.drawRect(skia.Rect(L + 14, T + 22, L + w + 24, y + 12), P((40, 26, 10), .4, MaskFilter=blur(20)))
    c.drawRect(skia.Rect(L, T, L + w, y), P((240, 230, 206) if not dark else (22, 16, 10)))
    for i in range(int(h / 34)): yy = T + 20 + i * 34; c.drawLine(L, yy, L + w, yy, stroke(ln, .14, 2))
    c.drawRect(skia.Rect(L - 24, T - 30, L + w + 24, T), P(GOLD2 if not dark else (80, 58, 24))); c.drawRect(skia.Rect(L - 24, T - 30, L + w + 24, T), stroke(ln, 1, 5)); fh = h * .2
    for i in range(cols):
        cx_ = L + w * (i + .5) / cols; p = skia.Path(); aw = w / cols * .6; p.moveTo(cx_ - aw / 2, y); p.lineTo(cx_ - aw / 2, y - fh * .6); p.arcTo(skia.Rect(cx_ - aw / 2, y - fh * .6 - aw / 2, cx_ + aw / 2, y - fh * .6 + aw / 2), 180, 180, False); p.lineTo(cx_ + aw / 2, y); c.drawPath(p, P((26, 19, 12) if not dark else (8, 6, 4))); c.drawPath(p, stroke(ln, 1, 5))
        for j in range(rows):
            cy_ = T + (h - fh) * (j + .5) / rows; window(c, cx_, cy_, w / cols * win[0], (h - fh) / rows * win[1], lit(i, j), dark)
    c.drawLine(L, y - fh, L + w, y - fh, stroke(ln, 1, 5)); c.drawRect(skia.Rect(L, T, L + w, y), stroke(ln, 1, 6))
    if a < 1: c.restore()
    c.restore()


def bolt(c, x, y, s, k, dark=False, a=1.):
    """An iron bolt on a plate; k 0..1 shoots the bar home."""
    ln = (250, 214, 130) if dark else INK; c.save(); c.translate(x, y); c.scale(s, s)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawRoundRect(skia.Rect(-120, -44, 40, 44), 10, 10, P((24, 18, 11))); c.drawRoundRect(skia.Rect(-120, -44, 40, 44), 10, 10, stroke((226, 178, 70), 1, 3)); [c.drawCircle(xx, yy, 6, P(GOLD2)) for xx in (-100, 20) for yy in (-26, 26)]
    c.drawRoundRect(skia.Rect(80, -40, 140, 40), 8, 8, P((24, 18, 11))); c.drawRoundRect(skia.Rect(80, -40, 140, 40), 8, 8, stroke((226, 178, 70), 1, 3)); bx = lerp(-70, 120, eo(clamp(k)))
    c.drawRect(skia.Rect(-110, -13, bx, 13), P(GOLD2)); c.drawRect(skia.Rect(-110, -13, bx, 13), stroke(ln, 1, 4)); c.drawCircle(lerp(-60, 10, eo(clamp(k))), -26, 13, P(GOLD2)); c.drawCircle(lerp(-60, 10, eo(clamp(k))), -26, 13, stroke(ln, 1, 4))
    if a < 1: c.restore()
    c.restore()


def thought(c, x, y, w, h, s, f, k, tail=None, rgb=INK, dark=False, seed=1):
    """A thought bubble with a word in it, scaled in by k; tail = (x, y) of the head that thinks it."""
    if k <= 0: return
    r = np.random.default_rng(seed); c.save(); c.translate(x, y); z = .3 + .7 * eo(clamp(k)) + .04 * math.sin(math.pi * clamp(k * 1.4)); c.scale(z, z); p = skia.Path(); n = 11
    for i in range(n): an = i * 2 * math.pi / n; rr = r.uniform(.16, .24) * min(w, h) * 1.3; p.addCircle(w / 2 * .82 * math.cos(an), h / 2 * .78 * math.sin(an), rr)
    p.addOval(skia.Rect(-w / 2 * .9, -h / 2 * .85, w / 2 * .9, h / 2 * .85)); q = skia.Op(p, skia.Path(), skia.PathOp.kUnion_PathOp) or p; sh = skia.Path(q); sh.offset(8, 14)
    bg, ln = ((24, 18, 11), (250, 214, 130)) if dark else ((252, 248, 238), rgb); c.drawPath(sh, P((40, 26, 10), .0 if dark else .35, MaskFilter=blur(14))); c.drawPath(q, P(bg)); c.drawPath(q, stroke(ln, 1, 5)); line(c, s, f, 0, f.getSize() * .32, ln, 1); c.restore()
    if tail:
        for i, u in enumerate((.55, .75, .9)):
            if k > .3 + .2 * i: tx, ty = lerp(x, tail[0], u), lerp(y + h * .4, tail[1], u); rr = 26 - 7 * i; c.drawCircle(tx, ty, rr, P(bg)); c.drawCircle(tx, ty, rr, stroke(ln, 1, 4))


def rail(c, x0, x1, y, h, fall=0., dark=False, a=1., gap=120):
    """A guardrail: posts and a top bar; fall 0..1 knocks it flat, post after post."""
    ln = (250, 214, 130) if dark else INK; xs = np.arange(x0, x1 + 1, gap); n = len(xs)
    for i, x in enumerate(xs):
        an = 88 * ei(clamp(fall * 1.6 - .6 * i / n)); c.save(); c.translate(x, y); c.rotate(an); c.drawRect(skia.Rect(-12, -h, 12, 0), P(GOLD2, a)); c.drawRect(skia.Rect(-12, -h, 12, 0), stroke(ln, a, 5)); c.drawRect(skia.Rect(-16, -h * .78, gap - 16, -h * .78 + 26), P(mix(WOOD, GOLD2, .3) if not dark else (60, 44, 20), a)) if i < n - 1 else None; (c.drawRect(skia.Rect(-16, -h * .78, gap - 16, -h * .78 + 26), stroke(ln, a, 4)) if i < n - 1 else None); c.restore()


def chair(c, x, y, s=1., a=1., dark=False, flip=False):
    """A plain chair seen from the side, (x, y) = where its back leg stands."""
    ln = (250, 214, 130) if dark else INK; c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    if not dark: c.drawOval(skia.Rect(-40, -14, 300, 22), P((40, 26, 10), .35 * a, MaskFilter=blur(12)))
    p = skia.Path(); p.moveTo(0, 0); p.cubicTo(-6, -200, -30, -380, -50, -560); c.drawPath(p, stroke(ln, a, 22)); c.drawPath(p, stroke(GOLD2, a, 10)); c.drawLine(250, 0, 245, -270, stroke(ln, a, 22)); c.drawLine(250, 0, 245, -270, stroke(GOLD2, a, 10)); c.drawLine(40, -6, 30, -270, stroke(ln, a, 16))
    c.drawRoundRect(skia.Rect(-14, -300, 290, -262), 10, 10, P(GOLD2, a)); c.drawRoundRect(skia.Rect(-14, -300, 290, -262), 10, 10, stroke(ln, a, 6)); [c.drawLine(-12 - 4 * i, -340 - 60 * i, -34 - 3 * i, -330 - 60 * i, stroke(ln, a, 8)) for i in range(3)]; c.restore()


def token(c, x, y, r, s, a=1., spin=1., dark=False, glow=0.):
    """A bronze token with a numeral, for the three questions. spin = cos of its turn (1 = facing us)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(max(.04, abs(spin)), 1)
    if not dark: c.drawCircle(10, 18, r, P((40, 26, 10), .42 * a, MaskFilter=blur(14)))
    if glow: light(c, 0, 0, r * 3, .5 * glow)
    gr = skia.GradientShader.MakeRadial(skia.Point(-r * .3, -r * .4), r * 1.6, [C((252, 222, 130)).toColor(), C((214, 158, 40)).toColor(), C((130, 84, 14)).toColor()], [0, .5, 1]); c.drawCircle(0, 0, r, skia.Paint(Shader=gr, AntiAlias=True, Alphaf=a)); c.drawCircle(0, 0, r, stroke((70, 44, 6), a, 5)); c.drawCircle(0, 0, r * .82, stroke((110, 70, 10), .8 * a, 3))
    for i in range(48): z = i * 2 * math.pi / 48; c.drawLine(r * .86 * math.cos(z), r * .86 * math.sin(z), r * .95 * math.cos(z), r * .95 * math.sin(z), stroke((110, 70, 10), .6 * a, 2))
    if spin > 0: f = F(nr(800, 72), r * .9); line(c, s, f, 2, r * .32 + 3, (90, 56, 6), a); line(c, s, f, 0, r * .32, (255, 240, 190), a * .9)
    c.restore()


# ---------------------------------------------------------------- f08 transitions
def _door_img(dark=False):
    def mk():
        sf = skia.Surface(W // 2, H); c = sf.getCanvas(); door_panel(c, W / 2, H, dark, 0., True); return sf.makeImageSnapshot()
    return cached(('doorimg', dark), mk)


def door_swing(a, b, k, dark=False):
    """Two door leaves swing shut over a (a thud where they meet), then open away from us onto b, light in the gap."""
    sf = S(); c = sf.getCanvas(); D = _door_img(dark); w = W / 2; src = [skia.Point(0, 0), skia.Point(w, 0), skia.Point(w, H), skia.Point(0, H)]
    closing = k < .46; u = eio(k / .46) if closing else (1. if k < .56 else eio((k - .56) / .44)); an = math.radians(82) * ((1 - u) if closing else (u if k >= .56 else 0)); z = (1 + .55 * math.sin(an)) if closing else (1 - .3 * math.sin(an)); fw = w * math.cos(an)
    c.drawImage(to_img(a if closing else b), 0, 0)
    if closing: c.drawRect(skia.Rect(0, 0, W, H), P((10, 6, 2), .5 * u))
    else: c.drawRect(skia.Rect(fw, 0, W - fw, H), P((255, 214, 130), .4 * (1 - u) * (k >= .56), BlendMode=skia.BlendMode.kPlus))
    for g in (-1, 1):
        x0 = 0 if g < 0 else W; xe = x0 - g * fw; m = skia.Matrix(); m.setPolyToPoly(src, [skia.Point(x0, 0), skia.Point(xe, CY - CY * z), skia.Point(xe, CY + CY * z), skia.Point(x0, H)] if g < 0 else [skia.Point(xe, CY - CY * z), skia.Point(x0, 0), skia.Point(x0, H), skia.Point(xe, CY + CY * z)])
        c.drawRect(skia.Rect(xe - 50, 0, xe + 50, H), P((10, 6, 2), .45 * math.sin(an), MaskFilter=blur(36))); c.save(); c.concat(m)
        if g > 0: c.translate(w, 0); c.scale(-1, 1)
        c.drawImage(D, 0, 0, LIN, skia.Paint()); c.drawRect(skia.Rect(0, 0, w, H), P((10, 6, 2), .55 * math.sin(an))); c.restore()
    if not closing and k < .56 or abs(k - .46) < .1: c.drawLine(CX, 0, CX, H, stroke((10, 6, 2), .8, 8))
    return out(sf)


def _keyhole_path(cx, cy, r):
    p = skia.Path(); p.addCircle(cx, cy - r * .35, r * .62); q = skia.Path(); q.moveTo(cx - r * .26, cy - r * .1); q.lineTo(cx + r * .26, cy - r * .1); q.lineTo(cx + r * .46, cy + r * 1.15); q.lineTo(cx - r * .46, cy + r * 1.15); q.close(); return skia.Op(p, q, skia.PathOp.kUnion_PathOp)


def keyhole(a, b, k, cx=CX, cy=CY):
    """The frame goes dark around a keyhole, and b is what we see through it."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); d = clamp(k * 3); c.drawRect(skia.Rect(0, 0, W, H), P((8, 5, 2), .82 * d * (1 - clamp((k - .7) / .3))))
    r = lerp(90, 120, clamp(k * 2.5)) + 4200 * ei(clamp((k - .28) / .72)); p = _keyhole_path(cx, cy, r); c.drawPath(p, P((255, 190, 70), .6, Style=skia.Paint.kStroke_Style, StrokeWidth=40, MaskFilter=blur(24)))
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); z = 1.25 - .25 * eo(k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy); c.drawImage(to_img(b), 0, 0, LIN, skia.Paint()); c.restore(); c.drawPath(p, stroke((255, 226, 150), 1 - .7 * k, 7)); return out(sf)


def mirror_wipe(a, b, k, cx=CX, cy=CY, fx=-1):
    """A bronze mirror is carried across the frame: inside it, b; it grows until b is all there is."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); e = eio(k); x = lerp(cx + fx * 900, cx, eo(clamp(k * 1.6))); r = 260 + 2100 * ei(clamp((k - .2) / .8))
    c.drawCircle(x + 18, cy + 30, r, P((10, 6, 2), .45 * (1 - e), MaskFilter=blur(30))); p = skia.Path(); p.addCircle(x, cy, r); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); gx = lerp(x - r, x + r, k); gl = skia.GradientShader.MakeLinear([skia.Point(gx - 160, 0), skia.Point(gx + 160, 0)], [C((255, 246, 214), 0).toColor(), C((255, 246, 214), .5 * (1 - e)).toColor(), C((255, 246, 214), 0).toColor()]); c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=gl, BlendMode=skia.BlendMode.kPlus)); c.restore()
    c.drawCircle(x, cy, r + 14, stroke((150, 98, 18), 1 - e * .6, 30)); c.drawCircle(x, cy, r + 14, stroke((255, 226, 150), 1 - e * .6, 6)); c.drawCircle(x, cy, r + 30, stroke((40, 26, 10), (1 - e) * .8, 4)); return out(sf)


def hourglass_drain(a, b, k, seed=4):
    """a runs out like the sand of an hourglass: it sinks through a funnel in the middle and b is above it."""
    r = np.random.default_rng(seed); xs = np.arange(W, dtype=np.float32); e = eio(k); lv = lerp(-260, H + 420, e); dip = 420 * math.sin(math.pi * clamp(k * 1.1)); surf_ = lv + dip * np.exp(-((xs - CX) / 260) ** 2) + 6 * np.sin(xs / 37 + k * 9)
    yy = np.arange(H, dtype=np.float32)[:, None]; m = (yy < surf_[None, :]).astype(np.float32); edge = np.exp(-((yy - surf_[None, :]) / 6) ** 2)
    o = a.astype(np.float32) * (1 - m[..., None]) + b.astype(np.float32) * m[..., None]; o = o * (1 - .6 * edge[..., None]) + np.array((236, 186, 80), np.float32) * .6 * edge[..., None]
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(o), 0, 0); top = float(surf_[int(CX)])
    if 0 < k < .95 and top > 6: c.drawRect(skia.Rect(CX - 7, -10, CX + 7, top), P((236, 186, 80), .8)); [c.drawCircle(CX + r.normal(0, 9), r.uniform(0, top), r.uniform(2, 4), P((255, 236, 170), .9)) for _ in range(60)]
    return out(sf)


def window_split(a, b, k, cols=4, rows=2, seed=3, dark=None):
    """The frame becomes a window of panes; pane after pane lights up and shows b."""
    r = np.random.default_rng(seed); order = r.permutation(cols * rows); sf = S(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); B = to_img(b); pw, ph = W / cols, H / rows
    for n, i in enumerate(order):
        x, y = (i % cols) * pw, (i // cols) * ph; u = clamp(k * 1.7 - .7 * n / (cols * rows)); rr = skia.Rect(x, y, x + pw, y + ph)
        if u > 0: c.save(); c.clipRect(rr); c.drawImage(B, 0, 0, LIN, skia.Paint(Alphaf=eo(u))); c.drawRect(rr, P((255, 220, 140), .55 * math.sin(math.pi * u), BlendMode=skia.BlendMode.kPlus)); c.restore()
    fa = 1 - clamp((k - .8) / .2); ln = (40, 26, 10)
    for i in range(1, cols): c.drawLine(i * pw, 0, i * pw, H, stroke(ln, fa, 22)); c.drawLine(i * pw, 0, i * pw, H, stroke((226, 178, 70), fa, 6))
    for j in range(1, rows): c.drawLine(0, j * ph, W, j * ph, stroke(ln, fa, 22)); c.drawLine(0, j * ph, W, j * ph, stroke((226, 178, 70), fa, 6))
    c.drawRect(skia.Rect(0, 0, W, H), stroke(ln, fa, 40)); return out(sf)


def lamp_out(a, b, k, cx=CX, cy=CY):
    """The lamp goes out on a (the dark closes in on one flame), and b comes up from that flame."""
    sf = S(); c = sf.getCanvas(); h = k < .5; u = eio(k / .5) if h else eio((k - .5) / .5); c.drawImage(to_img(a if h else b), 0, 0); R_ = lerp(1700, 40, u) if h else lerp(40, 1900, u)
    g = skia.GradientShader.MakeRadial(skia.Point(cx, cy), max(1., R_), [C((8, 5, 2), 0).toColor(), C((8, 5, 2), .3).toColor(), C((8, 5, 2), 1).toColor()], [0, .55, 1]); c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=g)); fl = math.sin(math.pi * k)
    light(c, cx, cy, 260 * fl + 40, .7 * fl); c.drawOval(skia.Rect(cx - 12 * fl, cy - 34 * fl, cx + 12 * fl, cy + 8 * fl), P((255, 240, 190), fl)); return out(sf)


TRS = {'door_swing': lambda t, d: [(t + d * .1, 'whoosh_low', .45, .7), (t + d * .44, 'hit_soft', .9, .62), (t + d * .45, 'punch', .3, .7), (t + d * .7, 'creak', .5)],
       'keyhole': lambda t, d: [(t + .02, 'latch', .7), (t + d * .55, 'whoosh', .4, .8)], 'mirror_wipe': lambda t, d: [(t + d * .2, 'whoosh', .5, 1.05), (t + d * .45, 'glass', .22, .8), (t + d * .55, 'shimmer', .22)],
       'hourglass_drain': lambda t, d: [(t, 'sand', .7), (t + d * .7, 'whoosh_low', .35, .8)], 'window_split': lambda t, d: [(t + d * i / 8, 'tap', .22, 1. + .06 * i) for i in range(8)] + [(t + d * .5, 'shimmer', .18)],
       'lamp_out': lambda t, d: [(t + d * .3, 'snuff', .45), (t + d * .62, 'flame', .25)]}


def more_sounds(X):
    """Recorded effects made from the CC0 library for f08: a creaking door, a latch, a ring of keys, running sand."""
    if 'creak' in X.BANK: return
    def creak(): y = X.pitch(X.filt(X.load('transition/kenney-interface-scroll-001.ogg'), 200, 3000), .42); return X.fade(y, .05, .2)
    def latch(): return X.mixn((X.pitch(X.load('kit/click.ogg'), .55), 1., 0), (X.filt(X.load('impact/kenney-impact-impactpunch-heavy-000.ogg'), 300), .35, .04))
    def jingle(): g = X.load('ding/kenney-interface-glass-001.ogg'); return X.mixn(*[(X.pitch(g, p), .5, d) for p, d in ((2.3, 0), (2.7, .05), (2.1, .11), (2.9, .16), (2.4, .24), (2.6, .33))], (X.load('kit/impact.ogg'), .6, 0))
    def sand(): y = X.load('transition/fs-702773-swipe-wav.ogg'); y = X.filt(np.concatenate([X.pitch(y, .55), X.pitch(y, .6)[::-1]]), 1800, 9000); return X.fade(y, .2, .4)
    X.BANK.update(creak=creak, latch=latch, jingle=jingle, sand=sand)


# ================================================================ f09 · The Father: new objects and transitions (23/12/2026)
GOLDLN = (226, 178, 70)
PLAN_WALLS = [(.02, .02, .98, .02), (.02, .02, .02, .92), (.98, .02, .98, .92), (.02, .92, .44, .92), (.56, .92, .98, .92), (.44, .92, .44, 1.), (.56, .92, .56, 1.),
              (.02, .19, .38, .19), (.62, .19, .98, .19), (.38, .19, .38, .38), (.62, .19, .62, .38), (.38, .38, .46, .38), (.54, .38, .62, .38),
              (.02, .38, .30, .38), (.70, .38, .98, .38), (.30, .38, .38, .38), (.62, .38, .70, .38), (.02, .56, .30, .56), (.70, .56, .98, .56), (.02, .74, .30, .74), (.70, .74, .98, .74),
              (.30, .38, .30, .44), (.30, .50, .30, .62), (.30, .68, .30, .80), (.30, .86, .30, .92), (.70, .38, .70, .44), (.70, .50, .70, .62), (.70, .68, .70, .80), (.70, .86, .70, .92)]
PLAN_ROOMS = {'garden': (.02, .02, .98, .19), 'tablinum': (.38, .19, .62, .38), 'atrium': (.30, .38, .70, .92), 'L1': (.02, .38, .30, .56), 'L2': (.02, .56, .30, .74), 'L3': (.02, .74, .30, .92),
              'R1': (.70, .38, .98, .56), 'R2': (.70, .56, .98, .74), 'R3': (.70, .74, .98, .92)}


def floorplan(c, x, y, w, h, k=1., lit=None, a=1., dark=False, door=0., seed=2):
    """A Roman house in plan, centred on (x, y): garden, tablinum, atrium with its basin, six small rooms. It draws itself wall by wall (k 0..1);
    lit = {room: 0..1} fills a room with gold. Returns the function that maps plan coordinates (0..1) to the canvas."""
    ln = GOLDLN if dark else INK; X_ = lambda u: x - w / 2 + u * w; Y_ = lambda v: y - h / 2 + v * h; n = len(PLAN_WALLS); r = np.random.default_rng(seed)
    for name, q in (lit or {}).items():
        if q <= 0: continue
        x0, y0, x1, y1 = PLAN_ROOMS[name]; rr = skia.Rect(X_(x0), Y_(y0), X_(x1), Y_(y1)); cx_, cy_ = (rr.left() + rr.right()) / 2, (rr.top() + rr.bottom()) / 2
        light(c, cx_, cy_, max(rr.width(), rr.height()) * .95, .55 * q * a); g = skia.GradientShader.MakeRadial(skia.Point(cx_, cy_), max(rr.width(), rr.height()) * .72, [C((255, 240, 190), .95 * q * a).toColor(), C((240, 176, 52), .85 * q * a).toColor(), C((176, 112, 24), .6 * q * a).toColor()], [0, .55, 1]); c.drawRect(rr, skia.Paint(Shader=g))
    imp = skia.Rect(X_(.42), Y_(.58), X_(.58), Y_(.72))
    if k > .3: c.drawRect(imp, stroke(ln, a * clamp((k - .3) * 3) * .8, 3.6)); c.drawRect(skia.Rect(imp.left() + 12, imp.top() + 12, imp.right() - 12, imp.bottom() - 12), stroke(ln, a * clamp((k - .3) * 3) * .45, 2.4))
    for i, (x0, y0, x1, y1) in enumerate(PLAN_WALLS):
        u = clamp(k * (n + 4) / 4 - i / 4 * 1.0) if k < 1 else 1.
        if u <= 0: continue
        xa, ya, xb, yb = X_(x0), Y_(y0), X_(x1), Y_(y1); c.drawLine(xa, ya, lerp(xa, xb, u), lerp(ya, yb, u), stroke(ln, a, 8 if i < 7 else 5.6))
    for j in range(11):                                                                               # columns of the garden
        if k > .6: c.drawCircle(X_(.10 + j * .078), Y_(.105), 7, stroke(ln, a * clamp((k - .6) * 4) * .8, 3))
    if door > 0:
        xh, yh = X_(.44), Y_(.92); ln_ = (X_(.56) - X_(.44)) * .5; an = math.radians(door * 95)
        c.drawLine(xh, yh, xh - ln_ * math.sin(an) * .9, yh + ln_ * math.cos(an) * .9 * -1 + ln_ * .9 * (1 - 1), stroke(GOLD2 if dark else INK, a, 7))
    return lambda u, v: (X_(u), Y_(v))


def person_top(c, x, y, s=1., a=1., life=0., dark=False, rot=0.):
    """Somebody seen from above (head and shoulders): ink on paper, gold when they are the one being talked about."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if life > .02: light(c, 0, 0, 88, .6 * life * a)
    body = mix((34, 26, 18), (255, 214, 96), life) if not dark else mix((70, 56, 34), (255, 220, 110), life); edge = mix(INK, (120, 70, 8), life) if not dark else (255, 236, 170)
    sh = skia.Rect(-30, -13, 30, 13); c.drawOval(sh, P(body, a)); c.drawOval(sh, stroke(edge, a, 3.4)); c.drawCircle(0, 2, 13, P(mix((236, 226, 204), (255, 246, 214), life), a)); c.drawCircle(0, 2, 13, stroke(edge, a, 3.4)); c.restore()


_COLD = {}


def coldcut(name, clahe=2.2, gamma=1.0):
    """The museum object as cold white stone on black (no warm colour): the hand that holds nothing."""
    def mk():
        from PIL import Image
        im = np.asarray(Image.open(A2 / f'{name}.webp').convert('RGBA')).astype(np.float32); g = im[..., :3] @ np.array((.3, .59, .11), np.float32); al = im[..., 3] / 255
        g8 = cv2.createCLAHE(clahe, (6, 6)).apply(np.clip(g, 0, 255).astype(np.uint8)).astype(np.float32); lo, hi = np.percentile(g8[al > .5], (3, 99.5)); v = np.clip((g8 - lo) / (hi - lo), 0, 1) ** gamma
        col = np.dstack([14 + v * 232, 14 + v * 230, 13 + v * 220]); h, w = v.shape; return to_img(np.dstack([col, al * 255])).withDefaultMipmaps(), w, h
    return cached(('cold', name, clahe, gamma), mk)


def hand_cold(c, x, y, hh, rot=0., a=1., flip=False, name='hand_cold', glow=0.):
    """The cold hand on a dark ground: white plaster, open, holding nothing."""
    G = coldcut(name); w_ = hh * G[1] / G[2]
    if glow > 0: light(c, x, y, hh * 1.1, .30 * glow * a, (230, 226, 214))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-1 if flip else 1, 1); c.drawOval(skia.Rect(-w_ * .46, hh * .34, w_ * .5, hh * .5), P((0, 0, 0), .5 * a, MaskFilter=blur(24))); lay(c, G, 0, 0, hh, 0, a); c.restore()


def hand_small(c, x, y, hh, rot=0., a=1., life=1., flip=False, name='hand_cold'):
    """The small hand: the same shape as a thread of gold light."""
    G = goldcut(name, 1.0, .62, 0., 1., 2.); w_ = hh * G[1] / G[2]; light(c, x, y, hh * 1.6, .55 * life * a)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-1 if flip else 1, 1); lay(c, G, 0, 0, hh, 0, a); c.restore()


def hand_live(c, x, y, hh, rot=0., a=1., flip=False, name='hand_reach', k=1.):
    """The living hand: an ink engraving on paper (warm), opening towards the small one."""
    K = sticker(name, .9, .5, 1.1, 18); b, s, w0, h0 = K[:4]; ww = hh * w0 / h0; c.save(); c.translate(x, y); c.rotate(rot); c.scale(-1 if flip else 1, 1)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    put(c, s, -ww / 2 + 14, -hh / 2 + 22, ww, hh, 1.); put(c, b, -ww / 2, -hh / 2, ww, hh)
    if a < 1: c.restore()
    c.restore()


def rope(c, q, k=1., w=24, a=1., dark=False, k0=0., tw=17.):
    """A twisted rope laid along the curve q (see along()), drawn from k0 to k."""
    o, L = q; k = clamp(k)
    if k <= k0 + .001: return
    ln = (232, 188, 96) if dark else INK; fill = (92, 66, 26) if dark else (216, 196, 156); p = skia.Path(); n = 90; p.moveTo(*at(q, k0))
    for i in range(1, n + 1): p.lineTo(*at(q, lerp(k0, k, i / n)))
    if not dark: c.drawPath(p, P((40, 26, 10), .30 * a, Style=skia.Paint.kStroke_Style, StrokeWidth=w * 1.2, MaskFilter=blur(10)))
    c.drawPath(p, stroke(ln, a, w + 8)); c.drawPath(p, stroke(fill, a, w))
    d0, d1 = k0 * L[-1], k * L[-1]; m = int((d1 - d0) / tw)
    for j in range(m):
        s0 = (d0 + (j + .5) * tw) / L[-1]; x0, y0 = at(q, s0); x1, y1 = at(q, min(1, s0 + .002)); tx, ty = x1 - x0, y1 - y0; nn = math.hypot(tx, ty) or 1; tx, ty = tx / nn, ty / nn; nx, ny = -ty, tx
        c.drawLine(x0 + nx * w * .5 - tx * w * .30, y0 + ny * w * .5 - ty * w * .30, x0 - nx * w * .5 + tx * w * .30, y0 - ny * w * .5 + ty * w * .30, stroke(ln, .85 * a, 3.4))
    c.drawPath(p, stroke((255, 236, 170) if dark else (250, 244, 228), .35 * a, 3, ))


def wax_card(c, x, y, w, h, label, f, rot=0., a=1., k=1.):
    """A card of gold wax with the word pressed into it. k 0..1 = how far it has landed."""
    if k <= 0 or a <= 0: return
    c.save(); c.translate(x, y + (1 - eo(k)) * -260); c.rotate(rot + (1 - eo(k)) * 8); z = 1 + .35 * (1 - eo(k)); c.scale(z, z)
    r = skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), 22, 22); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2 + 8, -h / 2 + 18, w / 2 + 16, h / 2 + 30), 22, 22), P((40, 26, 10), .5 * a, MaskFilter=blur(18)))
    g = skia.GradientShader.MakeLinear([skia.Point(-w / 2, -h / 2), skia.Point(w / 2, h / 2)], [C((252, 222, 130)).toColor(), C((214, 158, 40)).toColor(), C((150, 98, 18)).toColor()], [0, .55, 1]); c.drawRRect(r, skia.Paint(Shader=g, AntiAlias=True, Alphaf=a)); c.drawRRect(r, stroke((92, 58, 8), .9 * a, 4)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2 + 14, -h / 2 + 14, w / 2 - 14, h / 2 - 14), 14, 14), stroke((120, 76, 12), .7 * a, 3))
    line(c, label, f, 3, f.getSize() * .34 + 4, (100, 62, 8), a * .9, 6); line(c, label, f, 0, f.getSize() * .34, (255, 238, 176), a, 6); c.restore()


def crack_lines(c, cx, cy, k, seed=4, n=14, size=1., rgb=(255, 244, 205), glow=True, ang0=0., spread=6.283, a=1.):
    """Cracks that run out of a point, lit from inside. k 0..1."""
    if k <= 0: return
    r = np.random.default_rng(seed)
    for i in range(n):
        an = ang0 + r.uniform(0, spread); x0, y0 = cx, cy; p = skia.Path(); p.moveTo(x0, y0); m = int(10 * clamp(k * 1.5 - i * .02 / max(.1, k)))
        for j in range(10):
            an += r.normal(0, .5); x0 += 34 * size * math.cos(an) * r.uniform(.6, 1.4); y0 += 34 * size * math.sin(an) * r.uniform(.6, 1.4)
            if j < m: p.lineTo(x0, y0)
        if glow: c.drawPath(p, P((255, 190, 70), .6 * clamp(k * 2) * a, Style=skia.Paint.kStroke_Style, StrokeWidth=12 * size, MaskFilter=blur(9), BlendMode=skia.BlendMode.kPlus))
        c.drawPath(p, stroke(rgb, clamp(k * 3) * a, 3.4 * size))


def candle(c, x, y, hh, fl=1., a=1., t=0., dark=True):
    """A wax candle, (x, y) = its foot; the flame breathes."""
    ln = (232, 188, 96) if dark else INK; wd = hh * .17; c.drawRect(skia.Rect(x - wd / 2, y - hh, x + wd / 2, y), P((236, 226, 200), a)); c.drawRect(skia.Rect(x - wd / 2, y - hh, x + wd / 2, y), stroke(ln, a, 4)); c.drawLine(x, y - hh, x, y - hh - hh * .09, stroke(ln, a, 4))
    if fl > .02:
        fy = y - hh - hh * .09; br = 1 + .06 * math.sin(t * 13) + .04 * math.sin(t * 23 + 1); light(c, x, fy - hh * .14, hh * 1.4 * fl * br, .8 * a * fl); p = skia.Path(); fh = hh * .26 * fl * br; p.moveTo(x, fy - fh); p.cubicTo(x + wd * .75, fy - fh * .35, x + wd * .5, fy, x, fy); p.cubicTo(x - wd * .5, fy, x - wd * .75, fy - fh * .35, x, fy - fh); p.close()
        c.drawPath(p, P((255, 214, 110), a)); c.drawOval(skia.Rect(x - wd * .22, fy - fh * .5, x + wd * .22, fy), P((255, 250, 228), a))


def fasti(c, x, y, w, h, lit=11, k=1., a=1., t=0., mark=None):
    """A Roman calendar cut in stone: twelve month columns of day letters (A to H) with the K, N and I of the Roman month; the lit one glows gold."""
    c.save(); c.translate(x, y); sh = skia.Rect(-w / 2, -h / 2, w / 2, h / 2); c.drawRect(skia.Rect(-w / 2 + 10, -h / 2 + 24, w / 2 + 22, h / 2 + 40), P((40, 26, 10), .5 * a, MaskFilter=blur(22))); c.drawRect(sh, P((232, 222, 198), a)); c.drawRect(sh, stroke(INK, a, 6)); c.drawRect(skia.Rect(-w / 2 + 14, -h / 2 + 14, w / 2 - 14, h / 2 - 14), stroke(INK, .6 * a, 2.4))
    months = ('IAN', 'FEB', 'MAR', 'APR', 'MAI', 'IVN', 'IVL', 'AVG', 'SEP', 'OCT', 'NOV', 'DEC'); cw = (w - 60) / 12; f = F(nr(700, 14), min(h * .05, cw * .3)); fs = F(nr(600, 12), h * .029); rows = 29; rh = (h - 150) / rows; r = np.random.default_rng(2)
    for i, m_ in enumerate(months):
        cx_ = -w / 2 + 30 + cw * (i + .5); on = (i == lit); kk = clamp(k * 14 - i * .6)
        if on and kk > 0: light(c, cx_, 0, h * .62, .55 * kk * a); c.drawRect(skia.Rect(cx_ - cw * .46, -h / 2 + 28, cx_ + cw * .46, h / 2 - 28), P((248, 196, 70), .8 * kk * a)); c.drawRect(skia.Rect(cx_ - cw * .46, -h / 2 + 28, cx_ + cw * .46, h / 2 - 28), stroke((120, 76, 12), kk * a, 3))
        line(c, m_, f, cx_, -h / 2 + 84, (60, 36, 6) if on else INK, a * kk)
        for j in range(rows):
            y_ = -h / 2 + 120 + j * rh; s_ = 'ABCDEFGH'[j % 8] + ('' if j % 9 else '·'); (line(c, s_, fs, cx_ - cw * .16, y_, (70, 44, 8) if on else INK, a * kk * (.85 if on else .55)), None)
            c.drawLine(cx_ + cw * .06, y_ - fs.getSize() * .3, cx_ + cw * (.06 + .22 * r.uniform(.3, 1)), y_ - fs.getSize() * .3, stroke((70, 44, 8) if on else INK, .4 * a * kk, 2))
    if mark is not None and k > .9: mx, my = -w / 2 + 30 + cw * (lit + .5), -h / 2 + 120 + mark * rh; c.drawOval(skia.Rect(mx - cw * .5, my - rh * 1.2, mx + cw * .5, my + rh * .8), stroke((120, 40, 6) if False else INK, a, 5))
    c.restore()


def stamp(c, s, f, cx, y, t, t0, rgb=INK, a=1., rot=-4., crack=0., out_=None, seed=3):
    """A word stamped on the page: it slams down from a larger size with a ring of dust; `crack` 0..1 splits it with a fracture."""
    k = clamp((t - t0) / .12)
    if k <= 0: return 0
    al = a * (1 - prog(t, out_, .2) if out_ is not None else 1)
    if al <= 0: return 0
    z = 1 + .55 * (1 - eo(k)) + .04 * math.sin(math.pi * clamp((t - t0 - .12) / .2)) * (1 - clamp((t - t0 - .12) / .2)); wd = f.measureText(s); c.save(); c.translate(cx, y); c.rotate(rot * eo(k)); c.scale(z, z)
    p = text_path(s, f, 0, 0); c.drawPath(p, P(rgb, al)); c.drawPath(p, stroke(rgb, al * .8, 3))
    r = np.random.default_rng(seed)
    for _ in range(40):
        xx = r.uniform(-wd / 2, wd / 2); yy = r.uniform(-f.getSize() * .75, 0); c.drawCircle(xx, yy, r.uniform(1.2, 3.4), P((250, 244, 228), al * .55 * r.random()))
    if crack > 0:
        b = p.getBounds(); gp = skia.Path(); gp.moveTo(b.centerX() - 20, b.top() - 10); n = 9
        for i in range(1, n + 1): gp.lineTo(b.centerX() + 36 * math.sin(i * 2.1 + seed) * (1 if i % 2 else -1), lerp(b.top() - 10, b.bottom() + 10, i / n))
        m = skia.PathMeasure(gp, False); seg = skia.Path(); m.getSegment(0, m.getLength() * clamp(crack), seg, True); c.drawPath(seg, stroke((250, 244, 228), al, 15)); c.drawPath(seg, stroke(INK, al, 4)); c.drawPath(seg, P((255, 190, 70), .7 * al * clamp(crack), Style=skia.Paint.kStroke_Style, StrokeWidth=14, MaskFilter=blur(8), BlendMode=skia.BlendMode.kPlus))
    c.restore(); return wd


def _shards(seed=3, g=96):
    def mk():
        r = np.random.default_rng(seed); nx, ny = int(W / g) + 3, int(H / g) + 3; Q = np.zeros((ny, nx, 2)); o = []
        for j in range(ny):
            for i in range(nx): Q[j, i] = ((i - 1 + .5 * (j % 2)) * g + r.uniform(-.3 * g, .3 * g), (j - 1) * g + r.uniform(-.3 * g, .3 * g))
        for j in range(ny - 1):
            for i in range(nx - 1):
                for tri in ((Q[j, i], Q[j, i + 1], Q[j + 1, i]), (Q[j, i + 1], Q[j + 1, i + 1], Q[j + 1, i])):
                    m = np.mean(tri, 0)
                    if -g < m[0] < W + g and -g < m[1] < H + g: o.append(dict(tri=np.array(tri) - m, m=m, v=r.uniform(.6, 1.5), w=r.uniform(-400, 400), f=r.uniform(3, 9), z=r.uniform(0, 1)))
        return o
    return cached(('shards9', seed, g), mk)


def crack_open(a, b, k, cx=CX, cy=CY, seed=3, dark=False):
    """a is stone: cracks run out of (cx, cy), light leaks from them, then the pieces fall away and b is behind."""
    sf = S(); c = sf.getCanvas(); B = to_img(b); A = to_img(a); k1 = .34
    if k < k1:
        c.drawImage(A, 0, 0); u = eo(k / k1); crack_lines(c, cx, cy, u, seed, 16, 1.5); return out(sf)
    c.drawImage(B, 0, 0); u = (k - k1) / (1 - k1); c.drawRect(skia.Rect(0, 0, W, H), P((255, 200, 90), .32 * math.sin(math.pi * clamp(u * 1.3)), BlendMode=skia.BlendMode.kPlus))
    for s in _shards(seed):
        d = math.hypot(s['m'][0] - cx, s['m'][1] - cy) / 1500; v = clamp((u - d * .30) / .62)
        if v >= 1: continue
        e = v * v * 1.8; an = math.atan2(s['m'][1] - cy, s['m'][0] - cx); x = s['m'][0] + math.cos(an) * 420 * s['v'] * v + 0; y = s['m'][1] + math.sin(an) * 260 * s['v'] * v + 1700 * v * v * (.6 + s['z'] * .6)
        fa = 1 - clamp((v - .6) / .4)
        if fa <= 0: continue
        c.save(); c.translate(x, y); c.rotate(s['w'] * e * .5); fl = math.cos(s['f'] * v * .5); sc = 1 + .15 * v; c.scale(sc * max(.35, abs(fl)), sc); p = skia.Path(); p.addPoly([skia.Point(float(q[0]), float(q[1])) for q in s['tri']], True)
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(A, -s['m'][0], -s['m'][1], LIN, skia.Paint(Alphaf=fa)); c.restore(); c.drawPath(p, stroke((255, 232, 170), .8 * fa, 2.2)); c.restore()
    return out(sf)


def floorplan_zoom(a, b, k, cx=CX, cy=CY, seed=1, dark=False):
    """We fall into a room of the plan: its walls grow until they are the frame, and b is inside."""
    sf = S(); c = sf.getCanvas(); z = 1 + .35 * ei(k); c.save(); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy); c.drawImage(to_img(a), 0, 0); c.restore()
    u = eio(clamp(k * 1.05)); hw, hh = lerp(40, 1500, ei(u)), lerp(28, 1000, ei(u)); r_ = skia.Rect(cx - hw, cy - hh, cx + hw, cy + hh); ln = GOLDLN if dark else INK
    c.drawRect(r_, P((255, 214, 120), .55 * (1 - u), MaskFilter=blur(30), BlendMode=skia.BlendMode.kPlus)); c.save(); c.clipRect(r_); zz = .72 + .28 * eo(u); c.translate(cx, cy); c.scale(zz, zz); c.translate(-cx, -cy); c.drawImage(to_img(b), 0, 0, LIN, skia.Paint()); c.restore()
    w_ = 16 * (1 - .6 * u); c.drawRect(r_, stroke((246, 238, 220) if not dark else (20, 14, 8), 1 - clamp((k - .85) / .15), w_ + 8)); c.drawRect(r_, stroke(ln, 1 - clamp((k - .85) / .15), w_)); return out(sf)


def rope_pull(a, b, k, seed=2):
    """A rope goes round the picture and drags it away to the right; b is there where it was."""
    e = eio(k); s = lerp(-90., W + 110., e); ys = np.arange(H, dtype=np.float32); wob = (70 * np.sin(ys / 120 + 3 * k + seed) + 40 * np.sin(ys / 47 + seed)) * math.sin(math.pi * k); bx = s + wob
    xs = np.arange(W, dtype=np.float32)[None, :] * np.ones((H, 1), np.float32); mapy = ys[:, None] * np.ones((1, W), np.float32)
    A_ = cv2.remap(np.ascontiguousarray(a), xs - np.float32(s), mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); o = np.where((xs < bx[:, None])[..., None], b, A_).astype(np.uint8)
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(o), 0, 0)
    if -60 < s < W + 60:
        pts = [(float(bx[i]), float(i)) for i in range(0, H, 8)]; p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
        c.drawPath(p, P((10, 6, 2), .55, Style=skia.Paint.kStroke_Style, StrokeWidth=44, MaskFilter=blur(18))); c.drawPath(p, stroke((40, 26, 10), 1, 30)); c.drawPath(p, stroke((206, 186, 146), 1, 22))
        for i in range(0, H, 17): x0 = float(bx[min(H - 1, i)]); c.drawLine(x0 - 12, i - 8, x0 + 12, i + 8, stroke((40, 26, 10), .8, 3.4))
    return out(sf)


def candle_out(a, b, k, cx=CX, cy=CY, seed=5):
    """The scene gutters to one candle; its smoke climbs and b comes up out of it."""
    sf = S(); c = sf.getCanvas()
    if k < .5:
        u = eio(k / .5); c.drawImage(to_img(a), 0, 0); R_ = lerp(1800, 60, u); fl = 1 - .35 * abs(math.sin(k * 40)) * u
        g = skia.GradientShader.MakeRadial(skia.Point(cx, cy - 120), max(1., R_), [C((8, 5, 2), 0).toColor(), C((8, 5, 2), .45).toColor(), C((8, 5, 2), 1).toColor()], [0, .5, 1]); c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=g)); candle(c, cx, cy + 60, 190, clamp(u * 1.6) * fl, clamp(u * 2), k * 20); return out(sf)
    u = (k - .5) / .5; c.drawImage(to_img(a if False else b), 0, 0); key = ('smoke9', seed)
    if key not in _K: r = np.random.default_rng(seed); n1 = cv2.GaussianBlur(r.random((H, W), np.float32), (0, 0), sigmaX=14, sigmaY=70); n1 = (n1 - n1.min()) / (n1.max() - n1.min()); _K[key] = n1
    n1 = _K[key]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.sqrt(((xx - cx) / W) ** 2 + ((yy - cy) / H * .9) ** 2) + (n1 - .5) * .55 + np.clip((yy - cy) / H, 0, 1) * .25
    m = np.clip((eio(u) * 1.55 - d) * 5.5, 0, 1); dark = np.zeros((H, W, 3), np.float32); dark[...] = (8, 5, 2); o = b.astype(np.float32) * m[..., None] + dark * (1 - m[..., None]); c.drawImage(to_img(o), 0, 0)
    if u < .45: candle(c, cx, cy + 60, 190, 1 - u * 2.2, 1 - clamp((u - .2) / .25), k * 20)
    return out(sf)


def page_turn(a, b, k):
    """A page of the book is turned from the right: its back (a, faint through the paper) lies over the left, b is on the page below."""
    xf = W * (1 - eio(k) * 1.0); xs = np.arange(W, dtype=np.float32)[None, :] * np.ones((H, 1), np.float32); ys = np.arange(H, dtype=np.float32)[:, None] * np.ones((1, W), np.float32)
    o = b.astype(np.float32).copy(); left = xs <= xf; o[left] = a.astype(np.float32)[left]
    flap = (xs < xf) & (xs >= 2 * xf - W)
    if flap.any():
        sx = np.clip(2 * xf - xs, 0, W - 1).astype(np.float32); back = cv2.remap(a, sx, ys, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); u = np.clip((xf - xs) / max(1., W - xf), 0, 1)
        paper_ = np.array((244, 236, 216), np.float32); fl = paper_ * .82 + back * .18; fl = fl * (1 - .30 * u[..., None] ** 1.5) + 14 * np.sin(u[..., None] * 3.14)
        o = np.where(flap[..., None], fl, o)
    sh = np.exp(-((xs - xf) / 22.) ** 2) * (xs >= xf - 1); o = o * (1 - .45 * sh[..., None]); sh2 = np.exp(-((xf - xs) / 60.) ** 2) * (xs < xf) * (1 - flap.astype(np.float32)); o = o * (1 - .25 * sh2[..., None])
    return np.clip(o, 0, 255).astype(np.uint8)


TRS.update({'crack_open': lambda t, d: [(t + .02, 'crack', .6, 1.1), (t + d * .34, 'hit_big', .55, .9), (t + d * .34, 'boom', .4), (t + d * .42, 'glass', .3, .8), (t + d * .55, 'whoosh_low', .35, .8)],
            'floorplan_zoom': lambda t, d: [(t + d * .1, 'whoosh', .45, .8), (t + d * .35, 'dive', .5, 1.), (t + d * .6, 'hit_soft', .45, .8)], 'rope_pull': lambda t, d: [(t + d * .1, 'tear', .5, .9), (t + d * .25, 'whoosh_low', .5, .85), (t + d * .6, 'paper', .5, .8)],
            'candle_out': lambda t, d: [(t + d * .3, 'snuff', .45), (t + d * .55, 'flame', .3), (t + d * .65, 'shimmer', .2, .9)], 'page_turn': lambda t, d: [(t + d * .15, 'paper', .8, .9), (t + d * .5, 'whoosh', .4, .9), (t + d * .85, 'paper_land', .5, .9)]})


# ---- shared from f08 (23/12/2026): people and floors
LITE = (250, 214, 130)


def you_path(c, x, y, s, fill):
    """Head and shoulders of anybody."""
    p = skia.Path(); p.addOval(skia.Rect(-105, -330, 105, -70)); q = skia.Path(); q.moveTo(-60, -110); q.lineTo(60, -110); q.cubicTo(60, -30, 110, -14, 190, 12); q.cubicTo(290, 46, 320, 140, 330, 330); q.lineTo(-330, 330); q.cubicTo(-320, 140, -290, 46, -190, 12); q.cubicTo(-110, -14, -60, -30, -60, -110); q.close(); r = skia.Op(p, q, skia.PathOp.kUnion_PathOp); c.save(); c.translate(x, y); c.scale(s, s); fill(r); c.restore()


def figure(c, x, y, s=1., walk=0., ph=0., a=1., dark=False, staff=False, flip=False, beard=False, sit=False):
    """A man in a cloak seen from the side, (x, y) = his feet. walk 0..1 swings the legs (ph = step phase)."""
    if a <= 0: return
    ln = LITE if dark else INK; body = (14, 10, 6) if dark else INK; c.save(); c.translate(x, y - 6 * walk * abs(math.sin(ph))); c.scale(-s if flip else s, s)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    if not dark and not sit: c.drawOval(skia.Rect(-70, -10, 90, 12), P((40, 26, 10), .35, MaskFilter=blur(8)))
    sw = walk * 24 * math.sin(ph); p = skia.Path()
    for g in (-1, 1):
        if sit: q = skia.Path(); q.addRoundRect(skia.Rect(-14, -164 + 4 * g, 120, -136 + 4 * g), 12, 12); q.addRoundRect(skia.Rect(96, -160, 122, 0), 10, 10); q.addRoundRect(skia.Rect(96, -18, 150, 2), 8, 8); p.addPath(q); continue
        q = skia.Path(); q.addRoundRect(skia.Rect(-12, 0, 12, 150), 10, 10); q.addRoundRect(skia.Rect(-12, 132, 34, 152), 8, 8); m = skia.Matrix(); m.setRotate(g * sw); m.postTranslate(0, -150); q.transform(m); p.addPath(q)
    k = skia.Path(); k.moveTo(-36, -330); k.cubicTo(-62, -250, -74, -190, -66, -122); k.lineTo(60, -118); k.cubicTo(66, -190, 54, -270, 36, -330); k.close(); p.addPath(k); p.addCircle(4, -368, 30); p.addRect(skia.Rect(-10, -346, 16, -322))
    if beard: b = skia.Path(); b.moveTo(10, -352); b.quadTo(44, -340, 30, -306); b.quadTo(14, -318, 6, -336); b.close(); p.addPath(b)
    r = skia.Op(p, skia.Path(), skia.PathOp.kUnion_PathOp) or p
    if dark: c.drawPath(r, P((255, 180, 60), .45, Style=skia.Paint.kStroke_Style, StrokeWidth=12, MaskFilter=blur(8), BlendMode=skia.BlendMode.kPlus)); c.drawPath(r, P(body)); c.drawPath(r, stroke(ln, 1, 3.4))
    else: c.drawPath(r, P(body)); c.drawLine(-30, -300, 40, -150, stroke((250, 245, 232), .22, 3))
    if staff: c.drawLine(52, -262, 92, 0, stroke(ln if dark else INK, 1, 8)); c.drawLine(52, -262, 92, 0, stroke(GOLD2, 1, 3))
    if a < 1: c.restore()
    c.restore()


def floor_ink(c, y=860, x0=140, x1=W - 140): c.drawLine(x0, y, x1, y, stroke(INK, .9, 5)); [c.drawLine(x, y + 6, x - 46, y + 38, stroke(INK, .22, 2.4)) for x in range(int(x0) + 50, int(x1), 30)]


def floor_dark(c, y=860): c.drawLine(120, y, W - 120, y, stroke((226, 178, 70), .45, 3)); [c.drawLine(x, y + 8, x - 60, y + 44, stroke((226, 178, 70), .10, 2)) for x in range(160, W - 60, 34)]


# ================================================================ f10 · December (25/12/2026): the loaf of Pompeii, the glass, the sundial, the January page
def _loaf_edge(r, n=120, seed=7):
    g = np.random.default_rng(seed); ph = g.uniform(0, 6.283, 4); return [r * (1 + .035 * math.sin(3 * z + ph[0]) + .02 * math.sin(7 * z + ph[1]) + .012 * math.sin(13 * z + ph[2])) for z in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def bread(c, x, y, r, a=1., split=0., dark=False, life=0., rot=0., shadow=True):
    """The carbonised loaf of Pompeii from above: round, eight cuts, the string mark in the middle. split 0..1 breaks it into its eight wedges; life 0..1 turns it to gold."""
    if a <= 0 or r <= 0: return
    ln = (232, 188, 96) if dark else INK; body = mix((226, 210, 174), (240, 186, 56), life) if not dark else mix((40, 29, 16), (170, 118, 26), life); E = _loaf_edge(r); n = len(E)
    c.save(); c.translate(x, y); c.rotate(rot)
    if life > .03: light(c, 0, 0, r * 2.6, .75 * life * a)
    if shadow and not dark: c.drawCircle(r * .06, r * .13, r * 1.0, P((40, 26, 10), .42 * a * (1 - .8 * split), MaskFilter=blur(r * .07)))
    for i in range(8):
        z0, z1 = i * math.pi / 4 + .012, (i + 1) * math.pi / 4 - .012; zm = (z0 + z1) / 2; d = split * r * .46; c.save(); c.translate(d * math.cos(zm), d * math.sin(zm)); c.rotate(split * 5 * (1 if i % 2 else -1)); p = skia.Path(); p.moveTo(r * .10 * math.cos(zm), r * .10 * math.sin(zm))
        for j in range(13): z = lerp(z0, z1, j / 12); rr = E[int(z / (2 * math.pi) * n) % n] * (.97 + .03 * math.sin(j * 1.7 + i)); p.lineTo(rr * math.cos(z), rr * math.sin(z))
        p.close(); c.drawPath(p, P(body, a)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        for q in range(11): u = q / 10; c.drawLine(r * (.1 + .9 * u) * math.cos(z0 + .1), r * (.1 + .9 * u) * math.sin(z0 + .1) + 0, r * (.1 + .9 * u) * math.cos(z1 - .1), r * (.1 + .9 * u) * math.sin(z1 - .1), stroke(ln, (.10 + .25 * u) * a * (.8 if dark else 1), 2.2))
        for q in range(9): zz = lerp(z0 + .06, z1 - .06, q / 8); c.drawLine(r * .78 * math.cos(zz), r * .78 * math.sin(zz), r * 1.0 * math.cos(zz), r * 1.0 * math.sin(zz), stroke(ln, .30 * a, 2.4))
        c.restore(); c.drawPath(p, stroke(ln, a, max(3.4, r * .022))); c.restore()
    c.drawCircle(0, 0, r * .095, stroke(ln, .8 * a, 3.4)); c.drawCircle(0, 0, r * .045, P(ln, .6 * a)); c.restore()


def glass_cup(c, x, y, h, fill=0., a=1., dark=False, tilt=0., t=0., wine=(232, 172, 36)):
    """A Roman glass beaker, (x, y) = its foot; fill 0..1 is the wine, its surface trembles."""
    if a <= 0: return
    ln = (232, 188, 96) if dark else INK; wt, wb = h * .64, h * .42; c.save(); c.translate(x, y); c.rotate(tilt)
    if not dark: c.drawOval(skia.Rect(-wb * .7, -h * .035, wb * .7 + 26, h * .05), P((40, 26, 10), .36 * a, MaskFilter=blur(h * .03)))
    p = skia.Path(); p.moveTo(-wt / 2, -h); p.lineTo(-wb / 2, -h * .08); p.quadTo(-wb / 2, 0, -wb / 2 + h * .09, 0); p.lineTo(wb / 2 - h * .09, 0); p.quadTo(wb / 2, 0, wb / 2, -h * .08); p.lineTo(wt / 2, -h); p.close()
    c.drawPath(p, P((44, 34, 22) if dark else (253, 249, 240), .55 * a)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    if fill > .005:
        ys = -h * (.05 + .86 * fill); w = skia.Path(); w.moveTo(-wt, 0)
        for i in range(0, 41): xx = lerp(-wt, wt, i / 40); w.lineTo(xx, ys + 3.2 * math.sin(t * 9 + xx / 22) * (1 if fill < 1 else .4))
        w.lineTo(wt, 0); w.close(); c.drawPath(w, P(wine, .93 * a)); c.drawRect(skia.Rect(-wt, ys - 2, wt, ys + 7), P((255, 232, 160), .8 * a))
        if dark: light(c, 0, -h * .4, h * 1.1, .30 * fill * a)
    c.drawLine(-wt * .34, -h * .90, -wb * .32, -h * .18, stroke((255, 255, 250), .7 * a, max(4, h * .022))); c.restore()
    c.drawPath(p, stroke(ln, a, max(4, h * .024))); c.drawOval(skia.Rect(-wt / 2, -h - h * .04, wt / 2, -h + h * .04), stroke(ln, a, max(3, h * .018))); c.drawOval(skia.Rect(-wb / 2 + h * .03, -h * .04, wb / 2 - h * .03, h * .02), stroke(ln, .6 * a, 2.6)); c.restore()


def sundial(c, x, y, r, hour=10., a=1., dark=False, night=0., t=0.):
    """A Roman sundial laid flat: stone disc, hour lines, a gnomon. The shadow points to the hour; night = no sun, a cold dial and no shadow."""
    if a <= 0: return
    cold = night > .5; ln = (232, 188, 96) if (dark or cold) else INK; c.save(); c.translate(x, y)
    if not (dark or cold): c.drawCircle(r * .05, r * .10, r * 1.0, P((40, 26, 10), .42 * a, MaskFilter=blur(r * .06)))
    c.drawCircle(0, 0, r, P(mix((236, 227, 206), (36, 27, 16), night), a)); c.drawCircle(0, 0, r, stroke(ln, a, 6)); c.drawCircle(0, 0, r * .93, stroke(ln, .7 * a, 2.6)); c.drawCircle(0, 0, r * .30, stroke(ln, .6 * a, 2.4))
    for i in range(25):
        z = math.radians(-90 + i * 7.5); big = i % 2 == 0; r0 = r * (.30 if big else .84); c.drawLine(r0 * math.sin(z), -r0 * math.cos(z), r * .93 * math.sin(z), -r * .93 * math.cos(z), stroke(ln, (.75 if big else .45) * a, 3.2 if big else 2.2))
    for i in range(25):
        z = math.radians(-90 + i * 7.5); (c.drawCircle(r * .975 * math.sin(z), -r * .975 * math.cos(z), 3.4, P(ln, .8 * a)) if i % 2 == 0 else None)
    if not cold:
        th = math.radians((hour - 12) * 15); L = r * .84; q = skia.Path(); q.moveTo(-r * .045 * math.cos(th), -r * .045 * math.sin(th)); q.lineTo(L * math.sin(th), -L * math.cos(th)); q.lineTo(r * .045 * math.cos(th), r * .045 * math.sin(th)); q.close()
        c.drawPath(q, P((20, 14, 8), .72 * a, MaskFilter=blur(5))); c.drawPath(q, P(INK, .55 * a))
        hl = skia.Path(); hl.moveTo(0, 0); hl.lineTo(r * .93 * math.sin(th), -r * .93 * math.cos(th)); c.drawPath(hl, P((255, 190, 70), .6 * a, Style=skia.Paint.kStroke_Style, StrokeWidth=10, MaskFilter=blur(7), BlendMode=skia.BlendMode.kPlus))
    c.drawCircle(0, 0, r * .075, P(GOLD2, a)); c.drawCircle(0, 0, r * .075, stroke(ln, a, 4)); c.restore()


def jan_cal(c, x, y, w, h, marks=(), k=1., a=1., t=0., title='JANUARY', first=4, days=31):
    """A January page (2027 begins on a Friday): the days in a grid; each (day, 0..1) in marks gets our four-pointed star."""
    if a <= 0: return
    c.save(); c.translate(x, y); r = skia.Rect(-w / 2, -h / 2, w / 2, h / 2); c.drawRect(skia.Rect(-w / 2 + 10, -h / 2 + 22, w / 2 + 24, h / 2 + 36), P((40, 26, 10), .45 * a, MaskFilter=blur(22))); c.drawRect(r, P((252, 248, 238), a)); c.drawRect(r, stroke(INK, a, 5)); hb = h * .17
    c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, -h / 2 + hb), P(INK, a)); [c.drawCircle(g * w * .3, -h / 2 + hb * .2, 9, P((252, 248, 238), a)) for g in (-1, 1)]; line(c, title, F(nr(760, 40), hb * .52), 0, -h / 2 + hb * .70, (250, 244, 228), a * clamp(k * 3), 8)
    cw, rh = w / 7, (h - hb) / 5.6; f = F(nr(560, 18), rh * .36); fm = F(nr(700, 18), rh * .5); r0 = np.random.default_rng(3)
    for j, d in enumerate('MTWTFSS'): line(c, d, F(nr(700, 14), rh * .28), -w / 2 + cw * (j + .5), -h / 2 + hb + rh * .42, (110, 100, 86), a * clamp(k * 3))
    for dd in range(1, days + 1):
        i = dd - 1 + first; cx_, cy_ = -w / 2 + cw * (i % 7 + .5), -h / 2 + hb + rh * (1.05 + i // 7); kk = clamp(k * 40 - dd * .9)
        if kk > 0: line(c, str(dd), f, cx_, cy_ + rh * .12, (60, 48, 36), a * kk)
    for dd, mk in marks:
        i = dd - 1 + first; cx_, cy_ = -w / 2 + cw * (i % 7 + .5), -h / 2 + hb + rh * (1.05 + i // 7)
        if mk > 0: c.drawCircle(cx_, cy_, rh * .44 * eo(mk), P((248, 196, 70), .35 * a * mk)); pstar(c, cx_, cy_ + 2, rh * .40 * (.5 + .5 * eo(mk)) * (1 + .06 * math.sin(t * 5 + dd)), a * clamp(mk * 2), t * .3, mk, False)
    c.restore()


# ---- f10 transitions (uint8 RGB in, uint8 RGB out)
def calendar_flip(a, b, k):
    """The old page flips up over the top edge, like a tear-off calendar, and shows b under it."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); u = ei(clamp(k * 1.04)) ** .9; sy = max(.001, math.cos(u * math.pi / 2)) if u < 1 else 0
    if u < .995:
        c.save(); c.translate(0, 0); c.scale(1, sy); c.drawImage(to_img(a), 0, 0); c.drawRect(skia.Rect(0, 0, W, H), P((20, 12, 4), .55 * u)); c.restore(); yb = H * sy; c.drawRect(skia.Rect(0, yb, W, yb + 46), P((20, 12, 4), .42 * (1 - u), MaskFilter=blur(22))); c.drawLine(0, yb, W, yb, stroke((255, 252, 244), .9 * (1 - u), 6))
    for g in range(2): xx = W * (.34 + .32 * g); c.drawCircle(xx, 16, 11, P((20, 14, 8), .9 * (1 - clamp(k * 3)))); c.drawCircle(xx, 16, 5, P((250, 240, 214), 1 - clamp(k * 3)))
    return out(sf)


def tablecloth_pull(a, b, k):
    """a is a cloth yanked off to the right; the table (b) is left standing under it."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); e = eio(clamp(k * 1.06)); rip = 46 * math.sin(math.pi * clamp(k * 1.1)) * np.sin(yy / 60. + k * 9) + 22 * math.sin(math.pi * clamp(k * 1.1)) * np.sin(yy / 23. - k * 14)
    sh = (W + 160) * e + rip * (xx / W); mx = xx - sh; o = cv2.remap(a, mx, yy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0)); inside = ((mx >= 0) & (mx < W)).astype(np.float32)[..., None]; edge = np.clip(1 - np.abs(mx - 0) / 60., 0, 1)[..., None] * inside
    fold = (.5 + .5 * np.sin(yy / 38. + xx / 90. - k * 12))[..., None] * .10 * inside; res = o.astype(np.float32) * (1 - fold) * inside + b.astype(np.float32) * (1 - inside)
    sd = np.clip(1 - (mx - 0) / -1, 0, 1)[..., None] * 0; res = res * (1 - .0 * sd); lead = np.exp(-np.abs(mx) / 40.)[..., None] * (1 - inside) * .30; res = res * (1 - lead); return np.clip(res, 0, 255).astype(np.uint8)


def candle_light(a, b, k, cx=CX, cy=CY):
    """b is lit from a candle flame: a warm pool of light grows over a until it is the whole picture."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.sqrt((xx - cx) ** 2 + ((yy - cy) * 1.1) ** 2); rad = -200 + 1750 * eio(clamp(k * 1.02)) + 14 * math.sin(k * 40); m = np.clip((rad - d) / 340., 0, 1) ** 1.3; m = m[..., None]
    warm = np.exp(-((d - rad * .86) / 190) ** 2)[..., None] * math.sin(math.pi * clamp(k * 1.05)) * np.array((255, 196, 96), np.float32) * .34; return np.clip(a.astype(np.float32) * (1 - m) * (1 - .18 * (1 - m)) + b.astype(np.float32) * m + warm, 0, 255).astype(np.uint8)


def bread_break(a, b, k):
    """A crack runs down the middle of a and the two halves swing open on their lower corners; b waits in the gap."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(b), 0, 0); u = eio(clamp((k - .08) / .85)); r = np.random.default_rng(6); n = 22; ys = np.linspace(-30, H + 30, n); xs = CX + np.cumsum(r.normal(0, 26, n)); xs -= (xs[n // 2] - CX); A_ = to_img(a)
    for g in (-1, 1):
        p = skia.Path(); p.moveTo(CX + g * 4000 if False else (-60 if g < 0 else W + 60), -60)
        p.lineTo(float(xs[0]), float(ys[0]))
        for xx_, yy_ in zip(xs, ys): p.lineTo(float(xx_), float(yy_))
        p.lineTo(-60 if g < 0 else W + 60, H + 60); p.close(); c.save(); c.translate(g * 380 * u, 0 if False else 40 * u * u); c.rotate(g * 7.5 * u); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(A_, 0, 0); c.drawRect(skia.Rect(0, 0, W, H), P((20, 12, 4), .45 * u)); c.restore()
    if k < .5:
        q = skia.Path(); q.moveTo(float(xs[0]), float(ys[0]))
        for xx_, yy_ in zip(xs, ys): q.lineTo(float(xx_), float(yy_))
        c.drawPath(q, stroke((255, 214, 120), 1 - k * 2, 5)); c.drawPath(q, P((255, 180, 60), .6 * (1 - k * 2), Style=skia.Paint.kStroke_Style, StrokeWidth=16, MaskFilter=blur(9), BlendMode=skia.BlendMode.kPlus))
    for _ in range(46):
        px, py, v = CX + r.normal(0, 90), r.uniform(0, H), r.uniform(80, 360)
        if k > .05: yy_ = py + v * (k - .05) ** 1.4 * 3; c.drawCircle(px + r.normal(0, 40) * k, yy_ % H, r.uniform(2, 5.5), P((240, 218, 160), (1 - k) * .8))
    return out(sf)


def glass_fill(a, b, k):
    """b fills the screen from the bottom like wine in a glass; a is seen through the rising surface."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); lev = H + 70 - (H + 140) * eio(clamp(k * 1.02)); p = skia.Path(); p.moveTo(-10, H + 20)
    for i in range(0, 61): xx = lerp(-10, W + 10, i / 60); p.lineTo(xx, lev + 14 * math.sin(xx / 150. + k * 14) * math.sin(math.pi * clamp(k * 1.1)) + 5 * math.sin(xx / 41. - k * 20))
    p.lineTo(W + 10, H + 20); p.close(); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); c.drawRect(skia.Rect(0, lev - 10, W, lev + 150), P((255, 190, 70), .26, BlendMode=skia.BlendMode.kPlus, MaskFilter=blur(40))); c.restore()
    if 0 < k < 1: c.drawPath(p, stroke((255, 226, 150), .95 * math.sin(math.pi * k), 5))
    r = np.random.default_rng(8)
    for _ in range(26): bx = r.uniform(0, W); by = lev + r.uniform(30, 520); c.drawCircle(bx, by - 90 * k * r.random(), r.uniform(3, 9), stroke((255, 236, 180), .5 * math.sin(math.pi * clamp(k)), 2.6)) if by < H else None
    return out(sf)


TRS.update({'calendar_flip': lambda t, d: [(t + d * .12, 'paper', .85, .9), (t + d * .55, 'whoosh', .35, .9), (t + d * .86, 'hit_soft', .6, .8)],
            'tablecloth_pull': lambda t, d: [(t + d * .05, 'whoosh', .7, .8), (t + d * .2, 'slide', .5, .9), (t + d * .3, 'glass', .3, .9), (t + d * .34, 'glass2', .25, .8), (t + d * .55, 'tap', .35, 1.1), (t + d * .8, 'hit_soft', .5, .8)],
            'candle_light': lambda t, d: [(t + .02, 'flame', .5), (t + d * .4, 'shimmer', .3, .9), (t + d * .6, 'bell', .2, .8)],
            'bread_break': lambda t, d: [(t + .05, 'crack', .8, .9), (t + d * .25, 'hit_soft', .9, .65), (t + d * .35, 'whoosh_low', .5, .8), (t + d * .6, 'sand', .3, 1.1)],
            'glass_fill': lambda t, d: [(t + .02, 'drop', .55, .9), (t + d * .2, 'whoosh_low', .5, .9), (t + d * .45, 'glass', .3, 1.1), (t + d * .8, 'shimmer', .3)]})


def sundial_sweep(a, b, k, cx=CX, cy=CY):
    """b is revealed by a shadow that sweeps round a point like the shadow on a sundial."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); an = (np.degrees(np.arctan2(xx - cx, -(yy - cy))) + 360) % 360; lim = 360 * eio(clamp(k * 1.02)); m = np.clip((lim - an) / 3., 0, 1)[..., None]; edge = np.exp(-((an - lim) / 2.2) ** 2)[..., None] * math.sin(math.pi * clamp(k)) * np.array((255, 214, 120), np.float32) * .85
    return np.clip(a.astype(np.float32) * (1 - m) + b.astype(np.float32) * m + edge, 0, 255).astype(np.uint8)


TRS.update({'sundial_sweep': lambda t, d: [(t + d * .05, 'sweep', .5, .9), (t + d * .3, 'tick', .3, 1.), (t + d * .55, 'tick', .3, 1.1), (t + d * .8, 'tick', .3, 1.2)], 'cross': lambda t, d: [(t + d * .3, 'shimmer', .2, .9)]})


# ================================================================ f11 · Audit: new objects and transitions (28/12/2026)
CLAY = (226, 190, 140); GLD = (236, 176, 44)


def _amph_path():
    p = skia.Path(); p.moveTo(-95, -500); p.lineTo(95, -500); p.lineTo(66, -400); p.cubicTo(66, -330, 235, -310, 225, -140); p.cubicTo(218, 40, 160, 300, 52, 470); p.lineTo(40, 500); p.lineTo(-40, 500); p.lineTo(-52, 470); p.cubicTo(-160, 300, -218, 40, -225, -140); p.cubicTo(-235, -310, -66, -330, -66, -400); p.close(); return p


_AY = (-400, -330, -250, -140, 0, 150, 300, 470); _AW = (66, 110, 190, 225, 222, 200, 160, 52)
CRACK_AT = ((-196, -100), (196, -30), (-122, 200))                                    # where the three cracks start, in the jar's own coordinates


def crack_pts(i, n=5):
    r = np.random.default_rng(40 + i); x0, y0 = CRACK_AT[i]; d = -1 if x0 > 0 else 1; pts = [(x0, y0)]
    for j in range(n): x0 += 5 * d + r.normal(0, 13); y0 += 30 + r.uniform(0, 12); pts.append((x0, y0))
    return pts


def amphora(c, x, y, h, a=1., rot=0., dark=False, cracks=(0., 0., 0.), stream=(0., 0., 0.), t=0., floor=None, pool=0., life=1., fill=1.):
    """A Roman storage jar; (x, y) = the middle of its body, h = its height. Three cracks (k 0..1) open in it. From each open crack a gold
    thread (stream 1) or drops (stream < .5) fall to `floor`; `pool` grows a gold puddle under them. fill < 1 shows the level inside (dark only)."""
    if a <= 0: return
    s = h / 1000.; ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot)); fl = floor if floor is not None else y + 515 * s + 6; body = _amph_path(); ln = (232, 184, 84) if dark else INK
    if not dark: c.drawOval(skia.Rect(x - 250 * s, fl - 16 * s, x + 270 * s, fl + 30 * s), P((40, 26, 10), .42 * a, MaskFilter=blur(16 * s)))
    elif life > .02: light(c, x, y, 640 * s, .22 * life * a)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    for g in (-1, 1):                                                                # the two handles
        hp = skia.Path(); hp.moveTo(g * 70, -392); hp.cubicTo(g * 200, -430, g * 290, -330, g * 224, -205)
        c.drawPath(hp, stroke(ln, 1, 44)); c.drawPath(hp, stroke((70, 52, 24) if dark else CLAY, 1, 30))
    gr = skia.GradientShader.MakeLinear([skia.Point(-230, 0), skia.Point(230, 0)], [C((52, 38, 20) if dark else (240, 214, 168)).toColor(), C((34, 25, 14) if dark else CLAY).toColor(), C((22, 16, 9) if dark else (196, 160, 110)).toColor()], [0, .5, 1]); c.drawPath(body, skia.Paint(Shader=gr, AntiAlias=True)); c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
    for u in (-.82, -.55, -.28, 0, .28, .55, .82):
        pts = [(u * float(np.interp(yy, _AY, _AW)), yy) for yy in np.linspace(-390, 480, 14)]; pp = skia.Path(); pp.moveTo(*pts[0]); [pp.lineTo(*q) for q in pts[1:]]; c.drawPath(pp, stroke(ln, (.08 + .12 * (u + 1) / 2) * (.8 if dark else 1), 2.4))
    for yy in (-300, -150, 20, 190):
        wd = float(np.interp(yy, _AY, _AW)); pp = skia.Path(); pp.moveTo(-wd, yy); pp.quadTo(0, yy + 34, wd, yy); c.drawPath(pp, stroke(ln, .55, 3.4))
    c.restore(); c.drawPath(body, stroke(ln, 1, 7)); c.drawOval(skia.Rect(-100, -516, 100, -484), P((60, 42, 18) if dark else (176, 140, 92))); c.drawOval(skia.Rect(-100, -516, 100, -484), stroke(ln, 1, 6)); c.drawOval(skia.Rect(-66, -508, 66, -492), P((12, 8, 4)))
    if dark and fill < 1:                                                          # the level inside, seen through the wall in gold light
        lv = 470 - (470 + 330) * fill; c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True); c.drawRect(skia.Rect(-260, lv, 260, 520), P((236, 170, 40), .30 * a, BlendMode=skia.BlendMode.kPlus)); c.drawLine(-260, lv, 260, lv, stroke((255, 226, 150), .9 * a, 5)); c.restore()
    for i, k in enumerate(cracks):
        if k <= 0: continue
        pts = crack_pts(i); n = max(1, int(round(k * (len(pts) - 1)))); pp = skia.Path(); pp.moveTo(*pts[0]); [pp.lineTo(*q) for q in pts[1:n + 1]]
        c.drawPath(pp, P((255, 190, 70), .55 * min(1, k * 1.6), Style=skia.Paint.kStroke_Style, StrokeWidth=26, MaskFilter=blur(11), BlendMode=skia.BlendMode.kPlus)); c.drawPath(pp, stroke((26, 16, 6) if not dark else (255, 224, 150), 1, 9)); c.drawPath(pp, stroke(GLD if not dark else (255, 250, 220), .95, 3.6))
    if a < 1: c.restore()
    c.restore()
    for i, st in enumerate(stream):
        if st <= 0 or cracks[i] <= 0: continue
        lx, ly = crack_pts(i)[max(1, int(round(cracks[i] * 5)))]; wx, wy = x + s * (lx * ca - ly * sa), y + s * (lx * sa + ly * ca)
        if wy >= fl: continue
        if st > .45: e = clamp((st - .45) / .55); c.drawLine(wx, wy, wx, fl, P((236, 170, 40), .32 * a * e, Style=skia.Paint.kStroke_Style, StrokeWidth=(12 + 10 * e) * s * 2, MaskFilter=blur(8), BlendMode=skia.BlendMode.kPlus)); c.drawLine(wx, wy, wx, fl, stroke(ln if not dark else (255, 250, 214), a, (5 + 5 * e) * s * 2 + 3)); c.drawLine(wx, wy, wx, fl, stroke(GLD, a, (2.5 + 4 * e) * s * 2 + 1.5))
        for j in range(5 if st <= .55 else 0):
            f_ = (t * (.8 + .5 * st) + j / 5. + i * .21) % 1.; yy = wy + (fl - wy) * f_ ** 1.7; r_ = (7 + 6 * st) * s * 2 * (1 - .3 * f_)
            if yy < fl - 8: c.drawOval(skia.Rect(wx - r_ * .8, yy - r_ * 1.5, wx + r_ * .8, yy + r_ * .7), P(ln, a)); c.drawOval(skia.Rect(wx - r_ * .5, yy - r_ * 1.2, wx + r_ * .5, yy + r_ * .5), P(GLD if not dark else (255, 226, 150), a))
    if pool > 0:
        ps = []
        for i, st in enumerate(stream):
            if st <= 0 or cracks[i] <= 0: continue
            lx, ly = crack_pts(i)[max(1, int(round(cracks[i] * 5)))]; wx = x + s * (lx * ca - ly * sa); ps.append((wx, (30 + 260 * pool * min(1, st * 1.4)) * s * 2))
        for ink_ in (1, 0):
            for wx, pw in ps: c.drawOval(skia.Rect(wx - pw - 5 * ink_, fl - 8 * s * 2 - pw * .06 - 4 * ink_, wx + pw + 5 * ink_, fl + 12 * s * 2 + pw * .1 + 4 * ink_), P(ln, .9 * a) if ink_ else P(GLD if not dark else (240, 190, 70), a))


def abacus(c, x, y, w, pos=(0, 0, 0, 0, 0), a=1., dark=False, rot=0., n=9, hot=()):
    """A counting board: a plate with rods of beads. pos[i] = how many of rod i's n beads have been slid to the right (fractions glide). (x, y) = the middle."""
    if a <= 0: return
    r_ = len(pos); h = w * (.18 + .115 * r_); ln = (232, 184, 84) if dark else INK; c.save(); c.translate(x, y); c.rotate(rot)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    rr = skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), 22, 22)
    if not dark: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2 + 8, -h / 2 + 18, w / 2 + 16, h / 2 + 34), 22, 22), P((40, 26, 10), .42, MaskFilter=blur(20)))
    c.drawRRect(rr, P((46, 34, 18) if dark else (232, 214, 176))); c.drawRRect(rr, stroke(ln, 1, 7)); inner = skia.RRect.MakeRectXY(skia.Rect(-w / 2 + 30, -h / 2 + 30, w / 2 - 30, h / 2 - 30), 10, 10); c.drawRRect(inner, P((20, 14, 8) if dark else (248, 242, 224))); c.drawRRect(inner, stroke(ln, .8, 3.4))
    bw = (w - 150) / (n + 1.6); bh = min(66, (h - 90) / r_ * .78); x0, x1 = -w / 2 + 62, w / 2 - 62
    for i in range(r_):
        yy = -h / 2 + 30 + (h - 60) * (i + .5) / r_; c.drawLine(x0 - 10, yy, x1 + 10, yy, stroke(ln, 1, 5))
        for j in range(n):
            f = eio(clamp(pos[i] - (n - 1 - j))); xl = x0 + (j + .5) * bw; xr = x1 - (n - j - .5) * bw; xx = lerp(xl, xr, f); col = mix((236, 222, 190) if not dark else (110, 92, 66), GLD if not dark else (255, 214, 120), f)
            if f > .02 and f < .98: c.drawOval(skia.Rect(xx - bw * .8, yy - bh * .6, xx + bw * .8, yy + bh * .6), P((255, 190, 70), .35, MaskFilter=blur(9), BlendMode=skia.BlendMode.kPlus))
            c.drawOval(skia.Rect(xx - bw * .56, yy - bh * .5, xx + bw * .56, yy + bh * .5), P(col)); c.drawOval(skia.Rect(xx - bw * .56, yy - bh * .5, xx + bw * .56, yy + bh * .5), stroke(ln, 1, 3.6)); c.drawArc(skia.Rect(xx - bw * .34, yy - bh * .36, xx + bw * .2, yy + bh * .1), 200, 70, False, stroke((255, 250, 230), .6, 3))
    if a < 1: c.restore()
    c.restore()


def ledger(c, x, y, w, h, colk=(1., 1., 1.), heads=('TAKEN', 'FILCHED', 'SLIPPED'), hk=(1., 1., 1.), a=1., rows=8, f=None, dark=False):
    """An account book, one page seen from above, ruled into columns (colk = how far each rule has been drawn). Returns the geometry in canvas
    coordinates: ([(x centre, width)], [y of each row line], y of the header rule)."""
    if a <= 0: return [], [], 0
    f = f or F(nr(780, 56), 56) if f is None else f; col = (232, 184, 84) if dark else INK; n = len(heads); bx0, bx1, by0, by1 = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawRect(skia.Rect(bx0 - 22, by0 - 20, bx1 + 22, by1 + 24), P((40, 26, 10), .45 * (0 if dark else 1), MaskFilter=blur(24))); c.drawRect(skia.Rect(bx0 - 22, by0 - 20, bx1 + 22, by1 + 22), P((38, 28, 16) if not dark else (60, 44, 20))); c.drawRect(skia.Rect(bx0 - 22, by0 - 20, bx1 + 22, by1 + 22), stroke(col if dark else (120, 100, 60), .8, 3))
    c.drawRect(skia.Rect(bx0, by0, bx1, by1), P((250, 244, 228) if not dark else (28, 21, 12))); c.drawRect(skia.Rect(bx0, by0, bx1, by1), stroke((206, 190, 160) if not dark else col, .8, 2)); m0, m1 = bx0 + 50, bx1 - 40; cw = (m1 - m0) / n; hy = by0 + 112; ys = [hy + (by1 - 50 - hy) * (i + 1) / rows for i in range(rows)]
    for yy in ys: c.drawLine(m0, yy, m1, yy, stroke(col, .20, 2))
    c.drawLine(m0, hy, m1, hy, stroke(col, .85, 5)); c.drawLine(m0 - 14, by0 + 22, m0 - 14, by1 - 22, stroke(col, .5, 2.4)); geo = []
    for i in range(n + 1):
        k = colk[min(i, n - 1)] if i < n else colk[-1]; xx = m0 + cw * i; c.drawLine(xx, by0 + 24, xx, lerp(by0 + 24, by1 - 24, k), stroke(col, .9, 4.4))
    for i in range(n):
        geo.append((m0 + cw * (i + .5), cw)); k = hk[i]
        if k > 0 and heads[i]: line(c, heads[i], f, m0 + cw * (i + .5), by0 + 82 + (1 - k) * 22, col, k, 4)
    if a < 1: c.restore()
    return geo, ys, hy


# ---- transitions
def pour_drain(a, b, k):
    """The old scene drains out of the bottom like a jar being emptied; the new one is left behind, under a gold meniscus and a few late drips."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); e = eio(clamp(k * 1.03)); xs = np.linspace(-30, W + 30, 70); wv = math.sin(math.pi * clamp(k * 1.04)); ys = -90 + (H + 180) * e + wv * (34 * np.sin(xs / 130. + k * 9) + 13 * np.sin(xs / 37. - k * 17)) + 60 * wv * np.sin(xs / 700.)
    p = skia.Path(); p.moveTo(-30, -60); [p.lineTo(float(xx), float(yy)) for xx, yy in zip(xs, ys)]; p.lineTo(W + 30, -60); p.close(); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); c.restore()
    if 0 < k < 1:
        q = skia.Path(); q.moveTo(float(xs[0]), float(ys[0])); [q.lineTo(float(xx), float(yy)) for xx, yy in zip(xs, ys)]; c.drawPath(q, P((255, 190, 70), .5 * wv, Style=skia.Paint.kStroke_Style, StrokeWidth=26, MaskFilter=blur(12), BlendMode=skia.BlendMode.kPlus)); c.drawPath(q, stroke((255, 232, 168), .95 * wv, 6)); r = np.random.default_rng(12)
        for _ in range(16): j = int(r.integers(2, 68)); L = r.uniform(60, 280) * (e ** .6); c.drawLine(float(xs[j]), float(ys[j]), float(xs[j]), float(ys[j]) + L, stroke(GLD, .8 * wv, r.uniform(3, 7)))
    return out(sf)


def abacus_slide(a, b, k, rows=7):
    """Rods of beads sweep across the screen, left to right, one rod after another; the new scene is uncovered behind the beads."""
    sf = S(); c = sf.getCanvas(); hh = H / rows; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); bx = np.zeros(H, np.float32); bwid = 46.; us = []
    for i in range(rows): u = eio(clamp((k * 1.45 - i * .075) / .62)); us.append(u); bx[int(i * hh):int((i + 1) * hh) + 1] = -20 + (W + 20 + 9 * bwid) * u
    m = (xx < bx[:, None]).astype(np.float32)[..., None]; img = b.astype(np.float32) * m + a.astype(np.float32) * (1 - m); c.drawImage(to_img(img), 0, 0)
    for i, u in enumerate(us):
        yc = (i + .5) * hh; c.drawLine(0, yc, W, yc, stroke(INK, .55 * clamp(u * 8) * (1 - clamp((u - .95) * 20)), 4))
        if u <= 0 or u >= 1: continue
        for j in range(9):
            xj = -20 + (W + 20 + 9 * bwid) * u - (j + .5) * bwid
            if -40 < xj < W + 40: r = hh * .30; c.drawOval(skia.Rect(xj - bwid * .52, yc - r, xj + bwid * .52, yc + r), P((255, 190, 70), .4, MaskFilter=blur(8), BlendMode=skia.BlendMode.kPlus)); c.drawOval(skia.Rect(xj - bwid * .5, yc - r * .92, xj + bwid * .5, yc + r * .92), P(GLD)); c.drawOval(skia.Rect(xj - bwid * .5, yc - r * .92, xj + bwid * .5, yc + r * .92), stroke(INK, 1, 3.4)); c.drawArc(skia.Rect(xj - bwid * .3, yc - r * .66, xj + bwid * .12, yc - r * .1), 200, 70, False, stroke((255, 250, 230), .7, 3))
    return out(sf)


def ledger_rule(a, b, k):
    """Two ink rules cut the page into three columns, and the new scene is written into each column from the top, a pen line leading it down."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); B = to_img(b); xs = (0, W / 3, 2 * W / 3, W); rk = eio(clamp(k / .28))
    for i in range(3):
        u = eio(clamp((k - .16 - i * .13) / .5)); y1 = (H + 6) * u; c.save(); c.clipRect(skia.Rect(xs[i] + 2, 0, xs[i + 1] - 2, y1)); c.drawImage(B, 0, 0); c.restore()
        if 0 < u < 1: c.drawLine(xs[i] + 2, y1, xs[i + 1] - 2, y1, stroke(INK, .9, 5)); c.drawCircle(lerp(xs[i] + 40, xs[i + 1] - 40, u), y1, 11, P(GLD)); c.drawCircle(lerp(xs[i] + 40, xs[i + 1] - 40, u), y1, 11, stroke(INK, 1, 3))
    for x_ in xs[1:3]: c.drawLine(x_, 0, x_, H * rk, stroke(INK, .95 * (1 - clamp((k - .88) * 9)), 6))
    return out(sf)


def coin_flip(a, b, k):
    """The picture is a coin: it turns on its upright axis, the old face goes edge-on in gold, and the new face comes round."""
    s = math.cos(math.pi * k); img = a if k < .5 else b; sx = max(.012, abs(s)); sf = S(); c = sf.getCanvas(); c.drawRect(skia.Rect(0, 0, W, H), P((14, 10, 6))); sy = 1 - .10 * (1 - abs(s)); c.save(); c.translate(CX, CY); c.scale(sx, sy); c.translate(-CX, -CY); c.drawImage(to_img(img), 0, 0, LIN); c.drawRect(skia.Rect(0, 0, W, H), P((20, 12, 4), .5 * (1 - abs(s)))); c.restore()
    e = 1 - abs(s); hw = W / 2 * sx
    if e > .05: c.drawRect(skia.Rect(CX - hw - 14 * e, CY - H / 2 * sy, CX + hw + 14 * e, CY + H / 2 * sy), stroke((236, 176, 44), e, 16 * e + 2)); c.drawRect(skia.Rect(CX - hw - 6, CY - H / 2 * sy, CX + hw + 6, CY + H / 2 * sy), P((255, 190, 70), .3 * e, Style=skia.Paint.kStroke_Style, StrokeWidth=30, MaskFilter=blur(14), BlendMode=skia.BlendMode.kPlus))
    return out(sf)


def seal_stamp(a, b, k, cx=CX, cy=CY):
    """A gold seal comes down on the page with a thud; from under it the new scene spreads in a scalloped ring of wax."""
    sf = S(); c = sf.getCanvas(); c.drawImage(to_img(a), 0, 0); u1 = clamp(k / .24); u2 = eio(clamp((k - .26) / .66)); R0 = 170; mx = math.hypot(max(cx, W - cx), max(cy, H - cy)) + 160
    if u2 > 0:
        rad = R0 * .8 + (mx - R0 * .8) * u2; p = skia.Path(); n = 90
        for i in range(n + 1): th = i * 2 * math.pi / n; q = rad * (1 + .045 * (1 - u2) * math.sin(14 * th + 2)); (p.moveTo if i == 0 else p.lineTo)(cx + q * math.cos(th), cy + q * math.sin(th))
        p.close(); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawImage(to_img(b), 0, 0); c.restore(); c.drawPath(p, stroke((120, 78, 14), .9 * (1 - u2 * .8), 14)); c.drawPath(p, stroke((255, 214, 120), .8 * (1 - u2), 4))
    al = 1 - clamp((k - .60) / .22); z = 1 + .75 * (1 - eo(u1)) ** 1.5
    if al > 0 and k > 0: c.save(); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy); seal(c, cx, cy, R0, al * clamp(k * 14), -.2); c.restore()
    if .22 < k < .5: q = (k - .22) / .28; c.drawCircle(cx, cy, R0 * (1.1 + 1.6 * q), stroke((255, 226, 150), .7 * (1 - q), 8 * (1 - q) + 1))
    return out(sf)


TRS.update({'pour_drain': lambda t, d: [(t + d * .05, 'drop', .55, .8), (t + d * .25, 'whoosh_low', .5, .8), (t + d * .55, 'glass', .22, .9), (t + d * .8, 'drop', .3, 1.1)],
            'abacus_slide': lambda t, d: [(t + d * (.08 + .09 * i), 'tick2', .3, .9 + .05 * i) for i in range(7)] + [(t + d * .2, 'whoosh', .3, 1.1)],
            'ledger_rule': lambda t, d: [(t + d * .05, 'marker', .45, .9), (t + d * .2, 'ink', .5, .9), (t + d * .42, 'ink', .5, 1.), (t + d * .62, 'paper', .4, 1.)],
            'coin_flip': lambda t, d: [(t + d * .05, 'coin', .6, 1.), (t + d * .45, 'whoosh', .3, 1.2), (t + d * .55, 'coin', .55, 1.25)],
            'seal_stamp': lambda t, d: [(t + d * .22, 'stamp', .9, .85), (t + d * .22, 'hit_soft', .6, .8), (t + d * .4, 'whoosh_low', .45, .8), (t + d * .5, 'shimmer', .3)]})
