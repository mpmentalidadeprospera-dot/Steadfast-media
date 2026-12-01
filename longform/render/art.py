"""Line-art used by the pilot, as Drawings traced by the point of light."""

from __future__ import annotations

import math

from lf import Drawing, arc, bezier, lerp, rect_pts, rrect_pts


def bed_parts():
    """A man lying awake in bed, nightstand and alarm clock, as separate parts so
    they can move (blanket breathing, eye blinking, clock shaking)."""
    frame = Drawing()
    frame.add(rrect_pts(300, 430, 34, 360, 10))                               # headboard
    frame.add([(334, 640), (1010, 640)])                                       # mattress top
    frame.add([(334, 712), (1010, 712)])                                       # frame
    frame.add([(1010, 560), (1010, 790)])                                      # footboard
    frame.add([(334, 712), (334, 790)])
    frame.add(bezier((350, 640), (340, 588), (470, 578), (478, 636), 24))      # pillow
    head = Drawing().add(arc(428, 590, 38, 0, 360, 48))
    blanket = Drawing()
    blanket.add(bezier((478, 606), (560, 520), (760, 548), (860, 566), 40))
    blanket.add(bezier((860, 566), (930, 578), (980, 590), (996, 640), 20))
    blanket.add(bezier((520, 620), (600, 600), (700, 612), (760, 600), 20))
    stand = Drawing()
    stand.add(rect_pts(1060, 650, 130, 140))
    stand.add([(1060, 700), (1190, 700)])
    clock = Drawing()
    clock.add(arc(1125, 592, 44, 0, 360, 60))
    clock.add([(1125, 592), (1125, 562)])
    clock.add([(1125, 592), (1146, 604)])
    clock.add(arc(1093, 548, 14, 180, 360, 14))
    clock.add(arc(1157, 548, 14, 180, 360, 14))
    clock.add([(1098, 632), (1088, 648)])
    clock.add([(1152, 632), (1162, 648)])
    return {"frame": frame, "head": head, "blanket": blanket, "stand": stand, "clock": clock}


def eye(open_=1.0):
    """Open eye = small arc; closing flattens it to a line."""
    pts = [(434 + 16 * i / 10, 588 - math.sin(math.pi * i / 10) * 7 * open_) for i in range(11)]
    return Drawing().add(pts)


def laurel_on_head(cx=428, cy=590, r=50):
    d = Drawing()
    for side in (-1, 1):
        pts = arc(cx, cy, r, 200 if side < 0 else -20, 270 if side < 0 else -90, 16)
        d.add(pts)
        for i in range(1, len(pts) - 1, 3):
            x, y = pts[i]
            ang = math.atan2(y - cy, x - cx)
            lx, ly = x + math.cos(ang) * 16, y + math.sin(ang) * 16
            d.add(_leaf((x, y), (lx, ly), 6))
    return d


def _leaf(p0, p1, w):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    n = math.hypot(dx, dy) or 1
    nx, ny = -dy / n * w, dx / n * w
    a = bezier(p0, (mx + nx, my + ny), (mx + nx, my + ny), p1, 10)
    b = bezier(p1, (mx - nx, my - ny), (mx - nx, my - ny), p0, 10)
    return a + b[1:]


def laurel_wreath(cx=960, cy=470, r=300):
    d = Drawing()
    for side in (-1, 1):
        a0, a1 = (100, 262) if side < 0 else (80, -82)
        pts = arc(cx, cy, r, a0, a1, 60)
        d.add(pts)
        for i in range(2, len(pts) - 1, 4):
            x, y = pts[i]
            ang = math.atan2(y - cy, x - cx)
            tang = ang + (math.pi / 2) * (-side)
            for k, off in enumerate((-0.55, 0.55)):
                dirx = math.cos(ang + off * side * 0.6) * 0.7 + math.cos(tang) * 0.5
                diry = math.sin(ang + off * side * 0.6) * 0.7 + math.sin(tang) * 0.5
                ln = 46 - i * 0.25
                d.add(_leaf((x, y), (x + dirx * ln, y + diry * ln), 11))
    d.add(bezier((cx - 30, cy + r - 6), (cx - 10, cy + r + 24), (cx + 10, cy + r + 24), (cx + 30, cy + r - 6), 16))
    return d


def balance(cx=960, top=380, beam=660, tilt_deg=0.0):
    """A balance scale. Returns (frame, left_pan_center, right_pan_center, drawing)."""
    d = Drawing()
    d.add([(cx, top - 20), (cx, 820)])
    d.add([(cx - 120, 840), (cx + 120, 840), (cx + 70, 820), (cx - 70, 820), (cx - 120, 840)])
    d.add(arc(cx, top - 34, 14, 0, 360, 20))
    t = math.radians(tilt_deg)
    lx, ly = cx - math.cos(t) * beam / 2, top - math.sin(t) * beam / 2
    rx, ry = cx + math.cos(t) * beam / 2, top + math.sin(t) * beam / 2
    d.add([(lx, ly), (rx, ry)])
    centers = []
    for (px, py) in ((lx, ly), (rx, ry)):
        bowl_y = py + 230
        d.add([(px, py), (px - 110, bowl_y)])
        d.add([(px, py), (px + 110, bowl_y)])
        d.add(arc(px, bowl_y, 120, 0, 180, 30, ry=46))
        d.add([(px - 120, bowl_y), (px + 120, bowl_y)])
        centers.append((px, bowl_y))
    return d, centers[0], centers[1]


def ionic_column(cx=640, base_y=880, top_y=270, shaft_w=190):
    d = Drawing()
    half = shaft_w / 2
    d.add(rect_pts(cx - 165, base_y - 28, 330, 28))
    d.add(rect_pts(cx - 140, base_y - 56, 280, 28))
    d.add([(cx - half, base_y - 56), (cx - half + 10, top_y + 72)])
    d.add([(cx + half, base_y - 56), (cx + half - 10, top_y + 72)])
    for i in range(1, 6):
        x0 = lerp(cx - half, cx + half, i / 6)
        x1 = lerp(cx - half + 10, cx + half - 10, i / 6)
        d.add([(x0, base_y - 62), (x1, top_y + 78)])
    d.add(rect_pts(cx - half - 12, top_y + 50, shaft_w + 24, 22))
    d.add(rect_pts(cx - 170, top_y, 340, 50))
    for side in (-1, 1):
        sx = cx + side * 150
        pts = []
        for k in range(0, 110):
            a = math.radians(k * 9.5) * (-side)
            rr = 34 * (1 - k / 125)
            pts.append((sx + math.cos(a + math.pi / 2) * rr, top_y + 62 + math.sin(a + math.pi / 2) * rr))
        d.add(pts)
    d.add(rect_pts(cx - 190, top_y - 26, 380, 26))
    return d


def open_book(cx=960, top=400, bottom=780, half_w=380):
    d = Drawing()
    d.add([(cx, top + 10), (cx, bottom)])
    for side in (-1, 1):
        x2 = cx + side * half_w
        d.add(bezier((cx, top + 10), (cx + side * 120, top - 30), (x2 - side * 80, top - 20), (x2, top), 30))
        d.add([(x2, top), (x2, bottom - 10)])
        d.add(bezier((x2, bottom - 10), (x2 - side * 80, bottom - 30), (cx + side * 120, bottom - 30), (cx, bottom), 30))
    return d


def handwriting(x0, y0, width, lines=6, gap=46, seed=5):
    import random

    rnd = random.Random(seed)
    d = Drawing()
    for i in range(lines):
        y = y0 + i * gap
        w = width * (0.62 if i == lines - 1 else rnd.uniform(0.86, 1.0))
        pts = []
        steps = int(w / 5)
        for k in range(steps):
            x = x0 + k * 5
            amp = 7 + 4 * math.sin(k * 0.31 + i)
            y_ = y + math.sin(k * 0.9 + rnd.random()) * amp * (0.6 + 0.4 * math.sin(k * 0.13))
            pts.append((x, y_))
        d.add(pts)
    return d
