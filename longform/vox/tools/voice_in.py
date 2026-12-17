"""Brings the recorded blocks into the film: aligns every word, checks the read, saves audio/<film>_pN.flac + .json.
python3 tools/voice_in.py <film> folder_with_p1.wav_p2.wav...   (exit 1 = a block has to be recorded again)"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from pocketsphinx import Decoder
from script import VOX, blocks, words
PRON = json.load(open(Path(__file__).with_name('pron.json')))


def align(x, sr, text):
    T = ' '.join(words(text)); n = resample_poly(x, 16000, sr); d = Decoder(samprate=16000, loglevel='FATAL', beam=1e-120, pbeam=1e-120, wbeam=1e-100, maxhmmpf=-1)
    for q, p in PRON.items():
        if d.lookup_word(q) is None: d.add_word(q, p, True)
    miss = sorted({q for q in T.split() if d.lookup_word(q) is None})
    if miss: raise SystemExit(f'sem pronúncia: {miss} → acrescente em tools/pron.json (fonemas ARPAbet, sem número)')
    y = (np.clip(n * .9 / np.abs(n).max(), -1, 1) * 32767).astype('<i2'); y = np.concatenate([np.zeros(3200, '<i2'), y, np.zeros(8000, '<i2')]); y = (y + np.random.default_rng(0).normal(0, 6, len(y))).astype('<i2')       # silence around it, or the last words get lost
    d.set_align_text(T); d.start_utt(); d.process_raw(y.tobytes(), full_utt=True); d.end_utt()
    return [(s.word.split('(')[0], round(s.start_frame / 100 - .2, 2), round(s.end_frame / 100 - .2, 2)) for s in (d.seg() or []) if s.word[0] not in '<['], len(T.split())


def pitch(x, sr):
    n = int(.04 * sr); e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x) - n, n // 2)]); th = np.percentile(e, 60); F = []
    for j, i in enumerate(range(0, len(x) - n, n // 2)):
        if e[j] < th: continue
        s = x[i:i + n] * np.hanning(n); a = np.correlate(s, s, 'full')[n - 1:]; lo, hi = sr // 300, sr // 65; k = lo + int(np.argmax(a[lo:hi]))
        if a[k] > .45 * a[0]: F.append(sr / k)
    return float(np.median(F)) if F else 0.


if __name__ == '__main__':
    film, src = sys.argv[1], Path(sys.argv[2]); B = blocks(film); bad = []; P = {}
    for k, t in B.items():
        f = next((src / f'{a}p{k}.{b}' for a in ('', f'{film}_') for b in ('wav', 'flac') if (src / f'{a}p{k}.{b}').exists()), None)
        if f is None: print(f'p{k}: FALTA O ÁUDIO'); bad.append(k); continue
        x, sr = sf.read(f); x = x if x.ndim == 1 else x.mean(1); o, n = align(x, sr, t); dur = len(x) / sr; why = []
        if len(o) != n: why.append(f'alinhou {len(o)} de {n} palavras: texto diferente do áudio?')
        if o and any(b - a > 1.3 for _, a, b in o): why.append('palavra esticada: ' + str([(q, round(b - a, 2)) for q, a, b in o if b - a > 1.3]))
        wpm = n / dur * 60
        if not 85 <= wpm <= 190: why.append(f'{wpm:.0f} palavras/min: bloco cortado ou texto trocado')
        P[k] = pitch(x, sr); print(f'p{k}: {dur:.1f} s · {n} palavras · {wpm:.0f}/min · tom {P[k]:.0f} Hz' + (' · ' + '; '.join(why) if why else ''))
        if why: bad.append(k)
        sf.write(VOX / f'audio/{film}_p{k}.flac', x, sr); json.dump(o, open(VOX / f'audio/{film}_p{k}.json', 'w'))
    off = [k for k, v in P.items() if not 95 <= v <= 150]                                 # Jett reads between 110 and 135 Hz
    if off: print('tom fora da faixa do Jett (95 a 150 Hz):', off); bad += off
    print('REGRAVAR:', sorted(set(bad))) if bad else print('voz ok'); sys.exit(bool(bad))
