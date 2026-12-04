"""Scenes of the pilot (cold open), v2: themes by block, varied motion, transitions.

build(narr_dir, script) reads the narration's line and word timings and returns
scenes, sound cues, transitions and camera punches, so the film re-times itself
to any voice. Colours are read as lf.GOLD etc. at draw time: each scene draws in
its own theme.

Retention rules applied here (and to keep applying in long videos):
- theme changes by block, not by shot (dark: hook/epic/quote, light: explaining)
- something new on screen every ~2-4 s; no scene holds a static frame
- each transition is different and motivated by the story; none slides sideways
- emphasis is earned: slams, sparks and punch-ins only on the 2-3 key words
"""

from __future__ import annotations

import json
import math
import random
import re
from dataclasses import dataclass, field
from pathlib import Path

import art
import lf
from lf import (Word, card, clamp, ease_back, ease_in_out, ease_out, fell, font, glow_text, kinetic, lerp, lock_icon,
                newsreader, pill, prog, spring, typewriter)


@dataclass
class Scene:
    name: str
    start: float
    end: float
    draw: callable
    theme: str = "dark"
    cam: dict = field(default_factory=lambda: {"kind": "push", "amount": 0.03})


def _norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))


class Timing:
    def __init__(self, narr_dir: Path, script: dict):
        t = json.loads((narr_dir / "timings.json").read_text())
        self.lines = {ln["id"]: ln for ln in t["lines"]}
        self.duration = t["stats"]["duration_s"]
        words_path = narr_dir / "words.json"
        heard = json.loads(words_path.read_text()) if words_path.exists() else []
        self.words = {}
        for line in script["lines"]:
            lt = self.lines[line["id"]]
            toks = line["text"].split()
            inside = [w for w in heard if lt["start"] - 0.25 <= (w["start"] + w["end"]) / 2 <= lt["end"] + 0.25]
            if len(inside) == len(toks):
                times = [(w["start"], w["end"]) for w in inside]
            else:
                weights = [len(tk) + 2 for tk in toks]
                tot, acc, span = sum(weights), 0, lt["end"] - lt["start"] - 0.1
                times = []
                for wgt in weights:
                    s0 = lt["start"] + 0.05 + span * acc / tot
                    acc += wgt
                    times.append((s0, lt["start"] + 0.05 + span * acc / tot))
            self.words[line["id"]] = [Word(tk, a, b) for tk, (a, b) in zip(toks, times)]

    def line(self, lid):
        return self.lines[lid]

    def w(self, lid, gold=(), only=None):
        gold_set = {_norm(g) for g in gold}
        return [Word(wd.text, wd.start, wd.end, _norm(wd.text) in gold_set)
                for i, wd in enumerate(self.words[lid]) if only is None or i in only]

    def at(self, lid, token):
        for wd in self.words[lid]:
            if _norm(wd.text) == _norm(token):
                return wd.start
        return self.lines[lid]["start"]


def slam(c, s, t, t0, x, y, fnt, a=1.0):
    k = prog(t, t0 - 0.02, 0.22)
    if k <= 0:
        return
    sc = lerp(1.6, 1.0, ease_out(k))
    shake = 10 * math.exp(-(t - t0) * 7) * math.sin((t - t0) * 70) if t > t0 else 0
    c.save()
    c.translate(x + shake, y - fnt.getSize() * 0.3)
    c.scale(sc, sc)
    glow_text(c, s, 0, fnt.getSize() * 0.3, fnt, lf.GOLD_HI, a * clamp(k * 2.5), glow=1.0, align="center")
    c.restore()


def ring_arcs(c, t, cx, cy, strength):
    if strength <= 0:
        return
    for k in range(2):
        r = 62 + k * 16
        for pp in (lf.arc(cx, cy, r, -60, -20, 10), lf.arc(cx, cy, r, 200, 240, 10)):
            path = lf.skia.Path()
            path.moveTo(*pp[0])
            for q in pp[1:]:
                path.lineTo(*q)
            c.drawPath(path, lf.stroke_paint(lf.GOLD_HI, 0.85 * strength * (0.55 + 0.45 * math.sin(t * 30 + k)), 4))


def build(narr_dir: Path, script: dict, end_at: float | None = None):
    T = Timing(narr_dir, script)
    L = T.line
    cues: list = []
    punches: list = []          # (time, strength): quick camera push-ins on key beats
    transitions: list = []      # between consecutive scenes, at the boundary

    def cue(t, kind, gain=1.0):
        cues.append((round(t, 3), kind, gain))

    f_big = font(newsreader(600, 72), 104)
    f_slam = font(newsreader(800, 72), 240)
    f_body = font(newsreader(500, 48), 64)
    f_mid = font(newsreader(500, 36), 58)
    f_small = font(newsreader(500, 18), 34)
    f_label = font(newsreader(650, 18), 30)
    f_chip = font(newsreader(600, 36), 50)
    f_bubble = font(newsreader(600, 36), 46)
    f_quote = font(fell(True), 68)
    f_name = font(fell(False), 80)
    f_year = font(fell(False), 270)
    f_numeral = font(fell(False), 170)
    f_title = font(fell(False), 170)
    f_pan = font(fell(True), 52)

    bed = art.bed_parts()
    crown = art.laurel_on_head()
    column = art.ionic_column()
    wreath = art.laurel_wreath(960, 480, 340)
    wreath_pts = [p for s in wreath.strokes for p in s[::7]]
    book = art.open_book()
    writing = art.handwriting(990, 470, 300, lines=6)

    def bounds(lid_next):
        return L(lid_next)["start"] - 0.35

    scenes: list[Scene] = []

    # ---- bed helper (scenes B and F): drawn bigger, left of frame ----
    BED_T = (120, 372, 1.18)  # translate x, y, scale for the 300,430-origin bed art

    def bed_to_screen(x, y):
        return BED_T[0] + (x - 300) * BED_T[2], BED_T[1] + (y - 430) * BED_T[2]

    def draw_bed(c, t, p_frame, p_clock, breath=True, tuck=0.0, eye_open=1.0, ring=0.0, crown_p=None):
        c.save()
        c.translate(BED_T[0], BED_T[1])
        c.scale(BED_T[2], BED_T[2])
        c.translate(-300, -430)
        bed["frame"].draw(c, p_frame, width=5)
        bed["head"].draw(c, p_frame, width=5, pen=False)
        if p_frame >= 1:
            art.eye(eye_open).draw(c, 1.0, width=4, pen=False)
        c.save()
        dy = (3.2 * math.sin(2 * math.pi * t / 2.6) if breath else 0) - 12 * tuck
        c.translate(0, dy)
        bed["blanket"].draw(c, p_frame, width=5, pen=False)
        c.restore()
        bed["stand"].draw(c, p_clock, width=5, pen=False)
        c.save()
        if ring > 0:
            c.translate(math.sin(t * 95) * 4.5 * ring, 0)
        bed["clock"].draw(c, p_clock, width=5)
        c.restore()
        ring_arcs(c, t, 1125, 592, ring)
        if crown_p is not None:
            crown.draw(c, crown_p, width=4, rgb=lf.GOLD_HI)
        c.restore()

    def blink(t, period=2.9, offset=0.4):
        ph = ((t + offset) % period) / period
        return 1 - lf.bell(clamp((ph - 0.93) / 0.07)) if ph > 0.93 else 1.0

    # ===================================================================== A · dark
    t_disc = T.at("s01", "discipline.")
    t_s2 = L("s02")["start"]
    t_suffer = T.at("s02", "suffer.")
    b_ab = bounds("s03")
    cue(t_disc, "boom", 1.0)
    cue(t_disc, "spark", 0.6)
    cue(t_s2 + 0.02, "whoosh", 0.55)
    cue(t_suffer, "boom", 0.85)
    punches += [(t_disc, 0.05), (t_suffer, 0.045)]

    def draw_a(c, t):
        out = prog(t, t_s2 - 0.1, 0.35)
        kinetic(c, T.w("s01", only=range(0, 3)), t, 960, 420, f_big, style="rise", alpha=1 - out)
        if t >= t_disc - 0.05:
            k = ease_in_out(prog(t, t_s2 - 0.1, 0.6))
            y = lerp(650, 300, k)
            sc = lerp(1.0, 0.48, k)
            c.save()
            c.translate(960, y)
            c.scale(sc, sc)
            c.translate(-960, -y)
            slam(c, "discipline.", t, t_disc, 960, y, f_slam, a=lerp(1, 0.42, k))
            strike = ease_out(prog(t, t_s2 + 0.05, 0.35))
            if strike > 0:
                half = f_slam.measureText("discipline.") / 2
                c.drawLine(960 - half, y - 70, 960 - half + 2 * half * strike, y - 70, lf.stroke_paint(lf.TEXT, 0.95, 11))
            c.restore()
        lf.flash(c, t, t_disc, 960, 620, 1.0)
        lf.sparks(c, t, t_disc, 960, 620, n=34, seed=2, spread=520)
        kinetic(c, T.w("s02", only=range(0, 5)), t, 960, 585, f_big)
        slam(c, "suffer.", t, t_suffer, 960, 830, f_slam)
        lf.flash(c, t, t_suffer, 960, 800, 0.9)
        lf.sparks(c, t, t_suffer, 960, 800, n=30, seed=5, spread=480)

    scenes.append(Scene("A", 0.0, b_ab, draw_a, "dark", {"kind": "push", "amount": 0.025}))
    transitions.append({"kind": "flash_reveal", "at": b_ab, "dur": 0.75, "pos": (960, 790)})
    cue(b_ab - 0.3, "flash", 0.8)

    # ===================================================================== B · light
    b0 = b_ab
    t_neg = T.at("s03", "negotiate")
    t_s4 = L("s04")["start"]
    t_getup, t_notyet = t_neg + 0.12, t_neg + 0.62
    chips = [("Five more minutes.", T.at("s04", "Five"), 515), ("Tomorrow.", T.at("s04", "Tomorrow."), 650),
             ("Next week.", T.at("s04", "Next"), 785)]
    b_bc = bounds("s05")
    cue(b0 + 0.25, "scribble", 0.35)
    cue(b0 + 1.25, "alarm", 0.65)
    cue(t_getup, "pop", 0.8)
    cue(t_notyet, "pop", 0.6)
    for _, tw, _ in chips:
        cue(tw, "pop", 1.0)
    clock_xy = bed_to_screen(1125, 470)
    head_xy = bed_to_screen(428, 470)

    def draw_b(c, t):
        ring = prog(t, b0 + 1.25, 0.05) * (1 - prog(t, t_getup + 0.25, 0.35))
        tuck = ease_out(prog(t, t_notyet + 0.1, 0.5))
        eye_open = lerp(blink(t), 0.08, ease_out(prog(t, t_notyet + 0.3, 0.4)))
        draw_bed(c, t, ease_out(prog(t, b0 + 0.15, 1.1)), ease_out(prog(t, b0 + 0.8, 0.5)), tuck=tuck,
                 eye_open=eye_open, ring=ring)
        bub_out = 1 - prog(t, t_s4 - 0.1, 0.3)
        for txt, gold, (x, y), tail, t0 in (("Get up.", True, clock_xy, "right", t_getup),
                                           ("Not yet.", False, head_xy, "left", t_notyet)):
            k = prog(t, t0, 0.28)
            if k > 0 and bub_out > 0:
                lf.bubble(c, x + (60 if tail == "left" else -60), y, txt, f_bubble, a=bub_out * clamp(k * 2),
                          scale=ease_back(k, 2.4), tail=tail, gold=gold)
        dim = 1 - 0.4 * prog(t, t_s4 - 0.1, 0.4)
        kinetic(c, T.w("s03", gold=("negotiate",)), t, 1500, 250, f_body, max_w=640, style="rise", underline=True,
                alpha=dim)
        for txt, tw, y in chips:
            k = prog(t, tw - 0.03, 0.3)
            if k > 0:
                wob = math.sin((t - tw) * 9) * math.exp(-(t - tw) * 3) * 3
                c.save()
                c.translate(1500, y)
                c.rotate(wob)
                c.translate(-1500, -y)
                pill(c, 1500, y, txt, f_chip, a=clamp(k * 2), scale=ease_back(k, 2.4), gold=(txt == "Next week."))
                c.restore()

    scenes.append(Scene("B", b0, b_bc, draw_b, "light", {"kind": "drift", "amount": 22}))
    transitions.append({"kind": "zoom_through", "at": b_bc, "dur": 0.55})
    cue(b_bc - 0.25, "whoosh", 0.6)

    # ===================================================================== C · light
    c0 = b_bc
    t_win = T.at("s05", "win")
    t_lose = T.at("s05", "lose")
    b_cd = bounds("s06")
    cue(c0 + 0.1, "scribble", 0.3)
    cue(t_win + 0.05, "thud", 0.8)
    cue(t_lose, "thud", 0.6)
    cue(t_lose + 0.1, "shimmer", 0.6)
    rnd = random.Random(11)
    specks = [(rnd.uniform(-190, 190), rnd.uniform(-30, 20), rnd.uniform(0.6, 1.5), rnd.uniform(0, 1)) for _ in range(110)]

    def draw_c(c, t):
        tilt = -9 * spring(prog(t, t_win, 1.6), 1.6, 3.5) - 7 * spring(prog(t, t_lose, 1.6), 1.6, 3.5)
        frame, left, right = art.balance(960, 470, 760, tilt)
        c.save()
        c.translate(960, 640)
        c.scale(1.12, 1.12)
        c.translate(-960, -640)
        frame.draw(c, ease_out(prog(t, c0 + 0.1, 1.1)), width=5)
        a_lab = prog(t, c0 + 0.9, 0.4)
        glow_text(c, "comfort", left[0], left[1] + 108, f_pan, lf.TEXT, a_lab, align="center")
        fade = prog(t, t_lose, 1.1)
        glow_text(c, "who you could be", right[0], right[1] + 108, f_pan, lf.GOLD_HI, a_lab * (1 - 0.85 * fade), align="center")
        if fade > 0:
            for dx, dy, s, ph in specks:
                life = clamp(fade * 1.4 - ph * 0.4)
                if 0 < life < 1:
                    x = right[0] + dx + math.sin(t * 3 + ph * 9) * 10
                    y = right[1] + 90 + dy - life * 260
                    c.drawCircle(x, y, 2.6 * s, lf.fill_paint(lf.GOLD_HI, (1 - life) * 0.95, blur=1.2))
        c.restore()
        kinetic(c, T.w("s05", gold=("lose",)), t, 960, 165, f_mid, max_w=1560)

    scenes.append(Scene("C", c0, b_cd, draw_c, "light", {"kind": "pull", "amount": 0.05}))
    transitions.append({"kind": "iris", "at": b_cd, "dur": 0.7, "pos": (960, 560)})
    cue(b_cd - 0.35, "riser", 0.7)

    # ===================================================================== D · dark
    d0 = b_cd
    b_de = bounds("s07")
    cue(d0 + 0.2, "shimmer", 0.9)
    cue(d0 + 0.55, "ticks", 0.75)
    cue(d0 + 2.75, "boom", 0.55)
    punches.append((d0 + 2.75, 0.03))

    def draw_d(c, t):
        p_col = ease_in_out(prog(t, d0 + 0.1, 3.3))
        c.save()
        c.translate(640, 880)
        c.scale(1.18, 1.18)
        c.translate(-640, -880)
        column.draw(c, p_col, width=4.5)
        sweep = prog(t, d0 + 3.4, 1.2)
        if 0 < sweep < 1:
            yb = lerp(900, 230, ease_in_out(sweep))
            c.save()
            c.clipRect(lf.skia.Rect(400, yb - 70, 880, yb + 70))
            column.draw(c, 1.0, rgb=(255, 236, 170), width=6, glow=1.6, pen=False)
            c.restore()
        c.restore()
        k = ease_in_out(prog(t, d0 + 0.55, 2.2))
        speed = abs(lerp(2026, 170, ease_in_out(prog(t, d0 + 0.57, 2.2))) - lerp(2026, 170, ease_in_out(prog(t, d0 + 0.53, 2.2))))
        year = int(round(lerp(2026, 170, k)))
        a = prog(t, d0 + 0.35, 0.3)
        if 0 < k < 1 and speed > 4:
            for dy in (-26, 26):
                glow_text(c, f"{year}", 1390, 560 + dy, f_year, lf.GOLD_HI, a * 0.18, align="center")
        glow_text(c, f"{year}", 1390, 560, f_year, lf.GOLD_HI, a, glow=0.9, align="center")
        ad = prog(t, d0 + 2.75, 0.4)
        glow_text(c, "AD", 1390 + f_year.measureText(f"{year}") / 2 + 26, 560, f_mid, lf.GOLD, ad)
        lf.flash(c, t, d0 + 2.75, 1390, 470, 0.6)
        kinetic(c, T.w("s06", gold=("same", "war.")), t, 1390, 800, f_mid, max_w=860, style="blur", underline=True)

    scenes.append(Scene("D", d0, b_de, draw_d, "dark", {"kind": "rise", "amount": 34}))
    transitions.append({"kind": "light_sweep", "at": b_de, "dur": 0.6})
    cue(b_de - 0.3, "shimmer", 0.8)

    # ===================================================================== E · dark
    e0 = b_de
    t_name = T.at("s07", "Marcus")
    b_ef = bounds("s08")
    cue(e0 + 0.1, "shimmer", 0.8)
    cue(t_name, "boom", 0.6)
    punches.append((t_name, 0.025))

    def draw_e(c, t):
        p = ease_in_out(prog(t, e0 + 0.05, 2.2))
        wreath.draw(c, p, width=4)
        if p >= 1:
            lf.glints(c, t, wreath_pts, seed=9)
        k = prog(t, t_name - 0.1, 0.9)
        track = 9
        for row, (word, y) in enumerate((("MARCUS", 445), ("AURELIUS", 548))):
            total = sum(f_name.measureText(ch) + track for ch in word) - track
            x = 960 - total / 2
            for i, ch in enumerate(word):
                kk = clamp(k * 14 / 5 - (i + row * 6) / 5)
                if kk > 0:
                    glow_text(c, ch, x, y + (1 - ease_out(kk)) * 24, f_name, lf.TEXT, ease_out(kk))
                x += f_name.measureText(ch) + track
        glow_text(c, "Emperor of Rome  ·  AD 161–180", 960, 612, f_small, lf.GOLD, prog(t, t_name + 0.7, 0.5), align="center")
        kinetic(c, T.w("s07", gold=("most", "powerful", "empire")), t, 960, 935, f_mid, max_w=1560, style="rise")

    scenes.append(Scene("E", e0, b_ef, draw_e, "dark", {"kind": "push", "amount": 0.04}))
    transitions.append({"kind": "split", "at": b_ef, "dur": 0.65})
    cue(b_ef - 0.3, "page", 0.9)

    # ===================================================================== F · light
    f0 = b_ef
    b_fg = bounds("s09")
    cue(f0 + 0.45, "alarm", 0.55)
    cue(f0 + 0.3, "scribble", 0.3)
    cue(T.at("s08", "bed."), "pop", 0.7)

    def draw_f(c, t):
        ring = prog(t, f0 + 0.45, 0.05) * (1 - prog(t, f0 + 1.9, 0.4))
        draw_bed(c, t, 1.0, 1.0, eye_open=blink(t, 2.4, 1.1), ring=ring, crown_p=ease_out(prog(t, f0 + 0.25, 0.9)))
        glow_text(c, "AD 170", 1500, 190, f_label, lf.GOLD, prog(t, f0 + 0.3, 0.4), align="center")
        kinetic(c, T.w("s08", gold=("out", "of", "bed.")), t, 1500, 330, f_body, max_w=640, underline=True)

    scenes.append(Scene("F", f0, b_fg, draw_f, "light", {"kind": "push", "amount": 0.035}))
    transitions.append({"kind": "blur_dissolve", "at": b_fg, "dur": 0.55})
    cue(b_fg - 0.25, "whoosh", 0.4)

    # ===================================================================== G · light
    g0 = b_fg
    b_gh = bounds("s10")
    t_journal = T.at("s09", "journal.")
    cue(g0 + 0.05, "page", 0.8)
    cue(g0 + 1.0, "scribble", 0.7)
    pen_tip = {"xy": (1150, 700)}

    def draw_g(c, t):
        c.save()
        c.translate(960, 590)
        c.scale(1.2, 1.2)
        c.translate(-960, -590)
        book.draw(c, ease_out(prog(t, g0 + 0.05, 1.0)), width=4.5)
        tip = writing.draw(c, prog(t, g0 + 1.0, max(0.5, b_gh - g0 - 1.0)), width=3, glow=0.6)
        if tip is not None:
            m = c.getTotalMatrix()
            pen_tip["xy"] = tuple(m.mapXY(*tip))
        c.restore()
        kk = prog(t, t_journal - 0.25, 0.6)
        glow_text(c, "To Himself", 715, 600, font(fell(True), 76), lf.GOLD_HI, ease_out(kk), align="center",
                  blur=(1 - ease_out(kk)) * 10)
        glow_text(c, "the book we now call Meditations", 715, 655, f_small, lf.DIM, prog(t, t_journal + 0.25, 0.5), align="center")
        kinetic(c, T.w("s09", gold=("private", "journal.")), t, 960, 940, f_mid, max_w=1560, style="rise")

    scenes.append(Scene("G", g0, b_gh, draw_g, "light", {"kind": "drift", "amount": -20}))
    transitions.append({"kind": "ink_spread", "at": b_gh, "dur": 0.85, "pos_ref": pen_tip})
    cue(b_gh - 0.42, "ink", 0.9)

    # ===================================================================== H · dark
    h0 = b_gh
    words10 = T.w("s10", gold=("work", "of", "a", "human", "being."))
    b_hi = bounds("s11")

    def draw_h(c, t):
        a = prog(t, h0 + 0.1, 0.6)
        for i in range(5):
            ang = -0.5 + i * 0.25 + 0.04 * math.sin(t * 0.4 + i)
            path = lf.skia.Path()
            path.moveTo(960, -120)
            path.lineTo(960 + math.sin(ang - 0.05) * 1700, -120 + math.cos(ang - 0.05) * 1700)
            path.lineTo(960 + math.sin(ang + 0.05) * 1700, -120 + math.cos(ang + 0.05) * 1700)
            path.close()
            c.drawPath(path, lf.fill_paint(lf.GOLD_HI, 0.035 * a, blur=40))
        glow_text(c, "“", 270, 430, font(fell(False), 320), lf.GOLD, a * 0.55, glow=0.5)
        typewriter(c, words10, t, 960, 500, f_quote, max_w=1300)
        cit = prog(t, words10[0].start - 0.1, 0.6)   # who is speaking, before the words
        glow_text(c, "Marcus Aurelius, Meditations V.1  ·  translated by George Long (1862)", 960, 800, f_small, lf.DIM,
                  cit, align="center")

    scenes.append(Scene("H", h0, b_hi, draw_h, "dark", {"kind": "push", "amount": 0.03}))
    transitions.append({"kind": "zoom_through", "at": b_hi, "dur": 0.6})
    cue(b_hi - 0.3, "whoosh", 0.7)

    # ===================================================================== I · light
    i0 = b_hi
    t_three = T.at("s11", "three")
    t_s12 = L("s12")["start"]
    t_third = T.at("s12", "third")
    t_never = T.at("s12", "never")
    b_ij = bounds("s13")
    for k in range(3):
        cue(i0 + 0.2 + 0.12 * k, "flip", 0.45)       # cards dealt face-down
        cue(t_three + 0.14 * k + 0.2, "flip", 0.7)   # and turned over on "three"
    cue(t_third + 0.1, "lock", 1.0)
    cue(t_never, "boom", 0.8)
    punches += [(t_third + 0.1, 0.03), (t_never, 0.04)]
    xs = (520, 960, 1400)
    CW, CH, CY = 400, 500, 575

    # Optional subscribe CTA right after the promise (long-form #1 on): the locked rule III stays on
    # screen while the ask plays, so the open loop keeps holding attention through it.
    has_cta = "cta_01" in T.lines
    if has_cta:
        t_c1, t_c2, t_c2e = L("cta_01")["start"], L("cta_02")["start"], L("cta_02")["end"]
        t_sub = T.at("cta_01", "subscribe.")
        bell = art.bell_icon(0, 0, 0.34)
        cue(t_c1 - 0.15, "swell", 0.45)
        cue(t_sub, "pop", 0.9)
        cue(t_sub + 0.12, "shimmer", 0.4)
        punches.append((t_sub, 0.025))

    def draw_cta(c, t):
        a = ease_out(prog(t, t_c1 - 0.15, 0.4)) * (1 - prog(t, t_c2e + 0.05, 0.3))
        if a <= 0:
            return
        PW, PH, PY = 420, 96, 170
        PX = 960 - 48            # pill + bell centred as a group
        press = prog(t, t_sub - 0.04, 0.16)
        dip = 1 - 0.07 * math.sin(math.pi * press)
        reveal = ease_in_out(prog(t, t_c1 - 0.15, 0.55))
        c.save()
        c.translate(PX, PY)
        c.scale(dip, dip)
        c.save()
        c.clipRect(lf.skia.Rect(-PW / 2 * reveal - 6, -PH, PW / 2 * reveal + 6, PH))
        rr = lf.skia.RRect.MakeRectXY(lf.skia.Rect(-PW / 2, -PH / 2, PW / 2, PH / 2), PH / 2, PH / 2)
        if press > 0:
            c.drawRRect(rr, lf.fill_paint(lf.GOLD, 0.95 * a * press))
        c.drawRRect(rr, lf.stroke_paint(lf.GOLD_HI, a, 3))
        ink = tuple(int(lerp(g, b_, press)) for g, b_ in zip(lf.GOLD_HI, lf.BG))
        label, track = "SUBSCRIBE", 9
        total = sum(f_label.measureText(ch) + track for ch in label) - track
        x = -total / 2
        for ch in label:
            glow_text(c, ch, x, 11, f_label, ink, a, glow=0.4 * (1 - press))
            x += f_label.measureText(ch) + track
        c.restore()
        ring = 14 * math.sin((t - t_sub) * 22) * math.exp(-(t - t_sub) * 3.2) if t > t_sub else 0
        c.save()
        c.translate(PW / 2 + 78, -4)
        c.rotate(ring)
        bell.draw(c, ease_in_out(prog(t, t_c1 + 0.15, 0.6)), rgb=lf.GOLD_HI, width=3.5, a=a, pen=False)
        c.restore()
        c.restore()
        lf.sparks(c, t, t_sub, PX, PY, n=18, seed=11, spread=240)

    def draw_i(c, t):
        head_out = prog(t, t_s12 - 0.15, 0.3)
        kinetic(c, T.w("s11", gold=("three", "rules")), t, 960, 165, f_mid, max_w=1560, underline=True,
                alpha=1 - head_out)
        focus = prog(t, t_third - 0.1, 0.4)
        for k, (x, numeral) in enumerate(zip(xs, ("I", "II", "III"))):
            deal = prog(t, i0 + 0.2 + 0.12 * k, 0.55)
            if deal <= 0:
                continue
            fl = prog(t, t_three + 0.14 * k, 0.5)        # 0 = face down, 1 = face up
            is3 = k == 2
            sx = max(0.02, abs(math.cos(math.pi * ease_in_out(fl))))
            sc = 1 + (0.07 * focus if is3 else 0)
            shake = (7 * math.sin(t * 60) * math.exp(-(t - t_never) * 4)) if (is3 and t > t_never) else 0
            c.save()
            c.translate(x + shake, CY + (1 - ease_out(deal)) * 380)
            c.rotate((1 - ease_back(deal, 1.4)) * (k - 1) * 9)
            c.scale(sx * sc, sc)
            if fl < 0.5:
                da = clamp(deal * 2.5)
                card(c, -CW / 2, -CH / 2, CW, CH, a=da)
                inset = lf.skia.RRect.MakeRectXY(lf.skia.Rect(-CW / 2 + 26, -CH / 2 + 26, CW / 2 - 26, CH / 2 - 26), 14, 14)
                c.drawRRect(inset, lf.stroke_paint(lf.GOLD, 0.55 * da, 2))
                dm = lf.skia.Path()
                dm.moveTo(0, -70); dm.lineTo(52, 0); dm.lineTo(0, 70); dm.lineTo(-52, 0); dm.close()
                c.drawPath(dm, lf.stroke_paint(lf.GOLD_HI, 0.8 * da, 3))
                c.drawCircle(0, 0, 9, lf.fill_paint(lf.GOLD_HI, 0.8 * da))
                c.restore()
                continue
            alpha = 1 if is3 else 1 - 0.6 * focus
            card(c, -CW / 2, -CH / 2, CW, CH, a=alpha, border=lf.GOLD_HI if (is3 and focus > 0) else None,
                 glow=focus if is3 else 0)
            glow_text(c, numeral, 0, -45, f_numeral, lf.GOLD_HI, alpha, glow=0.7, align="center")
            glow_text(c, "R U L E", 0, 45, f_label, lf.DIM, alpha, align="center")
            for j, ww in enumerate((240, 170)):
                rr = lf.skia.RRect.MakeRectXY(lf.skia.Rect(-ww / 2, 100 + j * 36, ww / 2, 117 + j * 36), 8, 8)
                c.drawRRect(rr, lf.fill_paint(lf.DIM, 0.3 * alpha, blur=4))
            if is3:
                lk = prog(t, t_third + 0.05, 0.3)
                if lk > 0:
                    lock_icon(c, 0, -CH / 2 - 4, s=ease_back(lk, 2.5) * 1.15, a=clamp(lk * 2))
            c.restore()
        lf.sparks(c, t, t_third + 0.1, xs[2], CY - CH / 2, n=24, seed=8, spread=260)
        s12_a = (1 - prog(t, t_c1 - 0.3, 0.3)) if has_cta else 1.0
        kinetic(c, T.w("s12", gold=("never", "change.")), t, 960, 920, f_mid, max_w=1560, style="rise",
                alpha=s12_a)
        if has_cta:
            kinetic(c, T.w("cta_01", gold=("subscribe.",)), t, 960, 920, f_mid, max_w=1560, style="rise",
                    alpha=1 - prog(t, t_c2 - 0.25, 0.25))
            kinetic(c, T.w("cta_02", gold=("win", "it.")), t, 960, 920, f_mid, max_w=1560, style="rise",
                    alpha=1 - prog(t, t_c2e + 0.05, 0.3))
            draw_cta(c, t)

    scenes.append(Scene("I", i0, b_ij, draw_i, "light", {"kind": "still", "amount": 0}))
    transitions.append({"kind": "iris_lock", "at": b_ij, "dur": 0.9, "pos": (xs[2], CY - CH / 2 + 10)})
    cue(b_ij - 0.4, "riser", 0.6)

    # ===================================================================== J · dark
    j0 = b_ij
    end = T.duration + 1.6 if end_at is None else end_at
    line_d = lf.Drawing().add([(540, 615), (1380, 615)])
    cue(j0 + 0.3, "shimmer", 0.6)
    cue(j0 + 0.75, "boom", 0.75)
    punches.append((j0 + 0.75, 0.03))

    def draw_j(c, t):
        line_d.draw(c, ease_in_out(prog(t, j0 + 0.2, 1.0)), width=3.5)
        kk = ease_out(prog(t, j0 + 0.5, 1.2))
        label = "CHAPTER I"
        track = lerp(40, 14, kk)
        total = sum(f_label.measureText(ch) + track for ch in label) - track
        x = 960 - total / 2
        for ch in label:
            glow_text(c, ch, x, 455, f_label, lf.DIM, kk)
            x += f_label.measureText(ch) + track
        r = ease_in_out(prog(t, j0 + 0.75, 0.8))
        if r > 0:
            half = f_title.measureText("The Enemy") / 2 + 30
            c.save()
            c.clipRect(lf.skia.Rect(960 - half * r, 380, 960 + half * r, 640))
            glow_text(c, "The Enemy", 960, 580, f_title, lf.GOLD_HI, 1.0, glow=0.9, align="center")
            c.restore()
        lf.flash(c, t, j0 + 0.75, 960, 540, 0.7)
        kinetic(c, T.w("s13"), t, 960, 745, font(newsreader(500, 36), 44), max_w=1400, style="blur")

    scenes.append(Scene("J", j0, end, draw_j, "dark", {"kind": "push", "amount": 0.035}))
    return {"scenes": scenes, "cues": sorted(cues), "end": end, "transitions": transitions, "punches": punches}
