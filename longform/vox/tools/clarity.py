"""How far each word stands above music + effects. Run in the folder with the stems mix.py leaves. python3 tools/clarity.py <film>"""
import importlib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); X = importlib.import_module(sys.argv[1])
import numpy as np, soundfile as sf, json
from scipy.signal import butter, sosfiltfilt
VOX = Path(__file__).resolve().parents[1]; pre = getattr(X, 'AUDIO', sys.argv[1]); sos = butter(2, (300, 4500), 'band', fs=48000, output='sos'); rd = lambda n: sosfiltfilt(sos, sf.read(n)[0].mean(1)).astype(np.float32); v, m, f = (rd(f'stem_{q}.wav') for q in ('voz', 'musica', 'efeitos')); R = []
for k, t0 in X.T0.items():
    for a, b, c in json.load(open(VOX / f'audio/{pre}_p{k}.json')):
        i, j = int((t0 + b) * 48000), int((t0 + c) * 48000); r = lambda z: np.sqrt((z[i:j] ** 2).mean()) + 1e-7
        if j - i >= 2400: R.append((20 * np.log10(r(v) / np.hypot(r(m), r(f))), a, round(t0 + b, 1)))
d = np.array([q[0] for q in R]); print(len(d), 'palavras · mediana', round(float(np.median(d)), 1), 'dB (meta: 11 ou mais) · encobertas (menos de 5 dB):', [(q[1], q[2], round(float(q[0]), 1)) for q in sorted(R) if q[0] < 5 and len(q[1]) > 3][:30])
