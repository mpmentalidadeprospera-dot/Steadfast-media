"""Custom layers for v03 shots that no library type covers (referenced by "py" in shots.json)."""

import math

import art
from lf import ease_in_out, lerp, prog


def send_plane(sh, ctx, sp):
    """Z4: a paper plane crosses the frame on 'send'."""
    t_send = ctx.tm("z06:send")

    def plane(c, t):
        k = prog(t, t_send, 1.6)
        if k <= 0 or k >= 1:
            return
        x = lerp(260, 1700, ease_in_out(k))
        y = 330 - 140 * math.sin(math.pi * k)
        art.paper_plane(x, y, 1.0, -0.35 * math.cos(math.pi * k)).draw(c, 1.0, width=4, pen=False)
    sh.add(plane)
    ctx.cue(t_send, "whoosh", 0.6)
    ctx.onsets.append(t_send)
