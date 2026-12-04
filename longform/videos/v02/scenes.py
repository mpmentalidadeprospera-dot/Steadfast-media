"""Long-form #2 — Epictetus Was a Slave. He Was Freer Than You.

Format: real story in three chains (body, other people's words, fear). World: "iron" (cold slate
night, forge gold) with parchment for the practical parts and one warm dark quote. New in the
library for this video: iron theme, 'forge' text, 'bars' transition, chain/shackle/ship/sea map/
scroll/two columns/phone/hourglass drawings, iron music bed, chain and clang sounds.
Transitions avoid #1's mix (no light_sweep; few irises), and nothing only slides sideways.
"""

from __future__ import annotations

import math
from pathlib import Path

import art
import lf
import pilot_scenes
from lf import bezier, clamp, ease_in_out, ease_out, glow_text, lerp, lock_icon, prog
from lib import F, Shot, chapter_card, quote_shot

CELSUS = "As told by Celsus  ·  Origen, Against Celsus VII.53 (translated 1872)"
DISC = "Epictetus, Discourses I.1  ·  translated by George Long (1877)"


def ENCH(ch):
    return f"Epictetus, Encheiridion {ch}  ·  translated by George Long (1877)"


def build(narr_dir: Path, script: dict):
    T = pilot_scenes.Timing(narr_dir, script)
    L = T.line
    at = T.at
    scenes, transitions, cues, punches = [], [], [], []

    def b(lid):
        return L(lid)["start"] - 0.35

    def cue(t, kind, gain=1.0):
        cues.append((round(t, 3), kind, gain))

    def link(kind, at_t, dur=0.7, **kw):
        transitions.append({"kind": kind, "at": at_t, "dur": dur, **kw})
        cue(at_t - dur / 2, {"flash_reveal": "flash", "zoom_through": "whoosh", "iris": "riser", "split": "whoosh",
                             "blur_dissolve": "swell", "ink_spread": "ink", "bars": "clang"}[kind],
            0.55 if kind != "bars" else 0.7)

    def add(shot):
        scenes.append(shot.scene())

    def end_of(lid):
        return L(lid)["end"]

    def chain(links, t0, dur, snap_at=None, brk=None, width=4.0, shake_from=None, rgb=None, glow=0.7, fade_all=False):
        """Draw a chain link by link; optionally shake it and snap it (the lower links fall)."""
        n = len(links)
        brk = n // 2 if brk is None else brk

        def layer(c, t, links=links, t0=t0, dur=dur, snap_at=snap_at, brk=brk):
            k = prog(t, t0, dur)
            if k <= 0:
                return
            sh = 0.0
            if shake_from is not None and t > shake_from and (snap_at is None or t < snap_at):
                sh = 3.5 * math.sin(t * 61) * min(1.0, (t - shake_from) / 1.5)
            for i, d in enumerate(links):
                p = clamp(k * n - i)
                if p <= 0:
                    break
                c.save()
                c.translate(sh * (1 if i % 2 else -1), 0)
                a = 1.0
                if snap_at is not None and t > snap_at and i >= brk:
                    dt = t - snap_at
                    c.translate(0, 1100 * dt * dt)
                    a = max(0.0, 1 - dt / 0.9)
                elif fade_all and snap_at is not None and t > snap_at:
                    a = 1 - prog(t, snap_at + 0.15, 0.5)
                if a > 0:
                    d.draw(c, p, width=width, a=a, rgb=rgb, glow=glow, pen=False)
                c.restore()
        return layer

    def chips(sh, items, y, t_list, xs=None, strike=None, gold=(), out=None, size="chip"):
        xs = xs or [960 + (i - (len(items) - 1) / 2) * 400 for i in range(len(items))]
        for i, (s_, t_) in enumerate(zip(items, t_list)):
            sh.chip(s_, t_, xs[i], y, gold=(i in gold), strike_at=None if strike is None else strike[i], out=out, size=size)
            cue(t_, "pop", 0.7)

    # ============================================================ HOOK
    # H1 · iron: Rome, a shackle, the chain pulled taut and twisting
    s0, s1 = 0.0, b("h05")
    sh = Shot(T, "H1", s0, s1, "iron", {"kind": "push", "amount": 0.05})
    t_tw = at("h02", "twisting")
    sk = art.shackle(900, 560, 1.7)
    links = art.chain_links(900 + 118 * 1.7 + 30, 560 + 18 * 1.7, 1900, 470, link=60, w=26)

    def twist(c, t, t_tw=t_tw):
        a = 0.22 * ease_in_out(prog(t, t_tw, 6.0)) + 0.012 * math.sin(t * 40) * prog(t, t_tw, 1.0)
        c.translate(900, 560)
        c.rotate(math.degrees(a))
        c.translate(-900, -560)
    sh.art(sk["cuff"], s0 + 0.6, 1.4, width=5, xform=twist)
    sh.art(sk["ring"], s0 + 1.8, 0.5, width=4.5, pen=False, xform=twist)
    sh.add(chain(links, t_tw - 0.2, 1.0, shake_from=t_tw + 0.6))
    sh.text("h01", 960, 170, "big", style="forge", out=L("h02")["start"] - 0.1)
    sh.text("h02", 960, 930, "mid", gold=("twisting",), out=L("h03")["start"] - 0.1)
    sh.text("h03", 960, 930, "mid", gold=("Slowly.",), out=L("h04")["start"] - 0.1)
    sh.text("h04", 960, 930, "mid", gold=("beg.", "scream."))
    cue(s0 + 0.5, "clang", 0.5)
    cue(t_tw - 0.2, "chain", 0.8)
    cue(at("h03", "slowly."), "chain", 0.5)
    add(sh)
    link("blur_dissolve", s1, 0.7)

    # H2 · iron: his first sentence, calm
    s0, s1 = s1, b("h07")
    sh = Shot(T, "H2", s0, s1, "iron", {"kind": "pull", "amount": 0.04})
    sh.text("h05", 960, 220, "mid", style="blur", gold=("smiling,",))
    sh.text("h06", 960, 560, "big", style="forge", gold=("break",))
    sh.label(CELSUS, L("h06")["start"] - 0.1, 960, 900, "small")
    sh.add(chain(art.chain_links(200, 1010, 1720, 1010, link=50, w=22), s0, 1.2, glow=0.4, width=3))
    cue(L("h06")["start"], "thud", 0.6)
    add(sh)
    link("flash_reveal", s1, 0.6)

    # H3 · iron: the master keeps twisting; the leg breaks
    s0, s1 = s1, b("h09")
    sh = Shot(T, "H3", s0, s1, "iron", {"kind": "push", "amount": 0.07})
    t_brk = at("h08", "breaks.")
    sk3 = art.shackle(900, 560, 1.7)
    links3 = art.chain_links(900 + 118 * 1.7 + 30, 560 + 18 * 1.7, 1900, 470, link=60, w=26)

    def twist3(c, t, t_brk=t_brk, s0=s0):
        a = 0.22 + 0.2 * ease_in_out(prog(t, s0, t_brk - s0)) + 0.02 * math.sin(t * 55) * (t < t_brk)
        c.translate(900, 560)
        c.rotate(math.degrees(a))
        c.translate(-900, -560)
    sh.art(sk3["cuff"], s0, 0.01, width=5, pen=False, xform=twist3)
    sh.art(sk3["ring"], s0, 0.01, width=4.5, pen=False, xform=twist3)
    sh.add(chain(links3, s0, 0.01, snap_at=t_brk, brk=3, shake_from=s0))

    def crack(c, t, t_brk=t_brk):
        k = prog(t, t_brk, 0.25)
        if k <= 0:
            return
        pts = [(760, 380), (820, 470), (790, 520), (870, 610), (840, 680), (910, 760)]
        lf.Drawing().add(pts).draw(c, ease_out(k), rgb=(255, 236, 190), width=5, glow=1.2, pen=False)
    sh.add(crack)
    sh.fx("flash", t_brk, 900, 560, strength=0.9)
    sh.fx("sparks", t_brk, 900, 560, n=34, seed=5, spread=520)
    sh.text("h07", 960, 170, "mid", out=L("h08")["start"] - 0.1)
    sh.text("h08", 960, 930, "big", style="forge", gold=("breaks.",))
    cue(s0 + 0.2, "chain", 0.7)
    cue(t_brk, "clang", 1.0)
    cue(t_brk, "boom", 0.8)
    punches.append((t_brk, 0.06))
    add(sh)
    link("zoom_through", s1, 0.7)

    # H4 · iron quote: his second sentence
    s0, s1 = s1, b("h11")
    add(quote_shot(T, "H4", s0, s1, "h10", intro="h09", cite=CELSUS, theme="iron", y=520, gold=("tell",)))
    link("flash_reveal", s1, 0.6, pos=(960, 520))

    # H5 · iron: the name, and what it means
    s0, s1 = s1, b("h13")
    sh = Shot(T, "H5", s0, s1, "iron", {"kind": "pull", "amount": 0.05})
    t_name = at("h11", "Epictetus.")
    sh.text("h11", 960, 200, "mid", only=range(0, 3), style="blur")
    sh.label("EPICTETUS", t_name - 0.05, 960, 470, "title", rgb=lf.GOLD_HI, glow=0.8)
    sh.fx("flash", t_name, 960, 420, strength=0.5)
    chips(sh, ["acquired.", "bought.", "property."], 700, [at("h12", "acquired."), at("h12", "Bought."), at("h12", "Property.")],
          gold=(2,))
    sh.text("h12", 960, 900, "small", only=range(0, 5), style="blur")
    cue(t_name, "shimmer", 0.7)
    cue(at("h12", "Property."), "clang", 0.5)
    add(sh)
    link("iris", s1, 0.8, pos=(960, 470))

    # H6 · dark: decades later, an emperor
    s0, s1 = s1, b("p01")
    sh = Shot(T, "H6", s0, s1, "dark", {"kind": "rise", "amount": 22})
    t_pow = at("h13", "powerful")
    sh.art(art.laurel_wreath(960, 440, 230), t_pow - 0.4, 1.6, width=4)
    sh.glow_spot(960, 440, 260, t_pow, strength=0.35)
    sh.text("h13", 960, 880, "mid", gold=("freedom",), max_w=1500)
    cue(t_pow - 0.4, "shimmer", 0.6)
    add(sh)
    link("blur_dissolve", s1, 0.8)

    # ============================================================ PROMISE + CTA
    # P1 · iron: three chains; two break, the third is the one you lock yourself; then the ask
    s0, s1 = s1, b("a01")
    sh = Shot(T, "P1", s0, s1, "iron", {"kind": "push", "amount": 0.03})
    X3 = (560, 960, 1360)
    t3 = at("p01", "three")
    t_all = at("p03", "three.")
    hang = [art.chain_links(x, 190, x, 700, link=56, w=24) for x in X3]
    for i, lk in enumerate(hang):
        sh.add(chain(lk, t3 + i * 0.25, 0.9, snap_at=t_all + i * 0.12, brk=4, fade_all=True))
        cue(t3 + i * 0.25, "chain", 0.5)
    for i, (lab, tok) in enumerate((("HIS BODY", "body."), ("OTHERS' WORDS", "words."), ("FEAR", "fear."))):
        sh.label(lab, at("p02", tok) - 0.05, X3[i], 790, "label", rgb=lf.GOLD if i < 2 else lf.GOLD_HI,
                 out=t_all + 0.6)
    sh.fx("sparks", t_all, 960, 450, n=40, seed=9, spread=900)
    cue(t_all, "clang", 0.9)
    punches.append((t_all, 0.05))
    t_you = L("p04")["start"]
    sh.add(chain(art.chain_links(1360, 190, 1360, 700, link=56, w=24), t_you, 1.0, rgb=(255, 228, 170), glow=1.0))

    def padlock(c, t, t_you=t_you):
        k = ease_out(prog(t, t_you + 0.9, 0.5))
        if k > 0:
            lock_icon(c, 1360, 735, s=1.6, a=k, open_=1 - ease_out(prog(t, t_you + 1.3, 0.4)))
    sh.add(padlock)
    cue(t_you + 1.3, "lock", 0.8)
    sh.text("p01", 960, 100, "mid", gold=("three",), out=L("p02")["start"] - 0.1)
    sh.text("p03", 960, 100, "mid", gold=("all", "three."), out=L("p04")["start"] - 0.1)
    sh.text("p04", 960, 930, "mid", gold=("yourself,",), max_w=1600, out=L("k01")["start"] - 0.25)

    # the ask: a drawn subscribe pill; on the word, a link beside it snaps open
    t_k1, t_sub, t_k2e = L("k01")["start"], at("k01", "subscribe."), end_of("k02")
    small = art.chain_links(1215, 102, 1305, 102, link=46, w=20)

    def ask(c, t, t_k1=t_k1, t_sub=t_sub, t_k2e=t_k2e, small=small):
        a = ease_out(prog(t, t_k1 - 0.15, 0.4)) * (1 - prog(t, t_k2e + 0.05, 0.3))
        if a <= 0:
            return
        PW, PH, PX, PY = 400, 92, 930, 100
        press = prog(t, t_sub - 0.04, 0.16)
        dip = 1 - 0.07 * math.sin(math.pi * press)
        c.save()
        c.translate(PX, PY)
        c.scale(dip, dip)
        rr = lf.skia.RRect.MakeRectXY(lf.skia.Rect(-PW / 2, -PH / 2, PW / 2, PH / 2), PH / 2, PH / 2)
        if press > 0:
            c.drawRRect(rr, lf.fill_paint(lf.GOLD, 0.95 * a * press))
        c.drawRRect(rr, lf.stroke_paint(lf.GOLD_HI, a, 3))
        ink = tuple(int(lerp(g, b_, press)) for g, b_ in zip(lf.GOLD_HI, lf.BG))
        label, track = "SUBSCRIBE", 9
        fl = F("label")
        total = sum(fl.measureText(ch) + track for ch in label) - track
        x = -total / 2
        for ch in label:
            glow_text(c, ch, x, 11, fl, ink, a, glow=0.4 * (1 - press))
            x += fl.measureText(ch) + track
        c.restore()
        gap = 26 * ease_out(prog(t, t_sub, 0.3))
        for i, d in enumerate(small):
            c.save()
            c.translate((-gap if i == 0 else gap), 0)
            d.draw(c, 1.0, width=3.5, a=a, glow=0.8, pen=False)
            c.restore()
    sh.add(ask)
    sh.fx("sparks", t_sub, 1260, 102, n=20, seed=13, spread=260)
    sh.text("k01", 960, 930, "mid", gold=("subscribe.",), out=L("k02")["start"] - 0.2)
    sh.text("k02", 960, 930, "mid", gold=("one", "more", "chain."), out=t_k2e + 0.05)
    cue(t_k1 - 0.15, "swell", 0.45)
    cue(t_sub, "pop", 0.9)
    cue(t_sub + 0.05, "chain", 0.6)
    punches.append((t_sub, 0.025))
    add(sh)
    link("bars", s1, 1.0)

    # ============================================================ CHAIN I · the body
    s0, s1 = s1, b("a02")
    add(chapter_card(T, "A1", s0, s1, "a01", "C H A I N   I"))
    cue(s0 + 0.3, "chain", 0.6)
    cue(L("a01")["start"], "clang", 0.6)
    link("ink_spread", s1, 0.8, pos_ref={"xy": (1320, 760)})

    # A2 · parchment: Hierapolis; nobody knows how; whose slave
    s0, s1 = s1, b("a05")
    sh = Shot(T, "A2", s0, s1, "light", {"kind": "drift", "amount": -16})
    sh.art(art.ionic_column(700, 860, 330, 150), s0 + 0.2, 1.6, width=4)
    sh.label("HIERAPOLIS  ·  PHRYGIA", at("a02", "Hierapolis,"), 700, 940, "label", rgb=lf.GOLD)
    sh.art(art.question_mark(1380, 540, 1.1), L("a03")["start"], 0.9, width=5)
    sh.text("a02", 960, 170, "mid", gold=("Hierapolis,",), max_w=1700, out=L("a03")["start"] - 0.1)
    sh.text("a03", 960, 170, "mid", gold=("how",), out=L("a04")["start"] - 0.1)
    sh.text("a04", 960, 170, "mid", gold=("whose",))
    cue(s0 + 0.2, "scribble", 0.4)
    cue(L("a03")["start"], "scribble", 0.4)
    add(sh)
    link("split", s1, 0.8)

    # A3 · iron: Epaphroditus, Nero's house
    s0, s1 = s1, b("a07")
    sh = Shot(T, "A3", s0, s1, "iron", {"kind": "push", "amount": 0.05})
    sh.art(art.judge_chair(640, 860, 0.7), s0 + 0.1, 1.4, width=4)
    sh.art(art.laurel_wreath(640, 300, 90), at("a05", "Nero.") - 0.2, 0.8, width=3.5, pen=False)
    sh.label("NERO", at("a05", "Nero."), 640, 175, "label", rgb=lf.GOLD_HI)
    sh.chip("Epaphroditus", at("a05", "Epaphroditus.") - 0.05, 1320, 430, gold=True)
    sh.label("a former slave", at("a05", "former"), 1320, 520, "small")
    sh.text("a05", 960, 960, "small", only=range(1, 12), style="blur", out=L("a06")["start"] - 0.1)
    sh.text("a06", 1320, 720, "mid", style="forge", gold=("dangerous",), max_w=900)
    cue(at("a05", "Epaphroditus."), "pop", 0.8)
    cue(L("a06")["start"], "thud", 0.6)
    add(sh)
    link("zoom_through", s1, 0.7)

    # A4 · iron: and the leg? two versions
    s0, s1 = s1, b("a10")
    sh = Shot(T, "A4", s0, s1, "iron", {"kind": "pull", "amount": 0.04})
    sh.text("a07", 960, 230, "big", style="forge", out=L("a08")["start"] + 0.2)
    sh.art(art.question_mark(960, 520, 0.8), L("a08")["start"], 0.7, width=4, out=L("a09")["start"])
    sh.bubble("His master broke it.", at("a08", "master") - 0.1, 560, 420, tail="left", out=L("a09")["start"] - 0.1)
    sh.bubble("Lame from a young age.", at("a08", "lame") - 0.1, 1360, 620, tail="right", out=L("a09")["start"] - 0.1)
    sh.text("a09", 960, 560, "big", style="rise", gold=("limped",), max_w=1500)
    cue(at("a08", "master") - 0.1, "pop", 0.7)
    cue(at("a08", "lame") - 0.1, "pop", 0.7)
    add(sh)
    link("blur_dissolve", s1, 0.7)

    # A5 · iron: everything he could not choose, struck out
    s0, s1 = s1, b("a12")
    sh = Shot(T, "A5", s0, s1, "iron", {"kind": "drift", "amount": 18})
    sh.text("a10", 960, 170, "mid", gold=("not", "choose."))
    items = ["His master", "His body", "His city", "His name", "Whether he lived"]
    toks = ["master.", "body.", "city.", "name.", "lived"]
    ts = [at("a11", tk) - 0.05 for tk in toks]
    xs = [560, 960, 1360, 760, 1160]
    ys = [440, 440, 440, 600, 600]
    t_strike = end_of("a11") - 0.2
    for i, (s_, t_) in enumerate(zip(items, ts)):
        sh.chip(s_, t_, xs[i], ys[i], strike_at=t_strike + i * 0.08)
        cue(t_, "pop", 0.6)
    cue(t_strike, "scribble", 0.5)
    add(sh)
    link("flash_reveal", s1, 0.6)

    # A6 · parchment: the one thing still his; Musonius Rufus; the handbook
    s0, s1 = s1, b("a15")
    sh = Shot(T, "A6", s0, s1, "light", {"kind": "push", "amount": 0.04})
    t_one = at("a12", "one")
    sh.art(art.sparkle(960, 500, 70), t_one, 0.6, width=4, out=L("a13")["start"])
    sh.glow_spot(960, 500, 200, t_one, strength=0.4, out=L("a13")["start"])
    sh.chip("Musonius Rufus", at("a13", "Musonius") - 0.05, 960, 500, gold=True, out=L("a14")["start"])
    sh.label("the most respected Stoic teacher in Rome", at("a13", "respected"), 960, 590, "small", out=L("a14")["start"])
    scr = art.scroll(960, 600, 640, 300)
    sh.art(scr["scroll"], L("a14")["start"], 1.2, width=4)
    sh.art(scr["lines"], L("a14")["start"] + 1.0, 1.0, width=3, pen=False)
    sh.label("THE HANDBOOK", at("a14", "handbook"), 960, 820, "label", rgb=lf.GOLD)
    sh.text("a12", 960, 170, "mid", gold=("still", "his."), out=L("a13")["start"] - 0.1)
    sh.text("a13", 960, 170, "mid", max_w=1700, out=L("a14")["start"] - 0.1)
    sh.text("a14", 960, 170, "mid", gold=("first", "sentence"), max_w=1700)
    cue(t_one, "shimmer", 0.5)
    cue(L("a14")["start"], "paper", 0.6)
    add(sh)
    link("iris", s1, 0.8, pos=(960, 600))

    # A7 · quote: Encheiridion I
    s0, s1 = s1, b("a16")
    add(quote_shot(T, "A7", s0, s1, "a15", cite=ENCH("I"), theme="iron", y=500, gold=("power,",)))
    link("ink_spread", s1, 0.8)

    # A8 · parchment: the two piles on a balance
    s0, s1 = s1, b("a19")
    sh = Shot(T, "A8", s0, s1, "light", {"kind": "drift", "amount": -14})
    bal, cl, cr = art.balance(960, 330, 760, tilt_deg=0.0)
    sh.art(bal, s0 + 0.2, 1.4, width=4)
    sh.text("a16", 960, 150, "mid", gold=("whole",), out=L("a17")["start"] - 0.1)
    for i, tk in enumerate(("boss,", "past,", "economy,", "think")):
        lab = {"boss,": "your boss", "past,": "your past", "economy,": "the economy", "think": "opinions"}[tk]
        sh.chip(lab, at("a17", tk) - 0.05, cr[0], cr[1] + 80 + i * 78)
        cue(at("a17", tk) - 0.05, "pop", 0.5)
    sh.label("NOT IN YOUR POWER", at("a17", "power."), cr[0], cr[1] + 410, "label", rgb=lf.DIM)
    for i, tk in enumerate(("judgment,", "effort,", "move.")):
        lab = {"judgment,": "judgment", "effort,": "effort", "move.": "next move"}[tk]
        sh.chip(lab, at("a18", tk) - 0.05, cl[0], cl[1] + 80 + i * 78, gold=True)
        cue(at("a18", tk) - 0.05, "pop", 0.6)
    sh.label("IN YOUR POWER", at("a18", "power."), cl[0], cl[1] + 330, "label", rgb=lf.GOLD)
    add(sh)
    link("blur_dissolve", s1, 0.7)

    # A9 · parchment: tonight's practice, the sheet split in two
    s0, s1 = s1, b("a22")
    sh = Shot(T, "A9", s0, s1, "light", {"kind": "push", "amount": 0.04})
    tc = art.two_columns(960, 600, 1000, 560)
    sh.art(tc["sheet"], s0 + 0.2, 1.0, width=4)
    t_split = at("a20", "split")
    sh.art(tc["divider"], t_split, 0.6, width=4)
    sh.label("MINE", at("a20", "mine?"), 710, 400, "label", rgb=lf.GOLD)
    sh.label("NOT MINE", at("a20", "never"), 1210, 400, "label", rgb=lf.DIM, out=at("a21", "go."))
    sh.art(tc["left"], at("a20", "mine?") + 0.2, 1.6, width=3)
    sh.art(tc["right"], at("a20", "never") + 0.2, 1.4, width=3, out=at("a21", "go."))
    sh.glow_spot(710, 600, 300, at("a21", "strength"), strength=0.35)
    sh.text("a19", 960, 160, "mid", gold=("Tonight,",), max_w=1700, out=L("a20")["start"] - 0.1)
    sh.text("a20", 960, 160, "mid", only=range(0, 8), max_w=1700, out=L("a21")["start"] - 0.1)
    sh.text("a21", 960, 160, "mid", gold=("first", "go."), max_w=1700)
    cue(s0 + 0.2, "paper", 0.5)
    cue(t_split, "scribble", 0.5)
    cue(at("a21", "go."), "swell", 0.4)
    add(sh)
    link("split", s1, 0.8)

    # A10 · iron: most men pull on the wrong pile; he had nothing in it
    s0, s1 = s1, b("a24")
    sh = Shot(T, "A10", s0, s1, "iron", {"kind": "pull", "amount": 0.04})
    sh.text("a22", 960, 380, "mid", gold=("pulling",), max_w=1500)
    sh.text("a23", 960, 680, "big", style="forge", gold=("nothing",), max_w=1500)
    sh.add(chain(art.chain_links(260, 900, 1660, 900, link=52, w=22), s0 + 0.2, 1.4, glow=0.4, width=3))
    cue(at("a23", "nothing"), "thud", 0.7)
    add(sh)
    link("zoom_through", s1, 0.7)

    # A11 · iron: the next chain does not look like a chain (a speech bubble trailing links)
    s0, s1 = s1, b("b01")
    sh = Shot(T, "A11", s0, s1, "iron", {"kind": "push", "amount": 0.05})
    sh.text("a24", 960, 170, "mid", gold=("easy.",))
    t_ch = at("a25", "chain")
    sh.bubble("…", L("a25")["start"], 640, 480, tail="left")
    sh.add(chain(art.chain_links(720, 520, 1600, 640, link=56, w=24), t_ch - 0.6, 1.2, glow=0.9))
    sh.text("a25", 960, 900, "mid", gold=("fails,",), max_w=1700)
    cue(t_ch - 0.6, "chain", 0.8)
    add(sh)
    link("bars", s1, 1.0)

    # ============================================================ CHAIN II · words
    s0, s1 = s1, b("b02")
    add(chapter_card(T, "B1", s0, s1, "b01", "C H A I N   I I"))
    cue(s0 + 0.3, "chain", 0.6)
    cue(L("b01")["start"], "clang", 0.6)
    link("flash_reveal", s1, 0.6, pos=(1320, 760))

    # B2 · iron: someone says something; the phone lights up
    s0, s1 = s1, b("b04")
    sh = Shot(T, "B2", s0, s1, "iron", {"kind": "drift", "amount": 16})
    sh.art(art.phone(520, 560, 1.15), s0 + 0.1, 1.0, width=4)
    sh.glow_spot(520, 560, 220, s0 + 0.6, strength=0.3)
    for s_, tk, y, g in (("We need to talk.", "meeting.", 380, False), ("Interesting choice, lol.", "comment.", 530, False),
                         ("You always do this.", "text", 680, True)):
        sh.bubble(s_, at("b03", tk) - 0.05, 1220, y, tail="left", gold=g)
        cue(at("b03", tk) - 0.05, "pop", 0.7)
    sh.text("b02", 960, 160, "mid", gold=("something",), out=L("b03")["start"] - 0.1)
    sh.text("b03", 960, 930, "mid", gold=("hurts.",), max_w=1700)
    add(sh)
    link("split", s1, 0.8)

    # B3 · parchment: three seconds, three days
    s0, s1 = s1, b("b06")
    sh = Shot(T, "B3", s0, s1, "light", {"kind": "push", "amount": 0.04})
    sh.label("3 seconds", at("b04", "three") - 0.05, 560, 560, "name", rgb=lf.DIM)
    sh.label("3 days", at("b05", "three") - 0.05, 1360, 560, "name", rgb=lf.GOLD_HI, glow=0.5)
    hg = art.hourglass(960, 560, 0.7)
    sh.art(hg["frame"], s0 + 0.2, 0.9, width=4)
    sh.art(hg["glass"], s0 + 0.7, 0.9, width=3.5, pen=False)
    sh.text("b04", 960, 170, "mid", out=L("b05")["start"] - 0.05)
    sh.text("b05", 960, 900, "mid", gold=("days.",))
    cue(at("b05", "days."), "thud", 0.6)
    add(sh)
    link("ink_spread", s1, 0.8, pos_ref={"xy": (1360, 540)})

    # B4 · iron: 2 a.m., round thirty
    s0, s1 = s1, b("b08")
    sh = Shot(T, "B4", s0, s1, "iron", {"kind": "push", "amount": 0.05})
    t_r0, t_r1 = at("b06", "replay"), at("b07", "thirty")

    def counter(c, t, t_r0=t_r0, t_r1=t_r1):
        k = prog(t, t_r0, max(0.5, t_r1 - t_r0))
        if k <= 0:
            return
        n = max(1, int(round(lerp(1, 30, ease_in_out(k)))))
        glow_text(c, "R O U N D", 960, 330, F("label"), lf.DIM, ease_out(clamp(k * 4)), align="center")
        glow_text(c, str(n), 960, 560, F("numeral"), lf.GOLD_HI if n == 30 else lf.TEXT, 1.0, glow=0.7 if n == 30 else 0.2,
                  align="center")
    sh.add(counter)
    sh.label("2:00 a.m.", L("b06")["start"] + 0.4, 1640, 140, "small", rgb=lf.DIM)
    sh.text("b06", 960, 800, "mid", gold=("two",), max_w=1700, out=L("b07")["start"] - 0.05)
    sh.text("b07", 960, 800, "mid", gold=("thirty",), max_w=1700)
    for k in range(10):
        cue(lerp(t_r0, t_r1, k / 10), "ticks", 0.12)
    cue(t_r1, "pop", 0.8)
    add(sh)
    link("iris", s1, 0.8, pos=(960, 520))

    # B5 · quote: Encheiridion XX (first half)
    s0, s1 = s1, b("b11")
    add(quote_shot(T, "B5", s0, s1, ["b09", "b10"], intro="b08", cite=ENCH("XX"), theme="iron", size="quote_s", y=480,
                   gold=("opinion",)))
    link("blur_dissolve", s1, 0.7)

    # B6 · iron: the words came from them, the wound from you
    s0, s1 = s1, b("b13")
    sh = Shot(T, "B6", s0, s1, "iron", {"kind": "pull", "amount": 0.04})
    sh.text("b11", 960, 240, "big", style="forge", out=L("b12")["start"] - 0.1)
    sh.text("b12", 540, 600, "mid", only=range(0, 5), max_w=760)
    sh.text("b12", 1380, 600, "mid", only=range(5, 10), gold=("wound",), max_w=760)
    sh.label("THEM", L("b12")["start"], 540, 470, "label", rgb=lf.DIM)
    sh.label("YOU", at("b12", "wound"), 1380, 470, "label", rgb=lf.GOLD_HI)

    def divider(c, t, t0=L("b12")["start"]):
        k = ease_in_out(prog(t, t0, 0.6))
        if k > 0:
            c.drawLine(960, 540 - 200 * k, 960, 540 + 200 * k, lf.stroke_paint(lf.GOLD, 0.7, 2))
    sh.add(divider)
    cue(at("b12", "wound"), "thud", 0.6)
    add(sh)
    link("split", s1, 0.8)

    # B7 · parchment: the sting is natural, the rest is yours
    s0, s1 = s1, b("b15")
    sh = Shot(T, "B7", s0, s1, "light", {"kind": "drift", "amount": -14})
    t_st = at("b13", "sting.")
    sh.art(art.sparkle(960, 420, 50), t_st - 0.2, 0.5, width=4, out=L("b14")["start"])
    sh.text("b13", 960, 170, "mid", gold=("natural.",), out=L("b14")["start"] - 0.1)
    for i, (lab, tk) in enumerate((("the story", "story,"), ("the replay", "replay,"), ("the revenge", "revenge"))):
        sh.chip(lab, at("b14", tk) - 0.05, 560 + i * 400, 460)
        cue(at("b14", tk) - 0.05, "pop", 0.6)
    t_yours = at("b14", "yours.")
    sh.label("yours.", t_yours - 0.05, 960, 680, "title", rgb=lf.GOLD_HI, glow=0.4)
    sh.text("b14", 960, 930, "small", max_w=1700, style="blur")
    cue(t_yours, "thud", 0.7)
    add(sh)
    link("zoom_through", s1, 0.7)

    # B8 · quote: Encheiridion XX (the rest)
    s0, s1 = s1, b("b19")
    add(quote_shot(T, "B8", s0, s1, ["b16", "b17", "b18"], intro="b15", cite=ENCH("XX"), theme="iron", size="quote_s",
                   y=460, max_w=1400, cite_y=830, gold=("gain", "time", "delay,")))
    link("ink_spread", s1, 0.8)

    # B9 · parchment: gain time — an hourglass, one breath, another, decide
    s0, s1 = s1, b("b23")
    sh = Shot(T, "B9", s0, s1, "light", {"kind": "push", "amount": 0.035})
    hg = art.hourglass(960, 500, 1.0)
    sh.art(hg["frame"], s0 + 0.1, 0.9, width=4.5)
    sh.art(hg["glass"], s0 + 0.6, 0.9, width=4, pen=False)

    def sand(c, t, s0=s0, s1=s1):
        k = prog(t, s0 + 1.2, s1 - s0 - 1.4)
        if k <= 0:
            return
        top = 140 * (1 - k)
        bot = 140 * k
        c.drawPath(_tri(960, 490, top), lf.fill_paint(lf.GOLD, 0.55))
        c.drawPath(_mound(960, 690, bot), lf.fill_paint(lf.GOLD, 0.55))
        if k < 1:
            c.drawLine(960, 500, 960, 690 - bot * 0.6, lf.stroke_paint(lf.GOLD, 0.6, 2))
    sh.add(sand)
    sh.text("b19", 960, 900, "big", gold=("time.",), style="rise", out=L("b21")["start"] - 0.1)
    sh.text("b20", 960, 160, "mid", out=L("b21")["start"] - 0.1)
    sh.text("b21", 960, 160, "mid", gold=("minute.", "mood."), max_w=1700, out=L("b22")["start"] - 0.1)
    sh.text("b22", 960, 900, "big", gold=("decide.",), style="rise")
    cue(s0 + 0.2, "paper", 0.4)
    cue(at("b22", "decide."), "pop", 0.8)
    add(sh)
    link("flash_reveal", s1, 0.6)

    # B10 · iron: change one sentence; the key back
    s0, s1 = s1, b("b26")
    sh = Shot(T, "B10", s0, s1, "iron", {"kind": "pull", "amount": 0.04})
    sh.text("b23", 960, 160, "mid", gold=("one", "sentence"))
    t_he, t_my = at("b24", "he"), at("b24", "my")
    sh.chip("He made me angry.", t_he - 0.05, 960, 380, strike_at=t_my - 0.3)
    sh.chip("My opinion is making me angry.", t_my - 0.05, 960, 520, gold=True)
    t_key = at("b25", "key")

    def key_lock(c, t, t0=L("b25")["start"], t_key=t_key):
        k = ease_out(prog(t, t0, 0.5))
        if k > 0:
            lock_icon(c, 960, 720, s=1.8, a=k, open_=ease_out(prog(t, t_key, 0.5)))
    sh.add(key_lock)
    sh.text("b25", 960, 930, "mid", gold=("key",), max_w=1700)
    cue(t_he - 0.05, "pop", 0.6)
    cue(t_my - 0.3, "scribble", 0.5)
    cue(t_my - 0.05, "pop", 0.8)
    cue(t_key, "lock", 0.9)
    add(sh)
    link("blur_dissolve", s1, 0.7)

    # B11 · iron: owned — by law, or by choice
    s0, s1 = s1, b("b30")
    sh = Shot(T, "B11", s0, s1, "iron", {"kind": "push", "amount": 0.05})
    sh.text("b26", 960, 170, "mid", gold=("chains.",), max_w=1700, out=L("b27")["start"] - 0.1)
    sh.text("b27", 960, 420, "big", style="forge", gold=("owns",))
    sh.add(chain(art.chain_links(300, 580, 1620, 580, link=52, w=22), L("b27")["start"], 1.0, glow=0.8))
    sh.chip("owned by law", at("b28", "law.") - 0.1, 620, 780)
    sh.chip("owned by choice", at("b29", "choice.") - 0.1, 1300, 780, gold=True)
    cue(L("b27")["start"], "chain", 0.8)
    cue(at("b28", "law.") - 0.1, "pop", 0.6)
    cue(at("b29", "choice.") - 0.1, "thud", 0.8)
    add(sh)
    link("zoom_through", s1, 0.7)

    # B12 · dark: the chain with an emperor's name on it
    s0, s1 = s1, b("c01")
    sh = Shot(T, "B12", s0, s1, "dark", {"kind": "rise", "amount": 20})
    t_emp = at("b31", "emperor's")
    sh.art(art.laurel_wreath(960, 470, 210), t_emp - 0.5, 1.3, width=4)
    sh.text("b30", 960, 160, "mid", gold=("almost",))
    sh.text("b31", 960, 880, "mid", gold=("emperor's",))
    cue(t_emp - 0.5, "riser", 0.6)
    add(sh)
    link("bars", s1, 1.0)

    # ============================================================ CHAIN III · fear
    s0, s1 = s1, b("c02")
    add(chapter_card(T, "C1", s0, s1, "c01", "C H A I N   I I I"))
    cue(s0 + 0.3, "chain", 0.6)
    cue(L("c01")["start"], "clang", 0.7)
    link("ink_spread", s1, 0.8, pos_ref={"xy": (1320, 760)})

    # C2 · parchment: free; teaching in Rome
    s0, s1 = s1, b("c04")
    sh = Shot(T, "C2", s0, s1, "light", {"kind": "drift", "amount": 14})
    sk2 = art.shackle(620, 560, 1.3)
    t_free = at("c02", "free.")
    sh.art(sk2["cuff"], s0 + 0.1, 0.9, width=4.5, out=t_free)
    sh.art(sk2["ring"], s0 + 0.5, 0.4, width=4, pen=False, out=t_free)
    sh.fx("sparks", t_free, 620, 560, n=24, seed=4, spread=360)
    sh.chip("free", t_free - 0.05, 620, 560, gold=True)
    sh.art(art.open_book(1330, 420, 720, 270), L("c03")["start"], 1.1, width=4)
    sh.label("ROME", at("c03", "Rome."), 1330, 800, "label", rgb=lf.GOLD)
    sh.text("c02", 960, 160, "mid", gold=("free.",), max_w=1700, out=L("c03")["start"] - 0.1)
    sh.text("c03", 960, 160, "mid", gold=("teaching",))
    cue(t_free, "chain", 0.6)
    cue(t_free, "shimmer", 0.5)
    cue(L("c03")["start"], "page", 0.6)
    add(sh)
    link("split", s1, 0.8)

    # C3 · iron: Domitian; the old master put to death
    s0, s1 = s1, b("c07")
    sh = Shot(T, "C3", s0, s1, "iron", {"kind": "push", "amount": 0.05})
    t_dom = at("c04", "Domitian.")
    sh.art(art.judge_chair(600, 860, 0.72), t_dom - 0.4, 1.3, width=4)
    sh.art(art.laurel_wreath(600, 290, 90), t_dom, 0.7, width=3.5, pen=False)
    sh.label("D O M I T I A N", t_dom, 600, 170, "label", rgb=lf.GOLD_HI)
    sh.text("c04", 1300, 330, "mid", max_w=900, out=L("c05")["start"] - 0.1)
    sh.text("c05", 1300, 400, "mid", gold=("banished",), max_w=900, out=L("c06")["start"] - 0.1)
    t_death = at("c06", "death.")
    sh.chip("Epaphroditus", at("c06", "Epaphroditus?") - 0.05, 1300, 420, strike_at=t_death)
    sh.text("c06", 1300, 620, "small", only=range(5, 12), max_w=800, style="blur")
    cue(t_dom, "boom", 0.6)
    cue(t_death, "thud", 0.9)
    punches.append((t_death, 0.04))
    add(sh)
    link("blur_dissolve", s1, 0.7)

    # C4 · iron: everything again
    s0, s1 = s1, b("c08")
    sh = Shot(T, "C4", s0, s1, "iron", {"kind": "pull", "amount": 0.03})
    sh.text("c07", 960, 200, "mid", only=range(0, 4), gold=("again.",))
    toks = ["students.", "city.", "home."]
    ts = [at("c07", tk) - 0.05 for tk in toks]
    for i, (lab, t_) in enumerate(zip(["his students", "his city", "his home"], ts)):
        sh.chip(lab, t_, 560 + i * 400, 560, strike_at=t_ + 0.45)
        cue(t_, "pop", 0.6)
        cue(t_ + 0.45, "scribble", 0.3)
    add(sh)
    link("flash_reveal", s1, 0.6)

    # C5 · parchment: across the sea to Nicopolis
    s0, s1 = s1, b("c09")
    sh = Shot(T, "C5", s0, s1, "light", {"kind": "drift", "amount": -12})
    sm = art.sea_map(220, 1700, 520)
    sh.art(sm["left"], s0 + 0.1, 1.2, width=4)
    sh.art(sm["right"], s0 + 0.5, 1.2, width=4)
    sh.art(art.waves(700, 1220, 700, rows=3), s0 + 0.9, 1.0, width=2.5, pen=False, glow=0.4)
    t_sea = at("c08", "sea,")
    sh.art(sm["course"], t_sea - 0.2, 1.4, width=3.5, pen=False)
    route = bezier(sm["rome"], (220 + 520, 520 - 380), (1700 - 640, 520 - 200), sm["nicopolis"], 60)
    t_go, t_end = t_sea, end_of("c08") + 0.3

    def sail(c, t, route=route, t_go=t_go, t_end=t_end):
        k = ease_in_out(prog(t, t_go, t_end - t_go))
        if k <= 0:
            return
        i = min(len(route) - 2, int(k * (len(route) - 1)))
        x, y = route[i]
        d = art.ship(x, y - 30, 0.32)
        for part in ("hull", "mast", "sail", "oars"):
            d[part].draw(c, 1.0, width=3, pen=False, glow=0.4)
    sh.add(sail)
    sh.label("ROME", s0 + 0.8, sm["rome"][0] + 20, sm["rome"][1] - 40, "label", rgb=lf.GOLD)
    sh.label("NICOPOLIS", at("c08", "Nicopolis."), sm["nicopolis"][0] - 30, sm["nicopolis"][1] + 70, "label", rgb=lf.GOLD_HI)
    sh.text("c08", 960, 960, "mid", gold=("Nicopolis.",), max_w=1700)
    cue(s0 + 0.2, "scribble", 0.4)
    cue(t_sea, "whoosh", 0.4)
    add(sh)
    link("zoom_through", s1, 0.7)

    # C6 · iron: where men break — fear
    s0, s1 = s1, b("c11")
    sh = Shot(T, "C6", s0, s1, "iron", {"kind": "push", "amount": 0.06})
    sh.text("c09", 960, 400, "mid", gold=("break.",))
    sh.text("c10", 960, 640, "big", style="forge", gold=("fear.",))
    t_fear = at("c10", "fear.")
    sh.fx("flash", t_fear, 960, 600, strength=0.5)
    cue(t_fear, "boom", 0.7)
    punches.append((t_fear, 0.04))
    add(sh)
    link("blur_dissolve", s1, 0.7)

    # C7 · iron: what fear threatens; the lock nobody has to close
    s0, s1 = s1, b("c13")
    sh = Shot(T, "C7", s0, s1, "iron", {"kind": "drift", "amount": 16})
    labs = ["the job", "the money", "the approval", "the place in the room"]
    toks = ["job.", "money.", "approval.", "place"]
    xs = [560, 960, 1360, 960]
    ys = [300, 300, 300, 420]
    for i in range(4):
        t_ = at("c11", toks[i]) - 0.05
        sh.chip(labs[i], t_, xs[i], ys[i], gold=(i == 3))
        cue(t_, "pop", 0.6)
    t_lock = at("c12", "lock")

    def own_lock(c, t, t0=L("c12")["start"], t_lock=t_lock):
        k = ease_out(prog(t, t0, 0.5))
        if k > 0:
            lock_icon(c, 960, 690, s=2.3, a=k, open_=1 - ease_out(prog(t, t_lock, 0.4)))
    sh.add(own_lock)
    sh.text("c12", 960, 940, "mid", gold=("yourself.",), max_w=1700)
    cue(t_lock, "lock", 1.0)
    add(sh)
    link("iris", s1, 0.8, pos=(960, 690))

    # C8 · quote: Discourses I.1 (chains, lament)
    s0, s1 = s1, b("c15")
    add(quote_shot(T, "C8", s0, s1, "c14", intro="c13", cite=DISC, theme="iron", y=520, gold=("lament?",)))
    link("blur_dissolve", s1, 0.7)

    # C9 · quote: Discourses I.1 (the fettered leg)
    s0, s1 = s1, b("c17")
    add(quote_shot(T, "C9", s0, s1, ["c15", "c16"], cite=DISC, theme="iron", size="quote_s", y=480, gold=("will",)))
    link("split", s1, 0.8)

    # C10 · parchment: what a tyrant can take, and what he cannot
    s0, s1 = s1, b("c19")
    sh = Shot(T, "C10", s0, s1, "light", {"kind": "push", "amount": 0.04})
    toks = ["leg.", "city.", "move."]
    for i, (lab, tk) in enumerate(zip(["your leg", "your city", "your freedom to move"], toks)):
        t_ = at("c17", tk) - 0.05
        sh.chip(lab, t_, 560 + i * 400, 400, strike_at=t_ + 0.4)
        cue(t_, "pop", 0.5)
    t_j = at("c18", "judgment.")
    sh.chip("your judgment", t_j - 0.05, 960, 640, gold=True, size="bubble")
    sh.art(art.sparkle(1210, 600, 34), t_j + 0.1, 0.5, width=3.5)
    sh.text("c17", 960, 170, "mid", gold=("tyrant",), max_w=1700, out=L("c18")["start"] - 0.1)
    sh.text("c18", 960, 170, "mid", gold=("cannot",), max_w=1700)
    cue(t_j, "shimmer", 0.7)
    add(sh)
    link("ink_spread", s1, 0.8, pos_ref={"xy": (960, 640)})

    # C11 · warm dark quote: Encheiridion XXI
    s0, s1 = s1, b("c22")
    add(quote_shot(T, "C11", s0, s1, ["c20", "c21"], intro="c19", cite=ENCH("XXI"), theme="dark", size="quote_s", y=470,
                   cite_y=820, gold=("daily",)))
    link("flash_reveal", s1, 0.6)

    # C12 · iron: shrink the fear
    s0, s1 = s1, b("c24")
    sh = Shot(T, "C12", s0, s1, "iron", {"kind": "pull", "amount": 0.04})
    t_sh = at("c22", "shrink")

    def shrink(c, t, s0=s0, t_sh=t_sh):
        a = ease_out(prog(t, s0, 0.5))
        if a <= 0:
            return
        sc = lerp(3.4, 1.1, ease_in_out(prog(t, t_sh, 1.6)))
        lock_icon(c, 960, 520, s=sc, a=a, open_=0.0)
    sh.add(shrink)
    sh.text("c22", 960, 160, "mid", gold=("shrink",), max_w=1700)
    sh.text("c23", 960, 900, "mid", gold=("controlled",), max_w=1700)
    cue(t_sh, "swell", 0.5)
    add(sh)
    link("split", s1, 0.8)

    # C13 · parchment: a school in exile
    s0, s1 = s1, b("c27")
    sh = Shot(T, "C13", s0, s1, "light", {"kind": "push", "amount": 0.045})
    t_sch = at("c25", "school.")
    sh.art(art.open_book(860, 400, 720, 330), t_sch - 0.3, 1.2, width=4)
    sh.art(art.flame(1420, 700, 0.6), t_sch + 0.4, 0.8, width=3.5)
    sh.glow_spot(1420, 600, 180, t_sch + 0.8, strength=0.45)
    sh.label("NICOPOLIS", s0 + 0.4, 960, 120, "label", rgb=lf.GOLD)
    sh.text("c24", 960, 200, "mid", gold=("only",), max_w=1700, out=L("c25")["start"] - 0.1)
    sh.text("c25", 960, 880, "big", gold=("school.",), style="rise", out=L("c26")["start"] - 0.1)
    sh.text("c26", 960, 880, "mid", gold=("single", "word."), max_w=1700)
    cue(t_sch - 0.3, "page", 0.6)
    add(sh)
    link("blur_dissolve", s1, 0.7)

    # C14 · iron: Arrian's notes reach a future emperor
    s0, s1 = s1, b("c30")
    sh = Shot(T, "C14", s0, s1, "iron", {"kind": "drift", "amount": -16})
    sc2 = art.scroll(640, 560, 560, 280)
    sh.art(sc2["scroll"], s0 + 0.1, 1.0, width=4)
    sh.art(art.handwriting(410, 470, 420, lines=5, gap=40, seed=3), L("c27")["start"] + 0.4, 2.2, width=2.5, glow=0.5)
    sh.chip("Arrian", at("c27", "Arrian") - 0.05, 640, 800)
    t_e = at("c28", "emperor.")
    sh.art(art.laurel_wreath(1340, 480, 150), t_e - 0.4, 1.0, width=3.5)
    sh.label("MARCUS AURELIUS", at("c29", "Marcus"), 1340, 700, "label", rgb=lf.GOLD_HI)
    sh.label("Meditations, Book I", at("c29", "thanked"), 1340, 750, "small")
    sh.text("c27", 960, 160, "mid", gold=("Arrian",), out=L("c28")["start"] - 0.1)
    sh.text("c28", 960, 160, "mid", gold=("emperor.",), max_w=1700, out=L("c29")["start"] - 0.1)
    sh.text("c29", 960, 160, "mid", max_w=1750)
    cue(L("c27")["start"] + 0.4, "scribble", 0.6)
    cue(t_e - 0.4, "shimmer", 0.6)
    add(sh)
    link("zoom_through", s1, 0.7)

    # C15 · dark: the emperor learned freedom from a slave
    s0, s1 = s1, b("z01")
    sh = Shot(T, "C15", s0, s1, "dark", {"kind": "push", "amount": 0.05})
    falling = art.chain_links(500, 120, 1420, 160, link=56, w=24)
    sh.add(chain(falling, s0, 0.01, snap_at=s0 + 0.6, brk=0, glow=0.6))
    sh.text("c30", 960, 540, "big", style="forge", gold=("freedom", "slave."), max_w=1500)
    cue(s0 + 0.6, "chain", 0.6)
    cue(at("c30", "slave."), "boom", 0.6)
    add(sh)
    link("bars", s1, 1.0)

    # ============================================================ CLOSE
    # Z1 · iron: three chains again; all snap the same way
    s0, s1 = s1, b("z07")
    sh = Shot(T, "Z1", s0, s1, "iron", {"kind": "push", "amount": 0.03})
    t_same = at("z05", "same")
    for i, (lab, lid) in enumerate((("WHAT YOU CAN'T CONTROL", "z02"), ("WHAT PEOPLE SAY", "z03"), ("WHAT YOU FEAR TO LOSE", "z04"))):
        x = X3[i]
        sh.add(chain(art.chain_links(x, 170, x, 660, link=56, w=24), L(lid)["start"] - 0.1, 0.8, snap_at=t_same + i * 0.1,
                     brk=4, fade_all=True))
        sh.label(lab, L(lid)["start"], x, 760, "label", rgb=lf.GOLD if i < 2 else lf.GOLD_HI)
        cue(L(lid)["start"] - 0.1, "chain", 0.5)
    sh.fx("sparks", t_same, 960, 420, n=40, seed=21, spread=900)
    sh.text("z01", 960, 100, "mid", out=L("z05")["start"] - 0.1)
    sh.text("z05", 960, 100, "mid", gold=("same",), out=L("z06")["start"] - 0.1)
    sh.text("z06", 960, 930, "mid", gold=("worth",), max_w=1700)
    cue(t_same, "clang", 0.9)
    punches.append((t_same, 0.05))
    add(sh)
    link("iris", s1, 0.8, pos=(960, 420))

    # Z2 · quote: Encheiridion V
    s0, s1 = s1, b("z08")
    add(quote_shot(T, "Z2", s0, s1, "z07", cite=ENCH("V"), theme="iron", y=500, gold=("opinions",)))
    link("flash_reveal", s1, 0.6)

    # Z3 · iron: he was a slave and free; you are free; who's in chains?
    s0, s1 = s1, b("z11")
    sh = Shot(T, "Z3", s0, s1, "iron", {"kind": "pull", "amount": 0.05})
    sh.text("z08", 960, 260, "big", style="forge", gold=("free.",), max_w=1800)
    sh.text("z09", 960, 470, "big", style="forge", gold=("free.",))
    t_q = L("z10")["start"]
    sh.text("z10", 960, 720, "big", style="forge", gold=("chains?",))
    sh.add(chain(art.chain_links(200, 900, 1720, 900, link=54, w=24), t_q, 1.2, glow=0.9, shake_from=t_q + 1.0))
    cue(t_q, "chain", 0.9)
    cue(at("z10", "chains?"), "clang", 0.8)
    add(sh)
    link("blur_dissolve", s1, 0.8)

    # Z4 · dark: send it; tomorrow another Stoic; end screen
    s0 = s1
    end = T.duration + 12.0
    sh = Shot(T, "Z4", s0, end, "dark", {"kind": "push", "amount": 0.02})
    t_send = at("z11", "Send")

    def plane(c, t, t_send=t_send):
        k = prog(t, t_send, 1.6)
        if k <= 0 or k >= 1:
            return
        x = lerp(300, 1700, ease_in_out(k))
        y = 560 - 160 * math.sin(math.pi * k)
        art.paper_plane(x, y, 1.1, -0.35 * math.cos(math.pi * k)).draw(c, 1.0, width=4, pen=False)
    sh.add(plane)
    sh.text("z11", 960, 220, "mid", gold=("replaying",), max_w=1600, out=L("z12")["start"] - 0.1)
    sh.text("z12", 960, 560, "title", gold=("chain.",), style="forge", max_w=1700, out=T.duration + 1.5)
    sh.art(art.sparkle(480, 400, 46), T.duration + 1.9, 0.6, width=4)
    sh.label("THE STEADFAST", T.duration + 2.0, 480, 520, "wordmark", rgb=lf.GOLD_HI, glow=0.5)
    sh.label("Ancient wisdom. Unshaken mind.", T.duration + 2.6, 480, 600, "small")
    cue(t_send, "whoosh", 0.6)
    cue(L("z12")["start"], "chain", 0.6)
    cue(T.duration + 2.0, "shimmer", 0.6)
    add(sh)

    return {"scenes": scenes, "cues": sorted(cues), "end": end, "transitions": transitions, "punches": punches}


def _tri(cx, y_neck, h):
    """Sand left in the top bulb: a triangle sitting on the neck."""
    p = lf.skia.Path()
    if h > 1:
        p.moveTo(cx - h * 0.45, y_neck - h)
        p.lineTo(cx + h * 0.45, y_neck - h)
        p.lineTo(cx, y_neck)
        p.close()
    return p


def _mound(cx, y_floor, h):
    p = lf.skia.Path()
    if h > 1:
        p.moveTo(cx - h * 0.5, y_floor)
        p.quadTo(cx, y_floor - h * 0.9, cx + h * 0.5, y_floor)
        p.close()
    return p
