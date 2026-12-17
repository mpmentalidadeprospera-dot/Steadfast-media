"""Puts the blocks on the film clock with the same body and level as the approved read. python3 tools/voice_join.py <film> out.wav"""
import importlib, os, sys
from pathlib import Path
VOX = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(VOX))
import numpy as np, soundfile as sf
from scipy.signal import butter, resample_poly, sosfiltfilt
SR = 48000; R = ((70, 240), (2200, 5200), (6000, 11000)); X = importlib.import_module(sys.argv[1]); pre = getattr(X, 'AUDIO', sys.argv[1])
def rd(p): x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1); return resample_poly(x, SR, sr)
def band(x, a, b): return sosfiltfilt(butter(2, (a, b), 'band', fs=SR, output='sos'), x)
def act(x): e = np.sqrt(np.convolve(x ** 2, np.ones(2400) / 2400, 'same')); return x[e > .06 * e.max()]
def bal(x): t = np.sqrt((x ** 2).mean()); return np.array([np.sqrt((band(x, *r) ** 2).mean()) / t for r in R])
ref = act(rd(VOX / 'audio/exile_jett.flac')); rb, rl = bal(ref), np.sqrt((ref ** 2).mean()); y = np.zeros(int(X.DUR * SR)); last = 0
for k, t0 in sorted(X.T0.items()):
    x = rd(VOX / f'audio/{pre}_p{k}.flac'); g = np.clip(rb / bal(act(x)), .70, 1.42); x = x + sum((q - 1) * .8 * band(x, *r) for q, r in zip(g, R)); x *= rl / np.sqrt((act(x) ** 2).mean()); n, m = int(.012 * SR), int(.05 * SR); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); i = int(t0 * SR)      # never more than 3 dB per band
    if i < last: print(f'ATENÇÃO: o bloco {k} começa {(last - i) / SR:.2f} s antes do fim do anterior')
    j = min(len(x), len(y) - i); (print(f'ATENÇÃO: o bloco {k} passa {(len(x) - j) / SR:.2f} s do fim do filme') if j < len(x) else None); y[i:i + j] += x[:j]; last = i + len(x); print(k, f'{t0:.2f} → {last / SR:.2f} s · EQ dB', np.round(20 * np.log10(g), 1))
sf.write(sys.argv[2], y * min(1, .95 / np.abs(y).max()), SR)
