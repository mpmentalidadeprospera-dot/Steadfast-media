#!/usr/bin/env python3
"""Sound for the long-form videos: effects synthesized from scratch + a stoic drone bed.

No samples and no third-party music, so nothing can be claimed by Content ID.

    python sound.py --narr DIR --cues work/cues.json --out work/mix.wav
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 48000
RNG = np.random.default_rng(42)


def env(n, attack, release, sr=SR):
    t = np.arange(n) / sr
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    r = np.exp(-np.maximum(t - attack, 0) / max(release, 1e-4))
    return a * r


def lowpass(x, cutoff):
    alpha = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):  # one-pole; fine for short effects
        acc = (1 - alpha) * v + alpha * acc
        y[i] = acc
    return y


def fft_band(x, lo, hi):
    spec = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    spec[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(spec, len(x))


def box(x, k):
    """Moving average of width k, same as np.convolve(x, np.ones(k) / k, mode="same") but O(n) (cumulative sums):
    the direct convolution took over 10 minutes on a 9-minute mix."""
    n = len(x)
    c = np.concatenate([[0.0], np.cumsum(x, dtype=np.float64)])
    m = np.arange(n) + (k - 1) // 2
    hi = np.minimum(m, n - 1) + 1
    lo = np.maximum(0, m - k + 1)
    return (c[hi] - c[lo]) / k


def reverb(x, seconds=1.6, mix=0.25):
    n = int(seconds * SR)
    ir = RNG.standard_normal(n) * np.exp(-np.arange(n) / (SR * seconds / 5))
    ir = fft_band(ir, 200, 6000)
    ir /= np.max(np.abs(ir)) + 1e-9
    from scipy.signal import fftconvolve

    dry = np.concatenate([x, np.zeros(n)])
    wet = fftconvolve(x, ir)[: len(dry)] * 0.08
    wet = np.pad(wet, (0, len(dry) - len(wet)))
    return dry * (1 - mix) + wet * mix


def stereo(x, pan=0.0):
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    return np.stack([x * l, x * r], axis=1)


# ---------------------------------------------------------------- effects

def boom():
    n = int(2.4 * SR)
    t = np.arange(n) / SR
    f = 52 * np.exp(-t * 0.9) + 34
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.005, 0.9)
    thump = fft_band(RNG.standard_normal(n), 30, 400) * env(n, 0.002, 0.08) * 0.6
    return stereo(reverb(sub + thump, 2.2, 0.3)[:n])


def whoosh():
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    noise = RNG.standard_normal(n)
    shape = np.sin(np.pi * np.clip(t / 0.75, 0, 1)) ** 2
    bands = sum(fft_band(noise, lo, lo * 2.5) * np.exp(-((t - c) ** 2) / 0.02) for lo, c in ((400, 0.2), (900, 0.38), (1800, 0.55)))
    x = bands * shape * 0.5
    pan = np.linspace(-0.7, 0.7, n)
    return np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], axis=1)


def pop():
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    f = 260 + 700 * np.exp(-t * 45)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.05)
    click = fft_band(RNG.standard_normal(n), 2000, 9000) * env(n, 0.0005, 0.004) * 0.25
    return stereo((x + click) * 0.8)


def thud():
    n = int(0.8 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * (95 * np.exp(-t * 3) + 45) * t) * env(n, 0.003, 0.18)
    x += fft_band(RNG.standard_normal(n), 60, 800) * env(n, 0.001, 0.05) * 0.5
    return stereo(reverb(x, 1.2, 0.25)[:n])


def shimmer(seconds=2.2):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, base in enumerate((1318.5, 1975.5, 2637.0, 3135.9)):
        det = 1 + RNG.uniform(-0.004, 0.004)
        x += np.sin(2 * np.pi * base * det * t + RNG.uniform(0, 6)) * (0.5 + 0.5 * np.sin(2 * np.pi * (5 + k) * t)) / (k + 1.5)
    x *= np.sin(np.pi * np.clip(t / seconds, 0, 1)) ** 1.5 * 0.35
    return np.stack([x, np.roll(x, int(0.011 * SR))], axis=1)


def ticks(seconds=2.3):
    n = int(seconds * SR)
    x = np.zeros(n)
    t = 0.0
    while t < seconds - 0.05:
        i = int(t * SR)
        m = min(n - i, int(0.01 * SR))
        x[i : i + m] += fft_band(RNG.standard_normal(m), 3000, 9000) * np.exp(-np.arange(m) / (0.0015 * SR)) * 0.5
        phase = t / seconds
        t += 0.03 + 0.12 * (1 - np.sin(np.pi * phase))
    return stereo(x)


def alarm(seconds=1.3):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    ring = np.sin(2 * np.pi * 2350 * t) + 0.5 * np.sin(2 * np.pi * 3610 * t) + 0.3 * np.sin(2 * np.pi * 5100 * t)
    hammer = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 17 * t))
    x = ring * hammer * env(n, 0.01, 0.9) * 0.22
    return stereo(x, 0.35)


def paper():
    n = int(0.7 * SR)
    t = np.arange(n) / SR
    x = fft_band(RNG.standard_normal(n), 1500, 7000) * (np.abs(np.sin(2 * np.pi * 9 * t)) ** 3) * env(n, 0.05, 0.25) * 0.45
    return stereo(x, -0.2)


def scribble(seconds=2.4):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    mod = np.clip(np.sin(2 * np.pi * 6.5 * t) + 0.3 * np.sin(2 * np.pi * 13 * t), 0, None)
    x = fft_band(RNG.standard_normal(n), 2500, 8000) * mod * 0.12 * np.sin(np.pi * np.clip(t / seconds, 0, 1))
    return stereo(x, 0.25)


def swell(seconds=2.0):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    x = fft_band(RNG.standard_normal(n), 80, 1500) * (t / seconds) ** 2.5 * 0.5
    x += np.sin(2 * np.pi * 73.4 * t) * (t / seconds) ** 2 * 0.4
    return stereo(reverb(x, 1.5, 0.3)[:n])


def lock():
    n = int(0.35 * SR)
    x = np.zeros(n)
    for start, f in ((0.0, 3200), (0.075, 2100)):
        i = int(start * SR)
        m = int(0.06 * SR)
        tt = np.arange(m) / SR
        x[i : i + m] += (np.sin(2 * np.pi * f * tt) + fft_band(RNG.standard_normal(m), 3000, 10000) * 0.6) * np.exp(-tt / 0.008)
    return stereo(x * 0.6)


def spark():
    n = int(0.5 * SR)
    x = np.zeros(n)
    for k in range(14):
        i = int(RNG.uniform(0, 0.35) * SR)
        m = int(0.008 * SR)
        x[i : i + m] += fft_band(RNG.standard_normal(m), 4000, 12000) * np.exp(-np.arange(m) / (0.0012 * SR)) * RNG.uniform(0.2, 0.6)
    return np.stack([x, np.roll(x, 97)], axis=1) * 0.7 + shimmer(0.5) * 0.4


def flash_fx():
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    rise = np.clip(t / 0.4, 0, 1) ** 2 * np.exp(-np.maximum(t - 0.4, 0) / 0.12)
    x = fft_band(RNG.standard_normal(n), 1500, 12000) * rise * 0.5
    x += sum(np.sin(2 * np.pi * f * t) for f in (880, 1320, 1760)) * rise * 0.08
    return np.stack([x, np.roll(x, 211)], axis=1) * 0.55


def riser(seconds=0.9):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    f = 180 + 700 * (t / seconds) ** 2
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / seconds) ** 2 * 0.3
    x += fft_band(RNG.standard_normal(n), 600, 5000) * (t / seconds) ** 3 * 0.25
    return stereo(x)


def page_fx():
    n = int(0.55 * SR)
    t = np.arange(n) / SR
    x = fft_band(RNG.standard_normal(n), 900, 6500) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 24 * t))) * env(n, 0.03, 0.14) * 0.6
    pan = np.linspace(-0.6, 0.6, n)
    return np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], axis=1)


def ink_fx():
    n = int(1.0 * SR)
    t = np.arange(n) / SR
    swell_ = fft_band(RNG.standard_normal(n), 60, 900) * np.clip(t / 0.6, 0, 1) ** 2 * np.exp(-np.maximum(t - 0.6, 0) / 0.1) * 0.6
    blub = np.sin(2 * np.pi * (120 * np.exp(-np.maximum(t - 0.55, 0) * 6) + 50) * t) * np.exp(-np.maximum(t - 0.55, 0) / 0.15) * (t > 0.55) * 0.6
    return stereo(reverb(swell_ + blub, 1.4, 0.3)[:n])


def flip_fx():
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    x = fft_band(RNG.standard_normal(n), 700, 5000) * np.exp(-((t - 0.08) ** 2) / 0.0012) * 0.45
    i = int(0.15 * SR)
    m = int(0.01 * SR)
    x[i : i + m] += fft_band(RNG.standard_normal(m), 1500, 7000) * np.exp(-np.arange(m) / (0.002 * SR)) * 0.5
    return stereo(x)


def chain(seconds=0.9):
    """Links of an iron chain rattling: short inharmonic metallic ticks."""
    n = int(seconds * SR)
    x = np.zeros(n)
    rng = np.random.default_rng(7)
    for k in range(9):
        i = int(rng.uniform(0, seconds * 0.75) * SR)
        m = min(n - i, int(0.18 * SR))
        tt = np.arange(m) / SR
        for f, a in ((2140, 0.5), (3390, 0.35), (5210, 0.25), (1260, 0.3)):
            x[i:i + m] += a * np.sin(2 * np.pi * f * rng.uniform(0.95, 1.05) * tt) * np.exp(-tt / 0.03)
    return stereo(reverb(x * 0.35, 0.8, 0.2), 0.1)


def clang(seconds=2.4):
    """A heavy iron gate or bar landing: low inharmonic ring with a hard attack."""
    n = int(seconds * SR)
    tt = np.arange(n) / SR
    x = np.zeros(n)
    for f, a, d in ((96, 0.6, 0.9), (183, 0.45, 0.7), (412, 0.3, 0.45), (690, 0.2, 0.3), (1130, 0.12, 0.18)):
        x += a * np.sin(2 * np.pi * f * tt) * np.exp(-tt / d)
    x[: int(0.01 * SR)] += RNG.normal(0, 0.6, int(0.01 * SR))
    return stereo(reverb(x * 0.5, 1.8, 0.3))


EFFECTS = {"boom": boom, "whoosh": whoosh, "pop": pop, "thud": thud, "shimmer": shimmer, "ticks": ticks,
           "alarm": alarm, "paper": paper, "scribble": scribble, "swell": swell, "lock": lock,
           "spark": spark, "flash": flash_fx, "riser": riser, "page": page_fx, "ink": ink_fx, "flip": flip_fx,
           "chain": chain, "clang": clang}


def curtain_fx(seconds=1.4):
    """A heavy velvet drop curtain: a soft fabric rush that swells as it falls, then lands with a low thump."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    noise = fft_band(RNG.standard_normal(n), 180, 2400)
    rush = noise * np.clip(t / 0.55, 0, 1) ** 2 * np.exp(-np.clip(t - 0.55, 0, None) / 0.12) * 0.5
    land = np.zeros(n)
    i = int(0.56 * SR)
    m = n - i
    tt = np.arange(m) / SR
    land[i:] = np.sin(2 * np.pi * (70 * np.exp(-tt * 6) + 42) * tt) * np.exp(-tt / 0.16) * 0.8
    return stereo(reverb(rush + land, 1.2, 0.2))


def snap_fx():
    """A taut string cut: a bright tick and a fast, falling twang."""
    n = int(0.7 * SR)
    t = np.arange(n) / SR
    tick = fft_band(RNG.standard_normal(n), 2500, 9000) * np.exp(-t / 0.012) * 0.6
    f = 520 * np.exp(-t * 3.5) + 180
    twang = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.18) * 0.45
    return stereo(reverb(tick + twang, 0.8, 0.18), 0.1)


def pluck(f, seconds=2.2, bright=0.5):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for h, a in ((1, 1.0), (2, 0.5 * bright), (3, 0.28 * bright), (4, 0.12 * bright)):
        x += a * np.sin(2 * np.pi * f * h * t) * np.exp(-t * (1.6 + h * 0.9))
    return x * np.minimum(1, t / 0.004)


def wind_fx(seconds=1.6):
    """Night air through an opening window: a soft gust that swells and settles, with a faint wooden creak."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    gust = fft_band(RNG.standard_normal(n), 150, 1400) * np.sin(np.pi * np.clip(t / seconds, 0, 1)) ** 2 * 0.55
    creak = np.zeros(n)
    i, m = int(0.15 * SR), int(0.35 * SR)
    tt = np.arange(m) / SR
    f = 210 + 60 * np.sin(2 * np.pi * 3 * tt)
    creak[i:i + m] = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-tt / 0.12) * 0.05
    return stereo(reverb(gust + lowpass(creak, 1800), 1.4, 0.25))


def starfall_fx(seconds=1.5):
    """A shower of falling light: high glassy tones sliding down, scattered like sparks."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    rng = np.random.default_rng(11)
    for _ in range(9):
        t0 = rng.uniform(0, seconds * 0.55)
        i = int(t0 * SR)
        m = n - i
        tt = np.arange(m) / SR
        f = rng.uniform(1800, 3200) * np.exp(-tt * 1.1)
        x[i:] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.35) * 0.09
    air = fft_band(RNG.standard_normal(n), 3000, 9000) * np.sin(np.pi * t / seconds) ** 2 * 0.08
    return stereo(reverb(x + air, 1.6, 0.3))


EFFECTS.update({"curtain": curtain_fx, "snap": snap_fx, "wind": wind_fx, "starfall": starfall_fx})


def signature_fx(seconds=4.2):
    """The Steadfast sting (format v2, the same in every long video): a breath of air rising into a deep impact,
    two bells a fifth apart (E and B) and their octave shimmering out, over a low E and B that fade."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    rise = fft_band(np.random.default_rng(5).standard_normal(n), 300, 5000) * np.clip(t / 0.5, 0, 1) ** 3 * (t < 0.5) * 0.35
    hit_i = int(0.5 * SR)
    tt = np.clip(t - 0.5, 0, None)
    on = t >= 0.5
    impact = on * np.sin(2 * np.pi * (48 * np.exp(-tt * 2.5) + 36) * tt) * np.exp(-tt / 0.9) * 0.9
    bells = np.zeros(n)
    for f, a, d in ((659.25, 0.22, 1.6), (987.77, 0.18, 1.4), (1318.5, 0.08, 1.1)):
        bells += on * (np.sin(2 * np.pi * f * tt) + 0.15 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 4)) * np.exp(-tt / d) * a
    low = on * (np.sin(2 * np.pi * 82.41 * tt) * 0.25 + np.sin(2 * np.pi * 123.47 * tt) * 0.15) * np.minimum(1, tt / 0.3) * np.exp(-tt / 1.6)
    x = rise + impact + bells + low
    x *= np.minimum(1, (seconds - t) / 0.6)
    return stereo(reverb(x, 2.6, 0.32))


EFFECTS.update({"signature": signature_fx})


def crack_fx(seconds=1.6):
    """Struck stone (marble world, long-form #5): a sharp dry snap, a low body thud and a trickle of grit falling."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(17)
    snap = fft_band(rng.standard_normal(n), 1500, 9000) * np.exp(-t / 0.018) * 1.1
    body = np.sin(2 * np.pi * (70 * np.exp(-t * 6) + 45) * t) * np.exp(-t / 0.18) * 0.7
    grit = np.zeros(n)
    for _ in range(40):
        i = int(rng.uniform(0.06, seconds * 0.8) * SR)
        m = min(n - i, int(0.012 * SR))
        grit[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / (0.003 * SR)) * rng.uniform(0.05, 0.22)
    grit = fft_band(grit, 800, 7000) * np.exp(-t / 0.7)
    return stereo(reverb(snap + body + grit, 1.2, 0.22))


def chisel_fx(seconds=0.35):
    """One chisel blow: a bright metallic tick ringing at ~2.9 kHz over a tiny stone knock."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    tick = np.sin(2 * np.pi * 2900 * t) * np.exp(-t / 0.05) * 0.35 + np.sin(2 * np.pi * 4350 * t) * np.exp(-t / 0.03) * 0.15
    knock = fft_band(np.random.default_rng(3).standard_normal(n), 400, 3000) * np.exp(-t / 0.01) * 0.5
    return stereo(reverb(tick + knock, 0.8, 0.18))


EFFECTS.update({"crack": crack_fx, "chisel": chisel_fx})
EFFECTS.update({"ringbell": lambda: ringbell_fx(), "sand": lambda: sand_fx()})


def _thin_strings(freqs, seconds, seed):
    """Cold strings: high, thin, glassy (few harmonics, no vibrato) with a slow tremolo, like bows near the bridge."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.2, 0.2):
            ff = f * 2 ** (det / 48)
            ph = rng.uniform(0, 6.28)
            for h, g in ((1, 1.0), (2, 0.5), (3, 0.35), (5, 0.12)):
                x += g * np.sin(2 * np.pi * ff * h * t + ph * h)
    trem = 0.75 + 0.25 * np.sin(2 * np.pi * 5.5 * t)
    env = np.minimum(1, t / 2.2) * np.minimum(1, (seconds - t) / 1.8)
    return x * trem * env / (len(freqs) * 4)


def thaw_score(seconds):
    """Score of long-form #5 ("not a statue"): D minor, i - iv - VI - V (Dm, Gm, Bb, A), 8 s per chord, in two layers
    the mix crossfades: cold (thin high strings, marble scenes) and warm (full low strings and the piano, hearth
    scenes and, little by little, the whole ending). Returns (cold, warm)."""
    n = int(seconds * SR)
    bar = 8.0
    full = [(73.42, 146.83, 174.61, 220.0, 293.66), (98.0, 146.83, 196.0, 233.08, 293.66),
            (58.27, 116.54, 174.61, 233.08, 293.66), (55.0, 110.0, 164.81, 220.0, 277.18)]
    high = [(587.33, 698.46, 880.0), (587.33, 783.99, 932.33), (587.33, 698.46, 932.33), (554.37, 659.25, 880.0)]
    warm_r = [_strings_chord(c, bar + 1.6, 51 + i) for i, c in enumerate(full)]
    cold_r = [_thin_strings(c, bar + 1.6, 61 + i) for i, c in enumerate(high)]
    warm, cold = np.zeros(n), np.zeros(n)
    k, i = 0.0, 0
    while k < seconds:
        j = int(k * SR)
        for src, dst in ((warm_r, warm), (cold_r, cold)):
            x = src[i % 4]
            m = min(len(x), n - j)
            dst[j:j + m] += x[:m]
        k += bar
        i += 1
    melody = [440.0, 466.16, 440.0, 392.0, 349.23, 392.0, 329.63, 277.18]
    k, i = bar * 0.5, 0
    while k < seconds:
        pl = pluck(melody[i % len(melody)] / 2, 3.5, 0.3) * 0.22
        j = int(k * SR)
        m = min(len(pl), n - j)
        warm[j:j + m] += pl[:m]
        k += bar * 2
        i += 1
    t = np.arange(n) / SR
    fade = np.clip(np.minimum(1, np.minimum(t / 3.0, (seconds - t) / 3.0)), 0, 1)
    return (stereo(reverb(cold, 3.2, 0.38)[:n] * fade * 0.9), stereo(reverb(warm, 2.8, 0.3)[:n] * fade))


def ringbell_fx(seconds=2.6):
    """Long-form #6 (the duel): the boxing-ring bell, two quick strikes (ding ding), bright inharmonic partials."""
    n = int(seconds * SR)
    x = np.zeros(n)
    for t0, g in ((0.0, 1.0), (0.27, 0.85)):
        i = int(t0 * SR)
        tt = np.arange(n - i) / SR
        y = np.zeros(n - i)
        for f, a, d in ((880, 1.0, 1.4), (1647, 0.55, 0.9), (2413, 0.38, 0.6), (3520, 0.18, 0.35), (4610, 0.1, 0.2)):
            y += a * np.sin(2 * np.pi * f * tt) * np.exp(-tt / d)
        y[: int(0.004 * SR)] += RNG.normal(0, 0.8, int(0.004 * SR))
        x[i:] += g * y * 0.32
    return stereo(reverb(x, 1.2, 0.2), 0.05)


def sand_fx(seconds=1.5):
    """Long-form #6: sand pouring (the sandfall transition): a soft hiss that swells and settles, with grain crackle."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    hiss = fft_band(RNG.standard_normal(n), 1500, 9000) * np.sin(np.pi * np.clip(t / seconds, 0, 1)) ** 1.5 * 0.12
    grains = np.zeros(n)
    for i in RNG.integers(0, n - 200, 260):
        grains[i:i + 60] += RNG.normal(0, 0.12) * np.exp(-np.arange(60) / 12)
    thump = np.sin(2 * np.pi * 70 * t) * np.exp(-np.maximum(t - 0.55, 0) / 0.25) * (t > 0.55) * 0.12
    return stereo(reverb(hiss + grains * np.sin(np.pi * t / seconds) + thump, 1.0, 0.2))


def _drum(kind, seconds=0.9):
    """Dry frame drum: 'doum' (low, pitch dropping) or 'tek' (rim, short and bright)."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    if kind == "doum":
        f = 62 + 50 * np.exp(-t / 0.05)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.28)
        x += fft_band(RNG.standard_normal(n), 80, 900) * np.exp(-t / 0.03) * 0.3
    else:
        x = fft_band(RNG.standard_normal(n), 1200, 6000) * np.exp(-t / 0.035) * 0.55
        x += np.sin(2 * np.pi * 410 * t) * np.exp(-t / 0.05) * 0.25
    return x


def arena_score(seconds):
    """Score of long-form #6 ("the duel"): dry frame-drum percussion at 72 bpm (doum on 1 and 3, tek in between),
    a low D phrygian string drone (Dm - Eb - Dm - C, 2 bars each) and a lyre answering every 4 bars. Percussion
    is quiet at first and fills in over the first minute."""
    n = int(seconds * SR)
    beat = 60 / 72
    bar = beat * 4
    out = np.zeros(n)
    chords = [(73.42, 110.0, 146.83, 174.61, 220.0), (77.78, 116.54, 155.56, 196.0, 233.08),
              (73.42, 110.0, 146.83, 174.61, 220.0), (65.41, 98.0, 130.81, 164.81, 196.0)]
    rendered = [_strings_chord(c, bar * 2 + 1.6, 71 + i) for i, c in enumerate(chords)]
    k, i = 0.0, 0
    while k < seconds:
        x = rendered[i % 4]
        j = int(k * SR)
        m = min(len(x), n - j)
        out[j:j + m] += x[:m] * 0.8
        k += bar * 2
        i += 1
    doum, tek = _drum("doum"), _drum("tek")
    perc = np.zeros(n)
    pattern = ((0.0, doum, 1.0), (1.5, tek, 0.6), (2.0, doum, 0.8), (3.0, tek, 0.7), (3.5, tek, 0.45))
    k = 0.0
    while k < seconds:
        for off, hit, g in pattern:
            j = int((k + off * beat) * SR)
            if j >= n:
                continue
            m = min(len(hit), n - j)
            perc[j:j + m] += hit[:m] * g
        k += bar
    t = np.arange(n) / SR
    perc *= np.clip(0.35 + 0.65 * t / 60.0, 0, 1) * 0.09
    melody = [293.66, 311.13, 349.23, 293.66, 261.63, 311.13, 293.66, 220.0]
    k, i = bar * 2, 0
    while k < seconds:
        pl = pluck(melody[i % len(melody)], 3.0, 0.6) * 0.16
        j = int(k * SR)
        m = min(len(pl), n - j)
        out[j:j + m] += pl[:m]
        k += bar * 4
        i += 1
    fade = np.clip(np.minimum(1, np.minimum(t / 3.0, (seconds - t) / 3.0)), 0, 1)
    return stereo((reverb(out, 2.4, 0.28)[:n] + reverb(perc, 0.6, 0.08)[:n]) * fade)


def _strings_chord(freqs, seconds, seed):
    """A soft string-section chord: each note is a few detuned band-limited saws, slow bow attack and release."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.25, 0.0, 0.25):
            ff = f * 2 ** (det / 12 / 4)
            ph = rng.uniform(0, 6.28)
            vib = 0.0025 * np.sin(2 * np.pi * rng.uniform(4.5, 5.5) * t)
            for h in range(1, 9):
                if ff * h > 3200:
                    break
                x += np.sin(2 * np.pi * ff * h * t * (1 + vib) + ph * h) / h ** 1.25
    env = np.minimum(1, t / 1.8) * np.minimum(1, (seconds - t) / 1.6)
    return x * env / (len(freqs) * 6)


def score_bed(seconds):
    """Format v2 score: one continuous piece for the whole video (not a bed per theme), strings in E minor
    i - VI - III - VII (Em, C, G, D), 8 s per chord, with a sparse low piano answering every two bars.
    The mix automates it (lifts at the turns, silence before the key lines)."""
    n = int(seconds * SR)
    out = np.zeros(n)
    bar = 8.0
    chords = [(82.41, 123.47, 164.81, 196.0, 246.94), (65.41, 130.81, 164.81, 196.0, 246.94),
              (98.0, 146.83, 196.0, 246.94, 293.66), (73.42, 110.0, 146.83, 185.0, 220.0)]
    rendered = [_strings_chord(c, bar + 1.6, 31 + i) for i, c in enumerate(chords)]
    k, i = 0.0, 0
    while k < seconds:
        x = rendered[i % 4]
        j = int(k * SR)
        m = min(len(x), n - j)
        out[j:j + m] += x[:m]
        k += bar
        i += 1
    melody = [493.88, 392.0, 440.0, 369.99, 329.63, 392.0, 293.66, 369.99]
    k, i = bar * 0.5, 0
    while k < seconds:
        f = melody[i % len(melody)] / 2
        pl = pluck(f, 3.5, 0.35) * 0.22
        j = int(k * SR)
        m = min(len(pl), n - j)
        out[j:j + m] += pl[:m]
        k += bar * 2
        i += 1
    t = np.arange(n) / SR
    out *= 0.8 + 0.2 * np.sin(2 * np.pi * t / (bar * 4)) ** 2
    fade = np.minimum(1, np.minimum(t / 3.0, (seconds - t) / 3.0))
    return stereo(reverb(out, 2.8, 0.3)[:n] * np.clip(fade, 0, 1))


def music_envelope(events, n):
    """Automation for the score: ('drop', dur) cuts to silence in 0.25 s, holds, comes back in 0.9 s;
    ('lift', dur) rises about 5 dB over 1.5 s, holds, settles back over 1.5 s."""
    env = np.ones(n)
    for t0, kind, dur in events:
        i0 = int(t0 * SR)
        if kind == "drop":
            a, b, c = int(0.25 * SR), int(dur * SR), int(0.9 * SR)
            seg = np.concatenate([np.linspace(1, 0, a), np.zeros(b), np.linspace(0, 1, c)])
        else:
            a, b, c = int(1.5 * SR), int(dur * SR), int(1.5 * SR)
            seg = np.concatenate([np.linspace(1, 1.8, a), np.full(b, 1.8), np.linspace(1.8, 1, c)])
        j = max(0, i0)
        m = min(len(seg), n - j)
        if m > 0:
            env[j:j + m] = np.minimum(env[j:j + m], seg[:m]) if kind == "drop" else np.maximum(env[j:j + m], seg[:m])
    return env


# ---------------------------------------------------------------- music bed

def drone(seconds):
    """Low D drone with a slow-breathing fifth and a distant pulse, 'Roman / stoic'."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f, a in ((73.42, 0.5), (110.0, 0.28), (146.83, 0.2), (220.0, 0.07)):
        for det in (-0.6, 0.6):
            x += a * np.sin(2 * np.pi * (f + det) * t + RNG.uniform(0, 6))
    x *= 0.55 + 0.45 * np.sin(2 * np.pi * t / 11.0) ** 2
    pulse = np.zeros(n)
    beat = 2.0
    k = 0.0
    while k < seconds:
        i = int(k * SR)
        m = min(n - i, int(1.0 * SR))
        tt = np.arange(m) / SR
        pulse[i : i + m] += np.sin(2 * np.pi * (62 * np.exp(-tt * 2) + 40) * tt) * np.exp(-tt / 0.25) * 0.7
        k += beat
    x = x * 0.6 + pulse * 0.5
    fade = np.minimum(1, np.minimum(t / 2.5, (seconds - t) / 2.0))
    return stereo(x * np.clip(fade, 0, 1))


def airy_pad(seconds):
    """Open, lighter bed for the parchment sections: D-A-E fifths, slow shimmer, no pulse."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f, a in ((146.83, 0.32), (220.0, 0.3), (293.66, 0.22), (329.63, 0.12), (440.0, 0.1)):
        for det in (-0.8, 0.8):
            x += a * np.sin(2 * np.pi * (f + det) * t + RNG.uniform(0, 6))
    x *= 0.6 + 0.4 * np.sin(2 * np.pi * t / 7.0) ** 2
    return stereo(x * 0.55)


def iron_bed(seconds):
    """Cold A-minor bed for the iron world: low A and E, a minor third that comes and goes,
    a slow double heartbeat and a thin bowed high note. Darker and colder than the D drone."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f, a in ((55.0, 0.5), (82.41, 0.32), (110.0, 0.22), (130.81, 0.12)):
        for det in (-0.4, 0.4):
            x += a * np.sin(2 * np.pi * (f + det) * t + RNG.uniform(0, 6))
    x *= 0.6 + 0.4 * np.sin(2 * np.pi * t / 13.0) ** 2
    high = 0.05 * np.sin(2 * np.pi * 440.0 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * t * 5.5)) * np.sin(2 * np.pi * t / 17.0) ** 2
    pulse = np.zeros(n)
    k = 0.0
    while k < seconds:
        for off, g in ((0.0, 0.7), (0.24, 0.45)):
            i = int((k + off) * SR)
            if i >= n:
                break
            m = min(n - i, int(0.6 * SR))
            tt = np.arange(m) / SR
            pulse[i:i + m] += g * np.sin(2 * np.pi * (55 * np.exp(-tt * 3) + 38) * tt) * np.exp(-tt / 0.18)
        k += 1.7
    x = x * 0.6 + pulse * 0.45 + high
    fade = np.minimum(1, np.minimum(t / 2.5, (seconds - t) / 2.0))
    return stereo(x * np.clip(fade, 0, 1))


def stage_bed(seconds):
    """Theatre bed for the stage world: a slow 3/4 in D minor (i - VI - iv - V) on soft plucked strings over a
    low bowed D and A, like a pit orchestra tuning a sad waltz. Never a melody: a floor under the voice."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f, a in ((73.42, 0.34), (110.0, 0.2)):
        for det in (-0.5, 0.5):
            x += a * np.sin(2 * np.pi * (f + det) * t + RNG.uniform(0, 6))
    x *= 0.55 + 0.45 * np.sin(2 * np.pi * t / 9.0) ** 2
    bars = [(73.42, (220.0, 293.66, 349.23)), (58.27, (233.08, 293.66, 349.23)),
            (98.0, (233.08, 293.66, 392.0)), (110.0, (220.0, 277.18, 329.63))]
    beat = 60 / 64
    k, i = 0.0, 0
    cache = {}
    while k < seconds:
        root, chord = bars[(i // 3) % 4]
        f = root if i % 3 == 0 else chord[(i % 3) - 1 + (i // 12) % 2]
        g = 0.5 if i % 3 == 0 else 0.26
        if f not in cache:
            cache[f] = pluck(f, 2.4, 0.6 if i % 3 else 0.3)
        p = cache[f]
        j = int(k * SR)
        m = min(len(p), n - j)
        if m > 0:
            x[j:j + m] += p[:m] * g
        k += beat
        i += 1
    fade = np.minimum(1, np.minimum(t / 2.5, (seconds - t) / 2.0))
    return stereo(reverb(x, 1.8, 0.22)[:n] * np.clip(fade, 0, 1))


def night_bed(seconds):
    """Nocturne for the night world (long-form #4): a low bowed E and B that breathe slowly, sparse soft bell
    notes from E minor pentatonic falling at free, unmetered times (no waltz, no pulse), and a thin night wind."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f, a in ((82.41, 0.36), (123.47, 0.2), (164.81, 0.08)):
        for det in (-0.35, 0.35):
            x += a * np.sin(2 * np.pi * (f + det) * t + RNG.uniform(0, 6))
    x *= 0.55 + 0.45 * np.sin(2 * np.pi * t / 15.0) ** 2
    bells = np.zeros(n)
    rng = np.random.default_rng(23)
    notes = (329.63, 392.0, 440.0, 493.88, 587.33, 659.25)
    cache = {}
    k = 1.5
    while k < seconds:
        f = notes[rng.integers(len(notes))]
        if f not in cache:
            m = int(3.2 * SR)
            tt = np.arange(m) / SR
            cache[f] = (np.sin(2 * np.pi * f * tt) + 0.18 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 3)) \
                * np.exp(-tt / 1.1) * np.minimum(1, tt / 0.01)
        b = cache[f]
        j = int(k * SR)
        m = min(len(b), n - j)
        bells[j:j + m] += b[:m] * rng.uniform(0.12, 0.2)
        k += rng.uniform(2.2, 4.2)
    wind = fft_band(RNG.standard_normal(n), 120, 700) * (0.25 + 0.75 * np.sin(2 * np.pi * t / 23.0 + 1) ** 4) * 0.05
    fade = np.minimum(1, np.minimum(t / 2.5, (seconds - t) / 2.0))
    return stereo(reverb(x * 0.6 + bells, 2.4, 0.3)[:n] * np.clip(fade, 0, 1) + wind * np.clip(fade, 0, 1))


def theme_masks(themes, n, fade=0.6, names=("dark", "light", "iron", "stage", "night")):
    """Per-sample weights of each theme's bed, crossfading at theme changes (unknown themes use light)."""
    k = int(fade * SR)
    out = {}
    for nm in names:
        w = np.zeros(n)
        for start, end, name in themes:
            if name == nm or (nm == "light" and name not in names):
                w[int(start * SR) : int(end * SR)] = 1.0
        out[nm] = box(w, k)
    return out


# ---------------------------------------------------------------- mix

def mix(narr_dir: Path, cues_file: Path, out: Path):
    import librosa

    data = json.loads(cues_file.read_text())
    duration = data["duration"]
    n = int(duration * SR) + SR
    bus = np.zeros((n, 2))

    voice, vsr = sf.read(narr_dir / "narration.wav", dtype="float32")
    if voice.ndim > 1:
        voice = voice.mean(axis=1)
    voice = librosa.resample(voice, orig_sr=vsr, target_sr=SR)
    voice = voice / (np.max(np.abs(voice)) + 1e-9) * 0.9
    v = np.zeros(n)
    v[: min(n, len(voice))] = voice[: n]

    # music ducks under the voice
    frame = int(0.05 * SR)
    rms = np.sqrt(np.maximum(box(v**2, frame), 0))
    speech = np.clip(rms / 0.08, 0, 1)
    speech = box(speech, int(0.4 * SR))
    duck = (1 - 0.55 * speech)[:, None]
    themes = data.get("themes")
    if data.get("bed") == "score" and data.get("score") == "thaw":
        env = music_envelope(data.get("music", []), n)
        cold, warm = thaw_score(n / SR)
        w = theme_masks(themes or [], n, fade=1.5, names=("hearth", "lamp", "charcoal"))
        arc = np.linspace(0.1, 0.55, n)                       # the whole piece warms slowly toward the end
        ww = np.clip(np.maximum(np.maximum(np.maximum(w["hearth"], w["lamp"]), w["charcoal"] * 0.8), arc), 0, 1)
        gain = data.get("music_gain") or 0.27
        bus += (cold * (1 - ww)[:, None] + warm * ww[:, None]) * (gain * env)[:, None] * duck
    elif data.get("bed") == "score" and data.get("score") == "arena":
        env = music_envelope(data.get("music", []), n)
        bus += arena_score(n / SR) * ((data.get("music_gain") or 0.27) * env)[:, None] * duck
    elif data.get("bed") == "score":
        env = music_envelope(data.get("music", []), n)
        bus += score_bed(n / SR) * (0.27 * env)[:, None] * duck
    elif themes:
        w = theme_masks(themes, n)
        if w["dark"].any():
            bus += drone(n / SR) * (0.16 * w["dark"])[:, None] * duck
        if w["light"].any():
            bus += airy_pad(n / SR) * (0.12 * w["light"])[:, None] * duck
        if w["iron"].any():
            bus += iron_bed(n / SR) * (0.17 * w["iron"])[:, None] * duck
        if w["stage"].any():
            bus += stage_bed(n / SR) * (0.15 * w["stage"])[:, None] * duck
        if w["night"].any():
            bus += night_bed(n / SR) * (0.22 * w["night"])[:, None] * duck
    else:
        bus += drone(n / SR) * 0.16 * duck

    cache = {}
    for t, kind, gain in data["cues"]:
        if kind not in cache:
            cache[kind] = EFFECTS[kind]()
        fx = cache[kind]
        i = int(t * SR)
        if i >= n:
            continue
        if i < 0:                       # a cue before frame 0 (e.g. a stamp already on screen at frame 0): keep its tail
            fx, i = fx[-i:], 0
            if not len(fx):
                continue
        m = min(len(fx), n - i)
        bus[i : i + m] += fx[:m] * 0.42 * gain

    bus += np.stack([v, v], axis=1)
    peak = np.max(np.abs(bus))
    if peak > 0.98:
        bus *= 0.98 / peak
    sf.write(out, bus.astype(np.float32), SR, subtype="PCM_24")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--narr", required=True, type=Path)
    ap.add_argument("--cues", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    print(mix(args.narr, args.cues, args.out))


if __name__ == "__main__":
    main()
