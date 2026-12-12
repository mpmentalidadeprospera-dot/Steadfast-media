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
from lf import (bell, card, clamp, ease_back, ease_in, ease_in_out, ease_out, fell, font, glow_text, kinetic, lerp, lock_icon,
                newsreader, pill, prog, typewriter)
import pilot_scenes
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

    # ------------------------------------------------------------ format v2 (06/12/2026)
    def image(self, src, t0, t1, kb_from=(960, 540, 1.0), kb_to=(960, 540, 1.08), tone=None, alpha=1.0, fade=0.8,
              out=None, mask=None, w=None, flip=False, invert=False):
        """A real (CC0 / public-domain) picture as a layer: brand duotone (theme shadow -> tone light), slow Ken Burns
        from kb_from (x, y, scale) to kb_to across [t0, t1], soft fade in/out, optional radial mask (x, y, r)."""
        def layer(c, t):
            a = ease_out(prog(t, t0, fade)) * fade_out(t, out, 0.8) * alpha
            if a <= 0.004:
                return
            img = _duotone(src, tone, invert)        # built on first draw, in the scene's theme colours
            iw, ih = img.width(), img.height()
            base = w / iw if w else max(lf.W / iw, lf.H / ih)
            k = ease_in_out(prog(t, t0, max(0.1, t1 - t0)))
            x, y, sc = (lerp(kb_from[i], kb_to[i], k) for i in range(3))
            p = lf.skia.Paint()
            p.setAlphaf(clamp(a))
            if mask:
                c.saveLayer(lf.skia.Rect(0, 0, lf.W, lf.H), None)
            c.save()
            c.translate(x, y)
            c.scale(base * sc * (-1 if flip else 1), base * sc)
            c.drawImage(img, -iw / 2, -ih / 2, lf.skia.SamplingOptions(lf.skia.FilterMode.kLinear), p)
            c.restore()
            if mask:
                c.drawImage(_mask_image(tuple(mask)), 0, 0, lf.skia.SamplingOptions(),
                            lf.skia.Paint(BlendMode=lf.skia.BlendMode.kDstIn))
                c.restore()
        return self.add(layer)

    def figure(self, kind, t0, t1, frm, to, s=0.6, facing=1, steps=1.6, draw=0.0, out=None, gesture=None, nod=None,
               stride=1.0, rgb=None, width=3.5, glow=1.0):
        """A moving line figure (art.walker or art.philosopher_v2) that walks from frm to to between t0 and t1
        (format v2). Shapes are filled with the background, then outlined, so near limbs hide far ones."""
        import art as art_mod

        def layer(c, t):
            if t < t0 - 0.05:
                return
            a = fade_out(t, out, 0.5) * clamp((t - t0) / 0.25 + (1 if draw else 0))
            if a <= 0:
                return
            k = clamp((t - t0) / max(0.1, t1 - t0))
            x, y = lerp(frm[0], to[0], k), lerp(frm[1], to[1], k)
            moving = 0 < k < 1 and (frm != to)
            if kind == "walker":
                fig = art_mod.walker(x, y, s, phase=(t - t0) * steps / 2 if moving else 0.0, facing=facing,
                                     stride=stride if moving else 0.0)
            else:
                g = ease_in_out(prog(t, gesture[0], gesture[1])) * (1 - ease_in_out(prog(t, gesture[2], 0.8))) if gesture else 0.0
                n = bell(prog(t, nod[0], nod[1])) if nod else 0.0
                fig = art_mod.philosopher_v2(x, y, s, facing=facing, gesture=g, nod=n)
            col = lf.LINE if rgb is None else rgb
            pd = ease_out(clamp((t - t0) / draw)) if draw else 1.0
            sk = lf.skia
            union = None
            for pts in fig["shapes"]:
                path = sk.Path()
                path.moveTo(*pts[0])
                for q in pts[1:]:
                    path.lineTo(*q)
                path.close()
                union = path if union is None else (sk.Op(union, path, sk.PathOp.kUnion_PathOp) or union)
            aa = a * pd
            c.drawPath(union, sk.Paint(Color=lf.col(lf.BG, aa), AntiAlias=True))
            g = glow * lf.TH.glow_k
            if g:
                c.drawPath(union, lf.stroke_paint(col, aa * 0.55 * g, width * 3.2, blur=width * 2.2))
            c.drawPath(union, lf.stroke_paint(col, aa, width))
            if fig.get("lines"):
                d = lf.Drawing()
                for pts in fig["lines"]:
                    d.add(pts)
                d.draw(c, 1.0, rgb=col, width=width * 0.8, a=aa, glow=glow * 0.5, pen=False)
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


# ------------------------------------------------------------ new shot types (library growth, 05/12/2026)

def _noop_cue(*a, **k):
    pass


def mask_reveal(T, name, start, end, t_reveal, x=960, y=520, s=1.0, theme="stage", mood_after=0.0, cam=None,
                t_draw=None, cue=_noop_cue):
    """A smiling theatre mask worn over a man's face; on the beat it drops and turns away, and the real face
    behind it is there, quiet. ('An affected smile and acting a part', Meditations XI.18.) The mask is a solid
    object (filled), so the face under it only shows once it falls."""
    import art
    sh = Shot(T, name, start, end, theme, cam or {"kind": "push", "amount": 0.04})
    t0 = start + 0.15 if t_draw is None else t_draw
    fc = art.face_profile_front(x, y, s * 0.94, mood=mood_after)
    mk = art.theatre_mask(x, y - 12 * s, s * 0.98, mood=1.0)
    sh.art(fc["head"], t0, 1.1, width=4.5)

    def under(c, t):
        if t < t0 + 1.2:
            return
        for k in ("brows", "eyes", "nose", "mouth"):
            fc[k].draw(c, 1.0, width=4, pen=False)
    sh.add(under)

    def mask(c, t):
        k = prog(t, t0 + 0.9, 1.0)
        if k <= 0:
            return
        fall = ease_in(prog(t, t_reveal, 0.85)) if t >= t_reveal else 0.0
        a = 1 - clamp((fall - 0.22) / 0.38)   # gone before it can cross the text under the face
        if a <= 0:
            return
        c.save()
        c.translate(x + 60 * s * fall, y + 520 * s * fall)
        c.rotate(24 * fall)
        c.translate(-x, -y)
        path = lf.skia.Path()
        pts = mk["outline"]
        path.moveTo(*pts[0])
        for q in pts[1:]:
            path.lineTo(*q)
        path.close()
        c.drawPath(path, lf.fill_paint(lf.CARD, a * clamp(k * 3)))
        for nm, d0 in (("ribbons", 0.0), ("face", 0.0), ("brows", 0.45), ("eyes", 0.5), ("mouth", 0.6)):
            mk[nm].draw(c, ease_in_out(clamp((k - d0) / max(0.01, 1 - d0))), width=4.5, a=a, pen=nm == "face")
        c.restore()
    sh.add(mask)
    cue(t0 + 0.9, "scribble", 0.4)
    cue(t_reveal, "whoosh", 0.7)
    cue(t_reveal + 0.55, "thud", 0.6)
    return sh


def strings_shot(T, name, start, end, cuts, x=960, base_y=960, s=1.0, theme="stage", cam=None, labels=None,
                 cue=_noop_cue):
    """A man hanging from marionette strings under a control bar that sways him; each string snaps on its beat
    (cuts = times, in the order head, hand_l, hand_r, knee_l, knee_r for 5; hands + knees for 4; head + hands
    for 3; hands for 2). After the last cut the sway dies and he stands on his own, a little taller."""
    import art
    sh = Shot(T, name, start, end, theme, cam or {"kind": "push", "amount": 0.035})
    order = {1: ["head"], 2: ["hand_l", "hand_r"], 3: ["head", "hand_l", "hand_r"],
             4: ["hand_l", "hand_r", "knee_l", "knee_r"], 5: ["head", "hand_l", "hand_r", "knee_l", "knee_r"]}[len(cuts)]
    man = art.man_standing(x, base_y, 0.92 * s)
    bar = art.marionette_control(x, 150, 520 * s)
    t0 = start + 0.15
    last = max(cuts)
    labels = labels or []
    lf_font = F("chip")

    def sway(t):
        amp = 2.6 * (1 - ease_in_out(prog(t, last, 1.2)))
        return amp * math.sin(t * 1.5), 34 * s * (1 - ease_in_out(prog(t, last, 1.2))) * math.sin(t * 1.5 + 0.4)

    def rot(pt, ang, cx, cy):
        r = math.radians(ang)
        dx, dy = pt[0] - cx, pt[1] - cy
        return cx + dx * math.cos(r) - dy * math.sin(r), cy + dx * math.sin(r) + dy * math.cos(r)

    def layer(c, t):
        k = prog(t, t0, 1.4)
        if k <= 0:
            return
        ang, bx = sway(t)
        stand = ease_out(prog(t, last + 0.3, 0.9))
        # control bar
        c.save()
        c.translate(bx, 0)
        bar["bar"].draw(c, ease_in_out(prog(t, t0 + 0.6, 0.8)), width=4, a=1 - 0.6 * stand, pen=False)
        c.restore()
        # strings
        for i, part in enumerate(order):
            tie = bar["ties"][part]
            tie = (tie[0] + bx, tie[1])
            end_pt = rot(man[part] if part != "head" else man["head_top"], ang, x, base_y)
            sk = prog(t, t0 + 0.9 + i * 0.12, 0.5)
            if sk <= 0:
                continue
            tc = cuts[i]
            if t < tc:
                p1 = (lerp(tie[0], end_pt[0], sk), lerp(tie[1], end_pt[1], sk))
                c.drawLine(tie[0], tie[1], p1[0], p1[1], lf.stroke_paint(lf.GOLD, 0.75, 2.2))
                if i < len(labels) and labels[i] and sk >= 1:
                    fr = 0.3 if part in ("head", "hand_l", "hand_r") else 0.5
                    mx, my = lerp(tie[0], end_pt[0], fr), lerp(tie[1], end_pt[1], fr)
                    if part.startswith("knee"):          # knee strings run close together: push their tags outward
                        mx += (-1 if part.endswith("_l") else 1) * 170 * s
                    elif part == "head":
                        my -= 40
                    la = ease_out(prog(t, t0 + 1.4 + i * 0.35, 0.4))
                    lf.pill(c, mx, my, labels[i], lf_font, a=la, scale=0.8)
            else:
                # snapped: the upper piece springs back up and curls, the lower piece falls slack and fades
                r = ease_out(prog(t, tc, 0.5))
                cut_y = lerp(tie[1], end_pt[1], 0.5)
                cut_x = lerp(tie[0], end_pt[0], 0.5)
                up_end = (lerp(cut_x, tie[0], r * 0.85), lerp(cut_y, tie[1], r * 0.85) + 18 * math.sin(r * 6))
                c.drawLine(tie[0], tie[1], up_end[0], up_end[1], lf.stroke_paint(lf.GOLD, 0.75 * (1 - 0.7 * r), 2.2))
                fa = 1 - r
                if fa > 0.02:
                    c.drawLine(end_pt[0], end_pt[1], lerp(cut_x, end_pt[0], r) + 30 * r, lerp(cut_y, end_pt[1], r) + 40 * r,
                               lf.stroke_paint(lf.GOLD, 0.75 * fa, 2.2))
                lf.sparks(c, t, tc, cut_x, cut_y, n=14, seed=11 + i, spread=200, life=0.6)
        # the man
        c.save()
        c.translate(x, base_y)
        c.rotate(ang)
        c.scale(1, 1 + 0.025 * stand)
        c.translate(-x, -base_y)
        g = 1.0 + 0.8 * stand
        man["body"].draw(c, k, width=4.5, glow=g)
        man["head"].draw(c, ease_in_out(prog(t, t0 + 0.5, 0.6)), width=4.5, glow=g, pen=False)
        c.restore()
    sh.add(layer)
    cue(t0, "scribble", 0.4)
    for tc in cuts:
        cue(tc, "snap", 0.9)
    cue(last + 0.35, "swell", 0.5)
    return sh


def tally_shot(T, name, start, end, n, times, x=960, y=430, h=120, label=None, theme="dark", cam=None, number=True,
               cue=_noop_cue):
    """Tally marks struck on the beat (groups of five), with the running count above: a count you can see.
    times: one time per mark (or fewer: the rest are spread to the last given time)."""
    import art
    sh = Shot(T, name, start, end, theme, cam or {"kind": "push", "amount": 0.03})
    gap, group_gap = 30, 70
    groups = n // 5 + (1 if n % 5 else 0)
    width = groups * (3 * gap + group_gap) - group_gap
    marks = art.tally(x - width / 2, y, n, h=h, gap=gap, group_gap=group_gap)
    if len(times) < n:
        a, b = times[0], times[-1]
        times = [lerp(a, b, i / max(1, n - 1)) for i in range(n)]

    def layer(c, t):
        shown = 0
        for i, d in enumerate(marks):
            p = ease_out(prog(t, times[i], 0.18))
            if p <= 0:
                break
            shown = i + 1
            d.draw(c, p, width=6, glow=1.0, pen=False)
        if number and shown:
            pop_k = prog(t, times[shown - 1], 0.25)
            sc = 1 + 0.18 * (1 - ease_out(pop_k))
            c.save()
            c.translate(x, y - 70)
            c.scale(sc, sc)
            glow_text(c, str(shown), 0, 0, F("numeral"), lf.GOLD_HI, 1, glow=0.8, align="center")
            c.restore()
    sh.add(layer)
    if label:
        sh.label(label, start + 0.3, x, y + h + 80, "label", rgb=lf.GOLD, glow=0.3)
    for tt in times[:n]:
        cue(tt, "pop", 0.35)
    return sh


def subscribe_shot(T, name, start, end, line, loop=None, theme="dark", cam=None, gold=(), word="subscribe",
                   cue=_noop_cue):
    """The subscribe ask right after the promise (~7 s). The open loop stays on screen, locked (loop = short
    text, e.g. 'SIGN IV · THE ONE THAT COSTS YOU RESPECT'); a subscribe button drawn in the brand line presses on
    the word; the line itself runs under it."""
    import art
    sh = Shot(T, name, start, end, theme, cam or {"kind": "push", "amount": 0.025})
    if loop:
        sh.label(loop, start + 0.2, 960, 250, "label", rgb=lf.GOLD, glow=0.4)

        def lk(c, t):
            k = ease_out(prog(t, start + 0.4, 0.5))
            if k > 0:
                lock_icon(c, 960, 160, s=1.0, a=k, open_=0.0)
        sh.add(lk)
    t_sub = None
    for w in T.w(line):
        if w.text.lower().strip(".,!?") == word:
            t_sub = w.start
            break
    t_sub = t_sub if t_sub is not None else T.line(line)["start"] + 0.5
    bell_d = art.bell_icon(600, 540, 1.25)
    sh.art(bell_d, start + 0.3, 0.7, width=5)

    def button(c, t):
        k = prog(t, start + 0.5, 0.45)
        if k <= 0:
            return
        press = prog(t, t_sub, 0.35)
        dip = 1 - 0.1 * math.sin(math.pi * press) if 0 < press < 1 else 1.0
        on = press >= 0.5
        pill(c, 1080, 540, "Subscribed" if on else "Subscribe", F("big"), a=clamp(k * 3),
             scale=(ease_back(k, 2.0) if k < 1 else 1.0) * dip, gold=on)
    sh.add(button)
    sh.fx("flash", t_sub + 0.1, 1080, 520, strength=0.5)
    sh.fx("sparks", t_sub + 0.1, 1080, 520, n=20, seed=5, spread=300)
    sh.text(line, 960, 850, "mid", gold=gold, style="blur", max_w=1500)
    cue(t_sub, "pop", 0.9)
    cue(t_sub + 0.1, "shimmer", 0.4)
    return sh


def endcard_shot(T, name, start, end, line, gold=(), theme="dark", cam=None, cue=_noop_cue):
    """The last line big, then the wordmark on the left and the right half left empty for YouTube's end screen."""
    import art
    sh = Shot(T, name, start, end, theme, cam or {"kind": "push", "amount": 0.02})
    t_line = T.line(line)["start"]
    t_end = T.line(line)["end"] + 1.2
    sh.art(art.sparkle(960, 330, 60), t_line - 0.1, 0.6, width=4, out=t_end)
    sh.text(line, 960, 560, "title", gold=gold, style="blur", max_w=1700, out=t_end)
    sh.art(art.sparkle(480, 400, 46), t_end + 0.4, 0.6, width=4)
    sh.label("THE STEADFAST", t_end + 0.5, 480, 520, "wordmark", rgb=lf.GOLD_HI, glow=0.5)
    sh.label("Ancient wisdom. Unshaken mind.", t_end + 1.1, 480, 600, "small")
    cue(t_line, "boom", 0.6)
    cue(t_end + 0.5, "shimmer", 0.6)
    return sh


_DUO = {}
ASSETS = None


_MASKS: dict = {}


def _mask_image(mask):
    """The radial fade of an image layer, drawn once per (x, y, r) and reused every frame (a full-frame gradient
    costs ~30 ms on the CPU rasterizer, the cached image ~1 ms)."""
    if mask not in _MASKS:
        mx, my, mr = mask
        s = lf.skia.Surface(lf.W, lf.H)
        s.getCanvas().clear(lf.skia.Color(0, 0, 0, 0))
        sh = lf.skia.GradientShader.MakeRadial(lf.skia.Point(mx, my), mr,
                                               [lf.col((0, 0, 0), 1), lf.col((0, 0, 0), 1), lf.col((0, 0, 0), 0)],
                                               [0.0, 0.55, 1.0])
        s.getCanvas().drawRect(lf.skia.Rect(0, 0, lf.W, lf.H), lf.skia.Paint(Shader=sh))
        _MASKS[mask] = s.makeImageSnapshot()
    return _MASKS[mask]


def _carve_layer(s, t0, x, y, fnt, per, out, gold=False, seed=9):
    """A word cut into stone (marble world, long-form #5): letters appear one by one under a chisel point, each with
    a dark incised shadow and a light edge, a small spark and a puff of stone chips falling with gravity."""
    import numpy as np
    sk = lf.skia
    rng = np.random.default_rng(seed)
    letters = list(s)
    widths = [fnt.measureText(ch) for ch in letters]
    total = sum(widths)
    xs, acc = [], x - total / 2
    for wdt in widths:
        xs.append(acc)
        acc += wdt
    chips = rng.normal(0, 1, (len(letters), 7, 3))
    size = fnt.getSize()
    idx = []
    k = 0
    for ch in letters:
        idx.append(k)
        if not ch.isspace():
            k += 1

    def layer(c, t):
        a = fade_out(t, out, 0.5)
        if a <= 0 or t < t0 - 0.02:
            return
        for i, ch in enumerate(letters):
            if ch.isspace():
                continue
            ti = t0 + idx[i] * per
            k1 = prog(t, ti, 0.12)
            if k1 <= 0:
                continue
            col_l = lf.GOLD_HI if gold else lf.TEXT
            sc = lerp(1.18, 1.0, ease_out(k1))
            px = xs[i] + widths[i] / 2
            c.save()
            c.translate(px, y - size * 0.32)
            c.scale(sc, sc)
            c.translate(-px, -(y - size * 0.32))
            glow_text(c, ch, xs[i] + 3, y + 3, fnt, (6, 6, 8), 0.65 * a * k1, glow=0, align="left")
            glow_text(c, ch, xs[i] - 1.5, y - 1.5, fnt, (255, 255, 255), 0.25 * a * k1, glow=0, align="left")
            glow_text(c, ch, xs[i], y, fnt, col_l, a * min(1, k1 * 1.6), glow=0.5 if gold else 0.0, align="left")
            c.restore()
            sp = bell(clamp((t - ti) / 0.22))
            if sp > 0.02:
                c.drawCircle(px, y - size * 0.15, size * 0.12 * sp, lf.fill_paint((255, 236, 190), 0.8 * sp * a, blur=6))
            dt = t - ti
            if 0 < dt < 0.9:
                for vx, vy, rr in chips[i]:
                    cx_ = px + vx * 26 * dt * 3
                    cy_ = y - size * 0.2 + (-80 + vy * 40) * dt + 900 * dt * dt
                    c.drawCircle(cx_, cy_, 1.4 + abs(rr) * 1.2, lf.fill_paint((214, 218, 226), 0.7 * (1 - dt / 0.9) * a))
    return layer


def _crack_paths(x, y, r, n, seed):
    """Branching jagged fissures out of (x, y): each main crack wanders outward and sheds one or two branches."""
    import math as _m
    import numpy as np
    rng = np.random.default_rng(seed)
    paths = []

    def walk(px, py, ang, length, depth):
        pts = [(px, py)]
        steps = max(4, int(length / 18))
        for k in range(steps):
            ang += rng.normal(0, 0.28)
            px, py = px + _m.cos(ang) * length / steps, py + _m.sin(ang) * length / steps
            pts.append((px, py))
            if depth < 2 and k > 1 and rng.random() < 0.12:
                walk(px, py, ang + rng.choice([-1, 1]) * rng.uniform(0.5, 1.1), length * rng.uniform(0.3, 0.5), depth + 1)
        paths.append((pts, depth))

    for i in range(n):
        walk(x, y, 2 * _m.pi * i / n + rng.uniform(-0.4, 0.4), r * rng.uniform(0.55, 1.0), 0)
    return paths


def _crack_layer(t0, dur, x, y, r, n, seed, out, gold=True, width=2.4):
    """Fissures spreading over a picture from one point (marble world, long-form #5). With gold, warm light leaks
    through them, like a statue with something alive inside."""
    sk = lf.skia
    paths = _crack_paths(x, y, r, n, seed)

    def layer(c, t):
        k = ease_out(prog(t, t0, dur))
        a = fade_out(t, out, 0.6)
        if k <= 0 or a <= 0:
            return
        pulse = 0.85 + 0.15 * math.sin(t * 2.2)
        for pts, depth in paths:
            m = len(pts) - 1
            upto = k * m * (1.0 if depth == 0 else 0.9)
            if upto <= 0:
                continue
            path = sk.Path()
            path.moveTo(*pts[0])
            for i in range(1, int(upto) + 1):
                path.lineTo(*pts[min(i, m)])
            w = width * (1.0 if depth == 0 else 0.6)
            c.drawPath(path, lf.stroke_paint((8, 8, 10), 0.8 * a, w * 2.2, blur=1.0))
            if gold:
                bloom = lf.stroke_paint((255, 180, 80), 0.5 * a * pulse, w * 6.0, blur=14.0)
                bloom.setBlendMode(sk.BlendMode.kPlus)
                c.drawPath(path, bloom)
                c.drawPath(path, lf.stroke_paint((255, 196, 100), 0.55 * a * pulse, w * 3.0, blur=7.0))
                c.drawPath(path, lf.stroke_paint((255, 236, 190), 0.9 * a, w * 0.6))
            else:
                c.drawPath(path, lf.stroke_paint((240, 242, 248), 0.35 * a, w * 0.5))
    return layer


def _tear_layer(t0, dur, x, y, length, out, bend=10, size=1.0):
    """A single gold tear: a bead of light forms at (x, y), then runs down a slightly curved path, leaving a thin
    glowing trail (thumbnail motif of long-form #5)."""
    sk = lf.skia

    def layer(c, t):
        a = fade_out(t, out, 0.6)
        if t < t0 or a <= 0:
            return
        form = ease_out(prog(t, t0, 0.5))
        run = ease_in_out(prog(t, t0 + 0.5, dur))
        yy = y + run * length
        xx = x + math.sin(run * 2.2) * bend
        if run > 0:
            trail = sk.Path()
            trail.moveTo(x, y)
            for i in range(1, 21):
                q = run * i / 20
                trail.lineTo(x + math.sin(q * 2.2) * bend, y + q * length)
            c.drawPath(trail, lf.stroke_paint((255, 200, 110), 0.45 * a, 6, blur=6))
            c.drawPath(trail, lf.stroke_paint((255, 232, 180), 0.8 * a, 1.8))
        r = 11 * size * form * (1 + 0.25 * run)
        c.drawCircle(xx, yy + r * 0.4, r * 2.6, lf.fill_paint((255, 190, 90), 0.4 * a * form, blur=10))
        drop = sk.Path()
        drop.moveTo(xx, yy - r * 1.9)
        drop.quadTo(xx + r * 1.15, yy + r * 0.1, xx, yy + r)
        drop.quadTo(xx - r * 1.15, yy + r * 0.1, xx, yy - r * 1.9)
        c.drawPath(drop, lf.fill_paint((255, 222, 150), 0.95 * a * form))
        c.drawCircle(xx - r * 0.3, yy - r * 0.2, r * 0.28, lf.fill_paint((255, 255, 240), 0.9 * a * form))
    return layer


def _duotone(src, tone=None, invert=False):
    """Load longform/assets/<src>/image.jpg (or $STEADFAST_ASSETS) and map its brightness onto the brand duotone:
    the theme's shadow colour -> `tone` (default: the theme's line colour), with an S-curve for contrast."""
    import os
    from pathlib import Path
    import numpy as np
    key = (src, tuple(tone) if tone else None, lf.TH.name, invert)
    if key in _DUO:
        return _DUO[key]
    root = Path(os.environ.get("STEADFAST_ASSETS", Path(__file__).resolve().parents[1] / "assets"))
    from PIL import Image
    im = Image.open(root / src / "image.jpg").convert("L")
    im.thumbnail((2600, 2600))
    v = np.asarray(im).astype(np.float32) / 255
    lo, hi = np.percentile(v, 1.5), np.percentile(v, 99.2)
    v = np.clip((v - lo) / max(1e-3, hi - lo), 0, 1)
    v = 1 / (1 + np.exp(-(v - 0.5) * 5.5))
    v = (v - v.min()) / max(1e-6, v.max() - v.min())
    if invert:      # a drawing or engraving on white paper: its ink lines become light lines on the dark theme
        v = (1 - v) ** 1.15
    dark = np.array(lf.BG, dtype=np.float32) * 0.55
    light = np.array(tone or lf.LINE, dtype=np.float32)
    rgb = dark[None, None] * (1 - v[..., None]) + light[None, None] * v[..., None]
    rgba = np.dstack([rgb, np.full(v.shape, 255, np.float32)]).astype(np.uint8)
    img = lf.skia.Image.fromarray(np.ascontiguousarray(rgba), colorType=lf.skia.kRGBA_8888_ColorType)
    _DUO[key] = img
    return img


def signature_shot(T, name, start, end, line, series="L E T T E R S", theme="night", cam=None, cue=_noop_cue):
    """The fixed opening of every long video (format v2): the four-pointed sparkle drawn by the point of light,
    THE STEADFAST, the series name under it, and the fixed sting (sound 'signature') on the first frame."""
    import art
    sh = Shot(T, name, start, end, theme, cam or {"kind": "push", "amount": 0.02})
    sh.art(art.sparkle(960, 400, 70), start + 0.15, 0.9, width=4.5, glow=1.6)
    sh.label("THE STEADFAST", start + 0.9, 960, 560, "wordmark", rgb=lf.GOLD_HI, glow=0.7)
    sh.label(series, start + 1.5, 960, 640, "label", rgb=lf.DIM, glow=0.2)
    sh.fx("flash", start + 0.9, 960, 500, strength=0.45)
    cue(start + 0.05, "signature", 0.9)
    return sh


def _dark_mood(sp):
    """True when the shot's collage paper is a dark mood (night, rust, midnight...): text then goes light."""
    if sp.get("collage") is None:
        return None
    import collage as _cl
    return bool(_cl.MOODS.get(sp["collage"].get("mood", "classic"), {}).get("dark"))


def _hhmm_to_min(v):
    h, m = str(v).split(":")
    return int(h) * 60 + int(m)


def clock_shot(T, name, start, end, t_from, t_to, run, x=960, y=470, size=170, label=None, count=None, count_label=None,
               ampm="AM", theme="paper", cam=None, cue=_noop_cue, light_text=None):
    """Weekly library (12/12/2026): a split-flap bedside clock that runs fast through a sleepless night. The time
    goes from t_from to t_to ("1:12" → "2:40") between run = (t0, t1), every minute flipping its digits; with
    `count`, a tally of the same length runs under it ("REPLAYS 40"). For the 2 a.m. mind, a deadline, the hours
    of a day. The flips and the count land on 'ticks' cues (at most ~24)."""
    import collage as _cl
    import skia
    sh = Shot(T, name, start, end, theme, cam or {"kind": "push", "amount": 0.04})
    m0, m1 = _hhmm_to_min(t_from), _hhmm_to_min(t_to)
    r0, r1 = run
    f = lf.font(lf.newsreader(800, 72), size)
    fs = lf.font(lf.newsreader(700, 48), int(size * 0.34))
    cw, gap = size * 0.78, size * 0.08
    dark_paper = (theme not in ("paper", "light", "lamp", "marble")) if light_text is None else light_text

    def minute(t):
        k = clamp((t - r0) / max(0.01, r1 - r0))
        return m0 + (m1 - m0) * ease_in_out(k) if k < 1 else m1

    def digits(mv):
        mv = int(mv)
        h, m = (mv // 60 - 1) % 12 + 1, mv % 60
        return f"{h:>2}{m:02d}"

    def layer(c, t):
        if t < start:
            return
        a = clamp((t - start) / 0.3)
        mv = minute(t)
        cur = digits(mv)
        nxt = digits(mv + 1)
        ph = mv - int(mv)
        n_cells = 4
        lead = 0 if cur[0] == " " and digits(m0)[0] == " " and digits(m1)[0] == " " else 1
        total = (n_cells - 1 + lead) * cw + (n_cells - 2 + lead) * gap + size * 0.45
        x0 = x - total / 2 - (0 if lead else cw + gap)
        top = y - size * 0.61
        cx_l = x0 + (0 if lead else cw + gap)
        card = skia.Rect(cx_l - size * 0.35, top - size * 0.3, cx_l + total + size * 0.35, top + size * 1.22 + size * 0.3)
        c.drawRRect(skia.RRect.MakeRectXY(card.makeOffset(6, 10), 26, 26), lf.fill_paint((0, 0, 0), 0.35 * a, blur=14))
        c.drawRRect(skia.RRect.MakeRectXY(card, 26, 26), lf.fill_paint((52, 46, 42), 0.97 * a))
        c.drawRRect(skia.RRect.MakeRectXY(card, 26, 26), lf.stroke_paint((120, 108, 96), 0.6 * a, 2))
        for i in range(n_cells):
            cx = x0 + i * (cw + gap) + cw / 2 + (size * 0.45 if i >= 2 else 0)
            g_cur, g_nxt = cur[i], nxt[i]
            if g_cur == " ":
                continue
            if g_nxt != g_cur and ph > 1 - 0.5 and t < r1:
                _cl.flap_tile(c, cx, top, size, f, g_cur, g_nxt, (ph - 0.5) * 2, a)
            else:
                _cl.flap_tile(c, cx, top, size, f, g_cur, a=a)
        colon_x = x0 + 2 * (cw + gap) - gap / 2 + size * 0.2
        blink = 0.35 + 0.65 * (1 if int(t * 2) % 2 == 0 else 0)
        for dy in (-0.2, 0.2):
            c.drawCircle(colon_x, top + size * 0.61 + dy * size, size * 0.055, lf.fill_paint((255, 190, 110), blink * a, blur=1))
        lbl = ampm
        w = fs.measureText(lbl)
        c.drawString(lbl, card.right() - w - 18, card.bottom() - 16, fs, lf.fill_paint((255, 190, 110), 0.85 * a))
        glow = skia.GradientShader.MakeRadial(skia.Point(x, y), size * 3.2,
                                              [lf.col((255, 170, 90), 0.16 * a), lf.col((255, 170, 90), 0)], [0, 1])
        c.drawCircle(x, y, size * 3.2, skia.Paint(Shader=glow, BlendMode=skia.BlendMode.kScreen))
        if count:
            k = clamp((t - r0) / max(0.01, r1 - r0))
            n = int(round(count * ease_in_out(k))) if t >= r0 else 0
            txt = f"{count_label or ''} {n}".strip()
            fc = lf.font(lf.newsreader(800, 72), int(size * 0.5))
            wc = fc.measureText(txt)
            yy = card.bottom() + size * 0.75
            colr = (246, 236, 214) if dark_paper else (34, 28, 22)
            c.drawString(txt, x - wc / 2, yy, fc, lf.fill_paint(colr, a))
    sh.add(layer)
    if label:
        sh.label(label, start + 0.2, x, y - size * 1.25, "label", rgb=lf.GOLD, glow=0.2)
    n_ticks = min(24, max(1, abs(m1 - m0)))
    for i in range(n_ticks):
        cue(lerp(r0, r1, i / max(1, n_ticks - 1)), "ticks", 0.22)
    return sh


def ledger_shot(T, name, start, end, heads, items, strike=None, x=960, y=560, w=1180, h=700, rot=-1.5, theme="paper",
                cam=None, cue=_noop_cue):
    """Weekly library (12/12/2026): a ledger card with two columns (heads = ("WHAT I KNOW", "WHAT I ADDED")). Each
    item {"s", "col", "at"} is written into its column in hand-lettered italic with a small ink tick; strike =
    {"col": 1, "at": t} drives a coral marker line through every item of that column. Sorting thoughts on paper:
    seen vs. added, mine vs. not mine, needs vs. extras. Ink cue per item, scribble on the strike."""
    import skia
    sh = Shot(T, name, start, end, theme, cam or {"kind": "push", "amount": 0.03})
    fh = lf.font(lf.newsreader(800, 72), 46)
    fi = lf.font(lf.fell(italic=True), 52)
    ink, coral = (34, 28, 22), (198, 74, 54)
    x0, y0 = x - w / 2, y - h / 2
    rows = {0: [], 1: []}
    for it in items:
        rows[it["col"]].append(it)

    def layer(c, t):
        if t < start:
            return
        k = ease_out(clamp((t - start) / 0.45))
        c.save()
        c.translate(x, y + (1 - k) * 60)
        c.rotate(rot)
        c.translate(-x, -y)
        card = skia.Rect(x0, y0, x0 + w, y0 + h)
        c.save()
        c.translate(8, 14)
        c.drawRect(card, lf.fill_paint((0, 0, 0), 0.32 * k, blur=16))
        c.restore()
        c.drawRect(card, lf.fill_paint((246, 238, 220), k))
        for i in range(1, 9):
            yy = y0 + 150 + i * 62
            if yy < y0 + h - 30:
                c.drawLine(x0 + 30, yy, x0 + w - 30, yy, lf.stroke_paint((150, 176, 196), 0.35 * k, 1.5))
        c.drawLine(x0 + 70, y0, x0 + 70, y0 + h, lf.stroke_paint((206, 120, 110), 0.45 * k, 1.5))
        rule = ease_in_out(clamp((t - start - 0.25) / 0.6))
        c.drawLine(x, y0 + 40, x, y0 + 40 + (h - 80) * rule, lf.stroke_paint(ink, 0.85 * k, 3))
        c.drawLine(x0 + 40, y0 + 130, x0 + 40 + (w - 80) * rule, y0 + 130, lf.stroke_paint(ink, 0.85 * k, 3))
        for col_i, head in enumerate(heads):
            hw = fh.measureText(head)
            cx = x0 + w * (0.25 if col_i == 0 else 0.75)
            c.drawString(head, cx - hw / 2, y0 + 100, fh, lf.fill_paint(ink, k * clamp((t - start - 0.3) / 0.3)))
        for col_i in (0, 1):
            cx0 = x0 + (100 if col_i == 0 else w / 2 + 50)
            for r_i, it in enumerate(rows[col_i]):
                ta = it["_t"]
                if t < ta:
                    continue
                yy = y0 + 150 + (r_i + 1) * 62 - 12
                txt = it["s"]
                n = len(txt)
                shown = txt[:max(1, int(n * clamp((t - ta) / max(0.25, 0.045 * n))))]
                c.drawString(shown, cx0 + 40, yy, fi, lf.fill_paint(ink, 0.92))
                tk = ease_out(clamp((t - ta) / 0.2))
                c.drawLine(cx0, yy - 14, cx0 + 10 * tk, yy - 4 * tk, lf.stroke_paint(ink, 0.9, 3))
                if tk >= 1:
                    c.drawLine(cx0 + 10, yy - 4, cx0 + 26, yy - 30, lf.stroke_paint(ink, 0.9, 3))
                if strike and strike["col"] == col_i and t >= strike["_t"]:
                    sk = ease_in_out(clamp((t - strike["_t"] - 0.12 * r_i) / 0.35))
                    if sk > 0:
                        wtxt = fi.measureText(txt)
                        c.drawLine(cx0 + 30, yy - 16, cx0 + 30 + (wtxt + 30) * sk, yy - 20,
                                   lf.stroke_paint(coral, 0.9, 7))
        c.restore()
    sh.add(layer)
    return sh


# ============================================================ shot list (videos/vNN/shots.json → scenes)
#
# A video is described as a short list of shots instead of hundreds of lines of hand-written code.
# Format and examples: longform/LIBRARY.md, section "Lista de cenas (shots.json)".

import re as _re

SIZES = ("huge", "big", "slam", "body", "mid", "small", "label", "chip", "bubble", "quote", "quote_s", "quote_l",
         "hand", "voice", "numeral", "title", "name", "wordmark")
STYLES = ("pop", "rise", "blur", "forge", "spot", "frost")
TRANSITION_SOUND = {"flash_reveal": "flash", "zoom_through": "whoosh", "iris": "riser", "light_sweep": "shimmer",
                    "split": "whoosh", "blur_dissolve": "swell", "ink_spread": "ink", "iris_lock": "riser",
                    "bars": "clang", "curtain": "curtain", "window": "wind", "meteor": "starfall",
                    "crack": "crack", "cut": None, "tear": "paper", "punch_cut": "whoosh",
                    "sandfall": "sand", "calendar": "flip"}
_OFF = _re.compile(r"^(?P<base>.*?)(?P<off>[+-]\d*\.?\d+)?$")


class ShotListError(ValueError):
    pass


class _Ctx:
    """What a shot spec can reach: the timing, the shot bounds, and the cue/punch lists."""

    def __init__(self, T, cues, punches, video_dir=None):
        self.T, self.cues, self.punches, self.video_dir = T, cues, punches, video_dir
        self.s0 = self.s1 = 0.0
        self.shot = "?"
        self._art = {}
        self._extra = None
        self.onsets = []

    def cue(self, t, kind, gain=1.0):
        self.cues.append((round(t, 3), kind, gain))

    def punch(self, t, strength=0.04):
        self.punches.append((t, strength))

    def word(self, lid, tok, end=False):
        n = 1
        if "#" in tok:
            tok, n = tok.rsplit("#", 1)
            n = int(n)
        want = pilot_scenes._norm(tok)
        seen = 0
        for wd in self.T.words.get(lid, []):
            if pilot_scenes._norm(wd.text) == want:
                seen += 1
                if seen == n:
                    return wd.end if end else wd.start
        raise ShotListError(f"[{self.shot}] palavra '{tok}' não está na linha {lid}")

    def tm(self, expr):
        """Time expressions: 12.5 (seconds after the shot start), '+0.4', 'end-0.5', 'c1_04' (line start),
        'c1_04>' (line end), 'c1_04:never.' (word start), 'c1_04:never.>' (word end), 'c1_04:the#2' (2nd
        'the'); any of them with a +/- offset at the end."""
        if expr is None:
            return None
        if isinstance(expr, (int, float)):
            return self.s0 + float(expr)
        m = _OFF.match(str(expr).strip())
        base, off = m.group("base"), float(m.group("off") or 0)
        if base in ("", "start"):
            v = self.s0
        elif base == "end":
            v = self.s1
        elif ":" in base:
            lid, tok = base.split(":", 1)
            if lid not in self.T.lines:
                raise ShotListError(f"[{self.shot}] linha '{lid}' não existe no roteiro")
            v = self.word(lid, tok.rstrip(">"), end=tok.endswith(">"))
        else:
            lid = base.rstrip(">")
            if lid not in self.T.lines:
                raise ShotListError(f"[{self.shot}] linha '{lid}' não existe no roteiro")
            v = self.T.line(lid)["end" if base.endswith(">") else "start"]
        return v + off

    def art(self, name, args=(), kw=None):
        import art as art_mod
        key = (name, json_key(args), json_key(kw or {}))
        if key not in self._art:
            fn = getattr(art_mod, name, None)
            if fn is None:
                raise ShotListError(f"[{self.shot}] desenho '{name}' não existe em art.py")
            self._art[key] = fn(*args, **(kw or {}))
        return self._art[key]

    def extra(self, fn_name):
        if self._extra is None:
            import importlib.util
            path = self.video_dir / "extra.py" if self.video_dir else None
            if not path or not path.exists():
                raise ShotListError(f"[{self.shot}] 'py': {fn_name} pede videos/<vNN>/extra.py, que não existe")
            spec = importlib.util.spec_from_file_location("extra_shots", path)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            self._extra = mod
        return getattr(self._extra, fn_name)


def json_key(x):
    import json
    return json.dumps(x, sort_keys=True)


def _color(v):
    if v is None:
        return None
    if isinstance(v, (list, tuple)):
        return tuple(v)
    return {"gold": lf.GOLD, "gold_hi": lf.GOLD_HI, "text": lf.TEXT, "dim": lf.DIM, "line": lf.LINE}[v]


def _text_item(item):
    """'c1_01 y=175 mid blur out=c1_04-0.2 gold=reasonable.|exact' → dict. Bare words: a size, a style or y."""
    if isinstance(item, dict):
        return dict(item)
    toks = str(item).split()
    d = {"line": toks[0]}
    for tk in toks[1:]:
        if "=" in tk:
            k, v = tk.split("=", 1)
            if k == "gold":
                d[k] = v.split("|")
            elif k == "only":
                a, b = v.split(":")
                d[k] = [int(a), int(b)]
            else:
                try:
                    d[k] = float(v) if "." in v or v.lstrip("-").isdigit() else v
                except ValueError:
                    d[k] = v
            if k in ("x", "y", "max_w") and isinstance(d[k], float):
                d[k] = int(d[k])
        elif tk in SIZES:
            d["size"] = tk
        elif tk in STYLES:
            d["style"] = tk
        elif tk == "underline":
            d["underline"] = True
        elif tk.lstrip("-").isdigit():
            d["y"] = int(tk)
        else:
            raise ShotListError(f"texto '{item}': não entendi '{tk}'")
    return d


_MOVES = {
    "breathe": lambda c, t, ax, ay: (c.translate(ax, ay), c.scale(1 + 0.012 * math.sin(t * 2.4), 1 + 0.018 * math.sin(t * 2.4)),
                                    c.translate(-ax, -ay)),
    "float": lambda c, t, ax, ay: c.translate(0, 6 * math.sin(t * 1.3)),
    "sway": lambda c, t, ax, ay: (c.translate(ax, ay), c.rotate(1.8 * math.sin(t * 1.1)), c.translate(-ax, -ay)),
    "pulse": lambda c, t, ax, ay: (c.translate(ax, ay), c.scale(1 + 0.03 * math.sin(t * 3.0), 1 + 0.03 * math.sin(t * 3.0)),
                                  c.translate(-ax, -ay)),
    "drift": lambda c, t, ax, ay: c.translate(10 * math.sin(t * 0.5), 0),
}


def _pick_drawing(obj, pt, sid, name):
    """What a drawing function returned -> something sh.art can draw. Functions return a Drawing, a dict of
    parts, or a tuple (Drawing, anchor points...). Without 'part', a dict draws all its parts together and a
    tuple draws its Drawing."""
    if pt is not None:
        if not isinstance(obj, dict) or pt not in obj:
            raise ShotListError(f"[{sid}] '{name}' não tem a parte '{pt}'"
                                + (f" (partes: {', '.join(obj)})" if isinstance(obj, dict) else ""))
        return obj[pt]
    if hasattr(obj, "draw"):
        return obj
    if isinstance(obj, tuple):
        for x in obj:
            if hasattr(x, "draw"):
                return x
    if isinstance(obj, dict):
        merged = [v for v in obj.values() if hasattr(v, "draw")]
        if merged:
            return merged[0] if len(merged) == 1 else _Merged(merged)
    raise ShotListError(f"[{sid}] '{name}' não devolveu um desenho")


class _Merged:
    """Several Drawings drawn as one, with progress shared across them."""
    def __init__(self, ds):
        self.ds = ds

    def draw(self, c, p, **kw):
        for d in self.ds:
            d.draw(c, p, **kw)


def _shot_from_spec(sp, ctx: _Ctx):
    T, tm = ctx.T, ctx.tm
    s0, s1 = ctx.s0, ctx.s1
    cam = sp.get("cam", "push")
    if isinstance(cam, str):
        kind, _, amt = cam.partition(":")
        cam = {"kind": kind, "amount": float(amt) if amt else {"push": 0.03, "pull": 0.04, "drift": 18, "rise": 40}.get(kind, 0.03)}
    theme = sp.get("theme", "dark")
    typ = sp.get("type")
    a = {k: v for k, v in sp.get("args", {}).items()}
    if typ is None:
        sh = Shot(T, sp["id"], s0, s1, theme, cam)
    elif typ == "quote":
        sh = quote_shot(T, sp["id"], s0, s1, a["lines"], gold=tuple(a.get("gold", ())), size=a.get("size", "quote"),
                        y=a.get("y", 500), max_w=a.get("max_w", 1340), intro=a.get("intro"), cam=cam, cite=a["cite"],
                        theme=theme, cite_y=a.get("cite_y"))
        for lid in ([a["lines"]] if isinstance(a["lines"], str) else a["lines"]):   # typing is the motion of a quote shot
            ctx.onsets += [w.start for w in T.w(lid)][::3]
        if a.get("intro"):
            ctx.onsets.append(T.line(a["intro"])["start"])
    elif typ == "rule_card":
        sh = rule_card(T, sp["id"], s0, s1, a["numeral"], tm(a["flip"]), a["title"], gold=tuple(a.get("gold", ())),
                       lock=tm(a.get("lock")), cam=cam)
        sh.theme = theme
        ctx.cue(tm(a["flip"]), "flip", 0.8)
        ctx.onsets += [s0, tm(a["flip"])]
    elif typ == "chapter":
        sh = chapter_card(T, sp["id"], s0, s1, a["line"], a["label"], theme=theme, cam=cam)
        ctx.onsets.append(s0)
    elif typ == "mask":
        sh = mask_reveal(T, sp["id"], s0, s1, tm(a["reveal"]), x=a.get("x", 960), y=a.get("y", 520), s=a.get("s", 1.0),
                         theme=theme, mood_after=a.get("mood_after", 0.0), cam=cam, t_draw=tm(a.get("draw")), cue=ctx.cue)
        ctx.onsets += [s0, tm(a["reveal"])]
    elif typ == "strings":
        cuts = [tm(x) for x in a["cuts"]]
        sh = strings_shot(T, sp["id"], s0, s1, cuts, x=a.get("x", 960), base_y=a.get("base_y", 960), s=a.get("s", 1.0),
                          theme=theme, cam=cam, labels=a.get("labels"), cue=ctx.cue)
        ctx.onsets += [s0] + cuts
    elif typ == "tally":
        times = [tm(x) for x in a["times"]]
        sh = tally_shot(T, sp["id"], s0, s1, a["n"], times, x=a.get("x", 960), y=a.get("y", 430), h=a.get("h", 120),
                        label=a.get("label"), theme=theme, cam=cam, number=a.get("number", True), cue=ctx.cue)
        n = a["n"]
        ctx.onsets += times if len(times) >= n else [lerp(times[0], times[-1], i / max(1, n - 1)) for i in range(n)]
    elif typ == "subscribe":
        sh = subscribe_shot(T, sp["id"], s0, s1, a["line"], loop=a.get("loop"), theme=theme, cam=cam,
                            gold=tuple(a.get("gold", ())), word=a.get("word", "subscribe"), cue=ctx.cue)
        ctx.onsets += [s0, T.line(a["line"])["start"]]
    elif typ == "signature":
        sh = signature_shot(T, sp["id"], s0, s1, a.get("line"), series=a.get("series", "L E T T E R S"), theme=theme,
                            cam=cam, cue=ctx.cue)
        ctx.onsets += [s0, s0 + 0.9, s0 + 1.5]
    elif typ == "clock":
        run = (tm(a["run"][0]), tm(a["run"][1]))
        sh = clock_shot(T, sp["id"], s0, s1, a["from"], a["to"], run, x=a.get("x", 960), y=a.get("y", 470),
                        size=a.get("size", 170), label=a.get("label"), count=a.get("count"), count_label=a.get("count_label"),
                        ampm=a.get("ampm", "AM"), theme=theme, cam=cam, cue=ctx.cue, light_text=a.get("light_text", _dark_mood(sp)))
        ctx.onsets += [s0] + [lerp(run[0], run[1], i / 6) for i in range(7)]
    elif typ == "ledger":
        items = [dict(it, _t=tm(it["at"])) for it in a["items"]]
        strike = dict(a["strike"], _t=tm(a["strike"]["at"])) if a.get("strike") else None
        sh = ledger_shot(T, sp["id"], s0, s1, tuple(a.get("heads", ("WHAT I KNOW", "WHAT I ADDED"))), items, strike=strike,
                         x=a.get("x", 960), y=a.get("y", 560), w=a.get("w", 1180), h=a.get("h", 700), rot=a.get("rot", -1.5),
                         theme=theme, cam=cam, cue=ctx.cue)
        ctx.onsets += [s0] + [it["_t"] for it in items] + ([strike["_t"]] if strike else [])
        for it in items:
            ctx.cue(it["_t"], "ink", 0.25)
        if strike:
            ctx.cue(strike["_t"], "scribble", 0.4)
    elif typ == "endcard":
        sh = endcard_shot(T, sp["id"], s0, s1, a["line"], gold=tuple(a.get("gold", ())), theme=theme, cam=cam, cue=ctx.cue)
        ctx.onsets += [s0, T.line(a["line"])["start"], T.line(a["line"])["end"] + 1.7]
        ctx.static_ok = True   # the end screen holds still on purpose (YouTube end-screen elements)
    else:
        raise ShotListError(f"[{sp['id']}] tipo de cena '{typ}' não existe")

    for d in sp.get("art", []):
        obj = ctx.art(d["draw"], d.get("args", []), d.get("kw"))
        parts = d.get("part", d.get("parts"))
        parts = [parts] if isinstance(parts, str) else (parts or [None])
        t0 = tm(d.get("at", "+0.1"))
        move = d.get("move")
        ax, ay = d.get("anchor", (960, 540))
        xf = (lambda c, t, mv=_MOVES[move], ax=ax, ay=ay: mv(c, t, ax, ay)) if move else None
        for i, pt in enumerate(parts):
            dr = _pick_drawing(obj, pt, sp["id"], d["draw"])
            if isinstance(dr, list):
                for j, piece in enumerate(dr):
                    sh.art(piece, t0 + j * d.get("each", 0.15), d.get("dur", 0.3), width=d.get("width", 4.5),
                           out=tm(d.get("out")), rgb=_color(d.get("color")), glow=d.get("glow", 1.0), pen=False, xform=xf)
                ctx.onsets.append(t0 + len(dr) * d.get("each", 0.15))
                continue
            ti = t0 + i * d.get("stagger", 0.0)
            dur = (tm(d["to"]) - ti) if "to" in d else d.get("dur", 1.2)
            sh.art(dr, ti, max(0.01, dur), width=d.get("width", 4.5), out=tm(d.get("out")), rgb=_color(d.get("color")),
                   glow=d.get("glow", 1.0), pen=d.get("pen", True), xform=xf)
        ctx.onsets.append(t0)
        if d.get("sound", "scribble" if d.get("dur", 1.2) >= 0.8 and d.get("pen", True) and not ctx.cinema else None):
            ctx.cue(t0, d.get("sound", "scribble"), d.get("gain", 0.4))

    for i_img, d in enumerate(sp.get("img", [])):
        t0 = tm(d.get("at", "+0.0"))
        t1 = tm(d["to"]) if "to" in d else s1
        sh.image(d["src"], t0, t1, kb_from=tuple(d.get("from", (960, 540, 1.0))), kb_to=tuple(d.get("kb", (960, 540, 1.08))),
                 tone=d.get("tone"), alpha=d.get("alpha", 1.0), fade=d.get("fade", 0.8), out=tm(d.get("out")),
                 mask=tuple(d["mask"]) if d.get("mask") else None, flip=d.get("flip", False), invert=d.get("invert", False))
        sh.layers.insert(i_img, sh.layers.pop())     # pictures sit under everything the scene type drew
        ctx.onsets.append(t0)
        if d.get("moving", True):   # a Ken Burns image keeps the frame alive: count its motion as change
            ctx.onsets += [t0 + k * 4.0 for k in range(1, int((t1 - t0) / 4.0) + 1)]
    for d in sp.get("fig", []):
        t0 = tm(d.get("at", "+0.0"))
        t1 = tm(d["to"]) if "to" in d else t0 + 0.1
        g = [tm(d["gesture"][0]), d["gesture"][1], tm(d["gesture"][2])] if d.get("gesture") else None
        n = [tm(d["nod"][0]), d["nod"][1]] if d.get("nod") else None
        sh.figure(d["kind"], t0, t1, tuple(d["from"]), tuple(d.get("dest", d["from"])), s=d.get("s", 0.6),
                  facing=d.get("facing", 1), steps=d.get("steps", 1.6), draw=d.get("draw", 0.0), out=tm(d.get("out")),
                  gesture=g, nod=n, rgb=_color(d.get("color")), width=d.get("width", 3.5), glow=d.get("glow", 1.0))
        ctx.onsets.append(t0)
        if d.get("dest"):
            ctx.onsets += [t0 + k * 3.0 for k in range(1, int((t1 - t0) / 3.0) + 1)]
        if g:
            ctx.onsets.append(g[0])
    for t_, kind, dur in sp.get("music", []):
        ctx.music.append((round(tm(t_), 3), kind, dur))
    for it in sp.get("text", []):
        d = _text_item(it)
        only = d.get("only")
        sh.text(d["line"], d.get("x", 960), d.get("y", 540), d.get("size", "body"), gold=tuple(d.get("gold", ())),
                style=d.get("style", "pop"), max_w=d.get("max_w", 1500), out=tm(d.get("out")), underline=d.get("underline", False),
                only=range(*only) if only else None, align=d.get("align", "center"), rgb=_color(d.get("color")))
        ctx.onsets.append(T.line(d["line"])["start"])
        _reading_check(ctx, d)
    for d in sp.get("typed", []):
        only = d.get("only")
        sh.typed(d["line"], d.get("x", 960), d.get("y", 520), d.get("size", "quote"), gold=tuple(d.get("gold", ())),
                 max_w=d.get("max_w", 1400), out=tm(d.get("out")), only=range(*only) if only else None, strip=d.get("strip", False))
        for lid in ([d["line"]] if isinstance(d["line"], str) else d["line"]):
            ctx.onsets += [w.start for w in T.w(lid)][::3]
    for d in sp.get("label", []):
        t0 = tm(d.get("at", "+0.2"))
        sh.label(d["s"], t0, d.get("x", 960), d.get("y", 540), d.get("size", "small"), rgb=_color(d.get("color")),
                 out=tm(d.get("out")), align=d.get("align", "center"), glow=d.get("glow", 0.0))
        ctx.onsets.append(t0)
    for d in sp.get("slam", []):
        t0 = tm(d["at"])
        sh.slam(d["s"], t0, d.get("x", 960), d.get("y", 760), d.get("size", "slam"), flash=d.get("flash", True),
                sparks=d.get("sparks", True), out=tm(d.get("out")), seed=d.get("seed", 3))
        if not d.get("quiet"):
            ctx.cue(t0, "boom", d.get("gain", 0.9))
            ctx.punch(t0, d.get("punch", 0.05))
        ctx.onsets.append(t0)
    if sp.get("atmo"):
        import statue as _st
        a = dict(sp["atmo"])
        sh.layers.insert(0, _st.atmo_layer(t0=s0, **{k: v for k, v in a.items() if k != "front"}))
    for i_st, d in enumerate(sp.get("statue", [])):
        import statue as _st
        t0_ = tm(d.get("at", "+0.0"))
        t1_ = tm(d["to"]) if "to" in d else s1
        sh.add(_st.statue_layer(d["src"], t0_, t1_, tuple(d.get("from", (960, 560, 0.9))), tuple(d.get("kb", d.get("from", (960, 560, 0.95)))),
                                grade=d.get("grade", "warm"), trace=d.get("trace", 0.0), rim=d.get("rim", 0.8),
                                fade=d.get("fade", 0.6), out=tm(d.get("out")), sweep=tm(d.get("sweep")),
                                pen_rgb=_color(d.get("pen"))))
        ctx.onsets += [t0_, t0_ + d.get("trace", 0.0)]
        if d.get("trace") and not d.get("quiet"):
            ctx.cue(t0_, "scribble", d.get("gain", 0.25))
        ctx.onsets += [t0_ + k * 3.0 for k in range(1, int((t1_ - t0_) / 3.0) + 1)]
    if sp.get("collage") is not None:
        import collage as _cl
        cg = sp["collage"]
        sh.layers.insert(0, _cl.collage_bg_layer(cg.get("seed", 1), cg.get("sun"), True, cg.get("wash", True), t0=s0,
                                                 mood=cg.get("mood", "classic")))
    for i_c, d in enumerate(sp.get("cut", [])):
        import collage as _cl
        t0_ = tm(d.get("at", "+0.0"))
        sh.add(_cl.cut_layer(d["src"], t0_, tm(d.get("out")), d.get("x", 960), d.get("y", 540), d.get("s", 0.8),
                             enter=d.get("enter", "up"), exit_=d.get("exit", "down"), sway=d.get("sway", 1.2),
                             tone=d.get("tone", "bw"), shadow=d.get("shadow", True), drift=d.get("to"), t_end=s1, seed=i_c,
                             light=d.get("light"), push=d.get("push", 0.05)))
        ctx.onsets.append(t0_)
        if not d.get("quiet"):
            ctx.cue(t0_, d.get("sound", "paper"), d.get("gain", 0.35))
    if sp.get("collage") is not None and sp["collage"].get("hills", True):
        import collage as _cl
        sh.add(_cl.hills_layer(sp["collage"].get("seed", 1), t0=s0, mood=sp["collage"].get("mood", "classic")))
    if sp.get("leaves"):
        import collage as _cl
        sh.add(_cl.leaves_layer(sp["leaves"].get("n", 8), sp["leaves"].get("seed", 3), t0=s0))
        ctx.onsets += [s0 + k * 2.0 for k in range(1, int((s1 - s0) / 2.0) + 1)]
    if sp.get("leak"):
        import collage as _cl
        lk = sp["leak"]
        sh.add(_cl.leak_layer(tm(lk.get("at", "+0.0")), tm(lk["to"]) if "to" in lk else s1, tuple(lk.get("color", (255, 150, 60))),
                              lk.get("strength", 0.45), lk.get("seed", 1)))
    for d in sp.get("anno", []):
        import collage as _cl
        t0_ = tm(d["at"])
        sh.add(_cl.anno_layer(t0_, tm(d.get("out")), d["box"], d.get("tag"), d.get("tag2"), tm(d.get("at2"))))
        ctx.onsets.append(t0_)
        if d.get("at2"):
            ctx.onsets.append(tm(d["at2"]))
            ctx.cue(tm(d["at2"]), "ticks", 0.25)
    for d in sp.get("stamp", []):
        import collage as _cl
        t0_ = tm(d["at"])
        sh.add(_cl.stamp_layer(d["s"], t0_, tm(d.get("out")), d.get("x", 960), d.get("y", 200), d.get("size", 150),
                               d.get("rot", -3), d.get("color", "coral")))
        ctx.onsets.append(t0_)
        if not d.get("quiet"):
            ctx.cue(t0_, "thud", d.get("gain", 0.6))
            ctx.punch(t0_, d.get("punch", 0.03))
    for d in sp.get("strip", []):
        import collage as _cl
        t0_ = tm(d["at"])
        sh.add(_cl.strip_layer(d["s"], t0_, tm(d.get("out")), d.get("x", 960), d.get("y", 120), d.get("rot", -2), d.get("w")))
        ctx.onsets.append(t0_)
        if not d.get("quiet"):
            ctx.cue(t0_, "paper", d.get("gain", 0.4))
    for d in sp.get("flap", []):
        import collage as _cl
        t0_ = tm(d["at"])
        per = d.get("per", 0.07)
        sh.add(_cl.flap_layer(d["s"], t0_, tm(d.get("out")), d.get("x", 960), d.get("y", 540), d.get("size", 120),
                              d.get("color", "cream"), per, d.get("spins", 6)))
        ctx.onsets += [t0_, t0_ + len(d["s"]) * per + 0.4]
        if not d.get("quiet"):
            for k_ in range(0, len(d["s"]), 2):
                if d["s"][k_] != " ":
                    ctx.cue(t0_ + k_ * per, "ticks", d.get("gain", 0.25))
    for d in sp.get("marker", []):
        import collage as _cl
        t0_ = tm(d["at"])
        sh.add(_cl.marker_layer(t0_, d["x"], d["y"], d.get("rx", 160), d.get("ry", 70), d.get("dur", 0.7), tm(d.get("out"))))
        ctx.onsets.append(t0_)
        if not d.get("quiet"):
            ctx.cue(t0_, "scribble", d.get("gain", 0.35))
    if sp.get("atmo") and sp["atmo"].get("front", True):
        import statue as _st
        a = sp["atmo"]
        sh.add(_st.atmo_layer(t0=s0, front=True, warm=a.get("warm", True), bokeh=a.get("bokeh", 10), seed=a.get("seed", 5)))
    for d in sp.get("carve", []):
        t0 = tm(d["at"])
        n_letters = sum(1 for ch in d["s"] if not ch.isspace())
        per = d.get("per", 0.07)
        sh.add(_carve_layer(d["s"], t0, d.get("x", 960), d.get("y", 560), F(d.get("size", "slam")), per,
                            tm(d.get("out")), gold=d.get("gold", False), seed=d.get("seed", 9)))
        if not d.get("quiet"):
            for k in range(0, n_letters, 2):
                ctx.cue(t0 + k * per, "chisel", d.get("gain", 0.35))
        ctx.onsets += [t0, t0 + n_letters * per]
    for d in sp.get("crack", []):
        t0 = tm(d["at"])
        dur = d.get("dur", 1.1)
        sh.add(_crack_layer(t0, dur, d["x"], d["y"], d.get("r", 380), d.get("n", 6), d.get("seed", 4),
                            tm(d.get("out")), d.get("gold", True), d.get("width", 2.4)))
        if not d.get("quiet"):
            ctx.cue(t0, "crack", d.get("gain", 0.7))
        ctx.onsets += [t0, t0 + dur]
    for d in sp.get("tear", []):
        t0 = tm(d["at"])
        sh.add(_tear_layer(t0, d.get("dur", 2.2), d["x"], d["y"], d.get("len", 150), tm(d.get("out")), d.get("bend", 10),
                           d.get("size", 1.0)))
        if not d.get("quiet"):
            ctx.cue(t0 + 0.2, "shimmer", d.get("gain", 0.25))
        ctx.onsets.append(t0)
    for d in sp.get("bubble", []):
        t0 = tm(d["at"])
        sh.bubble(d["s"], t0, d["x"], d["y"], tail=d.get("tail", "left"), gold=d.get("gold", False), out=tm(d.get("out")),
                  strike_at=tm(d.get("strike")))
        if not d.get("quiet") and not ctx.cinema:
            ctx.cue(t0, "pop", d.get("gain", 0.7))
        ctx.onsets.append(t0)
    for d in sp.get("chip", []):
        t0 = tm(d["at"])
        sh.chip(d["s"], t0, d["x"], d["y"], gold=d.get("gold", False), strike_at=tm(d.get("strike")), out=tm(d.get("out")),
                size=d.get("size", "chip"), wob=d.get("wob", 0.0))
        if not d.get("quiet") and not ctx.cinema:
            ctx.cue(t0, "pop", d.get("gain", 0.8))
        ctx.onsets.append(t0)
    for d in sp.get("glow", []):
        sh.glow_spot(d["x"], d["y"], d.get("r", 120), tm(d.get("at", "+0.3")), rgb=_color(d.get("color")),
                     strength=d.get("strength", 0.5), out=tm(d.get("out")))
        ctx.onsets.append(tm(d.get("at", "+0.3")))
    for d in sp.get("fx", []):
        sh.fx(d["kind"], tm(d["at"]), d["x"], d["y"], **{k: v for k, v in d.items() if k not in ("kind", "at", "x", "y")})
    for t_, kind, *g in sp.get("cues", []):
        ctx.cue(tm(t_), kind, g[0] if g else 1.0)
    for t_, strength in sp.get("punch", []):
        ctx.punch(tm(t_), strength)
    if sp.get("py"):
        ctx.extra(sp["py"])(sh, ctx, sp)
    if getattr(ctx, "captions", False) and not sp.get("no_captions"):
        import collage as _cl
        words = [w for lid, ws in T.words.items() for w in ws if w.end > s0 - 0.5 and w.start < s1 + 0.5]
        words.sort(key=lambda w: w.start)
        sh.add(_cl.captions_layer(words, s0, s1))
    return sh


def _reading_check(ctx, d):
    """Reading-time rule: a text block stays fully on screen at least 0.5 s + 0.27 s per word."""
    if d.get("out") is None:
        return
    words = ctx.T.w(d["line"])
    if d.get("only"):
        words = words[d["only"][0]:d["only"][1]]
    if not words:
        return
    shown = ctx.tm(d["out"]) - words[-1].start
    need = 0.5 + 0.27 * len(words) - (words[-1].start - words[0].start)
    if shown < need - 0.05:
        ctx.warnings.append(f"[{ctx.shot}] texto {d['line']} sai cedo: {shown:.1f}s inteiro na tela, precisa {need:.1f}s")


def build_shotlist(narr_dir, script, spec, video_dir=None, verbose=True):
    """Turn a shot list (dict from shots.json) into what render.py needs: scenes, transitions, cues, punches."""
    from pathlib import Path
    T = pilot_scenes.Timing(Path(narr_dir), script)
    cues, punches, scenes, transitions = [], [], [], []
    ctx = _Ctx(T, cues, punches, Path(video_dir) if video_dir else None)
    ctx.warnings = []
    ctx.cinema = spec.get("sfx") == "cinema"
    ctx.captions = bool(spec.get("captions"))
    ctx.music = []
    shots = spec["shots"]
    lead = spec.get("lead", 0.35)
    starts = []
    for i, sp in enumerate(shots):
        ctx.shot = sp.get("id", f"#{i}")
        if "from" in sp:
            starts.append(ctx.tm(sp["from"]) - lead)
        elif i == 0:
            starts.append(float(sp.get("start", 0.0)))
        else:
            starts.append(ctx.tm(sp["start"]))
    end = T.duration + spec.get("end_pad", 12.0)
    for i, sp in enumerate(shots):
        ctx.shot = sp["id"]
        ctx.s0, ctx.s1 = starts[i], (starts[i + 1] if i + 1 < len(shots) else end)
        if ctx.s1 - ctx.s0 < 0.6:
            raise ShotListError(f"[{sp['id']}] cena com {ctx.s1 - ctx.s0:.2f}s: confira 'from'")
        ctx.onsets = [ctx.s0]
        scn = _shot_from_spec(sp, ctx).scene()
        scn.grade = sp.get("grade", spec.get("grade"))      # per-scene colour grade (render.py), 08/12/2026
        scenes.append(scn)
        _gap_check(ctx, sp)
        if i + 1 < len(shots):
            tr = sp.get("to")
            if tr is None:
                raise ShotListError(f"[{sp['id']}] falta a transição ('to') para a cena seguinte")
            if isinstance(tr, str):
                bits = tr.split()
                tr = {"kind": bits[0]}
                if len(bits) > 1:
                    tr["dur"] = float(bits[1])
                if len(bits) > 2:
                    tr["pos"] = [float(v) for v in bits[2].split(",")]
            kind = tr["kind"]
            if kind not in TRANSITION_SOUND:
                raise ShotListError(f"[{sp['id']}] transição '{kind}' não existe")
            dur = tr.get("dur", 0.7)
            entry = {"kind": kind, "at": ctx.s1, "dur": dur}
            if "pos" in tr:
                entry["pos"] = tuple(tr["pos"])
                entry["pos_ref"] = {"xy": tuple(tr["pos"])}
            transitions.append(entry)
            if tr.get("sound", True) and TRANSITION_SOUND[kind]:
                ctx.cue(ctx.s1 - dur / 2, TRANSITION_SOUND[kind], tr.get("gain", 0.35 if ctx.cinema else 0.6))
    _sequence_checks(ctx, shots, scenes, transitions)
    if verbose:
        for w in ctx.warnings:
            print("AVISO", w)
    return {"scenes": scenes, "cues": sorted(cues), "end": end, "transitions": transitions, "punches": punches,
            "warnings": ctx.warnings, "music": sorted(ctx.music), "bed": spec.get("bed"),
            "score": spec.get("score"), "music_gain": spec.get("music_gain"),
            "fade_out": spec.get("fade_out", True)}


def _gap_check(ctx, sp, max_gap=6.0, max_len=24.0):
    if getattr(ctx, "static_ok", False):
        ctx.static_ok = False
        return
    on = sorted(t for t in ctx.onsets if t is not None and ctx.s0 - 0.01 <= t <= ctx.s1)
    on.append(ctx.s1)
    for a, b in zip(on, on[1:]):
        if b - a > max_gap:
            ctx.warnings.append(f"[{ctx.shot}] {b - a:.1f}s sem nada novo na tela ({a:.1f}s → {b:.1f}s)")
    if ctx.s1 - ctx.s0 > max_len and not sp.get("long_ok"):
        ctx.warnings.append(f"[{ctx.shot}] cena de {ctx.s1 - ctx.s0:.0f}s: divida ou mude o visual no meio")


def _sequence_checks(ctx, shots, scenes, transitions):
    for a, b in zip(transitions, transitions[1:]):
        if a["kind"] == b["kind"] and a["kind"] != "cut":   # hard cuts may follow each other
            ctx.warnings.append(f"transição '{a['kind']}' repetida em seguida ({a['at']:.1f}s e {b['at']:.1f}s)")
    run, prev = 0, None
    for s in scenes:
        run = run + 1 if s.theme == prev else 1
        prev = s.theme
        if run == 6:
            ctx.warnings.append(f"6 cenas seguidas no tema '{s.theme}' até {s.name}: alterne o brilho")
    # the brighter backdrops: parchment, the oil lamp, the marble stone (long-form #5) and the collage paper (#5 remake)
    light = [(s.start, s.end) for s in scenes if s.theme in ("light", "lamp", "marble", "paper")]
    t, end = 0.0, scenes[-1].end
    while t + 90 < end - 15:
        if not any(a < t + 90 and b > t for a, b in light):
            ctx.warnings.append(f"90 s sem cena clara ({t:.0f}s → {t + 90:.0f}s)")
            t += 90
        else:
            t += 15
