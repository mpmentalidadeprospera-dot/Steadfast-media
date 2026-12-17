"""Score for the full film: one story, one key. D minor for the exile, F for the mother, D major only when something is truly
his: "exile" (0:43), the sky, "the pattern of his life" and "pick it up". Every chord change sits on a word."""
import exile_score as A
from exile_score import ost, chord
DUR = 414.0
#      bass   cello            viola            violin           arpeggio (piano)                     engine (spiccato)
CH = {'Dm': ('D2', ('D2', 'A2'), ('F3', 'A3'), ('D5',), ('D2', 'A2', 'F3', 'A3', 'D4', 'A3'), ('D3', 'F3', 'A3', 'D4')),
      'D': ('D2', ('D2', 'A2'), ('F#3', 'A3'), ('D5', 'F#5'), ('D2', 'A2', 'F#3', 'A3', 'D4', 'F#4'), ('D3', 'F#3', 'A3', 'D4')),
      'Bb': ('A#1', ('F2', 'D3'), ('F3', 'A#3'), ('D5',), ('A#1', 'F2', 'D3', 'F3', 'A#3', 'F3'), ('D3', 'F3', 'A#3', 'F3')),
      'F': ('F1', ('F2', 'C3'), ('A3', 'C4'), ('F5',), ('F2', 'C3', 'A3', 'C4', 'F4', 'C4'), ('F3', 'A3', 'C4', 'A3')),
      'C': ('C2', ('G2', 'E3'), ('G3', 'C4'), ('E5',), ('C2', 'G2', 'E3', 'G3', 'C4', 'G3'), ('E3', 'G3', 'C4', 'G3')),
      'Gm': ('G1', ('D2', 'A#2'), ('D3', 'G3'), ('D5',), ('G1', 'D2', 'A#2', 'D3', 'G3', 'D3'), ('D3', 'G3', 'A#3', 'G3')),
      'G': ('G1', ('D2', 'B2'), ('D3', 'G3'), ('D5', 'G5'), ('G1', 'D2', 'B2', 'D3', 'G3', 'D3'), ('D3', 'G3', 'B3', 'G3')),
      'A': ('A1', ('E2', 'A2'), ('A3', 'C#4'), ('E5',), ('A1', 'E2', 'C#3', 'E3', 'A3', 'E3'), ('E3', 'A3', 'C#4', 'A3')),
      'As': ('A1', ('E2', 'A2'), ('A3', 'D4'), ('E5',), ('A1', 'E2', 'D3', 'E3', 'A3', 'E3'), ('E3', 'A3', 'D4', 'A3')),
      'Bm': ('B1', ('F#2', 'D3'), ('F#3', 'B3'), ('D5',), ('B1', 'F#2', 'D3', 'F#3', 'B3', 'F#3'), ('D3', 'F#3', 'B3', 'F#3')),
      'dim': ('G#1', ('D3', 'F2'), ('F3', 'B3'), ('D5',), ('G#1', 'F2', 'D3', 'F3', 'B3', 'F3'), ('D3', 'F3', 'G#3', 'B3'))}


def pad(s, t0, t1, names, v=.4, v1=None, top=True, low=True, att=.35):
    n = len(names); v1 = v if v1 is None else v1
    for i, q in enumerate(names):
        a, b = t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n; b_, c, va, vi = CH[q][:4]; chord(s, a, b - a + .12, b_ if low else None, c, va, vi if top else (), v=v + (v1 - v) * i / max(1, n - 1), att=att, rel=.6)


def arp(s, t0, t1, names, v=.5, v1=None, step=.36):
    n = len(names); v1 = v if v1 is None else v1
    for i, q in enumerate(names):
        a, b = t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n; m = max(2, round((b - a) / step)); ns = CH[q][4]
        for j in range(m): s.play('piano', ns[j % len(ns)], a + (b - a) * j / m, .95, (v + (v1 - v) * (i + j / m) / n) * (1.12 if j == 0 else .9), rel=.6)


def eng(s, t0, t1, names, v=.4, v1=None, step=.27, d=.2):
    n = len(names); v1 = v if v1 is None else v1
    for i, q in enumerate(names):
        a, b = t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n; m = max(2, round((b - a) / step)); ost(s, a, b, m, CH[q][5], v + (v1 - v) * i / n, v + (v1 - v) * (i + 1) / n, d=d)


def walk(s, t0, t1, ns, v=.42):
    for i, q in enumerate(ns): s.play('bass_pizz', q, t0 + (t1 - t0) * i / len(ns), .6, v * (1.1 if i % 2 == 0 else .85))


def hit(s, t, q='D2', v=.9, name=None, d=.5, vv=.75):
    s.timp(t, v, q)
    if name: b, c, va, vi = CH[name][:4]; chord(s, t, d, b, c, va, vi, v=vv, att=.012, rel=.5)


def sig(s, t, v=.6):
    """Our four notes: A, D, F#, A over an open D."""
    for i, q in enumerate(('A3', 'D4', 'F#4', 'A4')): s.play('piano', q, t + .28 * i, 2.4, v * (.85 + .08 * i), rel=.9)
    s.play('piano', 'D2', t, 3., v * .9, rel=.9); chord(s, t, 2.3, 'D2', ('D2', 'A2'), ('F#3', 'A3'), ('D5',), v=v * .75, att=.4, rel=1.)


def score(s):
    import exile_full as X
    w = X.w; A.score(s)
    # 1 · the promise
    eng(s, 47.0, 49.6, ('D', 'D'), .20, .34); s.timp(w(1, 'both'), .5, 'D2'); walk(s, 49.8, 53.2, ('D2', 'F#2', 'A2', 'F#2', 'G2', 'B2', 'A2', 'F#2'), .42); pad(s, 49.7, 53.3, ('G',), .24, low=False); pad(s, 53.4, w(1, 'drop') - .35, ('A',), .3, top=False); s.timp(w(1, 'drop') - .9, .4, 'A2', roll=.75); hit(s, w(1, 'drop'), 'D2', 1., 'Dm', .5, .7)
    pad(s, 56.1, 60.6, ('Dm', 'Bb'), .34); eng(s, 57.2, 60.6, ('Dm', 'Bb'), .22, .36); arp(s, 60.8, 64.5, ('Gm', 'Bb'), .42, .5); pad(s, 60.8, 64.5, ('Gm', 'Bb'), .34, .42); s.timp(66.2, .55, 'A2', roll=1.8); pad(s, 64.6, w(1, 'subscribe') - .2, ('F', 'C'), .32, .5); eng(s, 65.4, w(1, 'subscribe') - .2, ('C',), .24, .5); hit(s, w(1, 'subscribe') - .2, 'D2', .7, 'D', 2.2, .5); sig(s, 70.4, .62)
    # 2 · the mother: F, slow piano, one line of strings
    arp(s, 73.2, 76.8, ('F', 'C'), .40, .44); pad(s, 73.2, 76.8, ('F', 'C'), .26, top=False); arp(s, 76.9, 88.2, ('Dm', 'Bb', 'F', 'C', 'Gm'), .40, .34, .42); pad(s, 76.9, 82.0, ('Dm', 'Bb'), .28, top=False); s.play('violin', 'A4', w(2, "seneca's") - .1, 2.3, .34, .7, .5); s.play('violin', 'G4', w(2, "seneca's") + 2.2, 1.2, .30, .3, .3); s.play('violin', 'F4', w(2, 'arms') - .05, 1.6, .34, .3, .9); s.play('cello', 'A#2', w(2, 'arms') - .05, 1.7, .4, .3, .8)
    for i in range(12): s.play('bass_pizz', 'D2' if i % 2 == 0 else 'A1', 88.3 + i * .155, .3, .26 + .02 * i)
    hit(s, w(2, 'took'), 'D2', .85, 'Dm', .9, .62); walk(s, 92.2, 95.6, ('D2', 'F2', 'G2', 'G#2', 'A2', 'G2', 'F2', 'E2'), .40); pad(s, 92.2, 95.6, ('Gm', 'A'), .28, top=False); hit(s, w(2, 'argument'), 'D2', .85, 'Bb', 1.2, .6); eng(s, w(2, 'argument') + .3, 98.2, ('Bb',), .34, .42)
    pad(s, 98.3, 103.4, ('Dm', 'C', 'Bb'), .34, .40); arp(s, 98.3, 103.4, ('Dm', 'C', 'Bb'), .34, .38, .42); walk(s, 103.6, 107.9, ('G1', 'A#1', 'D2', 'G2', 'A1', 'C#2', 'E2', 'A2'), .44); pad(s, 103.6, 107.9, ('Gm', 'A'), .26, top=False); eng(s, 108.0, w(2, 'took', 2), ('Dm', 'Gm'), .28, .52); hit(s, w(2, 'took', 2), 'A2', .6, 'A', .5, .5); s.play('violin', 'A4', w(2, 'took', 2) + .5, 2.6, .26, .5, .8)
    # 3 · the sky: D major, wide and slow; then the weight
    tu = w(3, 'up'); pad(s, 113.2, tu - .1, ('A',), .24, top=False); hit(s, tu, 'D2', .6, 'D', 1.2, .55); arp(s, tu, 121.0, ('D', 'A', 'Bm'), .44, .48, .30); pad(s, tu + .9, 121.0, ('A', 'Bm'), .36, .42); arp(s, 121.1, 124.0, ('G', 'D'), .46, .44, .30); pad(s, 121.1, 124.0, ('G', 'D'), .36); pad(s, 124.1, 127.1, ('Gm', 'A'), .34, .46); eng(s, 124.1, 127.1, ('Gm', 'A'), .26, .46); tn = w(3, 'not'); s.timp(tn - .75, .55, 'D2', roll=.7); hit(s, tn, 'D2', .95, 'D', 1.8, .72)
    arp(s, 130.2, 134.2, ('G', 'D'), .40, .46); pad(s, 130.2, 134.2, ('G', 'D'), .34, .42); arp(s, 134.3, w(3, 'gone') - .1, ('Bm', 'G'), .40, .34); pad(s, 134.3, w(3, 'gone') - .1, ('Bm', 'G'), .30, top=False); pad(s, w(3, 'gone'), 139.2, ('Gm',), .30); th = w(3, 'harder'); s.timp(th, 1., 'D2'); s.play('bass', 'D2', th, 1.6, .6, .02); s.play('cello', 'D2', th, 1.6, .5, .02)
    pad(s, w(3, 'our') - .1, w(3, 'virtue') - .05, ('Bb', 'C'), .42, .55); hit(s, w(3, 'virtue'), 'D2', .6, 'D', 1.5, .62); walk(s, 145.0, 149.6, ('D2', 'A2', 'F#2', 'A2', 'G2', 'D2', 'B1', 'D2', 'A1', 'E2'), .44); s.play('cello_spic', 'D3', w(3, 'who'), .2, .5); eng(s, w(3, 'who'), 149.6, ('G', 'A'), .20, .26)
    for q, n_ in ((w(3, 'contract'), 'Gm'), (w(3, 'address'), 'A')): hit(s, q, 'G2' if n_ == 'Gm' else 'A2', .42, n_, .9, .42)
    walk(s, 149.8, 154.2, ('G1', 'D2', 'G2', 'D2', 'A1', 'E2', 'A2', 'E2'), .40); arp(s, 154.4, 160.0, ('G', 'D', 'A'), .42, .48); pad(s, 154.4, 160.0, ('G', 'D', 'A'), .34, .44); pad(s, 160.1, w(3, 'nobody', 3) - .05, ('Bb',), .44); pad(s, w(3, 'nobody', 3) - .05, w(3, 'back') - .05, ('C',), .55); hit(s, w(3, 'back') + .22, 'D2', .55, 'D', 1.6, .5)
    # 4 · the second letter: the happy end is torn, the storm, the false praise, and silence
    arp(s, 164.6, w(4, 'stop'), ('G', 'D'), .40, .36, .42); pad(s, 164.6, w(4, 'stop'), ('G', 'D'), .26, top=False); s.play('piano', 'D2', w(4, 'stop'), 2.2, .5); s.play('piano', 'A3', w(4, 'stop'), 2.2, .42); s.play('piano', 'D4', w(4, 'stop'), 2.2, .42)
    hit(s, 170.5, 'D2', .95, 'Dm', .6, .7); chord(s, 170.6, 9.0, 'D2', ('D2',), v=.42, att=.6); [s.play('trem', q, 171.2 + i * 2.05, 2.2, .40 + .05 * i, .4, .5) for i, q in enumerate(('D3', 'D3', 'F3', 'E3'))]; s.play('violin', 'D5', 173.2, 5.6, .16, 1.5, 1.2)
    for q in (w(4, 'ship'), w(4, 'pardon'), w(4, 'rock')): s.timp(q, .5, 'D2')
    pad(s, 179.6, 183.2, ('Gm', 'A'), .32, .42); eng(s, 179.6, 183.2, ('Gm', 'A'), .20, .36); s.timp(w(4, 'another'), .5, 'A2'); walk(s, 183.4, 189.4, ('D2', 'F2', 'G2', 'G#2', 'A2', 'G#2', 'G2', 'F2', 'D2', 'C2', 'A#1', 'A1'), .46); [s.play('cello_spic', q, 183.9 + i * 1.0, .2, .3) for i, q in enumerate(('A3', 'G#3', 'A3', 'C4', 'A#3'))]
    arp(s, 189.6, 193.0, ('Bb', 'F'), .38, .38, .40); pad(s, 189.6, 193.0, ('Bb', 'F'), .30); t1, t2 = w(4, 'starts'), w(4, 'same'); pad(s, 193.4, t2 - .1, ('C', 'F', 'Bb'), .36, .54); eng(s, t1, t2 - .1, ('C', 'F', 'Bb'), .26, .44); s.timp(w(4, 'praising'), .5, 'C2'); hit(s, t2, 'G2', .7, 'dim', 1.4, .55); pad(s, t2 + 1.4, 201.2, ('dim', 'A'), .34, .42, top=False)
    for q, n_, v in ((w(4, 'star'), 'Bb', .50), (w(4, 'prays'), 'C', .56), (w(4, 'praises'), 'dim', .60)): chord(s, q - .05, {'Bb': 1.5, 'C': 2.0, 'dim': 2.6}[n_], *CH[n_][:4], v=v, att=.10, rel=.5); s.timp(q, .5, {'Bb': 'A#1', 'C': 'C2', 'dim': 'G#1'}[n_])
    s.timp(206.6, .5, 'G#1', roll=1.6); s.play('violin', 'A4', 209.4, 2.4, .16, .8, .5); s.play('cello', 'D2', w(4, 'begging') - .05, 1.5, .40, .1, .8); s.play('cello', 'D#2', w(4, 'begging') + .35, 1.2, .22, .4, .8); s.timp(w(4, 'begging'), .4, 'D2')
    # 5 · what it really is
    for t, q in ((213.4, 'D3'), (214.9, 'A3'), (216.6, 'F3')): s.play('piano', q, t, 1.6, .38)
    s.timp(w(5, 'put') + .64, .95, 'D2'); hit(s, w(5, 'himself'), 'D2', .7, 'Dm', 1.0, .55); s.play('trem', 'D3', 220.4, 2.9, .34, .5, .6); s.play('violin', 'A4', 221.2, 1.9, .18, .8, .5); [s.play('bass_pizz', 'D2' if i % 2 == 0 else 'F2', 223.5 + i * .62, .5, .34) for i in range(12)]; s.play('cello', 'A2', 225.8, 5.0, .26, .8, .4); s.play('cello', 'G#2', 228.0, 2.8, .18, .8, .3); hit(s, w(5, 'no', 2), 'A2', .85, 'A', .5, .65)
    pad(s, 232.3, 238.1, ('Gm', 'Bb', 'C'), .30, .42, top=False); arp(s, 232.3, 238.1, ('Gm', 'Bb', 'C'), .36, .42)
    for q, n_, v in ((w(5, 'every'), 'Bb', .55), (w(5, 'single'), 'C', .62), (w(5, 'day'), 'D', .74)): hit(s, q, {'Bb': 'A#1', 'C': 'C2', 'D': 'D2'}[n_], v, n_, 1.0, v)
    arp(s, 242.9, 249.4, ('Bb', 'F', 'D'), .36, .42, .40); pad(s, 242.9, 249.4, ('Bb', 'F', 'D'), .26, .34)
    # 6 · the return: the engine of the opening, in a major key, too fast
    eng(s, 249.7, 254.0, ('F', 'C'), .30, .46); pad(s, 249.7, 254.0, ('F', 'C'), .36, .46); s.timp(w(6, 'comes'), .5, 'C2'); walk(s, 254.1, 260.2, ('D2', 'A1', 'D2', 'F2', 'G2', 'D2', 'G2', 'A#2', 'A2', 'E2', 'A2', 'C#3'), .44); pad(s, 254.1, 260.2, ('Dm', 'Gm', 'A'), .26, .34, top=False); hit(s, w(6, 'nero'), 'D2', 1., 'Dm', .9, .78)
    t1, t2, t3, t4 = w(6, 'title'), w(6, 'power'), w(6, 'money'), w(6, 'three'); pad(s, 262.3, t1 - .05, ('Bb', 'C'), .38, .46); eng(s, 262.3, t1 - .05, ('Bb', 'C'), .30, .42); pad(s, t1, t4 - .05, ('F', 'C', 'Bb'), .48, .56); eng(s, t1, t4 - .05, ('F', 'C', 'Bb'), .42, .54); [s.timp(q, .5, n_) for q, n_ in ((t1, 'F2'), (t2, 'C2'), (t3, 'A#1'))]; pad(s, t4, 271.6, ('F', 'C'), .60, .40); eng(s, t4, 270.2, ('F',), .54, .62, step=.2); s.timp(w(6, 'million'), .7, 'F2')
    walk(s, 272.0, 276.2, ('D2', 'F2', 'A2', 'F2', 'G2', 'A#2', 'A2', 'A1'), .42); pad(s, 276.4, w(6, 'belong') - .05, ('Gm', 'As'), .36, .48); pad(s, w(6, 'belong'), 280.8, ('A',), .46); eng(s, 281.0, w(6, 'all', 3) - .05, ('Dm', 'Bb', 'C'), .28, .48); pad(s, 281.0, w(6, 'all', 3) - .05, ('Dm', 'Bb', 'C'), .34, .46); hit(s, w(6, 'all', 3), 'D2', .7, 'D', .9, .56); pad(s, w(6, 'all', 3) + .9, 288.3, ('G', 'A'), .42, .40)
    arp(s, 288.4, 292.2, ('G', 'D'), .42, .40, .34); pad(s, 288.4, 292.2, ('G', 'D'), .28); chord(s, 292.3, 5.0, 'D2', ('D2',), v=.36, att=.8); s.play('viola', 'F3', 292.8, 1.6, .34, .5, .4); s.play('viola', 'G#3', w(6, 'kisses') - .4, 2.2, .36, .5, .3); s.timp(w(6, 'no') - .95, .6, 'A1', roll=.9); hit(s, w(6, 'no'), 'D2', 1., 'dim', .5, .78)
    # 7 · the last day: a heart, the lament, the harbor, and the one big chord
    t = 299.4
    while t < 305.6: s.timp(t, .42, 'D2'); s.play('bass_pizz', 'D2', t + .22, .3, .3); t += .95
    eng(s, 300.9, 305.0, ('Dm', 'Dm', 'dim'), .18, .50, step=.22); s.play('trem', 'D3', 301.2, 3.6, .40, 1.2, .3); hit(s, w(7, 'order'), 'D2', .9, 'Dm', .6, .66); arp(s, 306.1, w(7, 'refuses') - .4, ('Dm', 'Bb', 'Gm'), .40, .40, .42); pad(s, 306.1, w(7, 'refuses') - .4, ('Dm', 'Bb', 'Gm'), .26, top=False); s.play('cello', 'A3', w(7, 'wants'), 1.5, .34, .4, .4); hit(s, w(7, 'refuses'), 'A2', .95, 'A', .4, .74)
    for q, n_ in ((w(7, 'gold'), 'D3'), (w(7, 'house', 2), 'C3'), (w(7, 'paper'), 'A#2')): s.play('piano', n_, q, 2.0, .5); s.play('bass', n_[:-1] + str(int(n_[-1]) - 1), q, 1.1, .34, .05)
    chord(s, 320.4, 2.6, 'D2', ('D2', 'A2'), v=.40, att=.5); s.play('violin', 'A4', 320.8, 2.2, .22, .8, .4); tn = w(7, 'not', 2); s.timp(tn, .8, 'D2'); pad(s, tn, 325.2, ('Bb',), .50); arp(s, 325.4, 332.0, ('F', 'C', 'Gm', 'Bb'), .42, .52, .30); pad(s, 325.4, 332.0, ('F', 'C', 'Gm', 'Bb'), .36, .52); tl = w(7, 'life'); pad(s, 332.1, tl - .05, ('C', 'A'), .54, .66); eng(s, 332.1, tl - .05, ('C', 'A'), .40, .64); s.timp(tl - 1.1, .7, 'A2', roll=1.05)
    s.timp(tl + .1, .75, 'D2'); chord(s, tl, 2.4, 'D2', ('D2', 'A2', 'F#3'), ('A3', 'D4', 'F#4'), ('A4', 'D5', 'F#5'), v=.70, att=.28, rel=1.); s.play('piano', 'D2', tl + .1, 3., .7); s.play('piano', 'D3', tl + .1, 3., .6); pad(s, 336.1, w(7, 'picked') - .1, ('G', 'A'), .36, .44); eng(s, 336.1, w(7, 'picked') - .1, ('G', 'A'), .24, .40); pad(s, w(7, 'picked') - .1, 340.9, ('D',), .52)
    # 8 · you: the mother's piano comes back
    P_ = [(341.0, 343.9, 'Dm'), (343.9, 346.8, 'Bb'), (346.8, 349.6, 'F'), (349.6, 353.2, 'C'), (353.2, 357.2, 'Dm'), (357.2, 360.2, 'Gm'), (360.2, 363.8, 'Bb'), (363.8, 366.8, 'F')]
    for a, b, q in P_: arp(s, a, b, (q,), .38, .40, .40); pad(s, a, b, (q,), .24 + .03 * (a > 359), top=a > 359)
    pad(s, 367.0, 371.2, ('C', 'As'), .28, .36); walk(s, 367.0, 371.2, ('C2', 'G2', 'E2', 'G2', 'A1', 'E2', 'A2', 'E2'), .34); pad(s, 371.4, w(8, 'you', 6) - .05, ('Dm', 'Gm'), .32, .38); hit(s, w(8, 'you', 6), 'A#1', .45, 'Bb', 2.1, .46); s.play('piano', 'D3', 376.8, 2.0, .40); s.play('piano', 'A2', 378.3, 2.0, .40); s.play('piano', 'D2', w(8, 'down', 2), 2.2, .5)
    tp, tu, td = w(8, 'pick'), w(8, 'up'), w(8, 'today'); pad(s, tp - .1, tu - .05, ('Bb',), .5); pad(s, tu, td - .05, ('C',), .62); eng(s, tp - .1, td - .05, ('Bb', 'C', 'A'), .40, .70, step=.18); s.timp(td - .85, .7, 'A2', roll=.8); hit(s, td, 'D2', 1., 'D', 1.9, .74)
    # 9 · send it, and goodbye
    arp(s, 385.3, 392.0, ('G', 'D', 'Bm'), .36, .40, .42); pad(s, 385.3, 392.0, ('G', 'D', 'Bm'), .26, .32, top=False); pad(s, 392.1, 395.5, ('G', 'A'), .36, .40); arp(s, 392.1, 395.5, ('G', 'A'), .42, .44); pad(s, 395.6, 399.9, ('Bm', 'G'), .32, .40); eng(s, 395.8, 399.9, ('Bm', 'G'), .18, .34); pad(s, 400.0, w(9, 'stay') - .1, ('A',), .40); sig(s, w(9, 'stay') + .5, .66); arp(s, 406.4, 411.6, ('G', 'D'), .36, .28, .42); pad(s, 406.4, 413.4, ('G', 'D'), .30, .22)
