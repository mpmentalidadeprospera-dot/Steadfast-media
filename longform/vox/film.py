"""What every narrated film shares, so a new one only brings its story. See _modelo.py for the smallest working film.

    from film import *
    X = Film('f08_the-letter', {1: .35, 2: 31.2}, 62.0)      # film id, where each narration block starts, length
    w, em = X.w, X.em                                         # w(2, 'harbor') = the second he says "harbor" in block 2
    def s1(t): sf, c = sheet_bg(1); em(c, 'the harbor', 170, 130, 560, t, w(1, 'harbor'), anchor='l'); return out(sf)
    X.start([(0, s1, 1, None, 0, {}), (31.0, s2, 0, ink_mix, .48, dict(cx=900, cy=500))])
    q = X.cues(); q.land(w(1, 'harbor')); CUES, HITS = q.done()
    frame, DUR, OFF, T0, ED = X.frame, X.DUR, 0., X.T0, X.ED
    if __name__ == '__main__': X.main(globals())

Edit rows: (start, scene, on paper? 1/0, transition or None, transition seconds, transition args)."""
import json, sys
from pathlib import Path
from kit import *
from exile import em as _em
HERE = Path(__file__).resolve().parent


class Film:
    def __init__(s, fid, starts, dur, words=None):
        s.id, s.T0, s.DUR, s.ED, s.HITS, s.still = fid, starts, dur, [], [], ()
        s._w = {k: json.load(open(HERE / f'audio/{words or fid}_p{k}.json')) for k in starts}

    def w(s, k, word, n=1):
        """Film second of the n-th time the narrator says this word in block k."""
        c_ = 0
        for a, b, _ in s._w[k]:
            c_ += a == word
            if a == word and c_ == n: return s.T0[k] + b
        raise KeyError(f'bloco {k}: "{word}" ({n}) não existe; palavras: {sorted({q[0] for q in s._w[k]})}')

    def end(s, k): return s.T0[k] + s._w[k][-1][2]

    @staticmethod
    def em(c, text, *a, **k): return _em(c, text.replace("'", '’'), *a, **k)

    def start(s, edit, still=(), dark=lambda fn, t: False):
        """still = scenes without the slow push (a match cut, the signature, the end screen); dark = a paper scene that turns dark."""
        s.ED, s.still, s._dark = edit, still, dark; return s

    def _scene(s, i, t):
        a, fn = s.ED[i][:2]; f = fn(t)
        if fn in s.still: return f
        e = s.ED[i + 1][0] + s.ED[i + 1][4] if i + 1 < len(s.ED) else s.DUR; u = clamp((t - a) / max(.1, e - a)); z = 1 + .034 * (u if i % 2 == 0 else 1 - u)
        if z < 1.0008: return f
        return cv2.warpAffine(np.ascontiguousarray(f), np.float32([[z, 0, CX - CX * z], [0, z, CY - CY * z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

    def _paper(s, i, t): return s.ED[i][2] and not s._dark(s.ED[i][1], t)

    def frame(s, t):
        i = max([j for j, e in enumerate(s.ED) if t >= e[0]] or [0]); a, fn, _, tr, d, kw = s.ED[i]; b = np.ascontiguousarray(s._scene(i, t)); b = vign(b) if s._paper(i, t) else b
        if tr and i and t < a + d:
            p = np.ascontiguousarray(s._scene(i - 1, t)); p = vign(p) if s._paper(i - 1, t) else p; b = np.ascontiguousarray(tr(p, b, prog(t, a, d), **kw))
        return grain(shake(b, t, s.HITS), t)

    def cues(s): return Cues(s)
    def main(s, mod): H_.render(sys.modules['__main__'], int(sys.argv[1]), int(sys.argv[2]), s.id)


class Cues:
    """Sound cues (time, sound, gain, pitch) and camera hits. Every transition brings its own sound."""
    def __init__(s, film):
        from exile_full_cues import TR
        TR = {**TR, **TRS}                                                                # every transition in kit.py brings its own sound
        s.film, s.c, s.h = film, [], []
        for t, fn, pap, tr, d, kw in film.ED:
            if tr: s.c += TR[tr.__name__](t, d)
    def add(s, *q): s.c.append(q)
    def land(s, t, g=.8, p=1.): s.add(t, 'paper_land', g, p)
    def ink(s, t, g=.8, p=1.): s.add(t, 'ink', g, p)
    def mark(s, t, g=.7, p=1.): s.add(t + .1, 'marker', g, p)
    def big(s, t, g=1., sh=16, boom=.8): s.c += [(t, 'hit_big', g), (t, 'boom', boom)]; s.h.append((t, sh))
    def tick(s, t, n, dt, snd='tap', g=.36, p=1., dp=0.): s.c += [(t + i * dt, snd, g, p + dp * i) for i in range(n)]
    def star(s, t, g=.4): s.c += [(t, 'glass', g), (t + .08, 'glass2', g * .8)]
    def hit(s, t, sh=10): s.h.append((t, sh))
    def done(s): s.film.HITS = sorted(s.h); return sorted(s.c, key=lambda q: q[0]), s.film.HITS
