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


# ====================================================================== library v1 (long-form #1)
# Every piece below takes a centre (cx, cy) and a scale s, so scenes can place and
# size it freely. Pieces that move are returned as parts (dict) that can be drawn
# separately. Keep them refined: clean curves, real proportions, no caricature.

def _sc(cx, cy, s):
    return lambda x, y: (cx + x * s, cy + y * s)


def _poly(f, pts):
    return [f(x, y) for x, y in pts]


def pillow_face(cx=700, cy=560, s=1.0):
    """A soft pillow with a calm face: the voice that keeps you in bed. Parts move:
    'smile' can be swapped for 'frown', 'eyes' for 'slits' (the mask slipping)."""
    f = _sc(cx, cy, s)
    body = Drawing()
    body.add(_poly(f, bezier((-260, -90), (-120, -150), (120, -150), (260, -90), 40)))
    body.add(_poly(f, bezier((260, -90), (310, -30), (310, 50), (260, 110), 30)))
    body.add(_poly(f, bezier((260, 110), (120, 160), (-120, 160), (-260, 110), 40)))
    body.add(_poly(f, bezier((-260, 110), (-310, 50), (-310, -30), (-260, -90), 30)))
    for sx in (-1, 1):                                              # corner tufts
        body.add(_poly(f, bezier((sx * 255, -95), (sx * 285, -120), (sx * 300, -112), (sx * 292, -86), 10)))
        body.add(_poly(f, bezier((sx * 255, 115), (sx * 285, 140), (sx * 300, 132), (sx * 292, 106), 10)))
    body.add(_poly(f, bezier((-200, -40), (-120, -10), (-60, 30), (-40, 90), 20)))  # crease
    eyes = Drawing()
    for ex in (-70, 70):
        eyes.add(_poly(f, [(ex - 28 + 56 * i / 12, -8 + math.sin(math.pi * i / 12) * 14) for i in range(13)]))
    slits = Drawing()
    for ex, tilt in ((-70, 10), (70, -10)):
        slits.add(_poly(f, [(ex - 30, -4 - tilt), (ex + 30, -4 + tilt)]))
    smile = Drawing().add(_poly(f, [(-46 + 92 * i / 16, 46 + math.sin(math.pi * i / 16) * 22) for i in range(17)]))
    frown = Drawing().add(_poly(f, [(-40 + 80 * i / 16, 62 - math.sin(math.pi * i / 16) * 14) for i in range(17)]))
    return {"body": body, "eyes": eyes, "slits": slits, "smile": smile, "frown": frown}


def tent_with_lamp(cx=1300, cy=640, s=1.0):
    """A Roman army tent at night (ridge tent seen at three-quarters) with an oil lamp in the open door."""
    f = _sc(cx, cy, s)
    d = Drawing()
    d.add(_poly(f, [(-360, 200), (620, 200)]))                                  # ground
    d.add(_poly(f, [(-250, 200), (0, -150), (250, 200)]))                      # front gable
    d.add(_poly(f, [(0, -150), (330, -150)]))                                   # ridge
    d.add(_poly(f, [(330, -150), (580, 200)]))                                  # back edge
    d.add(_poly(f, [(250, 200), (580, 200)]))
    for k in (1, 2):                                                            # seams on the side
        x = 330 * k / 3
        d.add(_poly(f, [(x, -150), (250 + x, 200)]))
    d.add(_poly(f, [(0, -150), (0, -196)]))                                     # pole tip
    d.add(_poly(f, bezier((-10, -100), (-50, 0), (-70, 120), (-95, 200), 16)))  # door flaps
    d.add(_poly(f, bezier((10, -100), (50, 0), (70, 120), (95, 200), 16)))
    d.add(_poly(f, [(-250, 200), (-330, 236)]))                                 # guy ropes
    d.add(_poly(f, [(580, 200), (650, 232)]))
    lamp = Drawing()
    lamp.add(_poly(f, bezier((-34, 172), (-28, 146), (28, 146), (40, 162), 12)))
    lamp.add(_poly(f, [(40, 162), (56, 154)]))
    lamp.add(_poly(f, [(-34, 172), (38, 172)]))
    return {"tent": d, "lamp": lamp, "flame_xy": f(56, 140)}


def river_map(x0=160, x1=1760, cy=560, seed=3):
    """The Danube frontier: a meandering river, the dashed limes and small forts."""
    river = Drawing()
    pts, y = [], cy
    for k in range(0, 161):
        x = lerp(x0, x1, k / 160)
        y = cy + 70 * math.sin(k * 0.07) + 28 * math.sin(k * 0.19 + 1.2)
        pts.append((x, y))
    river.add(pts)
    river.add([(px, py + 22) for px, py in pts])
    limes = Drawing()
    for k in range(0, 160, 6):
        a, b = pts[k], pts[min(k + 3, 160)]
        limes.add([(a[0], a[1] - 60), (b[0], b[1] - 60)])
    forts = Drawing()
    for k in (30, 75, 118, 150):
        fx, fy = pts[k][0], pts[k][1] - 95
        forts.add(rect_pts(fx - 14, fy - 14, 28, 28))
        forts.add([(fx - 14, fy - 14), (fx - 14, fy - 22), (fx - 7, fy - 22), (fx - 7, fy - 14)])
        forts.add([(fx + 7, fy - 14), (fx + 7, fy - 22), (fx + 14, fy - 22), (fx + 14, fy - 14)])
    return {"river": river, "limes": limes, "forts": forts, "pts": pts}


def question_mark(cx=960, cy=520, s=1.0):
    f = _sc(cx, cy, s)
    d = Drawing()
    hook = arc(0, -120, 110, 200, 405, 50)
    d.add(_poly(f, hook))
    d.add(_poly(f, bezier(hook[-1], (60, -10), (0, 0), (0, 70), 20)))
    d.add(_poly(f, arc(0, 150, 16, 0, 360, 24)))
    return d


def plant(cx, base_y, s=1.0):
    f = _sc(cx, base_y, s)
    d = Drawing()
    d.add(_poly(f, bezier((0, 0), (8, -60), (-10, -120), (6, -190), 30)))
    for (y, side, ln) in ((-60, 1, 70), (-105, -1, 80), (-150, 1, 64), (-185, -1, 46)):
        x = 4 * math.sin(y)
        d.add(_poly(f, _leaf((x, y), (x + side * ln, y - ln * 0.55), 14)))
    d.add(_poly(f, [(-50, 0), (50, 0)]))
    return d


def bird(cx, cy, s=1.0, flap=0.0):
    """A bird in flight seen from the front: two long curved wings meeting at the body.
    flap in [-1, 1] raises or lowers the wing tips."""
    f = _sc(cx, cy, s)
    d = Drawing()
    tip_y = -60 * flap
    for side in (-1, 1):
        d.add(_poly(f, bezier((0, 0), (side * 40, -50 - 20 * flap), (side * 110, -40 - 30 * flap), (side * 170, tip_y), 24)))
        d.add(_poly(f, bezier((side * 170, tip_y), (side * 120, -10 - 20 * flap), (side * 50, -6), (0, 10), 24)))
    d.add(_poly(f, arc(0, 2, 9, 0, 360, 14)))
    return d


def ant(cx, cy, s=1.0, step=0.0):
    f = _sc(cx, cy, s)
    d = Drawing()
    for (x, rx, ry) in ((-30, 16, 11), (0, 11, 8), (28, 13, 11)):
        d.add(_poly(f, arc(x, 0, rx, 0, 360, 20, rx=rx, ry=ry)))
    for i, lx in enumerate((-8, 0, 8)):
        sw = 6 * math.sin(step * 2 * math.pi + i * 2.1)
        d.add(_poly(f, [(lx, 4), (lx - 14 + sw, 18), (lx - 20 + sw, 26)]))
        d.add(_poly(f, [(lx, 4), (lx + 14 - sw, 18), (lx + 20 - sw, 26)]))
    d.add(_poly(f, bezier((38, -6), (48, -22), (56, -26), (64, -22), 8)))
    d.add(_poly(f, bezier((36, -8), (42, -26), (48, -32), (56, -32), 8)))
    return d


def spider_web(cx=1400, cy=480, r=260, spokes=12, turns=9):
    d = Drawing()
    for k in range(spokes):
        a = 2 * math.pi * k / spokes
        d.add([(cx, cy), (cx + math.cos(a) * r, cy + math.sin(a) * r)])
    spiral = []
    for k in range(spokes * turns + 1):
        a = 2 * math.pi * k / spokes
        rr = r * (0.12 + 0.86 * k / (spokes * turns))
        sag = 0.96 if k % 2 else 1.0
        spiral.append((cx + math.cos(a) * rr * sag, cy + math.sin(a) * rr * sag))
    d.add(spiral)
    return d


def spider(cx, cy, s=1.0):
    f = _sc(cx, cy, s)
    d = Drawing()
    d.add(_poly(f, arc(0, 14, 16, 0, 360, 20, rx=14, ry=18)))
    d.add(_poly(f, arc(0, -10, 9, 0, 360, 16)))
    for side in (-1, 1):
        for i, ang in enumerate((-40, -10, 20, 50)):
            a = math.radians(ang)
            k1 = (side * 26 * math.cos(a), -2 + 26 * math.sin(a) - 10)
            k2 = (side * 48 * math.cos(a), 20 + 30 * math.sin(a))
            d.add(_poly(f, [(side * 6, 4), k1, k2]))
    return d


def honeycomb(cx=520, cy=520, r=58):
    d = Drawing()
    cells = [(0, 0)] + [(math.cos(math.radians(30 + 60 * k)) * r * 1.74, math.sin(math.radians(30 + 60 * k)) * r * 1.74)
                        for k in range(6)]
    for (x, y) in cells:
        d.add([(cx + x + math.cos(math.radians(60 * k)) * r, cy + y + math.sin(math.radians(60 * k)) * r)
               for k in range(7)])
    return d


def bee(cx, cy, s=1.0, wing=0.0):
    f = _sc(cx, cy, s)
    d = Drawing()
    d.add(_poly(f, arc(0, 0, 30, 0, 360, 30, rx=34, ry=22)))
    for x in (-10, 6, 20):
        d.add(_poly(f, [(x, -21), (x - 4, 21)]))
    d.add(_poly(f, arc(-42, -2, 12, 0, 360, 16)))
    d.add(_poly(f, [(34, 0), (46, 2)]))
    lift = 10 * math.sin(wing * 2 * math.pi)
    d.add(_poly(f, arc(-6, -34 - lift, 20, 0, 360, 22, rx=16, ry=24)))
    d.add(_poly(f, arc(14, -30 - lift, 16, 0, 360, 22, rx=12, ry=20)))
    return d


def table_and_chairs(cx=960, floor=820, s=1.0):
    f = _sc(cx, floor, s)
    d = Drawing()
    d.add(_poly(f, [(-560, 0), (560, 0)]))
    d.add(_poly(f, [(-210, -200), (210, -200)]))
    d.add(_poly(f, [(-210, -186), (210, -186)]))
    for x in (-180, 180):
        d.add(_poly(f, [(x, -186), (x, 0)]))
    for side in (-1, 1):
        sx = side * 380
        d.add(_poly(f, [(sx - side * 70, -150), (sx + side * 70, -150)]))                 # seat
        d.add(_poly(f, [(sx + side * 70, -150), (sx + side * 74, -360)]))                 # back
        d.add(_poly(f, [(sx - side * 66, -150), (sx - side * 66, 0)]))
        d.add(_poly(f, [(sx + side * 66, -150), (sx + side * 66, 0)]))
    return d


def judge_chair(cx=960, floor=860, s=1.0, rise=1.0):
    """A chair of judgement on a stepped dais; rise in [0, 1] lifts it up the steps."""
    f = _sc(cx, floor, s)
    d = Drawing()
    d.add(_poly(f, [(-560, 0), (560, 0)]))
    step_h = (50 + 150 * rise) / 3
    for k in range(3):
        y0, y1 = -k * step_h, -(k + 1) * step_h
        w = 330 - k * 70
        d.add(_poly(f, [(-w, y0), (-w, y1), (w, y1), (w, y0)]))
    top = -3 * step_h
    seat = top - 130
    d.add(_poly(f, [(-150, seat), (150, seat)]))                                 # seat
    d.add(_poly(f, [(-150, seat + 18), (150, seat + 18)]))
    for x in (-130, 130):                                                       # legs
        d.add(_poly(f, [(x, seat + 18), (x, top)]))
    d.add(_poly(f, [(-120, seat)] + arc(0, seat - 300, 120, 180, 360, 30) + [(120, seat)]))  # high back, arched
    d.add(_poly(f, [(-80, seat - 40)] + arc(0, seat - 280, 80, 180, 360, 24) + [(80, seat - 40)]))  # back panel
    for side in (-1, 1):                                                        # armrests
        d.add(_poly(f, [(side * 120, seat - 120), (side * 190, seat - 120), (side * 190, seat)]))
        d.add(_poly(f, arc(side * 190, seat - 120, 12, 0, 360, 14)))
    return d


def jar(cx, base_y, s=1.0):
    """A tall glass jar (open top). Returns (drawing, inner rect x0, x1, y_bottom, y_top)."""
    f = _sc(cx, base_y, s)
    d = Drawing()
    d.add(_poly(f, [(-110, -380), (-110, -40)] + bezier((-110, -40), (-110, 0), (-90, 0), (-70, 0), 8)[1:]
               + [(70, 0)] + bezier((70, 0), (90, 0), (110, 0), (110, -40), 8)[1:] + [(110, -380)]))
    d.add(_poly(f, [(-124, -380), (124, -380)]))
    x0, y0 = f(-104, -6)
    x1, y1 = f(104, -374)
    return d, (x0, x1, y0, y1)


def lathe(cx=960, cy=560, s=1.0):
    """A lathe seen from the front: bed, headstock, tailstock, tool rest and a vase being turned
    between the two centres (axis at y=30)."""
    f = _sc(cx, cy, s)
    d = Drawing()
    d.add(_poly(f, [(-420, 140), (420, 140)]))
    d.add(_poly(f, [(-420, 168), (420, 168)]))
    for x in (-380, 380):
        d.add(_poly(f, [(x, 168), (x - 30, 330)]))
        d.add(_poly(f, [(x, 168), (x + 30, 330)]))
    d.add(_poly(f, rect_pts(-370, -60, 120, 200)))                              # headstock
    d.add(_poly(f, arc(-310, 30, 36, 0, 360, 24)))                              # pulley
    d.add(_poly(f, rect_pts(270, -10, 100, 150)))                               # tailstock
    d.add(_poly(f, [(-250, 30), (-215, 30)]))
    d.add(_poly(f, [(215, 30), (270, 30)]))

    def r(x):
        u = (x + 215) / 430
        return 34 + 70 * math.sin(math.pi * u ** 0.85) * (1 - 0.35 * u) + 10 * math.sin(u * 9)

    xs = [-215 + 430 * i / 60 for i in range(61)]
    bowl = Drawing()
    bowl.add(_poly(f, [(x, 30 - r(x)) for x in xs]))
    bowl.add(_poly(f, [(x, 30 + r(x)) for x in xs]))
    rest = Drawing().add(_poly(f, [(-140, 128), (90, 128), (120, 140)]))
    return {"lathe": d, "bowl": bowl, "rest": rest, "tool_tip": f(60, 30 + r(60)), "profile": (f, r, xs)}


def flame(cx, base_y, s=1.0, flicker=0.0):
    f = _sc(cx, base_y, s)
    w = 1 + 0.08 * math.sin(flicker * 9)
    d = Drawing()
    d.add(_poly(f, bezier((0, 0), (-90 * w, -40), (-40, -150), (6 * w, -260), 30)))
    d.add(_poly(f, bezier((6 * w, -260), (40, -160), (95 * w, -60), (0, 0), 30)))
    d.add(_poly(f, bezier((0, -20), (-40, -50), (-10, -110), (4, -150), 16)))
    return d


def tree(cx=960, base_y=900, s=1.0, depth=5, seed=11):
    """A young oak drawn trunk-first, so its progress reads as growth."""
    import random

    rnd = random.Random(seed)
    d = Drawing()
    d.add([(cx - 160 * s, base_y), (cx + 160 * s, base_y)])

    def branch(x, y, ang, ln, k):
        x2, y2 = x + math.cos(ang) * ln, y + math.sin(ang) * ln
        mx, my = (x + x2) / 2 + rnd.uniform(-8, 8) * s, (y + y2) / 2
        d.add(bezier((x, y), (mx, my), (mx, my), (x2, y2), 10))
        if k > 0:
            for da in (-0.42, 0.38):
                branch(x2, y2, ang + da + rnd.uniform(-0.12, 0.12), ln * rnd.uniform(0.66, 0.76), k - 1)
        else:
            d.add(_leaf((x2, y2), (x2 + math.cos(ang) * 22 * s, y2 + math.sin(ang) * 22 * s), 7 * s))

    branch(cx, base_y, -math.pi / 2, 200 * s, depth)
    return d


def sunrise(cx=960, horizon=760, r=210):
    d = Drawing()
    d.add([(cx - 760, horizon), (cx + 760, horizon)])
    d.add(arc(cx, horizon, r, 180, 360, 60))
    rays = Drawing()
    for k in range(9):
        a = math.radians(190 + k * 20)
        rays.add([(cx + math.cos(a) * (r + 40), horizon + math.sin(a) * (r + 40)),
                  (cx + math.cos(a) * (r + 120), horizon + math.sin(a) * (r + 120))])
    return {"sun": d, "rays": rays}


def paper_plane(cx, cy, s=1.0, ang=0.0):
    pts = [(-90, 10), (110, -30), (-40, 60), (-20, 20), (-90, 10)]
    fold = [(110, -30), (-20, 20)]
    ca, sa = math.cos(ang), math.sin(ang)
    rot = lambda p: (cx + (p[0] * ca - p[1] * sa) * s, cy + (p[0] * sa + p[1] * ca) * s)
    return Drawing().add([rot(p) for p in pts]).add([rot(p) for p in fold])


def bell_icon(cx, cy, s=1.0):
    f = _sc(cx, cy, s)
    d = Drawing()
    d.add(_poly(f, bezier((-60, 50), (-50, 30), (-50, -60), (0, -70), 20)))
    d.add(_poly(f, bezier((0, -70), (50, -60), (50, 30), (60, 50), 20)))
    d.add(_poly(f, [(-70, 50), (70, 50)]))
    d.add(_poly(f, arc(0, 64, 12, 0, 180, 12)))
    d.add(_poly(f, arc(0, -78, 8, 0, 360, 12)))
    return d


def sparkle(cx, cy, r=40):
    """The brand's four-pointed sparkle ornament."""
    pts = []
    for k in range(9):
        a = math.radians(k * 45 - 90)
        rr = r if k % 2 == 0 else r * 0.22
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    return Drawing().add(pts)


def moon_and_sun(cx=960, cy=520, gap=420):
    d = Drawing()
    d.add(arc(cx - gap, cy, 70, 40, 320, 40))
    d.add(bezier((cx - gap + 54, cy - 45), (cx - gap + 5, cy - 40), (cx - gap + 5, cy + 40), (cx - gap + 54, cy + 45), 20))
    d.add(arc(cx + gap, cy, 62, 0, 360, 40))
    for k in range(8):
        a = math.radians(k * 45)
        d.add([(cx + gap + math.cos(a) * 82, cy + math.sin(a) * 82), (cx + gap + math.cos(a) * 112, cy + math.sin(a) * 112)])
    return d


# ------------------------------------------------------------ long-form #2 (Epictetus, the chains)

def chain_links(x0, y0, x1, y1, link=58, w=26):
    """An iron chain from (x0, y0) to (x1, y1), one Drawing per link (alternating face-on ovals and
    edge-on bars), so links can fall, shake or snap one by one."""
    L = math.hypot(x1 - x0, y1 - y0)
    n = max(2, int(L / (link * 0.72)))
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    px, py = -uy, ux
    links = []
    for i in range(n):
        cx, cy = x0 + ux * (i + 0.5) * L / n, y0 + uy * (i + 0.5) * L / n
        d = Drawing()
        if i % 2 == 0:
            pts = []
            for k in range(29):
                a = 2 * math.pi * k / 28
                ex, ey = math.cos(a) * link / 2, math.sin(a) * w / 2
                pts.append((cx + ux * ex + px * ey, cy + uy * ex + py * ey))
            d.add(pts)
            inner = []
            for k in range(29):
                a = 2 * math.pi * k / 28
                ex, ey = math.cos(a) * (link / 2 - 11), math.sin(a) * (w / 2 - 8)
                inner.append((cx + ux * ex + px * ey, cy + uy * ex + py * ey))
            d.add(inner)
        else:
            hl = link / 2
            d.add([(cx - ux * hl - px * 4, cy - uy * hl - py * 4), (cx + ux * hl - px * 4, cy + uy * hl - py * 4)])
            d.add([(cx - ux * hl + px * 4, cy - uy * hl + py * 4), (cx + ux * hl + px * 4, cy + uy * hl + py * 4)])
        links.append(d)
    return links


def shackle(cx, cy, s=1.0):
    """An ankle cuff with its hinge and ring: the chain on the leg."""
    f = _sc(cx, cy, s)
    d = Drawing()
    d.add(_poly(f, arc(0, 0, 90, 200, 520, 60, ry=52)))
    d.add(_poly(f, arc(0, 0, 70, 200, 520, 60, ry=36)))
    d.add(_poly(f, [(-84, -20), (-84, 20)]))
    ring = Drawing().add(_poly(f, arc(118, 18, 22, 0, 360, 24)))
    return {"cuff": d, "ring": ring}


def ship(cx, cy, s=1.0):
    """A Roman merchant ship under one square sail, with oars and a stern post."""
    f = _sc(cx, cy, s)
    hull = Drawing()
    hull.add(_poly(f, bezier((-230, 0), (-150, 70), (150, 70), (230, -10), 40)))
    hull.add(_poly(f, [(-230, 0), (230, -10)]))
    hull.add(_poly(f, bezier((230, -10), (260, -40), (262, -80), (240, -100), 14)))
    mast = Drawing().add(_poly(f, [(0, 0), (0, -260)])).add(_poly(f, [(-120, -230), (120, -230)]))
    sail = Drawing()
    sail.add(_poly(f, [(-118, -228), (-128, -70)]))
    sail.add(_poly(f, bezier((-128, -70), (-40, -40), (40, -40), (128, -70), 20)))
    sail.add(_poly(f, [(128, -70), (118, -228)]))
    oars = Drawing()
    for k in range(6):
        x = -150 + k * 55
        oars.add(_poly(f, [(x, 30), (x - 40, 110)]))
    return {"hull": hull, "mast": mast, "sail": sail, "oars": oars}


def waves(x0, x1, y, n=5, amp=10, rows=3, gap=46, seed=3):
    d = Drawing()
    for r in range(rows):
        yy = y + r * gap
        off = (r * 37 + seed * 11) % 60
        pts = [(x, yy + amp * math.sin((x + off) / 40.0)) for x in range(int(x0), int(x1) + 1, 12)]
        d.add(pts)
    return d


def sea_map(x0=220, x1=1700, cy=560):
    """Italy's heel on the left, the coast of Epirus on the right, the sea between,
    and a dashed course from Rome's side to Nicopolis."""
    left = Drawing()
    left.add(bezier((x0, cy - 360), (x0 + 120, cy - 220), (x0 + 210, cy - 40), (x0 + 330, cy + 120), 40))
    left.add(bezier((x0 + 330, cy + 120), (x0 + 380, cy + 190), (x0 + 330, cy + 260), (x0 + 250, cy + 300), 20))
    right = Drawing()
    right.add(bezier((x1, cy - 380), (x1 - 160, cy - 260), (x1 - 300, cy - 120), (x1 - 330, cy + 40), 40))
    right.add(bezier((x1 - 330, cy + 40), (x1 - 360, cy + 140), (x1 - 300, cy + 260), (x1 - 200, cy + 380), 30))
    rome, nico = (x0 + 140, cy - 210), (x1 - 330, cy + 40)
    course = Drawing()
    pts = bezier(rome, (x0 + 520, cy - 380), (x1 - 640, cy - 200), nico, 60)
    for k in range(0, len(pts) - 2, 3):
        course.add(pts[k:k + 2])
    return {"left": left, "right": right, "course": course, "rome": rome, "nicopolis": nico}


def scroll(cx, cy, w=520, h=300):
    """An unrolled scroll with its two rolled ends and ruled lines: the handbook."""
    d = Drawing()
    d.add([(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2)])
    d.add([(cx - w / 2, cy + h / 2), (cx + w / 2, cy + h / 2)])
    for sx in (-1, 1):
        x = cx + sx * w / 2
        d.add(arc(x, cy, 26, 0, 360, 24, ry=h / 2 + 18))
        d.add(arc(x, cy - h / 2 - 18, 26, 180, 360, 12, ry=10))
    lines = Drawing()
    for k in range(6):
        y = cy - h / 2 + 50 + k * 40
        lines.add([(cx - w / 2 + 60, y), (cx + w / 2 - 60 - (k % 3) * 40, y)])
    return {"scroll": d, "lines": lines}


def two_columns(cx=960, cy=560, w=900, h=560):
    """A sheet split in two with a hand-ruled line: what is mine, what never was."""
    sheet = Drawing().add(rrect_pts(cx - w / 2, cy - h / 2, w, h, 14))
    divider = Drawing().add([(cx + 3 * math.sin(k) , cy - h / 2 + 40 + k * (h - 80) / 20) for k in range(21)])
    left, right = Drawing(), Drawing()
    for k in range(5):
        y = cy - h / 2 + 150 + k * 70
        left.add([(cx - w / 2 + 50, y), (cx - 50 - (k % 2) * 60, y)])
        right.add([(cx + 50, y), (cx + w / 2 - 50 - ((k + 1) % 2) * 80, y)])
    return {"sheet": sheet, "divider": divider, "left": left, "right": right}


def phone(cx, cy, s=1.0):
    f = _sc(cx, cy, s)
    d = Drawing().add(_poly(f, rrect_pts(-110, -220, 220, 440, 30)))
    d.add(_poly(f, [(-30, -196), (30, -196)]))
    return d


def hourglass(cx, cy, s=1.0):
    f = _sc(cx, cy, s)
    frame = Drawing()
    frame.add(_poly(f, [(-110, -200), (110, -200)])).add(_poly(f, [(-110, 200), (110, 200)]))
    frame.add(_poly(f, [(-95, -200), (-95, 200)])).add(_poly(f, [(95, -200), (95, 200)]))
    glass = Drawing()
    glass.add(_poly(f, bezier((-70, -190), (-70, -60), (-12, -30), (-10, 0), 20)))
    glass.add(_poly(f, bezier((-10, 0), (-12, 30), (-70, 60), (-70, 190), 20)))
    glass.add(_poly(f, bezier((70, -190), (70, -60), (12, -30), (10, 0), 20)))
    glass.add(_poly(f, bezier((10, 0), (12, 30), (70, 60), (70, 190), 20)))
    return {"frame": frame, "glass": glass}
