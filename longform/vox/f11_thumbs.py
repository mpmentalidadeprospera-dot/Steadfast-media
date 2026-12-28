"""Three thumbnails for "Where Did Your Year Go? Seneca Had Three Answers." (f11). python3 f11_thumbs.py outdir
A is frame 0 of the film (the jar leaking three gold threads); B is the ledger's three columns; C is the Gold Break (POOR MAN) with the abacus."""
import sys, os
from f11_audit import *


def word(c, s, size, x, y, rgb=INK): f = N(800, size); c.drawPath(text_path(s, f, x + f.measureText(s) / 2, y), P(rgb)); return f.measureText(s)


def a():
    """A · paper: the jar leaking three gold threads, WHERE DID IT / GO? under a gold highlighter."""
    sf, c = sheet_bg(2); light(c, 1540, 560, 760, .30, (255, 205, 100))
    amphora(c, 1610, 540, 860, 1, -2.5, False, (1, 1, 1), (1., 1., 1.), 1.3, 1030, .42)
    word(c, 'WHERE DID IT', 128, 70, 380); f = N(800, 400); wd = f.measureText('GO?'); marker(c, 56, 84 + wd + 30, 810 - 144, 368, 1, 6, (244, 186, 36), .95); word(c, 'GO?', 400, 70, 810)
    return vign(np.ascontiguousarray(out(sf)), .7)


def b():
    """B · paper: TAKEN. FILCHED. SLIPPED. stacked over a ledger page, the last one under the gold highlighter."""
    sf, c = sheet_bg(3); ledger(c, 1170, 540, 1700, 960, (1., 1., 1.), ('', '', ''), (1., 1., 1.), .42, 9)
    word(c, 'TAKEN.', 250, 70, 290); word(c, 'FILCHED.', 250, 70, 560)
    f = N(800, 250); wd = f.measureText('SLIPPED.'); marker(c, 56, 84 + wd + 30, 830 - 90, 230, 1, 5, (244, 186, 36), .95); word(c, 'SLIPPED.', 250, 70, 830)
    return vign(np.ascontiguousarray(out(sf)), .7)


def d():
    """C · dark gold: Seneca's bust in gold, A POOR MAN. in neon, the abacus in the corner."""
    sf, c = dark_bg(1460, 560, 1.15); G = goldcut('head', 1.05, .4); light(c, 1450, 540, 700, .35, (255, 190, 70)); lay(c, G, 1480, 560, 900, 0., 1.)
    abacus(c, 320, 915, 450, (3, 5, 2, 6, 1), 1., True, 0., 9)
    f = N(800, 120); line(c, 'A', f, 70 + f.measureText('A') / 2, 215, WHITE, 1.); f2 = N(800, 285)
    neon(c, text_path('POOR', f2, 70 + f2.measureText('POOR') / 2, 500), 1, .35, .95); neon(c, text_path('MAN.', f2, 70 + f2.measureText('MAN.') / 2, 735), 1, .35, .95); return out(sf)


if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); names = ('A_where-did-it-go', 'B_taken-filched-slipped', 'C_a-poor-man')
    for n, fn in zip(names, (a, b, d)): cv2.imwrite(f'{o}/{n}.jpg', cv2.resize(np.ascontiguousarray(fn()), (1280, 720), interpolation=cv2.INTER_AREA)[..., ::-1], [1, 93])
    q = [cv2.imread(f'{o}/{n}.jpg') for n in names]; r1 = np.hstack([cv2.resize(i, (720, 405), interpolation=cv2.INTER_AREA) for i in q])
    r2 = np.hstack([cv2.copyMakeBorder(cv2.resize(i, (320, 180), interpolation=cv2.INTER_AREA), 0, 0, 0, 80, cv2.BORDER_CONSTANT, value=(30, 30, 30)) for i in q]); r2 = cv2.copyMakeBorder(r2, 0, 0, 0, r1.shape[1] - r2.shape[1], cv2.BORDER_CONSTANT, value=(30, 30, 30))
    cv2.imwrite(f'{o}/folha.jpg', np.vstack([r1, r2]))
