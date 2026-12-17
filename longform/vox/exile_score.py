"""Score for 'The exile' (Seneca, AD 41). Clock = video time. D minor, a warm turn to F for the mother, D major at the end."""
DUR = 46.9


def ost(s, t0, t1, n, notes, v0, v1, inst='cello_spic', acc=4, d=.22):
    for i in range(n):
        u = i / n; s.play(inst, notes[i % len(notes)], t0 + (t1 - t0) * u, d, (v0 + (v1 - v0) * u) * (1.25 if i % acc == 0 else .85), rel=.12)


def chord(s, t, d, bass, cello=(), viola=(), violin=(), v=.45, att=.25, rel=.7):
    if bass: s.play('bass', bass, t, d, v, att, rel)
    for k, ns in (('cello', cello), ('viola', viola), ('violin', violin)):
        for q in ns: s.play(k, q, t, d, v * (.9 if k == 'violin' else 1), att, rel)


def score(s):
    # A · Rome, the year forty-one: one held fifth, an engine that starts to turn
    s.timp(.02, .55, 'D2'); chord(s, 0, 4.0, 'D2', ('D2', 'A2'), v=.42, att=.06); ost(s, 1.66, 4.0, 8, ('D3', 'D3', 'F3', 'D3', 'A3', 'D3', 'F3', 'E3'), .22, .36)
    chord(s, 4.0, 2.4, 'A#1', ('F2', 'D3'), ('A#3',), v=.42); ost(s, 4.0, 6.5, 8, ('D3', 'D3', 'F3', 'D3', 'A#3', 'D3', 'F3', 'A3'), .36, .55); s.play('violin', 'A4', 4.3, 2.1, .3, 1.2, .1)
    s.timp(6.55, .8, 'D2'); s.play('bass', 'D2', 6.55, 1.5, .6, .02); s.play('cello', 'D2', 6.55, 1.5, .5, .02)
    # B · money, power, home: the engine runs, one step up each time
    for t, b, c, va, v in ((8.33, 'D2', ('D3', 'A2'), ('F3', 'A3'), .5), (9.46, 'A#1', ('D3', 'A#2'), ('F3', 'A#3'), .56), (10.95, 'G1', ('D3', 'G2'), ('G3', 'A#3'), .62), (11.76, 'A1', ('E3', 'A2'), ('A3', 'C#4'), .7)):
        chord(s, t, {8.33: 1.1, 9.46: 1.45, 10.95: .8, 11.76: .62}[t], b, c, va, v=v, att=.05, rel=.2)
    ost(s, 8.33, 9.46, 4, ('D3', 'F3', 'A3', 'F3'), .5, .56); ost(s, 9.46, 10.95, 5, ('D3', 'F3', 'A#3', 'F3', 'D3'), .54, .62); ost(s, 10.95, 11.76, 4, ('D3', 'G3', 'A#3', 'G3'), .6, .7, d=.16); ost(s, 11.76, 12.4, 4, ('E3', 'A3', 'C#4', 'E4'), .7, .9, d=.14)
    for t, v, q in ((8.74, .5, 'D2'), (9.93, .6, 'F2')): s.timp(t, v, q)
    s.timp(12.42, 1., 'D2'); chord(s, 12.42, .42, 'D2', ('D2', 'A2'), ('D3',), v=.8, att=.01, rel=.35)
    # C · nobody can really say: dry plucks, then the sentence counted bow by bow
    for t, q, v in ((13.66, 'D2', .5), (14.12, 'F2', .42), (14.72, 'G#2', .42), (15.24, 'G2', .4), (15.80, 'F2', .36), (16.40, 'A#1', .5), (16.95, 'D2', .4)): s.play('bass_pizz', q, t, 1., v)
    for t, q in ((14.42, 'A3'), (14.98, 'G#3'), (15.5, 'A3')): s.play('cello_spic', q, t, .2, .26)
    for i, q in enumerate(('D3', 'E3', 'F3', 'G3', 'A3', 'A#3', 'C4', 'D4')): s.play('cello_spic', q, 17.64 + i * .118, .15, .42 + .04 * i)
    chord(s, 18.62, 1.6, 'G1', ('D2', 'A#2'), ('D3', 'G3'), ('D5',), v=.42, att=.2); s.timp(18.64, .45, 'G2'); chord(s, 20.16, 1.25, 'A1', ('E2', 'A2'), ('E3', 'A3'), ('C#5',), v=.48, att=.1, rel=.5); s.timp(20.16, .6, 'A2')
    # D · the question: almost nothing, a heartbeat that stops on "nothing"
    s.play('violin', 'A4', 21.6, 5.0, .22, 1., 1.3); s.play('violin', 'E5', 22.9, 2.1, .16, .8, 1.); s.play('viola', 'D4', 23.0, 1.7, .22, .5, .2)
    for t in (21.75, 22.05, 22.95, 23.25, 24.05, 24.35): s.play('bass_pizz', 'D2', t, .5, .42 if int(t * 100) % 10 == 5 and t in (21.75, 22.95, 24.05) else .26)
    s.timp(24.74, .5, 'D2')
    # E · the pen: piano and one slow line, F major
    arp = lambda t0, t1, n, ns, v0=.5, v1=.5: [s.play('piano', ns[i % len(ns)], t0 + (t1 - t0) * i / n, .9, v0 + (v1 - v0) * i / n, rel=.6) for i in range(n)]
    arp(26.86, 28.68, 6, ('F2', 'C3', 'A3', 'C4', 'F4', 'C4'), .42, .5); arp(28.68, 30.46, 6, ('E2', 'C3', 'G3', 'C4', 'E4', 'C4'), .46, .52); arp(30.46, 32.6, 7, ('D2', 'A2', 'F3', 'A3', 'D4', 'A3', 'F3'), .5, .42)
    chord(s, 28.68, 1.7, None, ('C3',), ('G3',), v=.3, att=.6); chord(s, 30.46, 2.1, None, ('D3',), ('A3',), v=.34, att=.5)
    arp(32.71, 34.13, 5, ('A#1', 'F2', 'D3', 'F3', 'A#3'), .54, .5); chord(s, 32.6, 1.5, 'A#1', ('F2', 'D3'), ('A#3',), ('D5',), v=.42, att=.35); s.play('violin', 'F5', 33.0, 1.1, .3, .4, .6)
    # F · two things go with him: the engine again, now climbing
    chord(s, 34.13, 1.65, 'A#1', ('D3', 'F2'), ('F3', 'A#3'), ('D5',), v=.42); ost(s, 34.13, 35.85, 6, ('D3', 'F3', 'A#3', 'F3', 'D4', 'A#3'), .3, .4)
    chord(s, 35.85, 1.7, 'C2', ('E3', 'G2'), ('G3', 'C4'), ('E5',), v=.5); ost(s, 35.85, 37.6, 6, ('E3', 'G3', 'C4', 'G3', 'E4', 'C4'), .4, .52)
    chord(s, 37.64, .95, 'D2', ('D3', 'A2'), ('F3', 'A3'), ('F5',), v=.54, att=.05); ost(s, 37.64, 38.67, 4, ('D3', 'F3', 'A3', 'D4'), .5, .58); s.timp(37.66, .4, 'D2')
    chord(s, 38.67, 1.15, 'G1', ('D3', 'G2'), ('G3', 'A#3'), ('D5',), v=.58, att=.05); ost(s, 38.67, 39.88, 5, ('D3', 'G3', 'A#3', 'D4', 'G3'), .56, .66); s.timp(38.69, .45, 'G2')
    # G · no emperor: full strings, a roll, and the first major chord of the piece on "exile"
    chord(s, 39.91, .88, 'A#1', ('F3', 'A#2'), ('A#3', 'D4'), ('D5', 'F5'), v=.64, att=.04); ost(s, 39.91, 40.84, 3, ('D3', 'F3', 'A#3'), .66, .74)
    s.timp(40.84, .9, 'G2'); chord(s, 40.84, 1.15, 'C2', ('G3', 'C3'), ('C4', 'E4'), ('E5', 'G5'), v=.72, att=.02); ost(s, 40.84, 42.03, 4, ('C3', 'E3', 'G3', 'C4'), .7, .8)
    chord(s, 42.03, 1.18, 'A1', ('E3', 'A2'), ('A3', 'C#4'), ('E5', 'A5'), v=.76, att=.03, rel=.12); ost(s, 42.03, 43.2, 6, ('A2', 'E3', 'A3', 'C#4', 'E4', 'A4'), .74, .95, d=.15); s.timp(41.9, .6, 'A2', roll=1.3)
    s.timp(43.29, 1., 'D2'); chord(s, 43.29, 2.6, 'D2', ('D2', 'A2', 'F#3'), ('A3', 'D4', 'F#4'), ('A4', 'D5', 'F#5'), v=.74, att=.02, rel=1.); s.play('piano', 'D2', 43.29, 3., .8, rel=.6); s.play('piano', 'D3', 43.29, 3., .7, rel=.6); s.play('violin', 'D5', 45.3, 1., .3, .5, .6)
