"""Three thumbnails for "Rome Went Wild Every December. Seneca Wrote This." (f10). python3 f10_thumbs.py outdir
Frame 0 of the film (s1a) is thumbnail B's idea: DECEMBER = A YEAR. beside the loaf of Pompeii."""
import sys, os
from f10_december import *
def word(c, s, size, x, y, rgb=INK): f = N(800, size); c.drawPath(text_path(s, f, x + f.measureText(s) / 2, y), P(rgb)); return f.measureText(s)


def a():
    """A · paper: the loaf of Pompeii alone on its plate, IS THIS black, IT? under a gold highlighter."""
    sf, c = sheet_bg(2); light(c, 1480, 560, 760, .35, (255, 205, 100)); put_cut(c, sticker('bread_real', .9, .22, 1.1, 22), 1490, 560, 900, -3.)
    word(c, 'IS THIS', 230, 70, 400); f = N(800, 400); wd = f.measureText('IT?'); marker(c, 56, 84 + wd + 30, 790 - 170, 270, 1, 5, (244, 186, 36), .95); word(c, 'IT?', 400, 70, 790); return vign(np.ascontiguousarray(out(sf)), .7)


def b():
    """B · paper and ink: a banquet fresco in a print, a black band, DEC = A YEAR. in gold."""
    sf, c = sheet_bg(1); print_on(c, 'fresco_table.jpg', 960, 380, 1180, -1.2); c.drawRect(skia.Rect(0, 745, W, H), P((12, 10, 8)))
    f = N(800, 200); neon(c, text_path('DEC = A YEAR.', f, CX, 960), 1, .35, 1.); return vign(np.ascontiguousarray(out(sf)), .6)


def d():
    """C · dark gold: Seneca's bust in gold beside a candle, PRACTICE / POOR."""
    sf, c = dark_bg(1460, 560, 1.15); G = goldcut('head', 1.05, .4); light(c, 1450, 540, 700, .35, (255, 190, 70)); lay(c, G, 1450, 570, 900, 0., 1.); candle(c, 1850, 900, 330, 1., 1., 0., True)
    f = N(800, 165); line(c, 'PRACTICE', f, 70 + f.measureText('PRACTICE') / 2, 450, WHITE, 1.); f2 = N(800, 285); neon(c, text_path('POOR.', f2, 70 + f2.measureText('POOR.') / 2, 760), 1, .35, .95); return out(sf)


if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); names = ('A_is-this-it', 'B_dec-a-year', 'C_practice-poor')
    for n, fn in zip(names, (a, b, d)): cv2.imwrite(f'{o}/{n}.jpg', cv2.resize(np.ascontiguousarray(fn()), (1280, 720), interpolation=cv2.INTER_AREA)[..., ::-1], [1, 93])
    q = [cv2.imread(f'{o}/{n}.jpg') for n in names]; r1 = np.hstack([cv2.resize(i, (720, 405), interpolation=cv2.INTER_AREA) for i in q])
    r2 = np.hstack([cv2.copyMakeBorder(cv2.resize(i, (320, 180), interpolation=cv2.INTER_AREA), 0, 0, 0, 80, cv2.BORDER_CONSTANT, value=(30, 30, 30)) for i in q]); r2 = cv2.copyMakeBorder(r2, 0, 0, 0, r1.shape[1] - r2.shape[1], cv2.BORDER_CONSTANT, value=(30, 30, 30))
    cv2.imwrite(f'{o}/folha.jpg', np.vstack([r1, r2]))
