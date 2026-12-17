"""The smallest narrated film: copy it, change the id, the blocks, the scenes and the edit. Uses block 1 of "The Exile" as a test.
python3 sheet.py _modelo folha.png 1,4,8,12   ·   python3 tools/audit.py _modelo"""
from film import *
X = Film('_modelo', {1: .4}, 24.0, words='full'); w, em = X.w, X.em


def s1(t):
    sf, c = dark_bg(1250, 480); [dstar(c, CX + g * 130, 420, 70, 1, .05 * math.sin(t * 2 + g)) for g in (-1, 1)]
    em(c, 'both', 230, CX, 800, t, w(1, 'both'), gold=True); dust(c, t, 50, 3, .9); return out(sf)


def s2(t):
    sf, c = sheet_bg(1); em(c, 'costs nothing', 170, 130, 500, t, w(1, 'costs'), anchor='l'); em(c, 'already yours', 110, 134, 680, t, w(1, 'already'), w_='fell', it=True, anchor='l'); return out(sf)


def s3(t):
    sf, c = sheet_bg(2); td = w(1, 'drop'); y = lerp(420, 880, clamp((t - td + .34) / .34) ** 2); weight(c, 1330, y, 1.2, 0, 1); impact(c, 1330, 880, t - td, 1.2); em(c, 'dropped', 190, 130, 600, t, td, anchor='l'); return out(sf)


X.start([(0, s1, 0, None, 0, {}), (w(1, 'costs') - .5, s2, 1, bloom, .5, dict(cx=CX, cy=420)), (w(1, 'second') - .3, s3, 1, flip, .42, {})])
q = X.cues(); q.star(w(1, 'both')); q.land(w(1, 'costs')); q.big(w(1, 'drop'), 1., 20); CUES, HITS = q.done()
frame, DUR, OFF, T0, ED, AUDIO = X.frame, X.DUR, 0., X.T0, X.ED, 'full'          # AUDIO only because the test borrows another film's blocks


def score(s):
    from exile_full_score import pad, arp
    arp(s, 0, 12, ('Dm', 'Bb', 'F', 'A'), .42); pad(s, 12, 24, ('Dm', 'Gm', 'A', 'Dm'), .34, .45)


if __name__ == '__main__': X.main(globals())
