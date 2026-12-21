"""Voice first, then recorded effects, then our own score underneath. python3 mix.py <film> voice.wav music.wav out.wav [music %]
The music sits at a share of the voice's level (default 25%), drops a little more while he speaks and breathes in his pauses."""
import importlib, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parents[1] / 'shorts/vox')]
import numpy as np, soundfile as sf, mixer as X
from scipy.signal import resample_poly, butter, sosfiltfilt
from scipy.ndimage import uniform_filter1d, minimum_filter1d
SR = 48000; db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)


def main(name, voice, music, out, pct=25.):
    m = importlib.import_module(name); D = m.DUR; N = int(D * SR)
    v, sr = sf.read(voice); v = v if v.ndim == 1 else v.mean(1); v = resample_poly(v, SR // 8000, sr // 8000); v = sosfiltfilt(butter(2, 72, 'high', fs=SR, output='sos'), v)
    e = np.sqrt(np.maximum(uniform_filter1d(v ** 2, int(.05 * SR)), 0)); on = e > .06 * e.max(); g = np.sqrt(np.maximum(uniform_filter1d(v ** 2, int(.35 * SR)), 0)) + 1e-5; ref = np.sqrt((v[on] ** 2).mean()); lev = np.clip((ref / np.maximum(g, ref * .35)) ** .28, .8, 1.3); v = v * uniform_filter1d(lev, int(.2 * SR))      # a light hand: the read keeps its own dynamics
    V = np.zeros(N); i = int(m.OFF * SR); n = min(len(v), N - i); V[i:i + n] = v[:n]; a = np.zeros(N, bool); a[i:i + n] = on[:n]; V *= .125 / np.sqrt((V[a] ** 2).mean()); spk = uniform_filter1d(a.astype(float), int(.12 * SR)) > .02
    M, _ = sf.read(music); M = np.pad(M, ((0, max(0, N - len(M))), (0, 0)))[:N]; M -= .38 * sosfiltfilt(butter(1, (900, 3600), 'band', fs=SR, output='sos'), M, axis=0)                       # leave the words' band to the words
    slow = np.sqrt(np.maximum(uniform_filter1d((M ** 2).mean(1), int(1.6 * SR)), 0)) + 1e-6; M = M * ((np.median(slow) / slow) ** .45)[:, None]; env = uniform_filter1d(np.where(spk, 1., 0.), int(.45 * SR)); M = M * (1.22 - .22 * env)[:, None]; M *= (pct / 100) * .125 / np.sqrt((M[a] ** 2).mean())
    fx = np.zeros((N + 8 * SR, 2))
    for q in m.CUES:
        t, s, gain = q[:3]; p = q[3] if len(q) > 3 else 1.; x = X.level(X.pitch(X.BANK[s](), p)); k = 0 if s in ('shimmer', 'bell') else (len(x) - 1 if s in ('suck', 'riser') else X.peak(x) if s in X.RISING else X.onset(x)); x = X.room(x, X.WET.get(s, .1)); j = int(t * SR) - k
        if j < 0: x = x[-j:]; j = 0
        c = min(len(x), len(fx) - j); fx[j:j + c] += x[:c] * gain
    fx = fx[:N] * .46; d = uniform_filter1d(np.where(spk, 1., 0.), int(.12 * SR)); fx *= (1 - .22 * d)[:, None]; en = uniform_filter1d(np.abs(fx).max(1), int(.16 * SR)); M *= (1 / (1 + 1.6 * en))[:, None]
    sos = butter(2, (400, 4500), 'band', fs=SR, output='sos'); bl = lambda z: np.sqrt(np.maximum(uniform_filter1d(sosfiltfilt(sos, z) ** 2, int(.14 * SR)), 0)) + 1e-6; R = bl(V) / bl((M + fx).mean(1)); need = np.where(spk, np.clip(R / 10 ** (7 / 20), .34, 1), 1.); need = uniform_filter1d(minimum_filter1d(need, int(.10 * SR)), int(.12 * SR)); M *= need[:, None]; fx *= (need ** .8)[:, None]      # every word keeps ~7 dB of air, even the soft ones
    V2 = np.repeat(V[:, None], 2, 1); y = V2 + M + fx; f = int(.5 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None] ** .7
    import subprocess, re
    def lufs(z):
        sf.write('/tmp/_l.wav', z, SR); r = subprocess.run('ffmpeg -nostats -i /tmp/_l.wav -af ebur128=peak=true -f null -'.split(), capture_output=True, text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
    y *= 10 ** ((-13.4 - lufs(y)[0]) / 20); c = .70; pk = np.abs(y).max(1); g = np.minimum(1, c / np.maximum(pk, 1e-6)); g = uniform_filter1d(minimum_filter1d(g, int(.008 * SR)), int(.006 * SR)); y *= g[:, None]; I, P = lufs(y)
    sf.write(out, y, SR); r = dict(LUFS=I, pico_dBFS=P, voz_dB=round(db(V[a]), 1), musica_sob_a_fala_dB=round(db(M[a]), 1), musica_nas_pausas_dB=round(db(M[~spk]), 1), efeitos_dB=round(db(fx), 1)); r['musica_pct_sob_a_fala'] = round(100 * 10 ** ((r['musica_sob_a_fala_dB'] - r['voz_dB']) / 20)); r['musica_pct_nas_pausas'] = round(100 * 10 ** ((r['musica_nas_pausas_dB'] - r['voz_dB']) / 20)); print(json.dumps(r, ensure_ascii=False))
    for nm, z in (('voz', V2), ('musica', M), ('efeitos', fx)): sf.write(str(Path(out).with_name(f'stem_{nm}.wav')), z, SR)


if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], *(float(q) for q in sys.argv[5:6]))
