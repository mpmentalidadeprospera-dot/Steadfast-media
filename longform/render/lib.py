"""Scene library for the long-form videos: timed layers, ready-made shot types and helpers.

A Shot is one scene: a theme, a camera move and a stack of layers, each a small
function (canvas, t) that knows when to enter and leave. Videos describe their
shots with these builders instead of hand-writing every frame, so a new video is
mostly a list of shots, and new shot types added here serve every video after.
Catalogue of what exists and where it was used: longform/LIBRARY.md.
"""

from __future__ import annotations

import math


import lf
from lf import (bell, card, clamp, ease_back, ease_in_out, ease_out, fell, font, glow_text, kinetic, lerp, lock_icon,
                newsreader, pill, prog, typewriter)
from pilot_scenes import Scene, slam

_F = {}


def F(name):
    """Named fonts, built once."""
    if not _F:
        _F.update({
            "huge": font(newsreader(700, 72), 150), "big": font(newsreader(600, 72), 104),
            "slam": font(newsreader(800, 72), 220), "body": font(newsreader(500, 48), 64),
            "mid": font(newsreader(500, 36), 56), "small": font(newsreader(500, 18), 34),
            "label": font(newsreader(650, 18), 30), "chip": font(newsreader(600, 36), 48),
            "bubble": font(newsreader(600, 36), 44), "quote": font(fell(True), 64), "quote_s": font(fell(True), 52),
            "quote_l": font(fell(True), 92), "hand": font(fell(True), 58), "voice": font(fell(False), 54),
            "numeral": font(fell(False), 170), "title": font(fell(False), 150), "name": font(fell(False), 80),
            "wordmark": font(fell(False), 96),
        })
    return _F[name]


def smart(words, strip=False):
    """Straight quotes from the script become typographic ones on screen (or are removed when the
    shot already frames the text as a quotation)."""
    out = []
    for w in words:
        tx = w.text
        if tx.startswith('"'):
            tx = ("" if strip else "\u201c") + tx[1:]
        if tx.endswith('"') or tx.endswith('",') or tx.endswith('".'):
            tail = tx[tx.rindex('"') + 1:]
            tx = tx[:tx.rindex('"')] + ("" if strip else "\u201d") + tail
        out.append(lf.Word(tx, w.start, w.end, w.gold))
    return out


def fade_out(t, out, dur=0.35):
    return 1.0 if out is None else 1.0 - ease_in_out(prog(t, out, dur))


class Shot:
    def __init__(self, T, name, start, end, theme="dark", cam=None):
        self.T, self.name, self.start, self.end, self.theme = T, name, start, end, theme
        self.cam = cam or {"kind": "push", "amount": 0.03}
        self.layers = []

    def add(self, fn):
        self.layers.append(fn)
        return self

    # ------------------------------------------------------------ text
    def text(self, lid, x=960, y=540, size="body", gold=(), style="pop", max_w=1500, out=None, underline=False,
             only=None, align="center", rgb=None):
        words = smart(self.T.w(lid, gold=gold, only=only))
        fnt = F(size)

        def layer(c, t):
            a = fade_out(t, out)
            if a > 0:
                kinetic(c, words, t, x, y, fnt, max_w=max_w, style=style, underline=underline, alpha=a, align=align,
                        rgb=rgb)
        return self.add(layer)

    def label(self, s, t0, x, y, size="small", rgb=None, out=None, align="center", glow=0.0, blur_in=True):
        fnt = F(size)

        def layer(c, t):
            k = ease_out(prog(t, t0, 0.45))
            a = k * fade_out(t, out)
            if a > 0:
                glow_text(c, s, x, y, fnt, lf.DIM if rgb is None else rgb, a, glow=glow, align=align,
                          blur=(1 - k) * 8 if blur_in else 0)
        return self.add(layer)

    def typed(self, lids, x=960, y=520, size="quote", gold=(), max_w=1400, out=None, only=None, strip=False):
        words = smart([w for lid in ([lids] if isinstance(lids, str) else lids) for w in self.T.w(lid, gold=gold, only=only)],
                      strip=strip)
        fnt = F(size)

        def layer(c, t):
            a = fade_out(t, out)
            if a <= 0:
                return
            if a < 1:
                c.saveLayerAlpha(None, int(255 * a))
            typewriter(c, words, t, x, y, fnt, max_w=max_w)
            if a < 1:
                c.restore()
        return self.add(layer)

    def slam(self, s, t0, x=960, y=760, size="slam", flash=True, sparks=True, out=None, seed=3):
        fnt = F(size)

        def layer(c, t):
            a = fade_out(t, out)
            if a <= 0:
                return
            slam(c, s, t, t0, x, y, fnt, a=a)
            if flash:
                lf.flash(c, t, t0, x, y - fnt.getSize() * 0.3, 0.8)
            if sparks:
                lf.sparks(c, t, t0, x, y - fnt.getSize() * 0.3, n=26, seed=seed, spread=420)
        return self.add(layer)

    def chip(self, s, t0, x, y, gold=False, strike_at=None, out=None, size="chip", wob=0.0):
        fnt = F(size)

        def layer(c, t):
            k = prog(t, t0 - 0.03, 0.4)
            if k <= 0:
                return
            a = clamp(k * 3) * fade_out(t, out)
            strike = ease_out(prog(t, strike_at, 0.3)) if strike_at is not None else 0.0
            c.save()
            c.translate(x, y)
            c.rotate(wob * math.sin(t * 1.7 + x))
            c.translate(-x, -y)
            pill(c, x, y, s, fnt, a=a, scale=ease_back(k, 2.2) if k < 1 else 1.0, gold=gold, strike=strike)
            c.restore()
        return self.add(layer)

    def bubble(self, s, t0, x, y, tail="left", gold=False, out=None, strike_at=None):
        fnt = F("bubble")

        def layer(c, t):
            k = prog(t, t0 - 0.03, 0.4)
            if k <= 0:
                return
            a = clamp(k * 3) * fade_out(t, out)
            lf.bubble(c, x, y, s, fnt, a=a, scale=ease_back(k, 2.0) if k < 1 else 1.0, tail=tail, gold=gold)
            if strike_at is not None and t >= strike_at:
                w = fnt.measureText(s) / 2 + 10
                u = ease_out(prog(t, strike_at, 0.3))
                c.drawLine(x - w, y - 12, x - w + 2 * w * u, y - 12, lf.stroke_paint(lf.GOLD_HI, a, 6))
        return self.add(layer)

    # ------------------------------------------------------------ drawings
    def art(self, d, t0, dur=1.2, width=4.5, out=None, rgb=None, glow=1.0, pen=True, xform=None, ease=ease_in_out):
        def layer(c, t):
            p = ease(prog(t, t0, dur))
            if p <= 0:
                return
            a = fade_out(t, out, 0.4)
            if a <= 0:
                return
            if xform:
                c.save()
                xform(c, t)
            d.draw(c, p, width=width, a=a, rgb=rgb, glow=glow, pen=pen)
            if xform:
                c.restore()
        return self.add(layer)

    def fx(self, kind, t0, x, y, **kw):
        def layer(c, t):
            if kind == "flash":
                lf.flash(c, t, t0, x, y, kw.get("strength", 0.8))
            elif kind == "sparks":
                lf.sparks(c, t, t0, x, y, n=kw.get("n", 24), seed=kw.get("seed", 2), spread=kw.get("spread", 360))
        return self.add(layer)

    def glow_spot(self, x, y, r, t0, rgb=None, strength=0.5, pulse=0.15, out=None):
        def layer(c, t):
            k = ease_out(prog(t, t0, 0.8)) * fade_out(t, out)
            if k <= 0:
                return
            s = strength * k * (1 - pulse + pulse * math.sin(t * 5.3) * math.sin(t * 2.1 + 1))
            light = lf.TH.ink_pen  # parchment: a warm wash of light, never a dark blot
            col = ((255, 206, 110) if light else lf.GOLD_HI) if rgb is None else rgb
            g = lf.skia.GradientShader.MakeRadial(lf.skia.Point(x, y), r, [lf.col(col, s * (0.7 if light else 1)), lf.col(col, 0)],
                                                  [0, 1])
            c.drawCircle(x, y, r, lf.skia.Paint(Shader=g, BlendMode=lf.skia.BlendMode.kMultiply if False else
                                                (lf.skia.BlendMode.kScreen if light else lf.skia.BlendMode.kSrcOver)))
        return self.add(layer)

    def scene(self):
        layers = list(self.layers)

        def draw(c, t):
            for fn in layers:
                fn(c, t)
        return Scene(self.name, self.start, self.end, draw, self.theme, self.cam)


# ------------------------------------------------------------ ready-made shot types

def rays(c, t, a, x=960, y=-120):
    for i in range(5):
        ang = -0.5 + i * 0.25 + 0.04 * math.sin(t * 0.4 + i)
        path = lf.skia.Path()
        path.moveTo(x, y)
        path.lineTo(x + math.sin(ang - 0.05) * 1700, y + math.cos(ang - 0.05) * 1700)
        path.lineTo(x + math.sin(ang + 0.05) * 1700, y + math.cos(ang + 0.05) * 1700)
        path.close()
        c.drawPath(path, lf.fill_paint(lf.GOLD_HI, 0.035 * a, blur=40))


CITATION = "Marcus Aurelius, Meditations V.1  ·  translated by George Long (1862)"


def quote_shot(T, name, start, end, lids, gold=(), size="quote", y=500, max_w=1340, intro=None, cam=None, cite_y=None,
               cite=CITATION, theme="dark"):
    """Dark, rays from above, a big quotation mark, the citation, and the quote typed at the speed it is read."""
    s = Shot(T, name, start, end, theme, cam or {"kind": "push", "amount": 0.03})
    lid_list = [lids] if isinstance(lids, str) else list(lids)

    def bg(c, t):
        a = prog(t, start + 0.1, 0.6)
        rays(c, t, a)
        glow_text(c, "“", 250, y - 70, font(fell(False), 320), lf.GOLD, a * 0.5, glow=0.5)
    s.add(bg)
    if intro:
        s.text(intro, 960, 170, "mid", style="blur", out=T.line(lid_list[0])["start"] + 0.3)
    s.typed(lid_list, 960, y, size, gold=gold, max_w=max_w, strip=True)
    # Who is speaking shows up with the first word and stays to the end of the shot (time to read it).
    first = T.w(lid_list[0])[0].start
    s.label(cite, first - 0.1, 960, cite_y or min(1000, y + 300), "small")
    return s


def rule_card(T, name, start, end, numeral, t_flip, title_lid, gold=(), lock=None, cam=None):
    """A card dealt face down, turned over on the beat, with the rule's title under it."""
    s = Shot(T, name, start, end, "dark", cam or {"kind": "push", "amount": 0.04})
    CW, CH, X, Y = 380, 470, 960, 440

    def layer(c, t):
        deal = prog(t, start + 0.1, 0.55)
        if deal <= 0:
            return
        fl = prog(t, t_flip, 0.5)
        sx = max(0.02, abs(math.cos(math.pi * ease_in_out(fl))))
        c.save()
        c.translate(X, Y + (1 - ease_out(deal)) * 420)
        c.rotate((1 - ease_back(deal, 1.4)) * 7)
        c.scale(sx, 1)
        if fl < 0.5:
            card(c, -CW / 2, -CH / 2, CW, CH, a=clamp(deal * 2.5))
            dm = lf.skia.Path()
            dm.moveTo(0, -70); dm.lineTo(52, 0); dm.lineTo(0, 70); dm.lineTo(-52, 0); dm.close()
            c.drawPath(dm, lf.stroke_paint(lf.GOLD_HI, 0.8, 3))
        else:
            glow_k = bell(clamp((t - t_flip - 0.25) / 1.2))
            card(c, -CW / 2, -CH / 2, CW, CH, a=1, border=lf.GOLD_HI, glow=0.4 + 0.6 * glow_k)
            glow_text(c, numeral, 0, -40, F("numeral"), lf.GOLD_HI, 1, glow=0.8, align="center")
            glow_text(c, "R U L E", 0, 50, F("label"), lf.DIM, 1, align="center")
            if lock is not None:
                lk = prog(t, lock, 0.6)
                lock_icon(c, 0, -CH / 2 - 4, s=1.15, a=1, open_=ease_out(lk))
        c.restore()
    s.add(layer)
    s.fx("sparks", t_flip + 0.2, X, Y, n=30, seed=7, spread=420)
    s.fx("flash", t_flip + 0.2, X, Y, strength=0.6)
    s.text(title_lid, 960, 840, "big", gold=gold, style="rise", max_w=1600)
    return s


def liquid(c, x0, x1, y_bottom, y_top, level, t, rgb=None, a=0.5, overflow=0.0):
    """Liquid filling a jar from y_bottom; level in [0, 1] of the jar height, with a moving surface."""
    rgb = lf.GOLD_HI if rgb is None else rgb
    h = (y_bottom - y_top) * clamp(level)
    if h <= 1:
        return
    surf = y_bottom - h
    path = lf.skia.Path()
    path.moveTo(x0, y_bottom)
    for i in range(21):
        x = lerp(x0, x1, i / 20)
        path.lineTo(x, surf + 4 * math.sin(i * 0.8 + t * 4))
    path.lineTo(x1, y_bottom)
    path.close()
    c.drawPath(path, lf.fill_paint(rgb, a))
    if overflow > 0:
        for side, xx in ((-1, x0 - 8), (1, x1 + 8)):
            ln = (y_bottom - y_top) * overflow
            c.drawRect(lf.skia.Rect(xx - 5, y_top, xx + 5, y_top + ln), lf.fill_paint(rgb, a * 0.9))


def chapter_card(T, name, start, end, lid, label, theme="iron", cam=None):
    """Chapter opener (long-form #2): a tracked label, the title struck in 'forge' text and an iron chain
    forged link by link under it; the last link glows."""
    import art
    s = Shot(T, name, start, end, theme, cam or {"kind": "pull", "amount": 0.04})
    s.label(label, start + 0.15, 960, 400, "label", rgb=lf.GOLD, glow=0.4)
    s.text(lid, 960, 590, "title", style="forge", max_w=1700)
    links = art.chain_links(600, 760, 1320, 760, link=60, w=26)

    def chain(c, t):
        k = prog(t, start + 0.3, 1.3)
        n = len(links)
        for i, d in enumerate(links):
            p = clamp(k * n - i)
            if p <= 0:
                break
            hot = i == n - 1
            d.draw(c, p, width=4, a=1.0, glow=1.0 if hot else 0.6, pen=False,
                   rgb=(255, 232, 180) if hot and p >= 1 else None)
    s.add(chain)
    return s
