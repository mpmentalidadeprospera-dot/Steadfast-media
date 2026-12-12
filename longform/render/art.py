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


def balance(cx=960, top=380, beam=660, tilt_deg=0.0, base_y=820):
    """A balance scale. Returns (drawing, left_pan_center, right_pan_center). base_y: top of the foot."""
    d = Drawing()
    d.add([(cx, top - 20), (cx, base_y)])
    d.add([(cx - 120, base_y + 20), (cx + 120, base_y + 20), (cx + 70, base_y), (cx - 70, base_y), (cx - 120, base_y + 20)])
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


# ---------------------------------------------------------------- library growth, 05/12/2026 (stage world)

def man_standing(cx=960, base_y=900, s=1.0):
    """A standing man in clean outline (about 7.5 heads tall), refined proportions, arms at his sides.
    Parts: 'head', 'body' (both contours, shoulders to feet). Anchor points for strings or gestures:
    'head_top', 'hand_l', 'hand_r', 'knee_l', 'knee_r', 'chest' (all in canvas coordinates)."""
    u = 82 * s                                   # one head height
    top = base_y - 7.5 * u
    P = lambda x, y: (cx + x * u, top + y * u)

    head = Drawing()
    head.add([P(0.36 * math.cos(a), 0.52 + 0.5 * math.sin(a)) for a in [i * 2 * math.pi / 56 - math.pi / 2 for i in range(57)]])
    head.add([P(0.36, 0.48), P(0.42, 0.56), P(0.36, 0.66)])          # ear
    body = Drawing()
    for sx in (-1, 1):
        x = lambda v: sx * v
        side = []
        side += bezier(P(x(0.16), 1.0), P(x(0.17), 1.12), P(x(0.2), 1.22), P(x(0.45), 1.3), 10)        # neck to trapezius
        side += bezier(P(x(0.45), 1.3), P(x(0.8), 1.38), P(x(1.02), 1.42), P(x(1.04), 1.72), 12)[1:]     # shoulder cap
        side += bezier(P(x(1.04), 1.72), P(x(1.08), 2.4), P(x(1.1), 3.0), P(x(1.06), 3.55), 16)[1:]      # outer arm
        side += bezier(P(x(1.06), 3.55), P(x(1.1), 3.8), P(x(1.04), 4.05), P(x(0.95), 4.08), 8)[1:]      # hand
        side += bezier(P(x(0.95), 4.08), P(x(0.86), 4.0), P(x(0.84), 3.8), P(x(0.86), 3.55), 8)[1:]
        side += bezier(P(x(0.86), 3.55), P(x(0.86), 3.0), P(x(0.8), 2.4), P(x(0.74), 2.02), 14)[1:]     # inner arm
        side += bezier(P(x(0.74), 2.02), P(x(0.7), 2.6), P(x(0.6), 3.1), P(x(0.62), 3.4), 12)[1:]       # flank to waist
        side += bezier(P(x(0.62), 3.4), P(x(0.66), 3.7), P(x(0.7), 3.95), P(x(0.66), 4.3), 10)[1:]      # hip
        side += bezier(P(x(0.66), 4.3), P(x(0.6), 5.0), P(x(0.5), 5.4), P(x(0.47), 5.7), 14)[1:]        # thigh
        side += bezier(P(x(0.47), 5.7), P(x(0.48), 6.3), P(x(0.42), 6.9), P(x(0.36), 7.25), 14)[1:]     # calf
        side += bezier(P(x(0.36), 7.25), P(x(0.4), 7.4), P(x(0.62), 7.42), P(x(0.66), 7.5), 8)[1:]      # foot top
        side += [P(x(0.66), 7.5), P(x(0.14), 7.5)]                                                      # sole
        side += bezier(P(x(0.14), 7.5), P(x(0.16), 7.0), P(x(0.2), 6.4), P(x(0.2), 5.8), 12)[1:]        # inner calf
        side += bezier(P(x(0.2), 5.8), P(x(0.2), 5.2), P(x(0.12), 4.6), P(0, 4.32), 12)[1:]              # inner thigh
        body.add(side)
    return {"head": head, "body": body, "head_top": P(0, 0.02), "hand_l": P(-0.97, 4.0), "hand_r": P(0.97, 4.0),
            "knee_l": P(-0.34, 5.7), "knee_r": P(0.34, 5.7), "chest": P(0, 2.2), "u": u}


def theatre_mask(cx=960, cy=520, s=1.0, mood=1.0):
    """A classical theatre mask (refined, not cartoon): broad brow, almond eye holes, a mouth that smiles
    (mood=1) or grieves (mood=-1), ribbons tied at the temples. Parts: 'face', 'eyes', 'brows', 'mouth',
    'ribbons'. 'outline' is the face contour as points (to fill it and hide what is behind)."""
    f = _sc(cx, cy, s)
    face_pts = []
    face_pts += bezier((0, -190), (110, -192), (168, -140), (172, -60), 18)
    face_pts += bezier((172, -60), (176, 30), (150, 120), (92, 172), 18)[1:]
    face_pts += bezier((92, 172), (52, 206), (-52, 206), (-92, 172), 14)[1:]
    face_pts += bezier((-92, 172), (-150, 120), (-176, 30), (-172, -60), 18)[1:]
    face_pts += bezier((-172, -60), (-168, -140), (-110, -192), (0, -190), 18)[1:]
    outline = _poly(f, face_pts)
    face = Drawing().add(outline)
    face.add(_poly(f, bezier((0, -40), (-8, 10), (-14, 40), (-22, 62), 10)))       # nose ridge
    face.add(_poly(f, bezier((-22, 62), (-8, 72), (8, 72), (20, 62), 8)))
    eyes = Drawing()
    brows = Drawing()
    tilt = 10 * mood
    for sx in (-1, 1):
        ex = sx * 68
        up = bezier((ex - sx * 44, -26 + tilt * 0.4), (ex - sx * 20, -54), (ex + sx * 22, -54), (ex + sx * 44, -30 - tilt * 0.6), 14)
        lo = bezier((ex + sx * 44, -30 - tilt * 0.6), (ex + sx * 22, -6), (ex - sx * 20, -6), (ex - sx * 44, -26 + tilt * 0.4), 14)[1:]
        eyes.add(_poly(f, up + lo))
        brows.add(_poly(f, bezier((ex - sx * 56, -66 + tilt), (ex - sx * 20, -100 - tilt * 0.3), (ex + sx * 30, -96),
                                  (ex + sx * 60, -72 - tilt), 14)))
    m = mood
    mouth = Drawing()
    upper = bezier((-74, 106 - 26 * m), (-34, 112 + 6 * m), (34, 112 + 6 * m), (74, 106 - 26 * m), 20)
    lower = bezier((74, 106 - 26 * m), (40, 150 + 10 * m), (-40, 150 + 10 * m), (-74, 106 - 26 * m), 20)[1:]
    mouth.add(_poly(f, upper + lower))
    for sx in (-1, 1):                                                   # cheek lines that sell the expression
        mouth.add(_poly(f, bezier((sx * 92, 40), (sx * 110, 70 - 10 * m), (sx * 104, 96 - 14 * m), (sx * 86, 108 - 24 * m), 10)))
    ribbons = Drawing()
    for sx in (-1, 1):                                                   # a small knot at the temple, two thin tails
        ribbons.add(_poly(f, arc(sx * 184, -62, 11, 0, 360, 16)))
        ribbons.add(_poly(f, bezier((sx * 192, -54), (sx * 236, -10), (sx * 206, 60), (sx * 244, 150), 18)))
        ribbons.add(_poly(f, bezier((sx * 186, -51), (sx * 210, 0), (sx * 186, 80), (sx * 208, 190), 18)))
    return {"face": face, "eyes": eyes, "brows": brows, "mouth": mouth, "ribbons": ribbons, "outline": outline}


def face_profile_front(cx=960, cy=520, s=1.0, mood=0.0):
    """A man's face, front view, quiet and tired (mood 0) or set and calm (mood 1): the face behind the mask.
    Parts: 'head' (skull, jaw, ears, hairline), 'eyes', 'brows', 'mouth', 'nose'."""
    f = _sc(cx, cy, s)
    head = Drawing()
    pts = []
    pts += bezier((0, -230), (120, -232), (176, -160), (178, -60), 18)
    pts += bezier((178, -60), (180, 40), (160, 120), (110, 176), 16)[1:]
    pts += bezier((110, 176), (70, 220), (-70, 220), (-110, 176), 14)[1:]
    pts += bezier((-110, 176), (-160, 120), (-180, 40), (-178, -60), 16)[1:]
    pts += bezier((-178, -60), (-176, -160), (-120, -232), (0, -230), 18)[1:]
    head.add(_poly(f, pts))
    head.add(_poly(f, bezier((-150, -120), (-90, -176), (60, -190), (150, -126), 20)))       # hairline
    for sx in (-1, 1):
        head.add(_poly(f, bezier((sx * 178, -30), (sx * 214, -40), (sx * 218, 40), (sx * 176, 52), 10)))
    eyes = Drawing()
    brows = Drawing()
    for sx in (-1, 1):
        ex = sx * 66
        eyes.add(_poly(f, bezier((ex - 30, -18), (ex - 12, -30 + 4 * mood), (ex + 12, -30 + 4 * mood), (ex + 30, -18), 10) +
                       bezier((ex + 30, -18), (ex + 12, -10), (ex - 12, -10), (ex - 30, -18), 10)[1:]))
        eyes.add(_poly(f, arc(ex, -20, 6, 0, 360, 14)))
        drop = 10 * (1 - mood)
        brows.add(_poly(f, bezier((ex - sx * 40, -58 + (drop if sx > 0 else 0)), (ex - sx * 10, -70), (ex + sx * 20, -68),
                                  (ex + sx * 44, -52 + (drop if sx < 0 else 0) * 0.3), 10)))
    nose = Drawing().add(_poly(f, bezier((-6, -10), (-12, 40), (-24, 60), (-10, 72), 10) + bezier((-10, 72), (4, 78), (16, 74), (24, 64), 6)[1:]))
    mouth = Drawing().add(_poly(f, bezier((-56, 120 + 6 * (1 - mood)), (-20, 116), (20, 116), (56, 120 + 6 * (1 - mood)), 14)))
    return {"head": head, "eyes": eyes, "brows": brows, "nose": nose, "mouth": mouth}


def marionette_control(cx=960, y=150, w=520, s=1.0):
    """The wooden cross of a marionette seen from the front: a main bar, a short cross bar in perspective,
    a hand hook on top. Returns the Drawing and the string tie points ('ties': head, hands, knees)."""
    f = _sc(cx, y, s)
    d = Drawing()
    hw = w / 2
    d.add(_poly(f, rrect_pts(-hw, -12, w, 24, 10)))
    d.add(_poly(f, rrect_pts(-14, -70, 28, 140, 10)))
    d.add(_poly(f, bezier((0, -70), (-4, -104), (26, -116), (30, -92), 10)))             # hook
    for sx in (-1, 1):
        d.add(_poly(f, arc(sx * (hw - 18), 0, 6, 0, 360, 12)))
    ties = {"head": f(0, 70), "hand_l": f(-hw + 18, 0), "hand_r": f(hw - 18, 0), "knee_l": f(-hw * 0.45, 0),
            "knee_r": f(hw * 0.45, 0)}
    return {"bar": d, "ties": ties}


def stage_frame(x0=120, x1=1800, top=110, floor=900):
    """A proscenium: the arch, a scalloped valance with tassels, side drapes with folds, the stage floor
    with a row of footlights. Parts: 'arch', 'valance', 'drapes', 'floor', 'lights' (+ 'light_xy' points)."""
    arch = Drawing()
    arch.add(rect_pts(x0, top, x1 - x0, floor - top + 60))
    arch.add([(x0 + 36, floor + 60), (x0 + 36, top + 36), (x1 - 36, top + 36), (x1 - 36, floor + 60)])
    valance = Drawing()
    n = 9
    span = (x1 - x0 - 72) / n
    pts = []
    for i in range(n):
        a = x0 + 36 + i * span
        pts += bezier((a, top + 70), (a + span * 0.25, top + 128), (a + span * 0.75, top + 128), (a + span, top + 70), 12)[(1 if i else 0):]
    valance.add([(x0 + 36, top + 70), (x1 - 36, top + 70)])
    valance.add(pts)
    for i in range(1, n):
        a = x0 + 36 + i * span
        valance.add([(a, top + 76), (a, top + 110)])
        valance.add(arc(a, top + 118, 8, 0, 360, 12))
    drapes = Drawing()
    for side in (-1, 1):
        edge = x0 + 36 if side < 0 else x1 - 36
        for k in range(4):
            xx = edge - side * (30 + k * 38)
            drapes.add(bezier((xx, top + 70), (xx - side * 18, top + 360), (xx + side * 14, floor - 260), (xx - side * (10 + 8 * k), floor), 30))
        inner = edge - side * 196
        drapes.add(bezier((inner, top + 70), (inner + side * 40, top + 380), (inner - side * 70, floor - 300), (inner - side * 30, floor), 30))
        drapes.add(bezier((inner - side * 6, floor - 380), (inner - side * 40, floor - 400), (inner - side * 70, floor - 370), (inner - side * 64, floor - 340), 12))
    floor_d = Drawing()
    floor_d.add([(x0 + 36, floor), (x1 - 36, floor)])
    floor_d.add([(x0 + 36, floor + 38), (x1 - 36, floor + 38)])
    lights = Drawing()
    light_xy = []
    for i in range(11):
        lx = lerp(x0 + 180, x1 - 180, i / 10)
        lights.add(arc(lx, floor + 30, 18, 180, 360, 14))
        light_xy.append((lx, floor + 20))
    return {"arch": arch, "valance": valance, "drapes": drapes, "floor": floor_d, "lights": lights, "light_xy": light_xy}


def tally(x0, y0, n, h=110, gap=26, group_gap=60, seed=4):
    """Tally marks in groups of five (four uprights and a slash), slightly hand-drawn. One Drawing per mark,
    in order, so a scene can strike them on the beat."""
    import random
    rnd = random.Random(seed)
    marks, x = [], x0
    for i in range(n):
        j = i % 5
        if j < 4:
            xx = x + j * gap
            d = Drawing().add([(xx + rnd.uniform(-3, 3), y0 + rnd.uniform(-4, 4)), (xx + rnd.uniform(-5, 5), y0 + h + rnd.uniform(-4, 4))])
        else:
            d = Drawing().add([(x - 14, y0 + h * 0.78), (x + 3 * gap + 14, y0 + h * 0.18)])
            x += 3 * gap + group_gap
        marks.append(d)
    return marks


def vine(cx=960, cy=520, s=1.0, seed=6):
    """A grapevine on a short trellis: a curling stem, five-lobed leaves, tendrils and one full cluster of
    grapes (Meditations V.6: 'like a vine which has produced grapes'). Parts: 'trellis', 'stem', 'leaves',
    'tendrils', 'grapes' (a list of Drawings, one per grape, top row first, so they can ripen one by one)."""
    import random
    rnd = random.Random(seed)
    f = _sc(cx, cy, s)
    trellis = Drawing()
    trellis.add(_poly(f, [(-420, -230), (420, -230)]))
    for x in (-380, 0, 380):
        trellis.add(_poly(f, [(x, -250), (x, 330)]))
    stem = Drawing()
    stem.add(_poly(f, bezier((-60, 330), (-90, 200), (30, 120), (-10, 20), 30)))
    stem.add(_poly(f, bezier((-10, 20), (-40, -80), (-200, -150), (-360, -220), 30)[1:]))
    stem.add(_poly(f, bezier((-10, 20), (60, -60), (220, -140), (380, -222), 30)))
    leaves = Drawing()

    def leaf(x, y, r, ang):
        a = math.radians(ang)
        pts = []
        for k in range(61):
            th = 2 * math.pi * k / 60
            lobe = abs(math.cos(2.5 * (th - a - math.pi / 2)))
            rr = r * (0.52 + 0.48 * lobe ** 1.6 + 0.035 * math.sin(16 * th))     # five pointed lobes, serrated edge
            if abs(math.sin((th - a - math.pi / 2) / 2)) < 0.12:                 # the notch where the stalk meets the leaf
                rr *= 0.55
            pts.append((x + rr * math.cos(th + a) * 0.95, y + rr * math.sin(th + a)))
        leaves.add(_poly(f, pts))
        leaves.add(_poly(f, [(x, y), (x + r * 0.8 * math.cos(a + math.pi / 2), y + r * 0.8 * math.sin(a + math.pi / 2))]))
    for x, y, r, ang in ((-250, -150, 58, 20), (-120, -95, 50, -30), (150, -110, 56, 10), (290, -175, 46, -20), (40, 90, 44, 40)):
        leaf(x, y, r, ang)
    tendrils = Drawing()
    for x0, y0, d in ((-300, -190, 1), (230, -160, -1)):
        tendrils.add(_poly(f, [(x0 + d * (14 * k / 30) * math.cos(k * 0.5), y0 + 40 * k / 30 + 10 * math.sin(k * 0.5)) for k in range(31)]))
    grapes = []
    rows = [5, 4, 4, 3, 2, 1]
    gy = -30
    for ri, n in enumerate(rows):
        for gi in range(n):
            gx = 60 + (gi - (n - 1) / 2) * 34 + rnd.uniform(-3, 3)
            grapes.append(Drawing().add(_poly(f, arc(gx, gy + ri * 30 + rnd.uniform(-2, 2), 16, 0, 360, 20))))
    stem.add(_poly(f, bezier((-10, 20), (20, -10), (50, -30), (60, -46), 10)))
    return {"trellis": trellis, "stem": stem, "leaves": leaves, "tendrils": tendrils, "grapes": grapes}


# ---------------------------------------------------------------- library growth, 06/12/2026 (night world, #4)

def crescent_moon(cx=1500, cy=230, r=110, phase=0.42):
    """A crescent moon lit on the right: the bright limb and the terminator (an ellipse arc between the same two
    tips; phase 0 = hairline, 1 = half moon), with two small craters on the lit part. Parts: 'moon', 'craters'."""
    moon = Drawing()
    limb = arc(cx, cy, r, -90, 90, 50)
    term = arc(cx, cy, r, 90, -90, 50, rx=r * (1 - phase))
    moon.add(limb + term[1:])
    craters = Drawing()
    craters.add(arc(cx + r * 0.72, cy - r * 0.32, r * 0.08, 0, 360, 14))
    craters.add(arc(cx + r * 0.8, cy + r * 0.25, r * 0.055, 0, 360, 12))
    return {"moon": moon, "craters": craters}


def city_gate(cx=960, base_y=760, s=1.0):
    """A walled ancient city at night seen from the road: a long wall with crenels, a round-arched gate with
    two towers, roofs and a temple pediment behind, and the road running towards the viewer in perspective.
    Parts: 'wall', 'gate', 'skyline', 'road'."""
    f = _sc(cx, base_y, s)
    wall = Drawing()
    top = -150
    for side in (-1, 1):
        pts = [(side * 170, top)]
        x = side * 170
        while abs(x) < 820:
            nx = x + side * 46
            pts += [(x, top - 24), (x + side * 22, top - 24), (x + side * 22, top), (nx, top)]
            x = nx
        wall.add(_poly(f, pts))
    wall.add(_poly(f, [(-820, 0), (-200, 0)])).add(_poly(f, [(200, 0), (820, 0)]))
    gate = Drawing()
    for sx in (-1, 1):
        gate.add(_poly(f, [(sx * 120, 0), (sx * 120, -250), (sx * 220, -250), (sx * 220, 0)]))
        gate.add(_poly(f, [(sx * 120, -250), (sx * 120, -272), (sx * 145, -272), (sx * 145, -250)]))
        gate.add(_poly(f, [(sx * 195, -250), (sx * 195, -272), (sx * 220, -272), (sx * 220, -250)]))
    gate.add(_poly(f, [(-70, 0), (-70, -120)] + arc(0, -120, 70, 180, 360, 28) + [(70, -120), (70, 0)]))
    skyline = Drawing()
    skyline.add(_poly(f, [(-560, top - 24), (-560, -260), (-470, -300), (-380, -260), (-380, top - 24)]))
    skyline.add(_poly(f, [(300, top - 24), (300, -300), (520, -300), (520, top - 24)]))
    skyline.add(_poly(f, [(280, -300), (410, -360), (540, -300), (280, -300)]))          # temple pediment
    for k in range(5):
        x = 320 + k * 46
        skyline.add(_poly(f, [(x, -300), (x, top - 24)]))
    road = Drawing()
    road.add(_poly(f, [(-70, 0), (-420, 330)]))
    road.add(_poly(f, [(70, 0), (420, 330)]))
    for k in range(4):
        y = 40 + k * 70
        road.add(_poly(f, [(-6, y), (6, y + 34)]))
    return {"wall": wall, "gate": gate, "skyline": skyline, "road": road}


def cloaked_philosopher(cx=1200, base_y=900, s=1.0, facing=-1):
    """An old philosopher in a long cloak (himation) with a beard and a walking staff, standing in clean outline,
    turned towards `facing` (-1 = looking left). Parts: 'head', 'cloak', 'staff'. Anchors: 'hand', 'head_c'."""
    u = 82 * s
    top = base_y - 7.3 * u
    P = lambda x, y: (cx + facing * -x * u, top + y * u)
    head = Drawing()
    head.add([P(0.34 * math.cos(a), 0.5 + 0.48 * math.sin(a)) for a in [i * 2 * math.pi / 50 - math.pi / 2 for i in range(51)]])
    head.add(bezier(P(-0.3, 0.72), P(-0.36, 1.1), P(-0.12, 1.42), P(0.05, 1.36), 14))        # beard
    head.add(bezier(P(0.05, 1.36), P(0.22, 1.3), P(0.32, 1.06), P(0.3, 0.78), 10))
    head.add([P(-0.34, 0.5), P(-0.46, 0.58), P(-0.34, 0.66)])                                   # nose (facing side)
    cloak = Drawing()
    cloak.add(bezier(P(-0.2, 1.2), P(-0.7, 1.35), P(-0.95, 1.6), P(-0.95, 2.1), 12)
              + bezier(P(-0.95, 2.1), P(-0.95, 3.6), P(-0.85, 5.6), P(-0.95, 7.3), 20)[1:])
    cloak.add(bezier(P(0.25, 1.2), P(0.75, 1.35), P(1.0, 1.65), P(1.0, 2.2), 12)
              + bezier(P(1.0, 2.2), P(1.05, 3.8), P(0.95, 5.6), P(1.05, 7.3), 20)[1:])
    cloak.add([P(-0.95, 7.3), P(1.05, 7.3)])
    cloak.add(bezier(P(0.9, 1.6), P(0.4, 2.4), P(-0.3, 3.0), P(-0.85, 3.9), 18))                 # diagonal drape
    cloak.add(bezier(P(0.95, 2.6), P(0.5, 3.4), P(-0.1, 4.2), P(-0.6, 5.1), 18))
    cloak.add(bezier(P(0.3, 4.5), P(0.25, 5.4), P(0.3, 6.3), P(0.2, 7.3), 12))                   # fold
    cloak.add(bezier(P(-0.95, 2.3), P(-1.2, 2.8), P(-1.3, 3.2), P(-1.32, 3.5), 10))              # arm to staff
    staff = Drawing()
    staff.add([P(-1.4, 1.9), P(-1.4, 7.35)])
    staff.add(arc(*P(-1.4, 1.78), 0.12 * u, 0, 360, 16))
    return {"head": head, "cloak": cloak, "staff": staff, "hand": P(-1.38, 3.5), "head_c": P(0, 0.5)}


def lit_window(cx, cy, s=1.0):
    """A small square window with a cross frame and a sill, to be lit from inside. Parts: 'frame', 'cross'.
    'rect' = (x0, y0, x1, y1) of the glass, for a glow."""
    f = _sc(cx, cy, s)
    frame = Drawing().add(_poly(f, rect_pts(-70, -90, 140, 180)))
    frame.add(_poly(f, [(-86, 98), (86, 98)]))
    cross = Drawing().add(_poly(f, [(0, -90), (0, 90)])).add(_poly(f, [(-70, 0), (70, 0)]))
    return {"frame": frame, "cross": cross, "rect": (cx - 70 * s, cy - 90 * s, cx + 70 * s, cy + 90 * s)}


def apartment_block(cx=960, base_y=900, s=1.0):
    """A plain modern apartment block at night, two floors of windows; the two centre windows are separate
    parts so each can light up on its own. Parts: 'block', 'win_l', 'win_r', 'others'."""
    f = _sc(cx, base_y, s)
    block = Drawing().add(_poly(f, [(-520, 0), (-520, -600), (520, -600), (520, 0)]))
    block.add(_poly(f, [(-560, -600), (560, -600)])).add(_poly(f, [(-600, 0), (600, 0)]))
    others = Drawing()
    wins = {}
    for row, y in enumerate((-470, -230)):
        for col, x in enumerate((-380, -130, 130, 380)):
            pts = _poly(f, rect_pts(x - 70, y, 140, 150))
            if row == 1 and col in (1, 2):
                d = Drawing().add(pts).add(_poly(f, [(x, y), (x, y + 150)]))
                wins["win_l" if col == 1 else "win_r"] = d
            else:
                others.add(pts)
    return {"block": block, "others": others, **wins,
            "glass_l": (cx + (-200) * s, base_y - 230 * s, cx + (-60) * s, base_y - 80 * s),
            "glass_r": (cx + 60 * s, base_y - 230 * s, cx + 200 * s, base_y - 80 * s)}


def door_and_keys(cx=760, base_y=900, s=1.0):
    """A front door seen from inside, with a handle, and a small table beside it with a ring of keys.
    Parts: 'door', 'table', 'keys'."""
    f = _sc(cx, base_y, s)
    door = Drawing().add(_poly(f, [(-170, 0), (-170, -620), (170, -620), (170, 0)]))
    door.add(_poly(f, rect_pts(-120, -560, 240, 220))).add(_poly(f, rect_pts(-120, -300, 240, 240)))
    door.add(_poly(f, arc(130, -320, 12, 0, 360, 16)))
    table = Drawing().add(_poly(f, [(260, -300), (560, -300)])).add(_poly(f, [(280, -300), (300, 0)]))
    table.add(_poly(f, [(540, -300), (520, 0)]))
    keys = Drawing().add(_poly(f, arc(390, -316, 16, 0, 360, 18)))
    for ang in (-30, 20):
        a = math.radians(ang)
        x0, y0 = 390 + 16 * math.cos(a), -316 + 16 * math.sin(a)
        x1, y1 = x0 + 70 * math.cos(a), y0 + 70 * math.sin(a) * 0.2
        keys.add(_poly(f, [(x0, y0), (x1, y1), (x1, y1 + 10), (x1 - 12, y1 + 10)]))
    return {"door": door, "table": table, "keys": keys}


def sound_waves(cx=960, cy=520, r0=150, n=4, gap=55, span=50):
    """Concentric arcs on both sides of a point, like sound coming out of a speaker: solitude as an amplifier.
    Part 'waves': a list of Drawings, inner to outer (draw them one after another with 'each')."""
    out = []
    for k in range(n):
        d = Drawing()
        r = r0 + k * gap
        d.add(arc(cx, cy, r, -span, span, 24))
        d.add(arc(cx, cy, r, 180 - span, 180 + span, 24))
        out.append(d)
    return {"waves": out}


def paper_sheet(cx=960, cy=540, w=560, h=720, rows=3):
    """A sheet of paper with a folded corner, a heading rule and `rows` numbered blocks of lines.
    Parts: 'sheet', 'rows' (a list: one Drawing per numbered block)."""
    sheet = Drawing()
    x0, y0 = cx - w / 2, cy - h / 2
    sheet.add([(x0, y0), (x0 + w - 60, y0), (x0 + w, y0 + 60), (x0 + w, y0 + h), (x0, y0 + h), (x0, y0)])
    sheet.add([(x0 + w - 60, y0), (x0 + w - 60, y0 + 60), (x0 + w, y0 + 60)])
    sheet.add([(x0 + 50, y0 + 90), (x0 + w - 110, y0 + 90)])
    blocks = []
    bh = (h - 150) / rows
    for r in range(rows):
        d = Drawing()
        by = y0 + 140 + r * bh
        d.add(arc(x0 + 70, by + 18, 16, 0, 360, 18))
        for k in range(2):
            yy = by + 20 + k * 46
            d.add([(x0 + 110, yy), (x0 + w - 60 - (k + r) % 2 * 90, yy)])
        blocks.append(d)
    return {"sheet": sheet, "rows": blocks}


# ---------------------------------------------------------------- format v2, 06/12/2026: figures that move

def _capsule(a, b, wa, wb, n=6):
    """Outline of a limb from joint a to joint b, wa/wb wide at each end, with round caps (closed polyline)."""
    ax, ay = a
    bx, by = b
    ang = math.atan2(by - ay, bx - ax)
    nx, ny = -math.sin(ang), math.cos(ang)
    pts = [(ax + nx * wa / 2, ay + ny * wa / 2), (bx + nx * wb / 2, by + ny * wb / 2)]
    for k in range(1, n):
        th = ang + math.pi / 2 - math.pi * k / n
        pts.append((bx + math.cos(th) * wb / 2, by + math.sin(th) * wb / 2))
    pts += [(bx - nx * wb / 2, by - ny * wb / 2), (ax - nx * wa / 2, ay - ny * wa / 2)]
    for k in range(1, n):
        th = ang - math.pi / 2 - math.pi * k / n
        pts.append((ax + math.cos(th) * wa / 2, ay + math.sin(th) * wa / 2))
    pts.append(pts[0])
    return pts


def walker(cx=960, base_y=900, s=1.0, phase=0.0, facing=1, stride=1.0):
    """A man seen from the side, walking (format v2). phase in cycles (0..1 = one full stride); stride 0 = standing.
    Returns an ordered list of closed shapes (back limbs first) for an occluding draw: each shape is filled with
    the background colour, then outlined, so near limbs hide far ones. Keys: 'shapes', 'head_c', 'hand'."""
    u = 80 * s
    ph = 2 * math.pi * phase
    bob = 0.06 * u * abs(math.cos(ph)) * stride
    top = base_y - 7.5 * u + bob
    X = lambda x: cx + facing * x * u
    Y = lambda y: top + y * u
    hip = (X(0.0), Y(3.9))
    sh = (X(0.05), Y(1.45))

    def leg(sign):
        a = 0.42 * math.sin(ph + (0 if sign > 0 else math.pi)) * stride
        bend = (0.55 * max(0.0, math.sin(ph + (math.pi / 2 if sign > 0 else 3 * math.pi / 2)))) * stride + 0.05
        knee = (hip[0] + facing * math.sin(a) * 1.8 * u, hip[1] + math.cos(a) * 1.8 * u)
        a2 = a - bend
        ankle = (knee[0] + facing * math.sin(a2) * 1.6 * u, knee[1] + math.cos(a2) * 1.6 * u)
        toe = (ankle[0] + facing * 0.8 * u, ankle[1] + 0.12 * u)
        return [_capsule(hip, knee, 0.8 * u, 0.56 * u), _capsule(knee, ankle, 0.52 * u, 0.34 * u),
                _capsule(ankle, toe, 0.36 * u, 0.24 * u, 4)]

    def arm(sign):
        a = -0.38 * math.sin(ph + (0 if sign > 0 else math.pi)) * stride
        elbow = (sh[0] + facing * math.sin(a) * 1.35 * u, sh[1] + math.cos(a) * 1.35 * u)
        a2 = a + 0.25 + 0.2 * stride * max(0.0, -math.sin(ph + (0 if sign > 0 else math.pi)))
        wrist = (elbow[0] + facing * math.sin(a2) * 1.2 * u, elbow[1] + math.cos(a2) * 1.2 * u)
        return [_capsule(sh, elbow, 0.44 * u, 0.34 * u), _capsule(elbow, wrist, 0.34 * u, 0.26 * u)], wrist

    torso = [(X(-0.4), Y(1.2)), (X(0.36), Y(1.25)), (X(0.52), Y(2.2)), (X(0.38), Y(3.3)), (X(0.42), Y(4.15)),
             (X(-0.44), Y(4.2)), (X(-0.42), Y(3.0)), (X(-0.5), Y(2.0)), (X(-0.4), Y(1.2))]
    neck = _capsule((X(0.02), Y(0.95)), (X(0.0), Y(1.35)), 0.36 * u, 0.42 * u, 4)
    hc = (X(0.06), Y(0.5))
    head = [(hc[0] + 0.44 * u * math.cos(t), hc[1] + 0.5 * u * math.sin(t)) for t in [i * 2 * math.pi / 40 for i in range(41)]]
    nose = [(X(0.45), Y(0.42)), (X(0.56), Y(0.6)), (X(0.44), Y(0.66))]
    back_arm, _ = arm(-1)
    front_arm, hand = arm(1)
    shapes = back_arm + leg(-1) + [torso] + leg(1) + [neck, head] + front_arm
    return {"shapes": shapes, "lines": [nose], "head_c": hc, "hand": hand}


def philosopher_v2(cx=1200, base_y=900, s=1.0, facing=-1, gesture=0.0, nod=0.0):
    """The old philosopher of format v2: cloak, beard and staff as in cloaked_philosopher, plus a free arm that rises
    towards whoever he faces (gesture 0..1) and a head that dips (nod 0..1). Same occluding shapes as walker."""
    u = 82 * s
    top = base_y - 7.3 * u
    P = lambda x, y: (cx + facing * -x * u, top + y * u)
    hc = P(0, 0.5 + 0.08 * nod)
    head = [(hc[0] + 0.34 * u * math.cos(a), hc[1] + 0.48 * u * math.sin(a)) for a in [i * 2 * math.pi / 50 for i in range(51)]]
    beard = bezier(P(-0.3, 0.72 + 0.08 * nod), P(-0.36, 1.1), P(-0.12, 1.42), P(0.05, 1.36), 14) + \
        bezier(P(0.05, 1.36), P(0.22, 1.3), P(0.32, 1.06), P(0.3, 0.78 + 0.08 * nod), 10)
    cloak = (bezier(P(-0.2, 1.2), P(-0.7, 1.35), P(-0.95, 1.6), P(-0.95, 2.1), 12)
             + bezier(P(-0.95, 2.1), P(-0.95, 3.6), P(-0.85, 5.6), P(-0.95, 7.3), 20)[1:]
             + [P(1.05, 7.3)]
             + bezier(P(1.05, 7.3), P(0.95, 5.6), P(1.05, 3.8), P(1.0, 2.2), 20)[1:]
             + bezier(P(1.0, 2.2), P(1.0, 1.65), P(0.75, 1.35), P(0.25, 1.2), 12)[1:] + [P(-0.2, 1.2)])
    folds = [bezier(P(0.9, 1.6), P(0.4, 2.4), P(-0.3, 3.0), P(-0.85, 3.9), 18),
             bezier(P(0.95, 2.6), P(0.5, 3.4), P(-0.1, 4.2), P(-0.6, 5.1), 18),
             bezier(P(0.3, 4.5), P(0.25, 5.4), P(0.3, 6.3), P(0.2, 7.3), 12)]
    staff_arm = _capsule(P(-0.8, 1.7), P(-1.35, 3.4), 0.34 * u, 0.26 * u)
    g = gesture
    sh = P(0.6, 1.7)
    ang = math.radians(lerp(10, 115, g))
    # forward is -x in this figure's local space (towards `facing`)
    fwd = facing
    elbow = (sh[0] + fwd * math.sin(ang) * 1.3 * u, sh[1] + math.cos(ang) * 1.3 * u)
    ang2 = math.radians(lerp(20, 95, g))
    hand = (elbow[0] + fwd * math.sin(ang2) * 1.15 * u, elbow[1] + math.cos(ang2) * 1.15 * u)
    free_arm = [_capsule(sh, elbow, 0.36 * u, 0.28 * u), _capsule(elbow, hand, 0.28 * u, 0.22 * u)]
    staff = [_capsule(P(-1.4, 1.75), P(-1.4, 7.35), 0.09 * u, 0.09 * u, 3)]
    shapes = staff + [cloak] + [staff_arm] + [head] + free_arm
    return {"shapes": shapes, "lines": folds + [beard], "head_c": hc, "hand": hand}


# ---------------------------------------------------------------- weekly library, 12/12/2026

def writing_desk(cx=960, base_y=900, s=1.0):
    """A Roman writing desk at night, drawn in clean ink line: a heavy table with turned legs, an oil lamp with its
    flame, an inkpot with a reed pen, a half-written letter (wax tablet beside it) and a stool. The things on the
    table are drawn larger than life (x1.7) so they read at a glance. The Steadfast Letters motif: Seneca writing to
    Lucilius. Parts: 'table', 'lamp', 'flame', 'ink', 'letter', 'tablet', 'stool'. Anchors: 'flame_c', 'letter_c'."""
    f = _sc(cx, base_y, s)
    k = 1.7

    def O(ax):                  # an object standing on the table top (y = -330), scaled around its own foot
        return lambda x, y: f(ax + (x - ax) * k, -330 + (y + 330) * k)
    L, P, I, TB = O(-230), O(40), O(220), O(330)
    table = Drawing()
    table.add(_poly(f, [(-430, -330), (430, -330), (450, -300), (-450, -300), (-430, -330)]))       # top with edge
    for lx in (-400, 380):                                                                          # turned legs
        leg = [(lx, -300), (lx + 6, -270), (lx - 4, -240), (lx + 8, -200), (lx + 4, -120), (lx + 10, -40), (lx + 2, 0)]
        table.add(_poly(f, leg))
        table.add(_poly(f, [(p[0] + 22, p[1]) for p in leg]))
    table.add(_poly(f, [(-378, -110), (402, -110)]))                                                # stretcher
    lamp = Drawing()
    lamp.add(_poly(L, bezier((-320, -330), (-330, -372), (-250, -392), (-210, -372), 16)))          # bowl (side view)
    lamp.add(_poly(L, bezier((-210, -372), (-180, -360), (-160, -364), (-140, -376), 10)))          # nozzle
    lamp.add(_poly(L, [(-320, -330), (-210, -330)]))
    lamp.add(_poly(L, arc(-262, -372, 12, 180, 360, 10)))                                           # filling hole
    lamp.add(_poly(L, bezier((-322, -352), (-360, -360), (-362, -392), (-330, -392), 10)))          # handle loop
    flame = Drawing()
    flame.add(_poly(L, bezier((-140, -378), (-160, -410), (-138, -440), (-128, -470), 12)
                    + bezier((-128, -470), (-112, -440), (-104, -410), (-140, -378), 12)[1:]))
    flame.add(_poly(L, bezier((-136, -386), (-144, -404), (-134, -420), (-130, -432), 8)))
    ink = Drawing()
    ink.add(_poly(I, rrect_pts(192, -380, 56, 50, 10)))                                             # inkpot
    ink.add(_poly(I, [(204, -380), (204, -392), (236, -392), (236, -380)]))
    ink.add(_poly(I, [(218, -392), (290, -500)]))                                                   # reed pen
    ink.add(_poly(I, [(226, -392), (296, -496)]))
    letter = Drawing()
    letter.add(_poly(P, [(-50, -336), (110, -344), (120, -332), (-44, -324), (-50, -336)]))          # sheet, foreshortened
    letter.add(_poly(P, bezier((110, -344), (132, -350), (140, -340), (128, -331), 8)))             # rolled end
    for i in range(3):
        y0 = -338 + i * 3.4
        x1 = 90 - (i % 2) * 30 - (40 if i == 2 else 0)
        letter.add(_poly(P, [(-36 + i * 1.5, y0 + 2), (x1, y0 - 3)]))
    tablet = Drawing()
    tablet.add(_poly(TB, [(290, -336), (380, -339), (386, -330), (296, -327), (290, -336)]))
    tablet.add(_poly(TB, [(300, -334), (376, -336)]))
    stool = Drawing()
    stool.add(_poly(f, [(500, -170), (640, -170)]))
    stool.add(_poly(f, [(516, -170), (540, 0)]))
    stool.add(_poly(f, [(624, -170), (600, 0)]))
    stool.add(_poly(f, [(520, -60), (620, -60)]))
    return {"table": table, "lamp": lamp, "flame": flame, "ink": ink, "letter": letter, "tablet": tablet, "stool": stool,
            "flame_c": L(-132, -425), "letter_c": P(30, -340)}


def island_watchtower(cx=960, sea_y=760, s=1.0, seed=5):
    """A small rocky island far out at sea with a square watchtower on the cliff (Corsica, Seneca's exile), drawn
    in fine ink line: layered cliff faces with strata, a path cut into the rock, the tower with a slit window and
    crenellations, gulls, and long low swells. Parts: 'rock', 'tower', 'path', 'sea', 'gulls'. Anchor 'window'."""
    import random
    rnd = random.Random(seed)
    f = _sc(cx, sea_y, s)
    rock = Drawing()
    outline = [(-520, 0), (-470, -40), (-420, -60), (-360, -130), (-300, -150), (-250, -230), (-170, -260), (-60, -270),
               (40, -250), (110, -270), (170, -240), (230, -180), (300, -150), (360, -90), (440, -50), (520, 0)]
    rock.add(_poly(f, outline))
    for k in range(6):                                                            # strata on the cliff face
        y = -230 + k * 36
        x0 = -260 + k * 30 + rnd.uniform(-10, 10)
        x1 = 200 - k * 12 + rnd.uniform(-10, 10)
        rock.add(_poly(f, [(x0, y + rnd.uniform(-6, 6)), ((x0 + x1) / 2, y + 8), (x1, y + rnd.uniform(-6, 6))]))
    for x_ in (-330, -140, 60, 260):                                              # vertical cracks
        rock.add(_poly(f, [(x_, -120 + rnd.uniform(-20, 20)), (x_ + 14, -70), (x_ + 4, -20)]))
    path = Drawing().add(_poly(f, bezier((-420, -60), (-330, -120), (-200, -150), (-120, -262), 24)))
    tower = Drawing()
    tx0, tx1, ttop = -40, 60, -470
    tower.add(_poly(f, [(tx0, -268), (tx0 + 6, ttop), (tx1 - 6, ttop), (tx1, -264)]))
    cren = [(tx0 + 6, ttop)]
    w = (tx1 - tx0 - 12) / 5
    for i in range(5):
        xa = tx0 + 6 + i * w
        cren += [(xa, ttop - 22), (xa + w * 0.55, ttop - 22), (xa + w * 0.55, ttop), (xa + w, ttop)]
    tower.add(_poly(f, cren))
    tower.add(_poly(f, rect_pts(4, -420, 14, 40)))                                # slit window
    tower.add(_poly(f, [(tx0 + 4, -330), (tx1 - 3, -332)]))                       # a course of stone
    sea = Drawing()
    for row in range(4):
        y = 26 + row * 34
        pts = [(-900 + i * 30, y + 6 * math.sin(i * 0.9 + row * 1.7)) for i in range(61)]
        sea.add(_poly(f, pts))
    sea.add(_poly(f, [(-560, 4), (-480, 0), (-430, 6)]))                          # foam at the foot
    sea.add(_poly(f, [(450, 6), (520, 0), (580, 5)]))
    gulls = Drawing()
    for gx, gy, gs in ((250, -430, 1.0), (330, -470, 0.7), (190, -500, 0.55)):
        gulls.add(_poly(f, bezier((gx - 26 * gs, gy), (gx - 14 * gs, gy - 12 * gs), (gx - 4 * gs, gy - 6 * gs), (gx, gy), 6)
                        + bezier((gx, gy), (gx + 4 * gs, gy - 6 * gs), (gx + 14 * gs, gy - 12 * gs), (gx + 26 * gs, gy), 6)[1:]))
    return {"rock": rock, "path": path, "tower": tower, "sea": sea, "gulls": gulls, "window": f(11, -400)}


def wall_calendar(cx=960, cy=520, s=1.0, month="DECEMBER", days=31, first=2, circle=None, crossed=0):
    """A paper wall calendar on a nail: ring binding, a month heading, a 7-column grid with the day numbers, the
    first `crossed` days struck out with an X and `circle` (a day number) ringed by hand. For time running out,
    an exile counted in days, the last weeks of a year. first = weekday column of day 1 (0 = Sunday).
    Parts: 'page', 'grid', 'crosses' (a list, one Drawing per crossed day), 'ring'. Day numbers are drawn by the
    scene's text, not here; 'cells' = list of (x, y) cell centres, day 1 first, for labels."""
    f = _sc(cx, cy, s)
    pw, ph = 620, 700
    x0, y0 = -pw / 2, -ph / 2
    page = Drawing()
    page.add(_poly(f, [(x0, y0 + 40), (x0 + pw, y0 + 40), (x0 + pw, y0 + ph), (x0 + 40, y0 + ph), (x0, y0 + ph - 40), (x0, y0 + 40)]))
    page.add(_poly(f, [(x0, y0 + ph - 40), (x0 + 40, y0 + ph - 46), (x0 + 40, y0 + ph)]))    # curled corner
    page.add(_poly(f, [(x0 + 40, y0 + 160), (x0 + pw - 40, y0 + 160)]))
    for i in range(12):                                                                     # rings
        rx = x0 + 40 + i * (pw - 80) / 11
        page.add(_poly(f, arc(rx, y0 + 40, 10, 180, 360, 8)))
    page.add(_poly(f, [(0, y0 - 40), (-60, y0 + 30)]))                                      # hanging cord
    page.add(_poly(f, [(0, y0 - 40), (60, y0 + 30)]))
    page.add(_poly(f, arc(0, y0 - 44, 6, 0, 360, 10)))
    grid = Drawing()
    gx0, gx1, gy0 = x0 + 40, x0 + pw - 40, y0 + 210
    rows_n = (first + days + 6) // 7
    cw = (gx1 - gx0) / 7
    rh = (y0 + ph - 50 - gy0) / rows_n
    for r in range(rows_n + 1):
        grid.add(_poly(f, [(gx0, gy0 + r * rh), (gx1, gy0 + r * rh)]))
    for k in range(8):
        grid.add(_poly(f, [(gx0 + k * cw, gy0), (gx0 + k * cw, gy0 + rows_n * rh)]))
    cells, crosses = [], []
    for d in range(days):
        idx = first + d
        ccx, ccy = gx0 + (idx % 7 + 0.5) * cw, gy0 + (idx // 7 + 0.5) * rh
        cells.append(f(ccx, ccy))
        if d < crossed:
            m = 0.28
            crosses.append(Drawing().add(_poly(f, [(ccx - cw * m, ccy - rh * m), (ccx + cw * m, ccy + rh * m)]))
                           .add(_poly(f, [(ccx + cw * m, ccy - rh * m), (ccx - cw * m, ccy + rh * m)])))
    ring = Drawing()
    if circle:
        idx = first + circle - 1
        ccx, ccy = gx0 + (idx % 7 + 0.5) * cw, gy0 + (idx // 7 + 0.5) * rh
        ring.add(_poly(f, [(ccx + cw * 0.48 * math.cos(a), ccy + rh * 0.46 * math.sin(a))
                           for a in [math.radians(-30 + i * 9.5) for i in range(41)]]))
    return {"page": page, "grid": grid, "crosses": crosses, "ring": ring, "cells": cells,
            "heading": f(0, y0 + 110), "month": month}
