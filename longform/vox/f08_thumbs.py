"""Three thumbnails for "Seneca's Warning to Every Man Who Likes Being Alone" (f08). python3 f08_thumbs.py outdir
A is also the first frame of the film (thumb_a in f08_alone.py)."""
import sys
from kit import *
N = lambda q, s: F(nr(q), s)
def word(c, s, size, x, y, rgb=INK): f = N(800, size); c.drawPath(text_path(s, f, x + f.measureText(s) / 2, y), P(rgb)); return f.measureText(s)


def a():
    """A · paper: the dull bronze mirror that shows nothing, and BAD COMPANY."""
    sf, c = sheet_bg(1); mirror(c, 1530, 540, 400, 0., ring=GOLD2); f = N(800, 330); wd = f.measureText('BAD'); marker(c, 40, 70 + wd + 30, 470 - 105, 250, 1, 4, (244, 186, 36), .95); word(c, 'BAD', 330, 60, 470); word(c, 'COMPANY.', 138, 66, 700); return vign(np.ascontiguousarray(out(sf)), .7)


def b():
    """B · dark: a door left ajar, a blade of gold light, and the question."""
    sf, c = dark_bg(1300, 560, 1.1); door(c, 1480, 1040, 500, 940, .2, True, glow=1.); light(c, 1200, 600, 700, .35); floor = None
    word(c, 'WHO’S', 196, 60, 440, (250, 244, 228)); f = N(800, 190); neon(c, text_path('IN HERE?', f, 60 + f.measureText('IN HERE?') / 2, 690), 1, .3, .9); return out(sf)


def d():
    """C · the Pseudo-Seneca head as an engraving, half of it in shadow."""
    sf, c = sheet_bg(3); put_cut(c, sticker('head', hatch=.3), 1500, 560, 1060, -1); g = skia.GradientShader.MakeLinear([skia.Point(1300, 0), skia.Point(1720, 0)], [C((8, 5, 2), 0).toColor(), C((8, 5, 2), .86).toColor()]); c.drawRect(skia.Rect(1300, 0, W, H), skia.Paint(Shader=g))
    f = N(800, 236); wd = f.measureText('ALONE?'); marker(c, 40, 70 + wd + 20, 620 - 80, 200, 1, 6, (244, 186, 36), .95); word(c, 'ALONE?', 236, 60, 620); return vign(np.ascontiguousarray(out(sf)), .7)


if __name__ == '__main__':
    import os; o = sys.argv[1]; os.makedirs(o, exist_ok=True); names = ('A_bad-company', 'B_whos-in-here', 'C_alone')
    for n, fn in zip(names, (a, b, d)): cv2.imwrite(f'{o}/{n}.jpg', cv2.resize(np.ascontiguousarray(fn()), (1280, 720), interpolation=cv2.INTER_AREA)[..., ::-1], [1, 93])
    q = [cv2.imread(f'{o}/{n}.jpg') for n in names]; cv2.imwrite(f'{o}/folha.jpg', np.vstack([np.hstack([cv2.resize(i, (720, 405), interpolation=cv2.INTER_AREA) for i in q]), np.hstack([cv2.copyMakeBorder(cv2.resize(i, (320, 180), interpolation=cv2.INTER_AREA), 10, 10, 200, 200, cv2.BORDER_CONSTANT, value=(24, 24, 24)) for i in q])]))
