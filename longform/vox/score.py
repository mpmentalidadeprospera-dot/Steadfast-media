"""Our own score, played by recorded instruments (VSCO 2 Community Edition, CC0: cellos, double bass, violas, violins,
upright piano, timpani). Nothing is synthesised and nothing is borrowed, so no copyright claim can land on it.
    VSCO=/path/to/VSCO-2-CE python3 score.py <film module> out.wav
The film module gives SCORE: a function score(play, hit) that writes the music on the narration's own clock."""
import glob, importlib, math, os, re, sys
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfiltfilt, fftconvolve
SR = 48000; V = os.environ.get('VSCO', '/home/claude/ext/vsco'); N_ = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
# the library names octaves one below concert pitch for the strings sections; OCT puts every file on its real MIDI note
BANK = {'cello': ('Strings/Cello Section/susvib/susvib_{}_v{}_1.wav', (1, 3), 12), 'cello_spic': ('Strings/Cello Section/spic/spic_{}_v{}_RR?.wav', (1, 2), 12),
        'bass': ('Strings/Solo Contrabass/SusVib/BKCtbss_SusVib_{}_v{}_rr1.wav', (1, 3), 12), 'bass_pizz': ('Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_{}_v{}_rr?.wav', (1, 1), 12),
        'viola': ('Strings/Viola Section/susvib/ViolaEns_susvib_{}_v{}_1.wav', (1, 2), 12), 'violin': ('Strings/Violin Section/susVib/VlnEns_susVib_{}_v{}.wav', (1, 2), 12),
        'trem': ('Strings/Cello Section/trem/trem_{}_v{}_1.wav', (2, 2), 12), 'piano': ('Keys/Upright Nr1/UR1_{}_{}_RR?.wav', ('pp', 'mf'), 0),
        'harp': ('Strings/Harp/KSHarp_{}_{}.wav', ('*',), 0), 'vsolo': ('Strings/Solo Violin/Arco Vib/LLVln_ArcoVib_{}_{}.wav', ('p', 'f'), 0),      # harp and solo violin: f08 (setup.sh fetches them)
        'oboe': ('Woodwinds/Oboe/Sus/Oboe_Sus_{}_v{}_Main.wav', (1, 3), 12), 'glock': ('Percussion/Glock/glock_medium_{}.wav', (1,), 12), 'vpizz': ('Strings/Violin Section/Pizz/VlnEns_Pizz_{}_v{}_rr?.wav', (1, 2), 12),
        'marimba': ('Percussion/Marimba/Marimba_hit_Outrigger_{}_loud_01.wav', (1,), 12)}      # f10: oboe, glockenspiel, violin pizzicato, marimba (the setup script adds Woodwinds/Oboe, Percussion/Glock, Percussion/Marimba, Violin Section/Pizz)
_c = {}; R = np.random.default_rng(5)


def midi(n): m = re.match(r'([A-G])(#?)(-?\d)', n); return 12 * (int(m[3]) + 1) + N_[m[1]] + (1 if m[2] else 0)


def wav(p):
    if p not in _c:
        x, sr = sf.read(p, always_2d=True, dtype='float32'); x = x if x.shape[1] == 2 else np.repeat(x[:, :1], 2, 1)
        g = math.gcd(sr, SR); x = resample_poly(x, SR // g, sr // g, axis=0).astype(np.float32); e = np.abs(x).max(1); i = int(np.argmax(e > .02 * e.max())); _c[p] = x[max(0, i - 200):]
    return _c[p]


def table(inst):
    k = ('t', inst)
    if k not in _c:
        pat, vs, o = BANK[inst]; t = {}
        for j, v in enumerate(vs):
            for f in glob.glob(os.path.join(V, pat.format('*', v))):
                m = re.search(r'_([A-G]#?\d)(?:_|\.)', os.path.basename(f))
                if m: t.setdefault(j, {}).setdefault(midi(m[1]) + o - (12 if 'trem_B2' in f else 0), []).append(f)      # trem_B2 is mislabelled: it sounds B1
        _c[k] = t
    return _c[k]


def tone(inst, m, dur, vel=.5, att=.02, rel=.25):
    t = table(inst); j = 1 if vel > .55 and 1 in t else 0; near = min(t[j], key=lambda q: abs(q - m)); fs = t[j][near]; x = wav(fs[int(R.integers(len(fs)))]); p = 2 ** ((m - near) / 12)
    if (fs[0], 'g') not in _c: _c[(fs[0], 'g')] = .12 / (np.sqrt((x[int(.03 * SR):int((.5 if inst in ('piano', 'cello_spic', 'bass_pizz', 'harp', 'glock', 'vpizz', 'marimba') else 1.6) * SR)] ** 2).mean()) + 1e-6)      # every recorded note at the same loudness, so `vel` is the only dynamic
    x = x * _c[(fs[0], 'g')]; n = min(int((dur + rel) * SR), int((len(x) - 2) / p)); q = np.arange(n) * p; i = q.astype(int); f = (q - i)[:, None]; y = x[i] * (1 - f) + x[i + 1] * f
    a, r = max(2, int(att * SR)), max(2, int(rel * SR)); y = y.copy(); a = min(a, n // 2); r = min(r, n // 2); y[:a] *= (np.linspace(0, 1, a) ** 1.3)[:, None]; y[-r:] *= (np.linspace(1, 0, r) ** 1.5)[:, None]; return y * vel


def filt(x, lo=None, hi=None):
    if lo: x = sosfiltfilt(butter(2, lo, 'high', fs=SR, output='sos'), x, axis=0)
    if hi: x = sosfiltfilt(butter(2, hi, 'low', fs=SR, output='sos'), x, axis=0)
    return x


class Score:
    def __init__(s, dur): s.n = int((dur + 4) * SR); s.bus = {}
    def add(s, bus, t, y, pan=.5):
        b = s.bus.setdefault(bus, np.zeros((s.n, 2), np.float32)); i = int(t * SR)
        if i < 0: y = y[-i:]; i = 0
        m = min(len(y), s.n - i)
        if m > 0: b[i:i + m] += y[:m] * np.array([math.cos(pan * math.pi / 2), math.sin(pan * math.pi / 2)]) * 1.41
    def play(s, inst, note, t, dur, vel=.5, att=None, rel=None, pan=None):
        sus = inst in ('cello', 'bass', 'viola', 'violin', 'trem', 'vsolo', 'oboe'); m = midi(note) if isinstance(note, str) else note
        s.add(inst, t - (.05 if sus else 0), tone(inst, m, dur, vel, att if att is not None else (.22 if sus else .003), rel if rel is not None else (.6 if sus else .3)), pan if pan is not None else dict(cello=.62, cello_spic=.6, bass=.5, bass_pizz=.5, viola=.42, violin=.34, trem=.6, piano=.46, harp=.56, vsolo=.4, oboe=.46, glock=.6, vpizz=.36, marimba=.55)[inst])
    def timp(s, t, vel=.5, note='D2', roll=None):                        # drum 1 is an F2; tuned to the chord
        f = sorted(glob.glob(f'{V}/Percussion/Timpani/Rolls/Timpani1_Roll_v3*'))[0] if roll else sorted(glob.glob(f'{V}/Percussion/Timpani/Timpani1_Hit_v{3 if vel > .45 else 1}*'))[int(R.integers(2))]
        x = wav(f); p = 2 ** ((midi(note) - 41) / 12); q = np.arange(int((len(x) - 2) / p)) * p; i = q.astype(int); fr = (q - i)[:, None]; x = x[i] * (1 - fr) + x[i + 1] * fr; x = x * (.16 / (np.sqrt((x[:int(.6 * SR)] ** 2).mean()) + 1e-6)) if not roll else x * (.14 / (np.sqrt((x[SR:3 * SR] ** 2).mean()) + 1e-6))
        if roll:
            n = int(roll * SR); y = x[:n + SR // 2].copy(); y *= np.concatenate([np.linspace(.08, 1, n) ** 2.2, np.linspace(1, 0, len(y) - n)])[:, None]; s.add('timp', t, y * vel)
        else: s.add('timp', t, x[:int(3.5 * SR)] * vel)
    def mix(s, dur, gains=None):
        g = dict(cello=.62, cello_spic=.95, bass=.75, bass_pizz=1.1, viola=.5, violin=.36, trem=.5, piano=.95, timp=.75, harp=1.0, vsolo=.5, oboe=.8, glock=.5, vpizz=.8, marimba=.7); g.update(gains or {}); y = np.zeros((s.n, 2))
        for k, b in s.bus.items(): y += b * g[k]
        n = int(2.4 * SR); ir = np.random.default_rng(1).standard_normal((n, 2)) * np.exp(-np.arange(n) / (SR * .55))[:, None]; ir = filt(ir, 180, 4200); ir /= np.sqrt((ir ** 2).sum(0))
        w = np.stack([fftconvolve(y[:, i], ir[:, i])[:s.n] for i in (0, 1)], 1); y = filt(y * .86 + w * .42, 34); return y[:int(dur * SR)]


def main(name, out):
    sys.path.insert(0, os.getcwd()); m = importlib.import_module(name); s = Score(m.DUR); m.score(s); y = s.mix(m.DUR); y *= .7 / np.abs(y).max(); sf.write(out, y, SR); print(out, round(len(y) / SR, 2), 's', {k: round(20 * math.log10(np.sqrt((b ** 2).mean()) + 1e-9), 1) for k, b in s.bus.items()})


if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
