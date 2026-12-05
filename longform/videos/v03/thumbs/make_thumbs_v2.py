"""Thumbnails v2 for long-form #3 (You're Not Kind. You're Afraid.), redone 05/12/2026 after Everson's note
("the thumbnail isn't interesting"). What the outliers on this topic do (Stoic Saga 10.8x, Stoic Journal, see
REFERENCIAS.md "Thumbnails"): one big stern statue face in high-contrast black and white, one gesture or object
that says the idea, and 2-3 huge words in a heavy condensed sans, white + yellow, filling half the frame.

Our version: the bronze head of the Capitoline Marcus Aurelius (Wikimedia Commons, "Ancient statue of emperor
Marcus Aurelius.jpg", CC0; branch `assets`, img/wc-145689130), cut out of its sky, graded to gold-on-black,
plus one tension element per variation:
  A  marionette strings from a control bar into his head      "YES MAN."
  B  the same strings                                          "THEIR PUPPET."
  C  the Capitoline equestrian Marcus with his hand raised      "SAY NO."
     (Wikimedia Commons, "2014 equestrian-statue-of-marcus-aurelius-3-left-corner-closeup…", public domain;
     branch `assets`, img/wc-32221141)
Fonts: Anton (OFL, Google Fonts) for the words.

  python3 make_thumbs_v2.py HEAD_JPG ANTON_TTF OUT_DIR
"""
import math
import sys
from pathlib import Path

import numpy as np
import skia
from PIL import Image
from scipy import ndimage

W, H = 1920, 1080
GOLD = (242, 193, 78)
IVORY = (243, 238, 228)


def col(rgb, a=1.0):
    return skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def cutout(path):
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    mx, mn = im.max(2), im.min(2)
    sky = (mx > 0.55) & ((mx - mn) / (mx + 1e-6) < 0.18)
    lab, _ = ndimage.label(sky)
    border = set(np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    bg = ndimage.binary_opening(bg, iterations=2, border_value=1)    # border_value=1: the sky keeps touching the edge
    fg = ndimage.binary_fill_holes(~bg)                                # specks of sky caught inside the hair
    fg = ndimage.binary_opening(fg, iterations=3)
    alpha = ndimage.gaussian_filter(fg.astype(np.float32), 1.6)
    return im, np.clip(alpha, 0, 1)


def cutout_blue_sky(path, keep_xy):
    """Statue against a blue sky with white clouds; keeps only the connected piece that contains keep_xy."""
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    r, b = im[..., 0], im[..., 2]
    mx, mn = im.max(2), im.min(2)
    sky = ((b > r + 0.08) & (b > 0.35)) | ((mx > 0.72) & ((mx - mn) / (mx + 1e-6) < 0.2))
    lab, _ = ndimage.label(sky)
    border = set(np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1]]))) - {0}
    bg = ndimage.binary_opening(np.isin(lab, list(border)), iterations=2, border_value=1)
    fg = ndimage.binary_opening(ndimage.binary_fill_holes(~bg), iterations=2)
    lab2, _ = ndimage.label(fg)
    fg = lab2 == lab2[keep_xy[1], keep_xy[0]]
    return im, np.clip(ndimage.gaussian_filter(fg.astype(np.float32), 1.4), 0, 1)


def grade(im, alpha, gamma=1.25):
    """Bronze with green patina -> dramatic gold on black: luminance through a contrast curve, then a duotone.
    The levels come from the statue only (the sky would make a backlit bronze look black)."""
    lum = im[..., 0] * 0.3 + im[..., 1] * 0.55 + im[..., 2] * 0.15
    fg = lum[alpha > 0.9]
    lo, hi = np.percentile(fg, 2), np.percentile(fg, 99.5)
    v = np.clip((lum - lo) / (hi - lo), 0, 1)
    v = v ** gamma
    v = np.clip((v - 0.5) * 1.35 + 0.5, 0, 1)
    dark, mid, light = np.array([10, 7, 5]) / 255, np.array([178, 128, 62]) / 255, np.array([255, 244, 214]) / 255
    out = np.where(v[..., None] < 0.55, dark + (mid - dark) * (v[..., None] / 0.55),
                   mid + (light - mid) * ((v[..., None] - 0.55) / 0.45))
    return np.clip(out, 0, 1)


def to_image(rgb, alpha):
    rgba = np.dstack([rgb * alpha[..., None], alpha])
    return skia.Image.fromarray(np.ascontiguousarray((rgba * 255).astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType,
                                alphaType=skia.kPremul_AlphaType)


def background(c, gx, gy):
    c.clear(col((7, 5, 4)))
    g = skia.GradientShader.MakeRadial(skia.Point(gx, gy), 900, [col((96, 62, 22), 0.85), col((7, 5, 4), 0)], [0, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=g))


def glow_line(c, pts, width=5, a=1.0, rgb=GOLD):
    path = skia.Path()
    path.moveTo(*pts[0])
    for p in pts[1:]:
        path.lineTo(*p)
    for w, aa, blur in ((width * 5, 0.35, width * 3), (width * 2.2, 0.55, width), (width, 1.0, 0)):
        paint = skia.Paint(Color4f=col(rgb, a * aa), Style=skia.Paint.kStroke_Style, StrokeWidth=w, AntiAlias=True,
                           StrokeCap=skia.Paint.kRound_Cap)
        if blur:
            paint.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        c.drawPath(path, paint)


def words(c, lines, x, y, tf, sizes, colors, lead=0.98, shadow=True):
    """Big stacked words, left-aligned at x, first baseline at y."""
    yy = y
    for s, size, rgb in zip(lines, sizes, colors):
        f = skia.Font(tf, size)
        if shadow:
            p = skia.Paint(Color4f=col((0, 0, 0), 0.85), AntiAlias=True)
            p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
            c.drawString(s, x + 8, yy + 12, f, p)
        c.drawString(s, x, yy, f, skia.Paint(Color4f=col(rgb), AntiAlias=True))
        yy += size * lead


def head_layer(c, img, cx, top, h):
    s = h / img.height()
    w = img.width() * s
    rect = skia.Rect(cx - w / 2, top, cx + w / 2, top + h)
    c.drawImageRect(img, rect, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    # fade the cut shoulders into the dark at the bottom
    g = skia.GradientShader.MakeLinear([skia.Point(0, H - 260), skia.Point(0, H)], [col((7, 5, 4), 0), col((7, 5, 4), 0.95)])
    c.drawRect(skia.Rect(cx - w / 2 - 10, H - 260, cx + w / 2 + 10, H), skia.Paint(Shader=g))
    return rect, s


def strings(c, rect, s, anchors_img):
    """The wooden cross of a marionette at the top edge, in gold light, and three taut strings into his face
    (anchor points in source-image pixels): bar ends to the temples, the cross bar to the middle of the brow."""
    cx, y = rect.centerX() - 20, 58
    hw = 300
    bar = skia.Path()
    bar.addRRect(skia.RRect.MakeRectXY(skia.Rect(cx - hw, y - 13, cx + hw, y + 13), 12, 12))
    cross = skia.Path()
    cross.addRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 15, y - 80, cx + 15, y + 80), 12, 12))
    for path in (cross, bar):
        c.drawPath(path, skia.Paint(Color4f=col((20, 13, 6)), AntiAlias=True))
        for w, aa, blur in ((16, 0.3, 10), (7, 0.6, 3), (3.5, 1.0, 0)):
            p = skia.Paint(Color4f=col(GOLD, aa), Style=skia.Paint.kStroke_Style, StrokeWidth=w, AntiAlias=True)
            if blur:
                p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
            c.drawPath(path, p)
    glow_line(c, [(cx, y - 80), (cx - 6, y - 118), (cx + 22, y - 128), (cx + 26, y - 104)], 3.5)       # hand hook
    ends = [(cx - hw + 18, y), (cx, y + 66), (cx + hw - 18, y)]
    for (ex, ey), (ax, ay) in zip(ends, anchors_img):
        px, py = rect.left() + ax * s, rect.top() + ay * s
        # dark halo first so the string stays readable where it crosses the lit bronze
        halo = skia.Paint(Color4f=col((0, 0, 0), 0.75), Style=skia.Paint.kStroke_Style, StrokeWidth=14, AntiAlias=True,
                          MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))
        c.drawLine(ex, ey, px, py, halo)
        glow_line(c, [(ex, ey), (px, py)], 5.5)
        c.drawLine(ex, ey, px, py, skia.Paint(Color4f=col((255, 246, 220)), StrokeWidth=2.4, AntiAlias=True))
        c.drawCircle(px, py, 13, skia.Paint(Color4f=col((0, 0, 0), 0.8), AntiAlias=True))
        c.drawCircle(px, py, 9, skia.Paint(Color4f=col((255, 246, 220)), AntiAlias=True))
        c.drawCircle(px, py, 20, skia.Paint(Color4f=col(GOLD, 0.35), AntiAlias=True,
                                            MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)))
    for ex, ey in (ends[0], ends[-1]):
        c.drawCircle(ex, ey, 9, skia.Paint(Color4f=col(GOLD), AntiAlias=True))


def mask_over(c, rect, s, face_img):
    """A smiling theatre mask, ivory and solid, torn half off the right side of his face."""
    fx, fy = rect.left() + face_img[0] * s, rect.top() + face_img[1] * s
    mw, mh = 300 * s / 0.5, 380 * s / 0.5
    c.save()
    c.translate(fx + mw * 0.45, fy + mh * 0.06)
    c.rotate(17)
    path = skia.Path()
    path.addOval(skia.Rect(-mw / 2, -mh / 2, mw / 2, mh / 2))
    shadow = skia.Path(path)
    shadow.offset(14, 22)
    c.drawPath(shadow, skia.Paint(Color4f=col((0, 0, 0), 0.7), AntiAlias=True,
               MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22)))
    c.drawPath(path, skia.Paint(Color4f=col((236, 228, 212)), AntiAlias=True))
    c.drawPath(path, skia.Paint(Color4f=col(GOLD), Style=skia.Paint.kStroke_Style, StrokeWidth=6, AntiAlias=True))
    ink = skia.Paint(Color4f=col((18, 12, 8)), AntiAlias=True)
    for ex in (-mw * 0.2, mw * 0.2):          # happy eyes: upward arcs cut out
        eye = skia.Path()
        eye.addArc(skia.Rect(ex - mw * 0.13, -mh * 0.16, ex + mw * 0.13, -mh * 0.02), 180, 180)
        eye.close()
        c.drawPath(eye, ink)
    smile = skia.Path()
    smile.addArc(skia.Rect(-mw * 0.3, -mh * 0.02, mw * 0.3, mh * 0.32), 10, 160)
    smile.close()
    c.drawPath(smile, ink)
    c.restore()


def hand_layer(c, img, crop, dst):
    """Draw the crop (x0, y0, x1, y1 in source pixels) of the raised-hand statue into dst (canvas rect)."""
    c.drawImageRect(img, skia.Rect(*crop), skia.Rect(*dst), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    g = skia.GradientShader.MakeLinear([skia.Point(0, H - 300), skia.Point(0, H)], [col((7, 5, 4), 0), col((7, 5, 4), 1)])
    c.drawRect(skia.Rect(0, H - 300, W, H), skia.Paint(Shader=g))


def render(head_jpg, hand_jpg, anton, out_dir, which):
    tf = skia.Typeface.MakeFromFile(str(anton))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    head = hand = None
    # source-image anchor points (pixels in the 2233x2400 bronze head photo): left temple, crown front/back, right temple
    anchors = [(600, 820), (1130, 640), (1670, 820)]   # left temple, mid forehead, right temple
    for name in which:
        surf = skia.Surface(W, H)
        c = surf.getCanvas()
        if name in ("A", "B"):
            if head is None:
                im, a = cutout(head_jpg)
                head = to_image(grade(im, a, 1.1), a)
            background(c, 1380, 470)
            rect, s = head_layer(c, head, 1400, -110, 1520)
            strings(c, rect, s, anchors)
            if name == "A":
                words(c, ["YES", "MAN."], 70, 500, tf, [420, 420], [GOLD, IVORY], lead=0.93)
            else:
                words(c, ["THEIR", "PUPPET."], 70, 470, tf, [330, 330], [IVORY, GOLD], lead=0.95)
        else:
            if hand is None:
                im, a = cutout_blue_sky(hand_jpg, (800, 800))
                hand = to_image(grade(im, a, 0.8), a)
            background(c, 1250, 430)
            # source crop: raised hand, head and chest of the Capitoline Marcus Aurelius (1800x2400 photo)
            crop = (450, 380, 1080, 1180)
            sc = 1.55
            w, h = (crop[2] - crop[0]) * sc, (crop[3] - crop[1]) * sc
            x0 = 1960 - w
            hand_layer(c, hand, crop, (x0, -10, x0 + w, -10 + h))
            words(c, ["SAY", "NO."], 70, 500, tf, [420, 420], [IVORY, GOLD], lead=0.93)
        arr = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
        Image.fromarray(arr).resize((1280, 720), Image.LANCZOS).save(out / f"v2_{name}.jpg", quality=92)
        print(out / f"v2_{name}.jpg")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else "ABC")
