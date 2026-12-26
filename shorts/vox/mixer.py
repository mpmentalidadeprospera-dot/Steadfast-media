"""Sound pass: real recorded CC0 effects (sound-effects library) placed with their PEAK on the cue, over our own low
bed (strings drone + soft pulses that always land on the cuts). python3 mixer.py s1 """
import sys, importlib, math
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'longform/render')); sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np, soundfile as sf, sound as S
from scipy.signal import resample_poly, butter, sosfiltfilt, fftconvolve
SR = 48000; LIB = str(ROOT / '.claude/skills/sound-effects/sfx') + '/'
R = np.random.default_rng(7); _c = {}


def load(f):
    if f not in _c:
        x, sr = sf.read(LIB + f, always_2d=True); x = x if x.shape[1] == 2 else np.repeat(x[:, :1], 2, 1)
        if sr != SR: g = math.gcd(sr, SR); x = resample_poly(x, SR // g, sr // g, axis=0)
        _c[f] = x / (np.abs(x).max() + 1e-9)
    return _c[f]


def pitch(x, p):
    if abs(p - 1) < .005: return x
    n = int(len(x) / p); t = np.arange(n) * p; i = np.minimum(t.astype(int), len(x) - 2); f = (t - i)[:, None]; return x[i] * (1 - f) + x[i + 1] * f


def filt(x, lo=None, hi=None):
    if lo: x = sosfiltfilt(butter(2, lo, 'high', fs=SR, output='sos'), x, axis=0)
    if hi: x = sosfiltfilt(butter(2, hi, 'low', fs=SR, output='sos'), x, axis=0)
    return x


def fade(x, a=.004, b=.06):
    n, m = int(a * SR), int(b * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n)[:, None]; x[-m:] *= np.linspace(1, 0, m)[:, None]; return x


def seg(f, a, b): x = load(f); return fade(x[int(a * SR):int(b * SR)])
def onset(x): e = np.convolve(np.abs(x).max(1), np.ones(240) / 240, 'same'); return int(np.argmax(e > .4 * e.max()))
RISING = {'riser', 'riser2', 'whoosh', 'whoosh_low', 'dive', 'route', 'marker', 'ink', 'flame', 'snuff', 'tear', 'paper', 'swing', 'slide', 'sweep'}
def peak(x): e = np.convolve(np.abs(x).max(1), np.ones(480) / 480, 'same'); return int(np.argmax(e))


def level(x, target=.2):
    """Equal perceived loudness: the loudest 80 ms after a K-like weighting (lows count less, presence counts more)."""
    w = filt(x, 110) + .55 * filt(x, 1800); k = int(.08 * SR); e = np.sqrt(np.convolve((w ** 2).mean(1), np.ones(k) / k, 'same').max()); y = x * target / (e + 1e-9); p = np.abs(y).max(); return y * min(1, 1.25 / p)


_ir = None
def room(x, wet=.18, sec=1.7):
    global _ir
    if _ir is None:
        n = int(sec * SR); _ir = R.standard_normal((n, 2)) * np.exp(-np.arange(n) / (SR * .34))[:, None]; _ir = filt(_ir, 160, 5200); _ir /= np.sqrt((_ir ** 2).sum(0))
    w = np.stack([fftconvolve(x[:, i], _ir[:, i]) for i in (0, 1)], 1); y = np.zeros_like(w); y[:len(x)] = x; return y * (1 - wet * .4) + w * wet * .9


def crackle(sec, dens=26):
    """Fire: hundreds of tiny recorded clicks at random pitch and level over a low recorded rumble."""
    n = int(sec * SR); y = np.zeros((n + SR, 2)); a, b = load('tick/fs721514.ogg'), load('kit/tick.ogg')
    for _ in range(int(sec * dens)):
        x = pitch(a if R.random() < .6 else b, R.uniform(.45, 1.5)); i = int(R.uniform(0, n)); g = R.uniform(.05, 1) ** 2.2; pan = R.uniform(.25, .75); y[i:i + len(x)] += x * g * np.array([1 - pan, pan]) * 1.6
    r = pitch(load('whoosh/fs-169867-swoosh.ogg'), .5); m = min(len(r), n); y[:m] += filt(r[:m], None, 500) * .5; return fade(y[:n], .05, .5)


BANK = {
    'hit_soft': lambda: load('impact/kenney-impact-impactsoft-heavy-000.ogg'), 'hit_big': lambda: load('impact/fs-222517-dramatic-hit.ogg'),
    'boom': lambda: load('impact/kenney-sci-lowfrequency-explosion-000.ogg'), 'sub': lambda: load('impact/kenney-sci-lowfrequency-explosion-001.ogg'),
    'crack': lambda: filt(load('impact/kenney-impact-impactpunch-heavy-001.ogg'), 180), 'riser': lambda: load('kit/riser.ogg'), 'riser2': lambda: filt(load('riser/fs-685256-riser-sound-effect-short-wav.ogg'), None, 6000),
    'suck': lambda: fade(load('impact/fs-222517-dramatic-hit.ogg')[int(.28 * SR):int(1.25 * SR)][::-1], .2, .01), 'glass': lambda: load('ding/kenney-interface-glass-001.ogg'), 'glass2': lambda: load('ding/kenney-interface-glass-002.ogg'),
    'shimmer': lambda: load('ding/fs-349504-triangle-open-04.ogg'), 'bell': lambda: pitch(load('ding/fs-349504-triangle-open-04.ogg'), .22),
    'ink': lambda: filt(fade(load('transition/fs-702773-swipe-wav.ogg')[:int(.3 * SR)], .02, .12), 300, 5200), 'tap': lambda: load('kit/impact.ogg'), 'whoosh': lambda: load('kit/whoosh.ogg'), 'whoosh_low': lambda: load('transition/fs-786514-swoosh-v2.ogg'),
    'paper_land': lambda: mixn((load('impact/kenney-impact-impactsoft-heavy-001.ogg'), 1., 0), (filt(load('transition/kenney-interface-scroll-002.ogg'), 700, 6500), .45, .0)), 'paper': lambda: filt(load('transition/kenney-interface-scroll-002.ogg'), 500, 7000),
    'marker': lambda: filt(seg('transition/fs-850347-swipe-various.ogg', 1.05, 1.6), 250, 6000), 'route': lambda: load('transition/fs-683096-woosh.ogg'), 'dive': lambda: fade(load('whoosh/fs-169867-swoosh.ogg'), .3, .3),
    'tick': lambda: load('kit/tick.ogg'), 'tick2': lambda: load('tick/fs528561.ogg'), 'click': lambda: load('kit/click.ogg'), 'toggle': lambda: load('click/kenney-interface-toggle-001.ogg'), 'pop': lambda: load('kit/pop.ogg'),
    'tear': lambda: mixn((filt(load('transition/kenney-interface-scroll-001.ogg'), 900, 9000), 1., 0), (load('transition/fs-702773-swipe-wav.ogg'), .6, .1), (filt(load('transition/kenney-interface-scroll-001.ogg')[::-1], 600, 7000), .5, .05)),
    'coin': lambda: pitch(load('ding/kenney-interface-glass-001.ogg'), 1.9), 'drop': lambda: load('pop/kenney-interface-drop-003.ogg'), 'flame': lambda: pitch(load('transition/fs-683096-woosh.ogg'), .62), 'snuff': lambda: pitch(load('kit/whoosh.ogg'), .8),
    'punch': lambda: load('impact/kenney-impact-impactpunch-heavy-000.ogg'),
    # 21/12 (s05-s07): a door, footsteps, a heartbeat, stone. All made from the recordings above.
    'slam': lambda: mixn((load('impact/fs-177242-cinematic-impact.ogg'), .8, 0), (filt(load('impact/kenney-impact-impactpunch-heavy-001.ogg'), None, 1800), 1., 0)),
    'bolt': lambda: mixn((filt(load('transition/kenney-interface-scroll-001.ogg'), 400, 6000), .7, 0), (load('click/kenney-interface-toggle-002.ogg'), 1., .1)),
    'knock': lambda: filt(pitch(load('impact/kenney-impact-impactpunch-heavy-000.ogg'), .8), 140, 3000), 'swing': lambda: filt(pitch(load('whoosh/fs-683101-quick-woosh.ogg'), .6), 120, 2500),
    'roll': lambda: mixn(*[(pitch(load('tick/fs384187.ogg'), 1.3 + .08 * j), .7 * (1 - j / 16), j * .04) for j in range(16)]), 'slide': lambda: mixn((filt(load('transition/fs-816262-broomstick-whoosh-3-quiet-okm1.ogg'), 700, 8000), .8, 0), (filt(load('transition/kenney-interface-scroll-002.ogg'), 600, 7000), .6, .05)),
    'stamp': lambda: mixn((load('impact/kenney-impact-impactpunch-heavy-001.ogg'), 1., 0), (load('impact/kenney-impact-impactsoft-heavy-000.ogg'), .8, 0), (filt(load('transition/kenney-interface-scroll-002.ogg'), 500, 6000), .35, 0)),
    'step': lambda: filt(pitch(load('kit/impact.ogg'), .62), 60, 1400), 'heart': lambda: mixn((filt(pitch(load('impact/kenney-impact-impactsoft-heavy-000.ogg'), .5), None, 300), 1., 0), (filt(pitch(load('impact/kenney-impact-impactsoft-heavy-000.ogg'), .56), None, 300), .65, .2)),
    'lamp': lambda: mixn((pitch(load('click/kenney-interface-toggle-001.ogg'), .7), .7, 0), (filt(pitch(load('transition/fs-683096-woosh.ogg'), .9), 300, 4000), .5, 0)),
    'stone': lambda: mixn((filt(load('impact/kenney-impact-impactpunch-heavy-001.ogg'), 250), 1., 0), (filt(pitch(load('tick/fs721514.ogg'), .7), 800), .8, .01), (filt(pitch(load('tick/fs528561.ogg'), .6), 600), .6, .05), (filt(pitch(load('tick/fs721514.ogg'), .9), 900), .5, .09)),
    'chisel': lambda: mixn((filt(pitch(load('tick/fs528561.ogg'), 1.4), 1500), 1., 0), (pitch(load('ding/kenney-interface-glass-002.ogg'), 2.2), .25, 0)),
    'sweep': lambda: filt(pitch(load('whoosh/fs-264777-swoosh.ogg'), .8), 200, 6000), 'buzz': lambda: fade(filt(pitch(seg('glitch/kenney-sci-computernoise-001.ogg', .2, 1.0), .35), 60, 500), .02, .1)}


def mixn(*p):
    n = max(len(x) + int(d * SR) for x, g, d in p); y = np.zeros((n, 2))
    for x, g, d in p: i = int(d * SR); y[i:i + len(x)] += x * g
    return y


WET = {'hit_big': .3, 'boom': .22, 'bell': .4, 'shimmer': .35, 'glass': .4, 'glass2': .4, 'suck': .1, 'riser': .12, 'coin': .3, 'hit_soft': .2}


def main(name):
    m = importlib.import_module(name); D = m.DUR; N = int(D * SR); fx = np.zeros((N + 6 * SR, 2)); log = []
    BANK.update(getattr(m, 'BANK_EXTRA', {}))                                   # a Short can bring its own recorded-sound recipes (lambdas using mixer.load/pitch/filt/mixn)
    for q in m.CUES:
        t, s, g = q[:3]; p = q[3] if len(q) > 3 else 1.
        x = crackle(p) if s == 'crackle' else pitch(BANK[s](), p); x = level(x); k = 0 if s in ('crackle', 'shimmer', 'bell') else (len(x) - 1 if s == 'suck' else peak(x) if s in RISING else onset(x))
        x = room(x, WET.get(s, .1)); i = int(t * SR) - k
        if i < 0: x = x[-i:]; i = 0
        n = min(len(x), len(fx) - i); fx[i:i + n] += x[:n] * g
    fx[:6 * SR] += fx[N:N + 6 * SR]; fx = fx[:N]                                  # tails wrap into the loop
    t = np.arange(N) / SR; bed = np.zeros((N, 2))
    for a, b, notes, lv in m.BED:                                                # strings, one chord per scene
        y = S._strings_chord(notes, b - a + 3.0, 3)[int(1.2 * SR):]; y = y[:int((b - a + .9) * SR)]; y = y if y.ndim == 2 else np.repeat(y[:, None], 2, 1); y = fade(y, .5, .7); y = filt(y, None, 1500) / (np.abs(y).max() + 1e-9); i = int(a * SR)
        idx = (i + np.arange(len(y))) % N; np.add.at(bed, idx, y * lv)
    dr = load('impact/kenney-impact-impactsoft-heavy-001.ogg'); cuts = m.PULSE; pul = np.zeros((N + SR, 2))
    for a, b, n, lv in cuts:                                                     # n even pulses between two cuts: every cut is on the beat
        for j in range(n):
            x = pitch(dr, .62 if j % 2 == 0 else .74) * lv * (1 if j % 2 == 0 else .6); i = int((a + (b - a) * j / n) * SR); pul[i:i + len(x)] += x[:len(pul) - i]
    pul = pul[:N]
    e = np.abs(fx).max(1); e = np.maximum.accumulate(np.where(np.arange(N) % 1 == 0, e, 0)) * 0 + e; k = int(.18 * SR); duck = np.convolve(e, np.ones(k) / k, 'same'); duck = 1 / (1 + 3.2 * duck)
    mixd = fx * 1.0 + (bed * .34 + pul * .5) * duck[:, None]; mixd = np.tanh(mixd * 1.15); mixd *= .8 / np.abs(mixd).max(); sf.write(f'{name}.wav', mixd, SR)
    r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print(name, 'fx', round(r(fx), 1), 'bed', round(r(bed * .34), 1), 'pulse', round(r(pul * .5), 1), 'first second', round(r(mixd[:SR]), 1), 'all', round(r(mixd), 1))


if __name__ == '__main__': main(sys.argv[1])
