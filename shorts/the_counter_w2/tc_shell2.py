"""THE COUNTER, week 2 (from Rep 08, 06/12/2026): the same series shell, rebuilt around what the week-1 curves showed.
Week 1 lost viewers between 50% and 75% of every rep: the action ended at ~7 s and the rest was a quote and a CTA card standing
still. So, in shell v2:
  * the story has a SECOND TURN near 10 s (a visible change in the world and in the man), and the action keeps moving under the
    quote, which is laid over the scene instead of replacing it;
  * the CTA card is gone: one short line ("Send it to him.", 4 words, ~1.6 s) over the moving loop-return, with the sign-off
    under the counter; "One Stoic rep a day" lives only in the caption;
  * total 19-21 s (week 1: 15-17 s, whose relative retention was worse than the 21-s reels).
Everything else stays: series label, gold split-flap counter with its unit, the same man (rig v5), hook legible on frame 0, loop."""
import numpy as np, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tc_shell as S1
from tc_shell import *

def init_shell2(ep, unit, cta='Send it to him.'):
    init_shell(ep, unit)
    TX['cta'] = word_block([[(cta, 'News-D500i', 92, B.GOLD, True)]], line_gap=1.1)

def shell_text2(img, t, dur, sched, hook_exit, quote_dev, counter, cite_dy=18):
    """sched: hook (0, b), quote (a, b), cta (a, b). The quote sits over the moving scene; the CTA line + sign-off are short."""
    B.comp(img, TX['series'], LABEL_Y - 40, 0.9)
    a, b = sched['hook']
    if t < b: B.comp(img, TX['hook'][0], HOOK_Y, 1.0, glow=TX['hook'][1], glow_a=0.55 + 0.05 * math.sin(2 * math.pi * 13 * t / dur))
    elif t < b + 0.7: hook_exit(img, t, b)
    elif t >= dur - 0.55:
        u = ramp(t, dur - 0.55, dur - 0.03)
        B.comp(img, TX['hook'][0], HOOK_Y, u, -10 * (1 - u), 7 * (1 - u), glow=TX['hook'][1], glow_a=(0.55 + 0.05 * math.sin(2 * math.pi * 13 * t / dur)) * u)
    a, b = sched['quote']
    if a <= t < b + 0.6:
        quote_dev(img, t, a, b)
        ui = ramp(t, a + 0.45, a + 0.75); uo = ramp(t, b, b + 0.45)
        B.comp(img, TX['cite'], HOOK_Y + TX['quote'][2][-1][3] + cite_dy, ui * (1 - uo), 8 * (1 - ui))
    a, b = sched['cta']
    na = 0.0
    if a <= t < b + 0.45:
        ui = ramp(t, a, a + 0.25); uo = ramp(t, b, b + 0.40)
        B.comp(img, TX['cta'][0], HOOK_Y + 40, ui * (1 - uo), 10 * (1 - ui) - 12 * uo, 4 * (1 - ui) + 3 * uo,
               glow=TX['cta'][1], glow_a=0.5 * ui * (1 - uo))
        na = ramp(t, a + 0.10, a + 0.35) * (1 - ramp(t, b, b + 0.40))
    counter.draw(img, t, unit_a=1 - na)
    if na > 0.003:
        B.comp(img, TX['next'], CNT_Y + TX['d0'][0].shape[0] - 72, na, 6 * (1 - na))

def schedule(hook_words, quote_words, cite_words, run_end, turn, dur_extra=0.0, lead=1.2):
    """times that respect the reading rule (0.5 s + 0.27 s per word, counted from when the block is complete)"""
    hook_b = max(2.6, rt(hook_words))
    q_a = turn + 0.6
    q_b = q_a + lead + rt(quote_words + cite_words)       # lead = time the quote device needs to complete the block
    c_a = q_b + 0.45
    c_b = c_a + 0.25 + rt(4)
    dur = c_b + 0.45 + 1.05 + dur_extra
    return dict(hook=(0.0, hook_b), quote=(q_a, q_b), cta=(c_a, c_b)), dur
