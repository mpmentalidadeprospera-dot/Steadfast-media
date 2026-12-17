"""Three thumbnails for 'Rome Took Everything From Seneca. Except Two Things.' python3 exile_thumbs.py outdir"""
import sys
from kit import *
import exile as E
from exile_full import hole, SEN, _senpic
N = lambda q, s: F(nr(q), s)
def word(c, s, size, x, y, rgb=INK): f = N(800, size); c.drawPath(text_path(s, f, x + f.measureText(s) / 2, y), P(rgb)); return f.measureText(s)
def a():
    """A · paper: the engraving on a gold disc, and the dare."""
    sf, c = sheet_bg(1); x, y, r = 1500, 600, 540; c.drawCircle(x + 8, y + 14, r, P((40, 26, 10), .30, MaskFilter=blur(22))); c.drawCircle(x, y, r, P((236, 178, 34))); put_cut(c, SEN(), x - 20, y + 60, 1180, -2); word(c, 'TAKE', 296, 70, 430); wd = N(800, 248).measureText('IT ALL.'); marker(c, 50, 70 + wd + 10, 672, 220, 1, 5, (244, 186, 36), .95); word(c, 'IT ALL.', 248, 70, 758); return vign(np.ascontiguousarray(out(sf)), .7)
def b():
    """B · the man is gone: his outline is a hole in the paper, and two gold stars are still inside."""
    sf, c = sheet_bg(2); x, y, h = 1450, 610, 1260; hole(c, SEN(), x, y, h); light(c, x - 30, 900, 420, .5); [pstar(c, x + g * 130 - 40, 905, 135, 1, 0, 1, False) for g in (-1, 1)]; word(c, 'WHAT’S', 224, 70, 420); word(c, 'LEFT?', 300, 64, 735); return vign(np.ascontiguousarray(out(sf)), .7)
def d():
    """C · dark: the marble head in gold, and the number."""
    sf, c = dark_bg(1250, 480, 1.3); G = goldcut('head', hatch=.22, foot=.05); lay(c, G, 1400, 620, 1380); neon(c, text_path('2', N(800, 740), 440, 720), 1, .25, .8); word(c, 'LEFT.', 250, 70, 990, (250, 244, 228)); return out(sf)
if __name__ == '__main__':
    import os; o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for n, fn in (('A_take-it-all', a), ('B_whats-left', b), ('C_2-left', d)): cv2.imwrite(f'{o}/{n}.jpg', cv2.resize(np.ascontiguousarray(fn()), (1280, 720), interpolation=cv2.INTER_AREA)[..., ::-1], [1, 93])
    q = [cv2.imread(f'{o}/{n}.jpg') for n in ('A_take-it-all', 'B_whats-left', 'C_2-left')]; cv2.imwrite(f'{o}/folha.jpg', np.vstack([np.hstack([cv2.resize(i, (720, 405), interpolation=cv2.INTER_AREA) for i in q]), np.hstack([cv2.copyMakeBorder(cv2.resize(i, (320, 180), interpolation=cv2.INTER_AREA), 10, 10, 200, 200, cv2.BORDER_CONSTANT, value=(24, 24, 24)) for i in q])]))
