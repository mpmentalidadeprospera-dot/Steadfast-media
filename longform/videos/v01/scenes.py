"""Long-form #1 — The 3 Rules Marcus Aurelius Used to Get Out of Bed.

Intro = the pilot (scenes A-J). Chapters I-IV and the close are built from the
library (render/lib.py) and the line art in render/art.py. Themes alternate by
block (dark: hooks, quotes, payoffs; parchment: explanations), every transition
is chosen to differ from its neighbours, and no shot holds a static frame.
"""

from __future__ import annotations

import math
from pathlib import Path

import art
import lf
import lib
import pilot_scenes
from lf import clamp, ease_back, ease_in_out, ease_out, glow_text, lerp, prog
from lib import F, Shot, quote_shot, rule_card


def build(narr_dir: Path, script: dict):
    T = pilot_scenes.Timing(narr_dir, script)
    L = T.line
    at = T.at

    def b(lid):  # boundary just before a line starts
        return L(lid)["start"] - 0.35

    intro = pilot_scenes.build(narr_dir, script, end_at=b("c1_01"))
    scenes = list(intro["scenes"])
    transitions = list(intro["transitions"])
    cues = list(intro["cues"])
    punches = list(intro["punches"])

    def cue(t, kind, gain=1.0):
        cues.append((round(t, 3), kind, gain))

    def link(kind, at_t, dur=0.7, **kw):
        transitions.append({"kind": kind, "at": at_t, "dur": dur, **kw})
        cue(at_t - dur / 2, {"flash_reveal": "flash", "zoom_through": "whoosh", "iris": "riser", "light_sweep": "shimmer",
                             "split": "whoosh", "blur_dissolve": "swell", "ink_spread": "ink", "iris_lock": "riser"}[kind], 0.6)

    def add(shot):
        scenes.append(shot.scene())

    pf = art.pillow_face(620, 600, 1.15)

    # ============================================================ CHAPTER I · The Enemy
    link("light_sweep", b("c1_01"), 0.8)          # pilot J (chapter title) -> chapter I

    # I1 · parchment: the voice is a pillow, and it sounds kind
    s0, s1 = b("c1_01"), b("c1_06")
    sh = Shot(T, "I1", s0, s1, "light", {"kind": "drift", "amount": -18})
    breathe = lambda c, t, s0=s0, s1=s1: (c.translate(620, 600), c.scale(1 + 0.012 * math.sin(t * 2.4), 1 + 0.018 * math.sin(t * 2.4)),
                            c.translate(-620, -600))
    sh.art(pf["body"], s0 + 0.1, 1.4, width=5, xform=breathe)
    sh.art(pf["eyes"], s0 + 1.3, 0.5, width=4.5, pen=False, xform=breathe)
    sh.art(pf["smile"], s0 + 1.6, 0.5, width=4.5, pen=False, xform=breathe)
    sh.text("c1_01", 960, 175, "mid", style="blur", out=L("c1_04")["start"] - 0.2)
    sh.text("c1_02", 1420, 470, "mid", max_w=780, out=L("c1_04")["start"] - 0.2)
    sh.text("c1_03", 1420, 640, "big", gold=("reasonable.",), style="rise", out=L("c1_04")["start"] - 0.2)
    t_never, t_notyet = at("c1_04", "never."), at("c1_04", "not")
    sh.bubble("never.", t_never, 1080, 330, tail="left", strike_at=t_never + 0.45, out=L("c1_05")["start"] + 0.2)
    sh.bubble("not yet.", t_notyet, 1120, 420, tail="left", gold=True, out=L("c1_05")["start"] + 0.2)
    for i, (s_, tok) in enumerate((("You slept badly.", "badly."), ("Ten more minutes.", "ten"), ("Train tonight instead.", "train"))):
        sh.chip(s_, at("c1_05", tok) - 0.15, 1430, 320 + i * 150, gold=(i == 1), wob=0.02)
    cue(s0 + 0.2, "scribble", 0.4)
    cue(at("c1_03", "reasonable."), "pop", 0.8)
    cue(t_never, "pop", 0.7)
    cue(t_notyet, "pop", 0.7)
    for tok in ("badly.", "ten", "train"):
        cue(at("c1_05", tok) - 0.15, "pop", 0.8)
    add(sh)
    link("iris", s1, 0.8, pos=(620, 600))

    # I2 · dark: kindness is the weapon; the mask slips
    s0, s1 = s1, b("c1_09")
    sh = Shot(T, "I2", s0, s1, "dark", {"kind": "push", "amount": 0.05})
    pf2 = art.pillow_face(960, 560, 1.35)
    t_enemy = at("c1_08", "enemy")
    t_side = at("c1_08", "side.")
    sh.art(pf2["body"], s0, 0.01, width=5, pen=False)
    sh.art(pf2["eyes"], s0, 0.01, width=4.5, pen=False, out=t_enemy)
    sh.art(pf2["smile"], s0, 0.01, width=4.5, pen=False, out=t_enemy)
    sh.art(pf2["slits"], t_enemy + 0.1, 0.35, width=5, pen=False)
    sh.art(pf2["frown"], t_enemy + 0.1, 0.35, width=5, pen=False)
    sh.text("c1_06", 960, 175, "mid", gold=("kindness.",), out=L("c1_08")["start"] - 0.1)
    sh.text("c1_07", 960, 880, "big", gold=("wins.",), style="rise", out=L("c1_08")["start"] - 0.1)
    sh.text("c1_08", 960, 175, "mid", only=range(0, 8), gold=("enemy",))
    sh.slam("on your side.", t_side - 0.25, 960, 930, size="huge")
    cue(t_enemy + 0.1, "thud", 0.9)
    cue(t_side - 0.25, "boom", 0.9)
    punches += [(t_enemy + 0.1, 0.04), (t_side - 0.25, 0.05)]
    add(sh)
    link("split", s1, 0.8)

    # I3 · parchment: the Danube frontier, a tent, a lamp
    s0, s1 = s1, b("c1_13")
    sh = Shot(T, "I3", s0, s1, "light", {"kind": "push", "amount": 0.06})
    rm = art.river_map(140, 1780, 800)
    tent = art.tent_with_lamp(1180, 520, 0.62)
    sh.art(rm["river"], s0 + 0.1, 2.2, width=4)
    sh.art(rm["limes"], s0 + 1.2, 1.4, width=3, pen=False)
    sh.art(rm["forts"], s0 + 2.0, 0.9, width=3, pen=False)
    t_danube = at("c1_11", "Danube")
    sh.label("D A N U B E", t_danube, 520, 940, "label", rgb=lf.GOLD)
    sh.art(tent["tent"], at("c1_11", "army") - 0.2, 1.6, width=4)
    sh.art(tent["lamp"], at("c1_11", "army") + 1.2, 0.5, width=3.5, pen=False)
    fx, fy = tent["flame_xy"]
    sh.glow_spot(fx, fy, 120, at("c1_11", "army") + 1.5, strength=0.55)
    sh.text("c1_09", 960, 170, "mid", out=L("c1_10")["start"] - 0.1)
    sh.text("c1_10", 960, 170, "mid", gold=("exact", "words."), out=L("c1_11")["start"] - 0.1)
    sh.text("c1_11", 960, 200, "mid", gold=("Danube", "frontier,"), max_w=1500, out=L("c1_12")["start"] - 0.1)
    sh.text("c1_12", 960, 200, "mid", gold=("line", "by", "line."), max_w=1500)
    hw = art.handwriting(330, 420, 420, lines=5, gap=44, seed=9)
    sh.art(hw, L("c1_12")["start"] + 0.3, max(0.8, s1 - L("c1_12")["start"] - 0.5), width=2.5, glow=0.5)
    cue(s0 + 0.2, "scribble", 0.4)
    cue(at("c1_11", "army"), "paper", 0.5)
    cue(L("c1_12")["start"] + 0.3, "scribble", 0.6)
    add(sh)
    link("ink_spread", s1, 0.85, pos_ref={"xy": (fx, fy)})

    # I4 · dark: the journal, his line and the voice's answer
    s0, s1 = s1, b("c1_16")
    sh = Shot(T, "I4", s0, s1, "dark", {"kind": "push", "amount": 0.035})
    book = art.open_book(960, 360, 860, 560)
    sh.art(book, s0 + 0.05, 0.9, width=4)
    sh.text("c1_13", 960, 170, "mid", only=range(0, 2), style="blur", out=L("c1_14")["start"])
    sh.typed("c1_13", 690, 560, "hand", max_w=430, only=range(3, 13))
    sh.text("c1_14", 960, 170, "mid", style="blur", out=L("c1_15")["start"] - 0.05)
    words15 = lib.smart(T.w("c1_15"))

    def voice_hand(c, t, s0=s0, s1=s1):
        k = prog(t, words15[0].start, 0.2)
        if k <= 0:
            return
        c.save()
        c.translate(1235, 600)
        c.rotate(-4 + 0.6 * math.sin(t * 1.3))
        c.translate(-1235, -600)
        lf.typewriter(c, words15, t, 1235, 600, F("voice"), max_w=440, rgb=lf.DIM, caret=False)
        c.restore()
    sh.add(voice_hand)
    cue(s0 + 0.1, "page", 0.7)
    cue(words15[0].start, "scribble", 0.7)
    add(sh)
    link("zoom_through", s1, 0.6)

    # I5 · dark: five words, counted
    s0, s1 = s1, b("c1_18")
    sh = Shot(T, "I5", s0, s1, "dark", {"kind": "pull", "amount": 0.04})
    t_five = L("c1_16")["start"]
    five = ["But", "this", "is", "more", "pleasant."]
    fnt = F("big")
    xs, x = [], 960 - (sum(fnt.measureText(w) for w in five) + fnt.measureText(" ") * 4) / 2
    for w in five:
        xs.append(x)
        x += fnt.measureText(w) + fnt.measureText(" ")

    def count(c, t, s0=s0, s1=s1):
        for i, (w, x0) in enumerate(zip(five, xs)):
            k = prog(t, t_five + 0.12 * i, 0.25)
            on = k > 0
            glow_text(c, w, x0, 430, fnt, lf.GOLD_HI if on else lf.DIM, 0.35 + 0.65 * ease_out(k), glow=0.8 * k)
            if on:
                glow_text(c, str(i + 1), x0 + fnt.measureText(w) / 2, 300, F("label"), lf.GOLD, ease_out(k), align="center")
    sh.add(count)
    sh.slam("Five words.", t_five, 960, 690, size="huge")
    sh.text("c1_17", 960, 880, "mid", gold=("oldest", "excuse"), max_w=1500, style="rise")
    for i in range(5):
        cue(t_five + 0.12 * i, "ticks", 0.5)
    cue(t_five, "boom", 0.8)
    punches.append((t_five, 0.04))
    add(sh)
    link("light_sweep", s1, 0.8)

    # I6 · parchment: what he does not do, and the question
    s0, s1 = s1, b("c1_21")
    sh = Shot(T, "I6", s0, s1, "light", {"kind": "drift", "amount": 16})
    sh.text("c1_18", 960, 175, "mid", gold=("next.",))
    t_shout, t_weak = at("c1_19", "shout"), at("c1_19", "weak.")
    sh.chip("Shout at himself", t_shout - 0.2, 600, 420, strike_at=t_shout + 0.5, out=L("c1_20")["start"] + 1.0)
    sh.chip("Call himself weak", t_weak - 0.3, 600, 560, strike_at=t_weak + 0.3, out=L("c1_20")["start"] + 1.0)
    qm = art.question_mark(1460, 580, 1.15)
    t_q = at("c1_20", "question.")
    sh.art(qm, L("c1_20")["start"], 1.2, width=7)
    sh.text("c1_20", 960, 900, "big", gold=("question.",), style="rise", max_w=1700)
    cue(t_shout + 0.5, "scribble", 0.5)
    cue(t_weak + 0.3, "scribble", 0.5)
    cue(t_q, "pop", 0.9)
    add(sh)
    link("iris", s1, 0.8, pos=(1460, 600))

    # I7 · dark: the question turns, the first rule is promised
    s0, s1 = s1, b("c2_01")
    sh = Shot(T, "I7", s0, s1, "dark", {"kind": "push", "amount": 0.04})
    qm2 = art.question_mark(960, 470, 1.35)

    def spin(c, t, s0=s0, s1=s1):
        c.translate(960, 470)
        c.scale(math.cos((t - s0) * 1.4), 1)
        c.translate(-960, -470)
    sh.art(qm2, s0, 0.01, width=7, pen=False, xform=spin)
    sh.glow_spot(960, 470, 300, s0, strength=0.25)
    sh.text("c1_21", 960, 820, "mid", gold=("second", "rule."), out=L("c1_22")["start"] - 0.1)
    sh.text("c1_22", 960, 820, "mid", gold=("first", "rule"), max_w=1500, style="blur")
    add(sh)
    link("zoom_through", s1, 0.6)

    # ============================================================ CHAPTER II · Rule I
    s0, s1 = s1, b("c2_03")
    sh = rule_card(T, "R1", s0, s1, "I", at("c2_01", "one."), "c2_02", gold=("getting", "up", "for."))
    cue(s0 + 0.15, "flip", 0.5)
    cue(at("c2_01", "one."), "flip", 0.8)
    cue(at("c2_01", "one.") + 0.2, "spark", 0.7)
    add(sh)
    link("blur_dissolve", s1, 0.7)

    s0, s1 = s1, b("c2_05")
    sh = quote_shot(T, "R2", s0, s1, "c2_04", gold=("work", "of", "a", "human", "being.\""), intro="c2_03", y=520)
    add(sh)
    link("light_sweep", s1, 0.8)

    # R3 · parchment: an order cracks, a reason holds
    s0, s1 = s1, b("c2_11")
    sh = Shot(T, "R3", s0, s1, "light", {"kind": "push", "amount": 0.03})
    sh.text("c2_05", 960, 170, "mid", out=L("c2_06")["start"] - 0.05)
    sh.text("c2_06", 960, 170, "mid", gold=("for.",), out=L("c2_07")["start"] - 0.05)
    sh.text("c2_07", 960, 170, "mid", gold=("difference.",), out=L("c2_08")["start"] - 0.05)
    sh.text("c2_08", 960, 170, "mid", gold=("order,",), max_w=1600, out=L("c2_09")["start"] - 0.05)
    sh.text("c2_09", 960, 170, "mid", gold=("reason.",), max_w=1600, out=L("c2_10")["start"] - 0.05)
    t_argue = at("c2_08", "argue")

    def order(c, t, s0=s0, s1=s1):
        k = prog(t, L("c2_08")["start"], 0.4)
        if k <= 0:
            return
        hit = prog(t, t_argue, 0.15)
        shake = 9 * math.exp(-(t - t_argue) * 6) * math.sin((t - t_argue) * 60) if t > t_argue else 0
        x = 560 + shake
        lf.pill(c, x, 520, "“Get up.”", F("big"), a=clamp(k * 3), scale=ease_back(k, 2) if k < 1 else 1)
        glow_text(c, "an order", x, 640, F("label"), lf.DIM, clamp(k * 3), align="center")
        if hit > 0:
            crack = lf.Drawing().add([(x - 30, 455), (x - 5, 500), (x - 28, 525), (x + 4, 585)])
            crack.add([(x - 5, 500), (x + 30, 492)])
            crack.draw(c, ease_out(hit), rgb=lf.LINE, width=4, glow=0, pen=False)
    sh.add(order)

    def reason(c, t, s0=s0, s1=s1):
        k = prog(t, L("c2_09")["start"], 0.5)
        if k <= 0:
            return
        g = 0.3 + 0.7 * ease_out(prog(t, L("c2_10")["start"], 0.6))
        lf.card(c, 1130, 390, 520, 260, a=clamp(k * 3), border=lf.GOLD_HI, glow=g)
        glow_text(c, "“I'm getting up to…”", 1390, 535, F("hand"), lf.TEXT, clamp(k * 3), align="center")
        glow_text(c, "a reason", 1390, 700, F("label"), lf.GOLD, clamp(k * 3), align="center")
    sh.add(reason)
    sh.text("c2_10", 960, 880, "big", gold=("harder",), style="rise", max_w=1700)
    cue(L("c2_08")["start"], "pop", 0.8)
    cue(t_argue, "thud", 0.8)
    cue(L("c2_09")["start"], "pop", 0.8)
    punches.append((t_argue, 0.03))
    add(sh)
    link("iris", s1, 0.8, pos=(1390, 520))

    # R4 · dark: the hook, echoed
    s0, s1 = s1, b("c2_13")
    sh = Shot(T, "R4", s0, s1, "dark", {"kind": "push", "amount": 0.05})
    sh.text("c2_11", 960, 200, "mid", style="blur")
    t_disc, t_reason2 = at("c2_12", "discipline."), at("c2_12", "reason")
    sh.text("c2_12", 960, 520, "big", only=range(0, 4), style="rise")
    sh.text("c2_12", 960, 700, "big", only=range(4, 10), gold=("reason",), style="pop")
    sh.fx("flash", t_reason2, 960, 690, strength=0.7)
    sh.fx("sparks", t_reason2, 960, 690, n=30, seed=4, spread=480)
    cue(t_disc, "boom", 0.6)
    cue(t_reason2, "boom", 0.9)
    punches.append((t_reason2, 0.045))
    add(sh)
    link("zoom_through", s1, 0.6)

    # R5 · dark: the quote of the living things; each appears as it is named
    s0, s1 = s1, b("c2_15")
    sh = quote_shot(T, "R5", s0, s1, "c2_14", gold=("plants,", "birds,", "ants,", "spiders,", "bees"), size="quote_s",
                    y=540, max_w=1180, intro="c2_13")
    beasts = [("plants,", art.plant(250, 960, 1.3)), ("birds,", art.bird(560, 230, 0.9, 0.4)),
              ("ants,", art.ant(1560, 950, 1.6)), ("spiders,", art.spider_web(1680, 320, 170, 10, 6)),
              ("bees", art.bee(1640, 640, 1.6))]
    for tok, d in beasts:
        tw = at("c2_14", tok)
        sh.art(d, tw - 0.1, 0.9, width=3.5)
        cue(tw - 0.1, "shimmer", 0.35)
    add(sh)
    link("split", s1, 0.8)

    # R6 · parchment: the bee, the spider, and the man in bed
    s0, s1 = s1, b("c2_19")
    sh = Shot(T, "R6", s0, s1, "light", {"kind": "drift", "amount": -16})
    hc = art.honeycomb(520, 470, 64)
    sh.art(hc, s0 + 0.05, 1.0, width=4, out=L("c2_17")["start"] - 0.2)
    sh.add(lambda c, t, s0=s0, s1=s1: art.bee(470 + 60 * math.sin(t * 1.7), 330 + 20 * math.sin(t * 3.1), 1.3, wing=t * 6).draw(
        c, 1.0, width=3.5, pen=False, a=clamp(prog(t, s0 + 0.5, 0.4)) * lib.fade_out(t, L("c2_17")["start"] - 0.2)))
    web = art.spider_web(1400, 470, 230, 12, 8)
    sh.art(web, at("c2_16", "spider") - 0.3, 1.6, width=3, out=L("c2_17")["start"] - 0.2)
    sh.art(art.spider(1440, 440, 1.3), at("c2_16", "weaving.") - 0.2, 0.6, width=3, pen=False,
           out=L("c2_17")["start"] - 0.2)
    sh.text("c2_15", 520, 800, "mid", max_w=720, out=L("c2_17")["start"] - 0.2)
    sh.text("c2_16", 1400, 800, "mid", max_w=760, out=L("c2_17")["start"] - 0.2)
    sh.text("c2_17", 960, 400, "big", gold=("work",), max_w=1500, style="rise", out=L("c2_18")["start"] - 0.1)
    bed = art.bed_parts()

    def small_bed(c, t, s0=s0, s1=s1):
        k = prog(t, L("c2_18")["start"] - 0.2, 1.0)
        if k <= 0:
            return
        c.save()
        c.translate(960, 560)
        c.scale(0.7, 0.7)
        c.translate(-700, -640)
        for part in ("frame", "head", "blanket", "stand", "clock"):
            bed[part].draw(c, ease_out(k), width=6, pen=False)
        c.restore()
    sh.add(small_bed)
    sh.text("c2_18", 960, 900, "mid", gold=("debates",), max_w=1500, style="rise")
    cue(at("c2_16", "spider") - 0.3, "scribble", 0.5)
    cue(L("c2_18")["start"] - 0.2, "paper", 0.5)
    add(sh)
    link("blur_dissolve", s1, 0.7)

    # R7 · parchment: the sentence on a card
    s0, s1 = s1, b("c2_24")
    sh = Shot(T, "R7", s0, s1, "light", {"kind": "push", "amount": 0.04})
    sh.text("c2_19", 960, 170, "mid", gold=("rule", "one"), out=L("c2_20")["start"] - 0.05)
    sh.text("c2_20", 960, 170, "mid", only=range(0, 7), out=L("c2_21")["start"] - 0.05)

    def note(c, t, s0=s0, s1=s1):
        k = prog(t, L("c2_20")["start"], 0.5)
        if k <= 0:
            return
        c.save()
        c.translate(960, 520)
        c.rotate(-2.5)
        c.translate(-960, -520)
        lf.card(c, 560, 330, 800, 380, a=clamp(k * 3))
        c.drawLine(640, 610, 1280, 610, lf.stroke_paint(lf.DIM, 0.35 * clamp(k * 3), 2))
        hand = [lf.Word(w, at("c2_20", "Tomorrow") + 0.18 * i, at("c2_20", "Tomorrow") + 0.18 * i + 0.16)
                for i, w in enumerate(["Tomorrow", "I'm", "getting", "up", "to…"])]
        lf.typewriter(c, hand, t, 960, 470, F("hand"), max_w=720, caret=False)
        fills = [("write the first page.", at("c2_23", "Write")), ("train before work.", at("c2_23", "Train")),
                 ("finish the proposal.", at("c2_23", "Finish"))]
        for i, (s_, tf) in enumerate(fills):
            kk = prog(t, tf - 0.05, 0.35)
            nxt = fills[i + 1][1] if i + 1 < len(fills) else 1e9
            a = ease_out(kk) * (1 - ease_out(prog(t, nxt - 0.1, 0.2)))
            if a > 0:
                glow_text(c, s_, 960, 590 - (1 - ease_out(kk)) * 20, F("hand"), lf.GOLD_HI, a, glow=0.4, align="center")
        c.restore()
    sh.add(note)
    sh.text("c2_21", 960, 860, "mid", gold=("real.",), out=L("c2_22")["start"] - 0.05)
    t_prod = at("c2_22", "productive.\"") if any(w.text.startswith("productive") for w in T.w("c2_22")) else L("c2_22")["start"]
    sh.chip("be productive.", L("c2_22")["start"] - 0.05, 760, 860, strike_at=t_prod + 0.35, out=L("c2_23")["start"] - 0.05)
    sh.text("c2_22", 1250, 875, "mid", only=range(2, 6), gold=("name.",), max_w=600, out=L("c2_23")["start"] - 0.05)
    cue(L("c2_20")["start"], "paper", 0.6)
    cue(at("c2_20", "Tomorrow"), "scribble", 0.6)
    for tok in ("Write", "Train", "Finish"):
        cue(at("c2_23", tok), "scribble", 0.5)
    add(sh)
    link("zoom_through", s1, 0.6)

    # R8 · parchment: the alarm at six, the man at night and in the morning
    s0, s1 = s1, b("c2_28")
    sh = Shot(T, "R8", s0, s1, "light", {"kind": "drift", "amount": 18})

    def clock(c, t, s0=s0, s1=s1):
        k = prog(t, s0 + 0.05, 0.9)
        if k <= 0:
            return
        out = lib.fade_out(t, L("c2_27")["start"] - 0.2)
        if out <= 0:
            return
        cx, cy, r = 600, 520, 170
        lf.Drawing().add(lf.arc(cx, cy, r, 0, 360, 80)).draw(c, ease_out(k), width=6, a=out)
        for i in range(12):
            a_ = math.radians(i * 30)
            c.drawLine(cx + math.cos(a_) * (r - 22), cy + math.sin(a_) * (r - 22), cx + math.cos(a_) * (r - 8),
                       cy + math.sin(a_) * (r - 8), lf.stroke_paint(lf.LINE, out * ease_out(k), 4))
        c.drawLine(cx, cy, cx, cy - r * 0.6, lf.stroke_paint(lf.LINE, out * ease_out(k), 7))
        c.drawLine(cx, cy, cx, cy + r * 0.78, lf.stroke_paint(lf.GOLD_HI, out * ease_out(k), 4))
        lf.card(c, cx + 120, cy + 40, 260, 160, a=out * clamp(prog(t, L("c2_24")["start"], 0.4) * 3))
        glow_text(c, "Tomorrow I'm", cx + 250, cy + 105, F("small"), lf.TEXT, out * clamp(prog(t, L("c2_24")["start"], 0.4) * 3), align="center")
        glow_text(c, "getting up to…", cx + 250, cy + 150, F("small"), lf.TEXT, out * clamp(prog(t, L("c2_24")["start"], 0.4) * 3), align="center")
    sh.add(clock)
    sh.text("c2_24", 1350, 330, "mid", gold=("alarm.",), max_w=760, out=L("c2_25")["start"] - 0.05)
    sh.text("c2_25", 1350, 400, "mid", max_w=760, out=L("c2_27")["start"] - 0.2)
    sh.text("c2_26", 1350, 640, "mid", gold=("read",), max_w=760, out=L("c2_27")["start"] - 0.2)
    ms = art.moon_and_sun(960, 470, 470)
    sh.art(ms, L("c2_27")["start"], 1.2, width=4.5)
    t_night, t_morning = at("c2_27", "night,"), at("c2_27", "morning.")
    sh.label("at night", t_night, 490, 640, "label", rgb=lf.GOLD)
    sh.label("in the morning", t_morning, 1430, 640, "label", rgb=lf.GOLD)
    sh.text("c2_27", 960, 870, "mid", gold=("night,", "morning."), max_w=1600, style="rise")
    cue(s0 + 0.2, "ticks", 0.6)
    cue(L("c2_27")["start"], "shimmer", 0.6)
    add(sh)
    link("iris", s1, 0.8, pos=(960, 520))

    # R9 · dark: the voice talks back; most men argue
    s0, s1 = s1, b("c3_01")
    sh = Shot(T, "R9", s0, s1, "dark", {"kind": "push", "amount": 0.05})
    pf3 = art.pillow_face(960, 540, 1.05)
    for k_ in ("body", "eyes", "smile"):
        sh.art(pf3[k_], s0 + 0.1, 0.9, width=5, pen=(k_ == "body"), out=L("c2_30")["start"] - 0.2)
    sh.bubble("not yet.", at("c2_28", "talk.") - 0.1, 1290, 360, tail="left", gold=True, out=L("c2_30")["start"] - 0.2)
    sh.text("c2_28", 960, 175, "mid", gold=("still", "talk."), out=L("c2_29")["start"] - 0.05)
    sh.text("c2_29", 960, 870, "mid", gold=("mistake",), max_w=1500, out=L("c2_30")["start"] - 0.2)
    sh.slam("They argue back.", L("c2_30")["start"] - 0.02, 960, 600, size="huge")
    cue(at("c2_28", "talk.") - 0.1, "pop", 0.8)
    cue(L("c2_30")["start"], "boom", 0.9)
    punches.append((L("c2_30")["start"], 0.05))
    add(sh)
    link("zoom_through", s1, 0.6)

    # ============================================================ CHAPTER III · Rule II
    s0, s1 = s1, b("c3_03")
    sh = rule_card(T, "Q1", s0, s1, "II", at("c3_01", "two."), "c3_02", gold=("Question", "it."))
    cue(s0 + 0.15, "flip", 0.5)
    cue(at("c3_01", "two."), "flip", 0.8)
    add(sh)
    link("light_sweep", s1, 0.8)

    # Q2 · parchment: the excuse, and a question instead of an argument
    s0, s1 = s1, b("c3_07")
    sh = Shot(T, "Q2", s0, s1, "light", {"kind": "drift", "amount": -16})
    pf4 = art.pillow_face(480, 640, 0.8)
    for k_ in ("body", "eyes", "smile"):
        sh.art(pf4[k_], s0 + 0.05, 0.8, width=4.5, pen=(k_ == "body"))
    sh.text("c3_03", 960, 170, "mid", gold=("excuse.",), out=L("c3_04")["start"] - 0.05)
    sh.bubble("“But this is more pleasant.”", L("c3_04")["start"] + 0.6, 720, 420,
              tail="left")
    sh.text("c3_04", 960, 170, "mid", only=range(0, 3), out=L("c3_05")["start"] - 0.05)
    t_counter = at("c3_05", "counter-argument.")
    sh.chip("a counter-argument", t_counter - 0.1, 1400, 600, strike_at=L("c3_06")["start"] + 0.1)
    sh.chip("a question", at("c3_06", "question.") - 0.05, 1400, 760, gold=True)
    sh.text("c3_05", 960, 170, "mid", out=L("c3_06")["start"] - 0.05)
    sh.text("c3_06", 960, 170, "mid", gold=("question.",))
    cue(L("c3_04")["start"] + 0.6, "pop", 0.8)
    cue(t_counter - 0.1, "pop", 0.7)
    cue(at("c3_06", "question.") - 0.05, "pop", 0.9)
    add(sh)
    link("iris", s1, 0.8, pos=(1400, 760))

    # Q3 · dark: his question, then ours
    s0, s1 = s1, b("c3_09")
    sh = quote_shot(T, "Q3", s0, s1, "c3_07", gold=("action", "exertion?\""), y=400, max_w=1300, cite_y=620)
    sh.text("c3_08", 960, 860, "big", gold=("comfortable?",), style="rise", max_w=1700)
    sh.fx("flash", at("c3_08", "comfortable?"), 960, 840, strength=0.6)
    cue(at("c3_08", "comfortable?"), "boom", 0.8)
    punches.append((at("c3_08", "comfortable?"), 0.04))
    add(sh)
    link("flash_reveal", s1, 0.75, pos=(960, 840))

    # Q4 · parchment: the negotiating table
    s0, s1 = s1, b("c3_14")
    sh = Shot(T, "Q4", s0, s1, "light", {"kind": "push", "amount": 0.03})
    tb = art.table_and_chairs(960, 880, 1.0)
    sh.art(tb, s0 + 0.05, 1.3, width=4.5)
    sh.label("you", s0 + 1.0, 580, 960, "label", rgb=lf.DIM)
    pf5 = art.pillow_face(1340, 640, 0.38)
    for k_ in ("body", "eyes", "smile"):
        sh.art(pf5[k_], s0 + 1.1, 0.5, width=3.5, pen=False)
    sh.text("c3_09", 960, 170, "mid", out=L("c3_10")["start"] - 0.05)
    sh.text("c3_10", 960, 170, "mid", gold=("equals.",), out=L("c3_11")["start"] - 0.05)
    sh.text("c3_11", 960, 200, "mid", max_w=1600, gold=("partner.",), out=L("c3_12")["start"] - 0.05)
    bargains = [("5 min", at("c3_11", "\"okay,")), ("10 min", at("c3_11", "five")), ("tomorrow", at("c3_11", "go,\""))]

    def chips_slide(c, t, s0=s0, s1=s1):
        for i, (s_, t0) in enumerate(bargains):
            k = prog(t, t0, 0.35)
            if k <= 0:
                continue
            slide = ease_in_out(prog(t, t0 + 0.6, 0.6))
            x = lerp(960, 1150 + i * 40, slide)
            y = 600 - i * 70
            lf.pill(c, x, y, s_, F("chip"), a=clamp(k * 3), scale=ease_back(k, 2) if k < 1 else 1)
    sh.add(chips_slide)
    t_half = at("c3_12", "half")
    sh.slam("½", t_half, 960, 560, size="huge", sparks=False)
    sh.text("c3_12", 960, 200, "mid", gold=("half",), out=L("c3_13")["start"] - 0.05)
    sh.text("c3_13", 960, 200, "big", gold=("Every", "single", "time."), style="rise")
    for _, t0 in bargains:
        cue(t0, "pop", 0.7)
    cue(t_half, "thud", 0.8)
    cue(L("c3_13")["start"], "boom", 0.7)
    add(sh)
    link("zoom_through", s1, 0.6)

    # Q5 · parchment: from the bed to the judge's chair
    s0, s1 = s1, b("c3_18")
    sh = Shot(T, "Q5", s0, s1, "light", {"kind": "rise", "amount": 40})
    t_judge = at("c3_15", "judge's")

    def judge(c, t, s0=s0, s1=s1):
        r = ease_in_out(prog(t, t_judge - 0.3, 1.4))
        d = art.judge_chair(960, 950, 0.8, rise=r)
        d.draw(c, ease_out(prog(t, s0 + 0.05, 1.2)), width=4.5, pen=prog(t, s0 + 0.05, 1.2) < 1)
    sh.add(judge)
    sh.glow_spot(960, 520, 260, at("c3_17", "deciding."), strength=0.35)
    sh.text("c3_14", 960, 170, "mid", gold=("position.",), out=L("c3_15")["start"] - 0.05)
    sh.text("c3_15", 960, 170, "mid", gold=("judge's", "chair."), out=L("c3_16")["start"] - 0.05)
    sh.text("c3_16", 960, 170, "mid", out=L("c3_17")["start"] - 0.05)
    sh.text("c3_17", 960, 170, "big", gold=("deciding.",), style="rise")
    cue(t_judge - 0.3, "riser", 0.6)
    cue(at("c3_17", "deciding."), "boom", 0.7)
    punches.append((at("c3_17", "deciding."), 0.035))
    add(sh)
    link("iris", s1, 0.8, pos=(960, 380))

    # Q6 · dark: rest is allowed, within a limit
    s0, s1 = s1, b("c3_22")
    sh = Shot(T, "Q6", s0, s1, "dark", {"kind": "push", "amount": 0.03})
    sh.text("c3_18", 960, 170, "mid", gold=("fanatic.",), out=L("c3_19")["start"] - 0.05)
    sh.text("c3_19", 960, 170, "mid", only=range(0, 6), out=L("c3_21")["start"] - 0.1)
    w19 = lib.smart(T.w("c3_19"))
    sh.add(lambda c, t, s0=s0, s1=s1: lf.typewriter(c, w19[6:], t, 760, 420, F("voice"), max_w=760, rgb=lf.DIM, caret=False)
           if t < L("c3_21")["start"] - 0.1 else None)
    sh.text("c3_20", 1250, 560, "big", only=range(3, 6), gold=("necessary.\"",), out=L("c3_21")["start"] - 0.1)
    t_limit = at("c3_21", "limit")

    def gauge(c, t, s0=s0, s1=s1):
        k = prog(t, L("c3_21")["start"] - 0.1, 0.4)
        if k <= 0:
            return
        x0, x1, y = 460, 1460, 640
        lim = lerp(x0, x1, 0.62)
        c.drawRoundRect(lf.skia.Rect(x0, y - 22, x1, y + 22), 22, 22, lf.stroke_paint(lf.LINE, clamp(k * 3), 3))
        fill = ease_in_out(prog(t, L("c3_21")["start"], 1.2)) * 0.62 + ease_in_out(prog(t, t_limit - 0.2, 0.8)) * 0.3
        xf = lerp(x0, x1, fill)
        c.drawRoundRect(lf.skia.Rect(x0 + 4, y - 18, min(xf, lim), y + 18), 18, 18, lf.fill_paint(lf.GOLD_HI, 0.8))
        if xf > lim:
            c.drawRoundRect(lf.skia.Rect(lim, y - 18, xf, y + 18), 18, 18, lf.fill_paint(lf.DIM, 0.5))
        c.drawLine(lim, y - 60, lim, y + 60, lf.stroke_paint(lf.TEXT, clamp(k * 3), 4))
        glow_text(c, "the limit", lim, y - 80, F("label"), lf.TEXT, clamp(k * 3), align="center")
        glow_text(c, "rest", lerp(x0, lim, 0.5), y + 80, F("label"), lf.GOLD, clamp(k * 3), align="center")
    sh.add(gauge)
    sh.text("c3_21", 960, 880, "mid", gold=("beyond", "limit"), max_w=1500, style="rise")
    cue(L("c3_19")["start"], "scribble", 0.4)
    cue(at("c3_20", "agrees."), "pop", 0.6)
    cue(t_limit - 0.2, "swell", 0.6)
    add(sh)
    link("light_sweep", s1, 0.8)

    # Q7 · parchment: three excuses turn into three questions
    s0, s1 = s1, b("c3_28")
    sh = Shot(T, "Q7", s0, s1, "light", {"kind": "still", "amount": 0})
    sh.text("c3_22", 960, 170, "mid", gold=("rule", "two"), out=L("c3_23")["start"] - 0.05)
    sh.text("c3_23", 960, 170, "mid", gold=("three",), out=L("c3_24")["start"] - 0.05)
    sh.text("c3_24", 960, 170, "mid", gold=("question",), out=L("c3_25")["start"] - 0.05)
    pairs = [("“I'm tired.”", "Tired, or comfortable?", "c3_25"),
             ("“I'll do it tomorrow.”", "What will tomorrow's man have that I don't?", "c3_26"),
             ("“I deserve this.”", "Do I deserve comfort, or a better life?", "c3_27")]
    CW, CH, CY = 500, 380, 600

    def excuse_cards(c, t, s0=s0, s1=s1):
        for i, (front, back, lid) in enumerate(pairs):
            x = 400 + i * 560
            deal = prog(t, L("c3_23")["start"] + 0.12 * i, 0.5)
            if deal <= 0:
                continue
            t_flip = T.w(lid)[2].start if len(T.w(lid)) > 2 else L(lid)["start"] + 0.6
            fl = prog(t, t_flip, 0.45)
            sx = max(0.02, abs(math.cos(math.pi * ease_in_out(fl))))
            c.save()
            c.translate(x, CY + (1 - ease_out(deal)) * 400)
            c.scale(sx, 1)
            if fl < 0.5:
                lf.card(c, -CW / 2, -CH / 2, CW, CH, a=clamp(deal * 3))
                glow_text(c, front, 0, 10, F("mid"), lf.TEXT, clamp(deal * 3), align="center")
                glow_text(c, "the voice", 0, 120, F("label"), lf.DIM, clamp(deal * 3), align="center")
            else:
                lf.card(c, -CW / 2, -CH / 2, CW, CH, a=1, border=lf.GOLD_HI, glow=0.5)
                rows, lh = lf.layout_words([lf.Word(w, 0, 0) for w in back.split()], F("chip"), CW - 70)
                y0 = -lh * len(rows) / 2 + F("chip").getSize() * 0.75
                for r, (row, row_w) in enumerate(rows):
                    for wd, off, _ww in row:
                        glow_text(c, wd.text, -row_w / 2 + off, y0 + r * lh, F("chip"), lf.GOLD_HI, 1, glow=0.4)
                glow_text(c, "your question", 0, 150, F("label"), lf.DIM, 1, align="center")
            c.restore()
    sh.add(excuse_cards)
    for i, (_, _, lid) in enumerate(pairs):
        cue(L("c3_23")["start"] + 0.12 * i, "flip", 0.45)
        t_flip = T.w(lid)[2].start if len(T.w(lid)) > 2 else L(lid)["start"] + 0.6
        cue(t_flip, "flip", 0.8)
    add(sh)
    link("split", s1, 0.8)

    # Q8 · dark: don't debate, ask and stand up
    s0, s1 = s1, b("c3_32")
    sh = Shot(T, "Q8", s0, s1, "dark", {"kind": "rise", "amount": 30})
    qm3 = art.question_mark(960, 460, 1.1)
    sh.art(qm3, s0 + 0.1, 1.0, width=6, out=L("c3_30")["start"] - 0.1)
    arrow = lf.Drawing().add([(1240, 640), (1240, 320)]).add([(1190, 380), (1240, 320), (1290, 380)])
    sh.art(arrow, at("c3_29", "stand"), 0.6, width=6, out=L("c3_30")["start"] - 0.1)
    sh.text("c3_28", 960, 820, "mid", gold=("debate.",), out=L("c3_29")["start"] - 0.05)
    sh.text("c3_29", 960, 820, "mid", gold=("stand", "up."), out=L("c3_30")["start"] - 0.1)
    sh.text("c3_30", 960, 380, "big", gold=("arguments.",), style="rise", out=L("c3_31")["start"] - 0.05)
    sh.text("c3_31", 960, 380, "big", only=range(0, 3), style="rise")
    sh.slam("questions.", at("c3_31", "questions."), 960, 700, size="huge")
    cue(at("c3_29", "stand"), "whoosh", 0.6)
    cue(at("c3_31", "questions."), "boom", 0.9)
    punches.append((at("c3_31", "questions."), 0.05))
    add(sh)
    link("blur_dissolve", s1, 0.7)

    # Q9 · dark: one more line, still out of focus
    s0, s1 = s1, b("c4_01")
    sh = Shot(T, "Q9", s0, s1, "dark", {"kind": "push", "amount": 0.04})
    hidden = "“So thou lovest not thyself, for if thou didst, thou wouldst love thy nature and her will.”"

    def blurred(c, t, s0=s0, s1=s1):
        k = prog(t, s0 + 0.2, 0.8)
        rows, lh = lf.layout_words([lf.Word(w, 0, 0) for w in hidden.split()], F("quote"), 1300)
        y0 = 470 - lh * len(rows) / 2
        for r, (row, row_w) in enumerate(rows):
            for wd, off, _ww in row:
                glow_text(c, wd.text, 960 - row_w / 2 + off, y0 + r * lh, F("quote"), lf.GOLD, 0.95 * ease_out(k), glow=0.4,
                          blur=9 + 2 * math.sin(t * 2 + off))
    sh.add(blurred)
    sh.text("c3_32", 960, 175, "mid", gold=("one", "more", "line"), out=L("c3_33")["start"] - 0.05)
    sh.text("c3_33", 960, 175, "mid", out=L("c3_34")["start"] - 0.05)
    sh.text("c3_34", 960, 850, "mid", gold=("never", "change."), max_w=1500, style="blur")
    cue(s0 + 0.2, "swell", 0.6)
    add(sh)
    link("zoom_through", s1, 0.6)

    # ============================================================ CHAPTER IV · Rule III
    s0, s1 = s1, b("c4_03")
    sh = rule_card(T, "F1", s0, s1, "III", at("c4_01", "three."), "c4_02", gold=("never", "change."),
                   lock=at("c4_02", "explains"))
    cue(s0 + 0.15, "flip", 0.5)
    cue(at("c4_01", "three."), "flip", 0.8)
    cue(at("c4_02", "explains"), "lock", 0.9)
    add(sh)
    link("blur_dissolve", s1, 0.7)

    s0, s1 = s1, b("c4_06")
    sh = quote_shot(T, "F2", s0, s1, ["c4_04", "c4_05"], gold=("goest", "beyond", "stoppest", "short"), size="quote_s",
                    y=520, max_w=1440, intro="c4_03")
    add(sh)
    link("flash_reveal", s1, 0.75, pos=(960, 600))

    # F3 · parchment: two jars, one limit
    s0, s1 = s1, b("c4_15")
    sh = Shot(T, "F3", s0, s1, "light", {"kind": "push", "amount": 0.03})
    j1, r1 = art.jar(620, 900, 1.25)
    j2, r2 = art.jar(1300, 900, 1.25)
    sh.art(j1, s0 + 0.05, 0.9, width=5)
    sh.art(j2, s0 + 0.35, 0.9, width=5)
    lim_y = lerp(r1[2], r1[3], 0.7)
    t_c, t_e = L("c4_07")["start"], L("c4_09")["start"]

    def jars(c, t, s0=s0, s1=s1):
        k = prog(t, s0 + 0.8, 0.5)
        if k <= 0:
            return
        for (x0, x1, _y0, _y1) in (r1, r2):
            c.drawLine(x0 - 40, lim_y, x1 + 40, lim_y, lf.stroke_paint(lf.LINE, clamp(k * 3) * 0.8, 3))
        glow_text(c, "the limit", r2[1] + 60, lim_y + 10, F("label"), lf.DIM, clamp(k * 3))
        lvl_c = 0.15 + 0.6 * ease_in_out(prog(t, t_c, 1.0)) + 0.35 * ease_in_out(prog(t, at("c4_08", "plate."), 0.6))
        lib.liquid(c, *r1, min(lvl_c, 1.0), t, a=0.55, overflow=clamp((lvl_c - 1.0) * 3 + prog(t, at("c4_08", "plate."), 1.2) * 0.4))
        lvl_e = 0.12 + 0.43 * ease_in_out(prog(t, t_e, 1.4))
        lib.liquid(c, *r2, lvl_e, t, a=0.55)
        glow_text(c, "comfort", 620, 980, F("name"), lf.TEXT, clamp(k * 3), align="center")
        glow_text(c, "effort", 1300, 980, F("name"), lf.TEXT, clamp(k * 3), align="center")
    sh.add(jars)
    sh.text("c4_06", 960, 170, "mid", gold=("slowly.",), out=L("c4_07")["start"] - 0.05)
    sh.text("c4_07", 960, 170, "mid", gold=("past",), out=L("c4_09")["start"] - 0.05)
    for i, tok in enumerate(("episode.", "snooze.", "plate.")):
        sh.chip("one more " + tok.rstrip("."), at("c4_08", tok) - 0.3, 330, 330 + i * 110, out=L("c4_09")["start"] + 0.3)
    sh.text("c4_09", 960, 170, "mid", gold=("short.",), out=L("c4_13")["start"] - 0.05)
    for i, (s_, tok, lid) in enumerate((("8 of 10 reps", "eight", "c4_10"), ("email: tomorrow", "email", "c4_11"),
                                        ("hardest page: later", "hardest", "c4_12"))):
        sh.chip(s_, at(lid, tok) - 0.2, 1640, 330 + i * 110, out=L("c4_13")["start"] + 0.3)
    sh.slam("Generous", L("c4_13")["start"], 620, 290, size="big", sparks=False)
    sh.slam("Stingy", L("c4_14")["start"], 1300, 290, size="big", sparks=False)
    for tok in ("episode.", "snooze.", "plate."):
        cue(at("c4_08", tok) - 0.3, "pop", 0.7)
    for tok, lid in (("eight", "c4_10"), ("email", "c4_11"), ("hardest", "c4_12")):
        cue(at(lid, tok) - 0.2, "pop", 0.6)
    cue(L("c4_13")["start"], "boom", 0.6)
    cue(L("c4_14")["start"], "boom", 0.7)
    add(sh)
    link("iris", s1, 0.8, pos=(960, 600))

    # F4 · dark: the line comes into focus
    s0, s1 = s1, b("c4_17")
    sh = Shot(T, "F4", s0, s1, "dark", {"kind": "push", "amount": 0.06})
    sh.text("c4_15", 960, 200, "mid", style="blur", out=L("c4_16")["start"] - 0.05)
    sh.add(lambda c, t, s0=s0, s1=s1: lib.rays(c, t, prog(t, L("c4_16")["start"] - 0.3, 1.0)))
    sh.text("c4_16", 960, 520, "quote_l", gold=("lovest", "not", "thyself,"), style="blur", max_w=1500)
    sh.label(lib.CITATION, T.w("c4_16")[-1].end + 0.2, 960, 920, "small")
    sh.fx("flash", at("c4_16", "lovest"), 960, 470, strength=0.5)
    cue(at("c4_16", "lovest"), "boom", 0.8)
    punches.append((at("c4_16", "lovest"), 0.04))
    add(sh)
    link("light_sweep", s1, 0.8)

    # F5 · parchment: not kindness; love what you could become, and grow it
    s0, s1 = s1, b("c4_22")
    sh = Shot(T, "F5", s0, s1, "light", {"kind": "drift", "amount": 18})
    bed2 = art.bed_parts()

    def bed_left(c, t, s0=s0, s1=s1):
        k = prog(t, s0 + 0.05, 1.0)
        a = lib.fade_out(t, L("c4_20")["start"] + 0.4)
        if k <= 0 or a <= 0:
            return
        c.save()
        c.translate(520, 600)
        c.scale(0.62, 0.62)
        c.translate(-700, -640)
        for part in ("frame", "head", "blanket", "stand", "clock"):
            bed2[part].draw(c, ease_out(k), width=6, pen=False, a=a)
        c.restore()
    sh.add(bed_left)
    sh.text("c4_17", 960, 175, "mid", gold=("kind",), out=L("c4_18")["start"] - 0.05)
    sh.text("c4_18", 1380, 520, "big", gold=("opposite.",), max_w=780, style="rise", out=L("c4_20")["start"] - 0.2)
    sh.text("c4_19", 960, 880, "mid", gold=("love", "yourself"), max_w=1500, out=L("c4_20")["start"] - 0.2)
    tr = art.tree(1300, 900, 0.95)
    sh.art(tr, L("c4_19")["end"] - 0.1, 2.4, width=3.5, glow=0.7)
    sh.text("c4_20", 620, 420, "mid", gold=("become.",), max_w=760, out=L("c4_21")["start"] - 0.05)
    sh.text("c4_21", 620, 420, "mid", gold=("build",), max_w=760)
    cue(L("c4_20")["start"], "swell", 0.6)
    add(sh)
    link("iris", s1, 0.8, pos=(1300, 600))

    # F6 · dark: hate burns out
    s0, s1 = s1, b("c4_26")
    sh = Shot(T, "F6", s0, s1, "dark", {"kind": "push", "amount": 0.035})
    t_hate, t_lasts = at("c4_24", "hate"), at("c4_25", "lasts")

    def fire(c, t, s0=s0, s1=s1):
        k = prog(t, t_hate - 0.2, 0.5)
        if k <= 0:
            return
        grow = ease_back(k, 1.6) if k < 1 else 1.0
        die = ease_in_out(prog(t, t_lasts, 1.6))
        sc = (0.6 + 1.0 * grow) * (1 - 0.82 * die)
        a = 1 - 0.5 * die
        art.flame(960, 640, sc, flicker=t).draw(c, 1.0, width=5, a=a, pen=False)
        lf.Drawing().add([(860, 644), (1060, 644)]).draw(c, 1.0, width=4, a=0.8, pen=False)
        if die > 0.6:
            c.drawCircle(960, 632, 10, lf.fill_paint(lf.GOLD_HI, 0.8 * (1 - die) + 0.2, blur=6))
    sh.add(fire)
    sh.text("c4_22", 960, 175, "mid", gold=("never", "change."), out=L("c4_23")["start"] - 0.05)
    sh.text("c4_23", 960, 175, "mid", gold=("punishment,",), max_w=1500, out=L("c4_24")["start"] - 0.05)
    sh.text("c4_24", 960, 175, "mid", gold=("hate",), max_w=1500, out=L("c4_25")["start"] - 0.05)
    sh.text("c4_25", 960, 860, "big", gold=("never", "lasts"), max_w=1750, style="rise")
    cue(t_hate - 0.2, "swell", 0.8)
    cue(t_lasts, "thud", 0.5)
    add(sh)
    link("split", s1, 0.8)

    # F7 · parchment: the turner at his lathe
    s0, s1 = s1, b("c4_30")
    sh = Shot(T, "F7", s0, s1, "light", {"kind": "push", "amount": 0.04})
    la = art.lathe(960, 410, 0.95)
    sh.art(la["lathe"], s0 + 0.05, 1.2, width=4.5)
    sh.art(la["bowl"], s0 + 0.8, 0.9, width=4.5)
    sh.art(la["rest"], s0 + 1.2, 0.4, width=4, pen=False)
    f_, r_, xs_ = la["profile"]

    def spin_lines(c, t, s0=s0, s1=s1):
        k = prog(t, s0 + 1.4, 0.4)
        if k <= 0:
            return
        for j in range(7):
            ph = ((t * 1.6 + j / 7) % 1.0)
            for x in xs_[2:-2:6]:
                y_off = r_(x) * math.cos(ph * math.pi)
                p0 = f_(x, 30 - y_off)
                c.drawCircle(p0[0], p0[1], 1.6, lf.fill_paint(lf.LINE, 0.35 * k))
        tx, ty = la["tool_tip"]
        lf.sparks(c, t, math.floor(t * 3) / 3, tx, ty, n=6, seed=int(t * 3), spread=120, life=0.33)
    sh.add(spin_lines)
    sh.text("c4_26", 960, 170, "mid", gold=("comparison.",), out=L("c4_27")["start"] - 0.05)
    sh.text("c4_27", 960, 190, "mid", gold=("unwashed", "without", "food.\""), max_w=1500, out=L("c4_28")["start"] - 0.05)
    sh.text("c4_28", 960, 190, "mid", gold=("turner",), max_w=1600, out=L("c4_29")["start"] - 0.05)
    sh.text("c4_29", 960, 880, "big", gold=("your", "own", "life."), max_w=1700, style="rise")
    cue(s0 + 1.4, "ticks", 0.4)
    cue(L("c4_29")["start"], "boom", 0.6)
    add(sh)
    link("iris", s1, 0.8, pos=(960, 440))

    # F8 · dark: a decision, and the sun comes up
    s0, s1 = s1, b("c5_01")
    sh = Shot(T, "F8", s0, s1, "dark", {"kind": "rise", "amount": 30})
    su = art.sunrise(960, 760, 220)
    t_resp = at("c4_33", "respect")

    def rise(c, t, s0=s0, s1=s1):
        k = prog(t, s0 + 0.1, 1.0)
        if k <= 0:
            return
        up = ease_in_out(prog(t, L("c4_32")["start"], max(1.0, t_resp - L("c4_32")["start"])))
        lf.Drawing().add([(200, 760), (1720, 760)]).draw(c, ease_out(k), width=4)
        c.save()
        c.clipRect(lf.skia.Rect(0, 0, 1920, 760))
        c.translate(0, (1 - up) * 240)
        su["sun"].strokes[1:] and lf.Drawing(su["sun"].strokes[1:]).draw(c, 1.0, width=5, pen=False)
        su["rays"].draw(c, ease_out(prog(t, t_resp - 0.3, 0.8)), width=4, pen=False)
        c.restore()
    sh.add(rise)
    sh.glow_spot(960, 700, 420, t_resp - 0.3, strength=0.35)
    sh.text("c4_30", 960, 175, "mid", gold=("trick.",), out=L("c4_31")["start"] - 0.05)
    sh.text("c4_31", 960, 175, "mid", gold=("who", "you", "are."), out=L("c4_32")["start"] - 0.05)
    sh.text("c4_32", 960, 175, "mid", gold=("against",), max_w=1500, out=L("c4_33")["start"] - 0.05)
    sh.text("c4_33", 960, 175, "mid", gold=("first", "act", "of", "respect"), max_w=1600)
    cue(L("c4_32")["start"], "swell", 0.6)
    cue(t_resp, "boom", 0.7)
    punches.append((t_resp, 0.03))
    add(sh)
    link("zoom_through", s1, 0.6)

    # ============================================================ CLOSE
    s0, s1 = s1, b("c5_05")
    sh = Shot(T, "Z1", s0, s1, "dark", {"kind": "push", "amount": 0.03})
    titles = [("I", "Know the work", "c5_02"), ("II", "Don't negotiate", "c5_03"), ("III", "Love yourself enough", "c5_04")]

    def three(c, t, s0=s0, s1=s1):
        for i, (num, ttl, lid) in enumerate(titles):
            x = 460 + i * 500
            deal = prog(t, s0 + 0.1 + 0.12 * i, 0.5)
            if deal <= 0:
                continue
            on = ease_out(prog(t, L(lid)["start"], 0.4))
            dim = 1 - 0.55 * ease_out(prog(t, L(titles[i + 1][2])["start"], 0.4)) if i < 2 else 1
            a = clamp(deal * 3) * (0.45 + 0.55 * on) * (dim if on > 0 else 1)
            lf.card(c, x - 170, 300 + (1 - ease_out(deal)) * 300, 340, 400, a=a, border=lf.GOLD_HI if on > 0 else None,
                    glow=0.8 * on * dim)
            glow_text(c, num, x, 520, F("numeral"), lf.GOLD_HI, a, glow=0.6 * on, align="center")
            glow_text(c, ttl, x, 790, F("chip"), lf.TEXT, a * (0.4 + 0.6 * on), align="center")
    sh.add(three)
    sh.text("c5_01", 960, 175, "mid", gold=("three", "rules."))
    for lid in ("c5_02", "c5_03", "c5_04"):
        cue(L(lid)["start"], "pop", 0.8)
    add(sh)
    link("flash_reveal", s1, 0.75, pos=(1300, 560))

    # Z2 · parchment: the alarm, an emperor, an empty bed
    s0, s1 = s1, b("c5_09")
    sh = Shot(T, "Z2", s0, s1, "light", {"kind": "drift", "amount": -16})
    bed3 = art.bed_parts()
    crown = art.laurel_on_head()
    t_ring, t_emp, t_up = at("c5_05", "voice"), at("c5_07", "emperor."), at("c5_08", "say")

    def morning(c, t, s0=s0, s1=s1):
        k = prog(t, s0 + 0.05, 0.9)
        if k <= 0:
            return
        up = ease_in_out(prog(t, t_up, 0.8))
        ring = prog(t, t_ring, 0.05) * (1 - prog(t, t_up, 0.3))
        c.save()
        c.translate(150, 372)
        c.scale(1.1, 1.1)
        c.translate(-300, -430)
        bed3["frame"].draw(c, ease_out(k), width=5, pen=False)
        if up < 1:
            bed3["head"].draw(c, ease_out(k), width=5, pen=False, a=1 - up)
            art.eye(1.0).draw(c, 1.0, width=4, pen=False, a=(1 - up) * clamp(k * 2))
        c.save()
        c.translate(0, -30 * up)
        bed3["blanket"].draw(c, ease_out(k), width=5, pen=False)
        c.restore()
        bed3["stand"].draw(c, ease_out(k), width=5, pen=False)
        c.save()
        c.translate(math.sin(t * 95) * 4.5 * ring, 0)
        bed3["clock"].draw(c, ease_out(k), width=5, pen=False)
        c.restore()
        pilot_scenes.ring_arcs(c, t, 1125, 592, ring)
        cp = ease_out(prog(t, t_emp - 0.2, 0.6)) * (1 - up)
        if cp > 0:
            crown.draw(c, cp, width=4, rgb=lf.GOLD_HI, pen=False)
        c.restore()
    sh.add(morning)
    sh.text("c5_05", 1500, 260, "mid", max_w=700, out=L("c5_06")["start"] - 0.05)
    sh.text("c5_06", 1500, 260, "mid", max_w=700, gold=("always",), out=L("c5_07")["start"] - 0.05)
    sh.text("c5_07", 1500, 260, "mid", max_w=700, gold=("emperor.",), out=L("c5_08")["start"] - 0.05)
    sh.text("c5_08", 960, 900, "mid", gold=("what", "to", "say"), max_w=1600, style="rise")
    cue(t_ring, "alarm", 0.6)
    cue(t_emp - 0.2, "shimmer", 0.6)
    cue(t_up, "whoosh", 0.6)
    add(sh)
    link("iris", s1, 0.8, pos=(1460, 600))

    # Z3 · dark: send it to him; subscribe
    s0, s1 = s1, b("c5_12")
    sh = Shot(T, "Z3", s0, s1, "dark", {"kind": "push", "amount": 0.03})
    t_send = at("c5_09", "send")

    def plane(c, t, s0=s0, s1=s1):
        k = prog(t, t_send, 1.6)
        if k <= 0 or k >= 1:
            return
        x = lerp(300, 1700, ease_in_out(k))
        y = 520 - 160 * math.sin(math.pi * k)
        art.paper_plane(x, y, 1.1, -0.35 * math.cos(math.pi * k)).draw(c, 1.0, width=4, pen=False)
    sh.add(plane)
    sh.text("c5_09", 960, 200, "mid", gold=("negotiated",), max_w=1600, out=L("c5_10")["start"] - 0.05)
    sh.text("c5_10", 960, 520, "big", gold=("who",), style="rise", out=L("c5_11")["start"] - 0.05)
    t_sub = at("c5_11", "subscribe.")
    sh.art(art.bell_icon(760, 500, 1.2), t_sub - 0.2, 0.7, width=5)
    sh.chip("Subscribe", t_sub, 1040, 500, gold=True)
    sh.text("c5_11", 960, 860, "mid", only=range(2, 21), max_w=1500, style="blur")
    cue(t_send, "whoosh", 0.6)
    cue(t_sub, "pop", 0.9)
    add(sh)
    link("blur_dissolve", s1, 0.7)

    # Z4 · dark: the last line, then room for the end screen
    s0 = s1
    end = T.duration + 12.0
    sh = Shot(T, "Z4", s0, end, "dark", {"kind": "push", "amount": 0.02})
    t_rise = L("c5_12")["start"]
    sh.art(art.sparkle(960, 330, 60), t_rise - 0.1, 0.6, width=4, out=T.duration + 1.5)
    sh.art(art.sparkle(480, 400, 46), T.duration + 1.9, 0.6, width=4)
    sh.text("c5_12", 960, 560, "title", gold=("work.",), style="blur", max_w=1700, out=T.duration + 1.5)
    sh.label("THE STEADFAST", T.duration + 2.0, 480, 520, "wordmark", rgb=lf.GOLD_HI, glow=0.5)
    sh.label("Ancient wisdom. Unshaken mind.", T.duration + 2.6, 480, 600, "small")
    cue(t_rise, "boom", 0.6)
    cue(T.duration + 2.0, "shimmer", 0.6)
    add(sh)

    return {"scenes": scenes, "cues": sorted(cues), "end": end, "transitions": transitions, "punches": punches}
