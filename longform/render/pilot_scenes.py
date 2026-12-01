"""Scenes of the pilot (cold open). Every scene is a function of absolute time.

build(narr_dir) reads the narration's line timings and word timings and returns
the scene list plus the sound-effect cues, so the same code re-times itself to
any voice.
"""

from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass
from pathlib import Path

import art
import lf
from lf import (DIM, GOLD, GOLD_HI, TEXT, W, Word, card, clamp, ease_back, ease_in_out, ease_out, fell, glow_text,
                kinetic, lerp, light_point, lock_icon, newsreader, pill, prog)


@dataclass
class Scene:
    name: str
    start: float
    end: float
    draw: callable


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
            else:  # fall back to spreading the line's time by word length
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
        out = []
        for i, wd in enumerate(self.words[lid]):
            if only is not None and i not in only:
                continue
            out.append(Word(wd.text, wd.start, wd.end, _norm(wd.text) in {_norm(g) for g in gold}))
        return out

    def at(self, lid, token):
        for wd in self.words[lid]:
            if _norm(wd.text) == _norm(token):
                return wd.start
        return self.lines[lid]["start"]


def slam(c, s, t, t0, x, y, font, rgb=GOLD_HI, glow=1.0, a=1.0):
    k = prog(t, t0 - 0.02, 0.22)
    if k <= 0:
        return
    sc = lerp(1.55, 1.0, ease_out(k))
    shake = 9 * math.exp(-(t - t0) * 7) * math.sin((t - t0) * 70) if t > t0 else 0
    c.save()
    c.translate(x + shake, y - font.getSize() * 0.3)
    c.scale(sc, sc)
    glow_text(c, s, 0, font.getSize() * 0.3, font, rgb, a * clamp(k * 2.5), glow=glow, align="center")
    c.restore()


def build(narr_dir: Path, script: dict):
    T = Timing(narr_dir, script)
    L = T.line
    cues: list[tuple[float, str, float]] = []
    cue = lambda t, kind, gain=1.0: cues.append((t, kind, gain))  # noqa: E731

    f_big = lf.skia.Font(newsreader(600, 72), 96)
    f_slam = lf.skia.Font(newsreader(800, 72), 210)
    f_body = lf.skia.Font(newsreader(500, 48), 62)
    f_mid = lf.skia.Font(newsreader(500, 36), 52)
    f_small = lf.skia.Font(newsreader(500, 18), 32)
    f_label = lf.skia.Font(newsreader(650, 18), 28)
    f_chip = lf.skia.Font(newsreader(600, 36), 46)
    f_bubble = lf.skia.Font(newsreader(600, 36), 44)
    f_quote = lf.skia.Font(fell(True), 64)
    f_name = lf.skia.Font(fell(False), 74)
    f_year = lf.skia.Font(fell(False), 240)
    f_numeral = lf.skia.Font(fell(False), 150)
    f_title = lf.skia.Font(fell(False), 150)
    f_pan = lf.skia.Font(fell(True), 46)

    bed, clock = art.bed_scene()
    crown = art.laurel_on_head()
    column = art.ionic_column()
    wreath = art.laurel_wreath(960, 480, 340)
    book = art.open_book()
    writing = art.handwriting(990, 470, 300, lines=6)

    scenes: list[Scene] = []

    # A · discipline -------------------------------------------------------
    t_disc = T.at("s01", "discipline.")
    t_s2 = L("s02")["start"]
    t_suffer = T.at("s02", "suffer.")
    cue(t_disc, "boom", 1.0)
    cue(t_s2 - 0.05, "whoosh", 0.6)
    cue(t_suffer, "boom", 0.8)

    def draw_a_wrapped(c, t):
        out = prog(t, t_s2 - 0.1, 0.35)
        c.saveLayerAlpha(None, int(255 * (1 - out)))
        kinetic(c, T.w("s01", only=range(0, 3)), t, 960, 430, f_big)
        c.restore()
        if t >= t_disc - 0.05:
            k = ease_in_out(prog(t, t_s2 - 0.1, 0.6))
            y = lerp(640, 330, k)
            sc = lerp(1.0, 0.5, k)
            c.save()
            c.translate(960, y)
            c.scale(sc, sc)
            c.translate(-960, -y)
            slam(c, "discipline.", t, t_disc, 960, y, f_slam, a=lerp(1, 0.45, k))
            strike = ease_out(prog(t, t_s2 + 0.05, 0.35))
            if strike > 0:
                half = f_slam.measureText("discipline.") / 2
                c.drawLine(960 - half, y - 62, 960 - half + 2 * half * strike, y - 62, lf.stroke_paint(TEXT, 0.95, 10))
            c.restore()
        kinetic(c, T.w("s02", only=range(0, 5)), t, 960, 600, f_big)
        slam(c, "suffer.", t, t_suffer, 960, 810, f_slam)

    scenes.append(Scene("A", 0.0, L("s03")["start"] - 0.35, draw_a_wrapped))

    # B · the negotiation --------------------------------------------------
    b0 = L("s03")["start"] - 0.35
    t_neg = T.at("s03", "negotiate")
    t_s4 = L("s04")["start"]
    chip_words = [("Five more minutes.", T.at("s04", "Five"), 560), ("Tomorrow.", T.at("s04", "Tomorrow."), 690),
                  ("Next week.", T.at("s04", "Next"), 820)]
    cue(b0 + 0.05, "shimmer", 0.5)
    cue(b0 + 1.25, "alarm", 0.7)
    cue(t_neg + 0.15, "pop", 0.8)
    cue(t_neg + 0.6, "pop", 0.6)
    for _, tw, _ in chip_words:
        cue(tw, "pop", 1.0)

    def draw_b(c, t):
        p_bed = ease_out(prog(t, b0 + 0.05, 1.1))
        bed.draw(c, p_bed, width=4.5)
        p_clock = ease_out(prog(t, b0 + 0.9, 0.5))
        ring = prog(t, b0 + 1.25, 0.05) * (1 - prog(t, t_neg, 0.4))
        c.save()
        if ring > 0:
            c.translate(math.sin(t * 90) * 4 * ring, 0)
        clock.draw(c, p_clock, width=4.5)
        c.restore()
        if ring > 0:
            for k in range(2):
                r = 62 + k * 16
                pts = lf.arc(1125, 592, r, -60, -20, 10)
                pts2 = lf.arc(1125, 592, r, 200, 240, 10)
                for pp in (pts, pts2):
                    path = lf.skia.Path()
                    path.moveTo(*pp[0])
                    for q in pp[1:]:
                        path.lineTo(*q)
                    c.drawPath(path, lf.stroke_paint(GOLD_HI, 0.8 * ring * (0.5 + 0.5 * math.sin(t * 30 + k)), 3.5))
        dim = 1 - 0.45 * prog(t, t_s4 - 0.1, 0.4)
        c.saveLayerAlpha(None, int(255 * dim))
        kinetic(c, T.w("s03", gold=("negotiate",)), t, 1440, 300, f_body, max_w=700)
        c.restore()
        bubbles_out = 1 - prog(t, t_s4 - 0.1, 0.3)
        for i, (txt, gold, x, y, tail) in enumerate((("Get up.", True, 520, 420, "left"), ("Not yet.", False, 760, 330, "right"))):
            k = prog(t, t_neg + 0.15 + 0.45 * i, 0.25)
            if k > 0 and bubbles_out > 0:
                lf.bubble(c, x, y, txt, f_bubble, a=bubbles_out * clamp(k * 2), scale=ease_back(k), tail=tail, gold=gold)
        for txt, tw, y in chip_words:
            k = prog(t, tw - 0.03, 0.28)
            if k > 0:
                pill(c, 1440, y, txt, f_chip, a=clamp(k * 2), scale=ease_back(k, 2.4), gold=(txt == "Next week."))

    scenes.append(Scene("B", b0, L("s05")["start"] - 0.35, draw_b))

    # C · the scale --------------------------------------------------------
    c0 = L("s05")["start"] - 0.35
    t_win = T.at("s05", "win")
    t_lose = T.at("s05", "lose")
    cue(c0 + 0.05, "whoosh", 0.5)
    cue(t_win + 0.1, "thud", 0.7)
    cue(t_lose, "shimmer", 0.8)

    import random

    rnd = random.Random(11)
    specks = [(rnd.uniform(-170, 170), rnd.uniform(-30, 20), rnd.uniform(0.6, 1.4), rnd.uniform(0, 1)) for _ in range(90)]

    def draw_c(c, t):
        tilt = lerp(0, -9, ease_in_out(prog(t, t_win, 0.9))) + lerp(0, -7, ease_in_out(prog(t, t_lose, 0.9)))
        frame, left, right = art.balance(960, 470, 700, tilt)
        frame.draw(c, ease_out(prog(t, c0 + 0.05, 1.0)), width=4.5)
        a_lab = prog(t, c0 + 0.8, 0.4)
        glow_text(c, "comfort", left[0], left[1] - 18, f_pan, TEXT, a_lab, align="center")
        fade = prog(t, t_lose, 1.0)
        glow_text(c, "who you could be", right[0], right[1] - 18, f_pan, GOLD_HI, a_lab * (1 - 0.8 * fade), glow=0.8, align="center")
        if fade > 0:
            for dx, dy, s, ph in specks:
                life = clamp(fade * 1.4 - ph * 0.4)
                if 0 < life < 1:
                    x = right[0] + dx + math.sin(t * 3 + ph * 9) * 10
                    y = right[1] - 30 + dy - life * 220
                    c.drawCircle(x, y, 2.2 * s, lf.fill_paint(GOLD_HI, (1 - life) * 0.9, blur=1.5))
        kinetic(c, T.w("s05", gold=("lose",)), t, 960, 175, f_mid, max_w=1500)

    scenes.append(Scene("C", c0, L("s06")["start"] - 0.35, draw_c))

    # D · the column and the year -------------------------------------------
    d0 = L("s06")["start"] - 0.35
    cue(d0 + 0.05, "shimmer", 0.9)
    cue(d0 + 0.5, "ticks", 0.7)
    cue(d0 + 2.7, "boom", 0.5)

    def draw_d(c, t):
        column.draw(c, ease_in_out(prog(t, d0 + 0.05, 3.4)), width=4.0)
        k = ease_in_out(prog(t, d0 + 0.5, 2.2))
        year = int(round(lerp(2026, 170, k)))
        a = prog(t, d0 + 0.3, 0.3)
        glow_text(c, f"{year}", 1380, 520, f_year, GOLD_HI, a, glow=0.9, align="center")
        ad = prog(t, d0 + 2.7, 0.4)
        glow_text(c, "AD", 1380 + f_year.measureText(f"{year}") / 2 + 24, 520, f_mid, GOLD, ad)
        glow_text(c, "years ago" if k < 1 else "", 1380, 590, f_small, DIM, a * (1 - ad))
        kinetic(c, T.w("s06", gold=("same", "war.")), t, 1380, 760, f_mid, max_w=880)

    scenes.append(Scene("D", d0, L("s07")["start"] - 0.35, draw_d))

    # E · the emperor ------------------------------------------------------
    e0 = L("s07")["start"] - 0.35
    t_name = T.at("s07", "Marcus")
    cue(e0 + 0.05, "shimmer", 0.8)
    cue(t_name, "boom", 0.6)

    def draw_e(c, t):
        wreath.draw(c, ease_in_out(prog(t, e0 + 0.05, 2.2)), width=3.6)
        k = prog(t, t_name - 0.1, 0.9)
        track = 9
        for row, (word, y) in enumerate((("MARCUS", 445), ("AURELIUS", 548))):
            total = sum(f_name.measureText(ch) + track for ch in word) - track
            x = 960 - total / 2
            for i, ch in enumerate(word):
                kk = clamp(k * 14 / 5 - (i + row * 6) / 5)
                if kk > 0:
                    glow_text(c, ch, x, y + (1 - ease_out(kk)) * 20, f_name, TEXT, ease_out(kk))
                x += f_name.measureText(ch) + track
        glow_text(c, "Emperor of Rome  ·  AD 161–180", 960, 612, f_small, GOLD, prog(t, t_name + 0.7, 0.5), align="center")
        kinetic(c, T.w("s07", gold=("most", "powerful", "empire")), t, 960, 925, f_mid, max_w=1500)

    scenes.append(Scene("E", e0, L("s08")["start"] - 0.35, draw_e))

    # F · same war, same bed -----------------------------------------------
    f0 = L("s08")["start"] - 0.35
    cue(f0 + 0.1, "whoosh", 0.5)
    cue(f0 + 0.5, "alarm", 0.6)
    cue(T.at("s08", "bed."), "pop", 0.7)

    def draw_f(c, t):
        a = prog(t, f0, 0.3)
        c.saveLayerAlpha(None, int(255 * a))
        bed.draw(c, 1.0, width=4.5, pen=False)
        clock.draw(c, 1.0, width=4.5, pen=False)
        c.restore()
        crown.draw(c, ease_out(prog(t, f0 + 0.2, 0.9)), width=3.5)
        ring = prog(t, f0 + 0.5, 0.05) * (1 - prog(t, f0 + 1.8, 0.4))
        if ring > 0:
            for k in range(2):
                r = 62 + k * 16
                for pp in (lf.arc(1125, 592, r, -60, -20, 10), lf.arc(1125, 592, r, 200, 240, 10)):
                    path = lf.skia.Path()
                    path.moveTo(*pp[0])
                    for q in pp[1:]:
                        path.lineTo(*q)
                    c.drawPath(path, lf.stroke_paint(GOLD_HI, 0.8 * ring, 3.5))
        glow_text(c, "AD 170", 1440, 200, f_label, GOLD, prog(t, f0 + 0.3, 0.4), align="center")
        kinetic(c, T.w("s08", gold=("out", "of", "bed.")), t, 1440, 330, f_body, max_w=700)

    scenes.append(Scene("F", f0, L("s09")["start"] - 0.35, draw_f))

    # G · the journal ------------------------------------------------------
    g0 = L("s09")["start"] - 0.35
    g_end = L("s10")["start"] - 0.35
    cue(g0 + 0.05, "paper", 0.8)
    cue(g0 + 1.0, "scribble", 0.6)

    def draw_g(c, t):
        book.draw(c, ease_out(prog(t, g0 + 0.05, 1.0)), width=4.0)
        writing.draw(c, prog(t, g0 + 1.0, max(0.5, g_end - g0 - 1.2)), width=2.6, glow=0.6)
        glow_text(c, "To Himself", 700, 600, lf.skia.Font(fell(True), 70), GOLD_HI, prog(t, T.at("s09", "journal.") - 0.2, 0.5), glow=0.6, align="center")
        glow_text(c, "the book we now call Meditations", 700, 650, f_small, DIM, prog(t, T.at("s09", "journal.") + 0.2, 0.5), align="center")
        kinetic(c, T.w("s09", gold=("private", "journal.")), t, 960, 910, f_mid, max_w=1500)

    scenes.append(Scene("G", g0, g_end, draw_g))

    # H · the quote --------------------------------------------------------
    h0 = g_end
    words10 = T.w("s10", gold=("work", "of", "a", "human", "being."))
    t_last = words10[-1].end
    cue(h0 + 0.1, "swell", 0.8)

    def draw_h(c, t):
        a = prog(t, h0 + 0.05, 0.6)
        glow_text(c, "“", 300, 420, lf.skia.Font(fell(False), 300), GOLD, a * 0.55, glow=0.5)
        kinetic(c, words10, t, 960, 500, f_quote, max_w=1300, rise=14)
        cit = prog(t, t_last + 0.2, 0.6)
        glow_text(c, "Marcus Aurelius, Meditations V.1  ·  translated by George Long (1862)", 960, 790, f_small, DIM, cit, align="center")

    scenes.append(Scene("H", h0, L("s11")["start"] - 0.35, draw_h))

    # I · three rules ------------------------------------------------------
    i0 = L("s11")["start"] - 0.35
    t_three = T.at("s11", "three")
    t_s12 = L("s12")["start"]
    t_third = T.at("s12", "third")
    t_never = T.at("s12", "never")
    for k in range(3):
        cue(t_three + 0.12 * k, "whoosh", 0.45)
    cue(t_third + 0.1, "lock", 1.0)
    cue(t_never, "boom", 0.8)
    xs = (560, 960, 1360)

    def draw_i(c, t):
        head_out = prog(t, t_s12 - 0.15, 0.3)
        c.saveLayerAlpha(None, int(255 * (1 - head_out)))
        kinetic(c, T.w("s11", gold=("three", "rules")), t, 960, 175, f_mid, max_w=1500)
        c.restore()
        for k, (x, numeral) in enumerate(zip(xs, ("I", "II", "III"))):
            kk = ease_out(prog(t, t_three + 0.12 * k, 0.45))
            if kk <= 0:
                continue
            is3 = k == 2
            focus = prog(t, t_third - 0.1, 0.4)
            alpha = kk * (1 - 0.62 * focus if not is3 else 1)
            sc = 1 + (0.06 * focus if is3 else 0)
            shake = (6 * math.sin(t * 60) * math.exp(-(t - t_never) * 4)) if (is3 and t > t_never) else 0
            w_, h_ = 340, 430
            c.save()
            c.translate(x + shake, 545 + (1 - kk) * 120)
            c.scale(sc, sc)
            card(c, -w_ / 2, -h_ / 2, w_, h_, a=alpha, border=GOLD_HI if (is3 and focus > 0) else GOLD, glow=focus if is3 else 0)
            glow_text(c, numeral, 0, -40, f_numeral, GOLD_HI, alpha, glow=0.7, align="center")
            glow_text(c, "R U L E", 0, 40, f_label, DIM, alpha, align="center")
            for j, ww in enumerate((220, 160)):
                rr = lf.skia.RRect.MakeRectXY(lf.skia.Rect(-ww / 2, 90 + j * 34, ww / 2, 106 + j * 34), 8, 8)
                c.drawRRect(rr, lf.fill_paint(DIM, 0.28 * alpha, blur=4))
            if is3:
                lk = prog(t, t_third + 0.05, 0.3)
                if lk > 0:
                    lock_icon(c, 0, -h_ / 2 - 4, s=ease_back(lk, 2.5) * 1.1, a=clamp(lk * 2))
            c.restore()
        kinetic(c, T.w("s12", gold=("never", "change.")), t, 960, 900, f_mid, max_w=1500)

    scenes.append(Scene("I", i0, L("s13")["start"] - 0.35, draw_i))

    # J · chapter one ------------------------------------------------------
    j0 = L("s13")["start"] - 0.35
    end = T.duration + 1.6
    line_d = lf.Drawing().add([(560, 610), (1360, 610)])
    cue(j0 + 0.05, "shimmer", 0.6)
    cue(j0 + 0.7, "boom", 0.7)

    def draw_j(c, t):
        line_d.draw(c, ease_in_out(prog(t, j0 + 0.05, 1.0)), width=3)
        glow_text(c, "C H A P T E R   I", 960, 450, f_label, DIM, prog(t, j0 + 0.4, 0.5), align="center")
        k = ease_out(prog(t, j0 + 0.6, 0.7))
        glow_text(c, "The Enemy", 960, 575 + (1 - k) * 24, f_title, GOLD_HI, k, glow=0.9, align="center")
        kinetic(c, T.w("s13"), t, 960, 740, lf.skia.Font(newsreader(500, 36), 42), max_w=1400)

    scenes.append(Scene("J", j0, end, draw_j))
    return scenes, sorted(cues), end
