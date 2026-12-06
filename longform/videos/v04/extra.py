"""Custom layers for v04 shots that no library type covers (referenced by "py" in shots.json)."""

import math

import art
from lf import ease_in_out, lerp, prog


def send_plane(sh, ctx, sp):
    """Z2: a paper plane crosses the night towards the friend's lit window on 'send'."""
    t_send = ctx.tm("z03:send")

    def plane(c, t):
        k = prog(t, t_send, 1.8)
        if k <= 0 or k >= 1:
            return
        x = lerp(220, 1500, ease_in_out(k))
        y = lerp(620, 360, ease_in_out(k)) - 120 * math.sin(math.pi * k)
        art.paper_plane(x, y, 1.0, -0.3 * math.cos(math.pi * k) - 0.15).draw(c, 1.0, width=4, pen=False)
    sh.add(plane)
    ctx.cue(t_send, "whoosh", 0.6)
    ctx.onsets.append(t_send)


def tear(sh, ctx, sp):
    """Z3: on 'cried', one tear forms under the left eye of the face and runs down the cheek (the next video)."""
    import lf
    t0 = ctx.tm("z04:cried")
    x0, y0 = 960 - 66 * 0.72, 520 - 6 * 0.72

    def drop(c, t):
        k = prog(t, t0, 2.4)
        if k <= 0:
            return
        y = y0 + 150 * ease_in_out(min(1.0, k * 1.3))
        s = 10 * min(1.0, k * 5)
        path = lf.skia.Path()
        path.moveTo(x0, y - 2.2 * s)
        path.cubicTo(x0 + 1.2 * s, y - 0.4 * s, x0 + s, y + s, x0, y + s)
        path.cubicTo(x0 - s, y + s, x0 - 1.2 * s, y - 0.4 * s, x0, y - 2.2 * s)
        c.drawPath(path, lf.stroke_paint(lf.LINE, 0.95, 2.5))
        c.drawPath(path, lf.fill_paint((200, 220, 255), 0.35, blur=4))
    sh.add(drop)
    ctx.onsets.append(t0)
