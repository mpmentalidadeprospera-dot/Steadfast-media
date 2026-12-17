"""Joins the approved opening and the nine narration blocks on the film clock, with the same body and level in every block.
python3 voice_join.py out.wav   (reads audio/exile_jett.flac and audio/full_p1..p9.flac)"""
import sys, numpy as np, soundfile as sf
from pathlib import Path
from scipy.signal import resample_poly, butter, sosfiltfilt
HERE = Path(__file__).resolve().parent; SR = 48000
import exile_full as X
def rd(p): x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1); return resample_poly(x, 2, 1) if sr == 24000 else x
def band(x, a, b): return sosfiltfilt(butter(2, (a, b), 'band', fs=SR, output='sos'), x)
def bal(x): t = np.sqrt((x ** 2).mean()); return np.array([np.sqrt((band(x, a, b) ** 2).mean()) / t for a, b in ((70, 240), (2200, 5200), (6000, 11000))])
def act(x): e = np.sqrt(np.convolve(x ** 2, np.ones(2400) / 2400, 'same')); return x[e > .06 * e.max()]
ref = rd(HERE / 'audio/exile_jett.flac'); rb = bal(act(ref)); rl = np.sqrt((act(ref) ** 2).mean()); y = np.zeros(int(X.DUR * SR)); i = int(.35 * SR); y[i:i + len(ref)] += ref
for k in range(1, 10):
    x = rd(HERE / f'audio/full_p{k}.flac'); b = bal(act(x)); g = np.clip(rb / b, .70, 1.42)                # gentle: never more than 3 dB per band
    x = x + sum((q - 1) * .8 * band(x, *r) for q, r in zip(g, ((70, 240), (2200, 5200), (6000, 11000)))); x *= rl / np.sqrt((act(x) ** 2).mean()); n = int(.012 * SR); x[:n] *= np.linspace(0, 1, n); m = int(.05 * SR); x[-m:] *= np.linspace(1, 0, m); i = int(X.T0[k] * SR); y[i:i + len(x)] += x; print(k, 'EQ dB', np.round(20 * np.log10(g), 1), 'de', np.round(20 * np.log10(b / rb), 1))
print('pico', round(float(np.abs(y).max()), 2)); sf.write(sys.argv[1], y * min(1, .95 / np.abs(y).max()), SR)
