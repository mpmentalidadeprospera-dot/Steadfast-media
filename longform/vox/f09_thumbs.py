"""Three thumbnails for "How to Control Your Emotions Without Going Cold" (f09). python3 f09_thumbs.py outdir
A is also the first frame of the film (thumb_a in f09_father.py)."""
import sys, os
from f09_father import *
def word(c, s, size, x, y, rgb=INK): f = N(800, size); c.drawPath(text_path(s, f, x + f.measureText(s) / 2, y), P(rgb)); return f.measureText(s)


def a():
    """A · dark: the cold hand that holds nothing, a small gold hand coming, NOT COLD."""
    sf, c = dark_bg(CX, 600, .9); thumb_a(c); return out(sf)


def b():
    """B · paper: a door left open on gold light, black text, a gold marker under RAN."""
    sf, c = sheet_bg(1); light(c, 1480, 560, 760, .5, (255, 205, 100)); door(c, 1500, 1040, 520, 940, .5, False, glow=1.); figure_ = None
    word(c, 'HE', 250, 70, 400); f = N(800, 380); wd = f.measureText('RAN.'); marker(c, 60, 90 + wd + 30, 760 - 160, 250, 1, 5, (244, 186, 36), .95); word(c, 'RAN.', 380, 80, 760); return vign(np.ascontiguousarray(out(sf)), .7)


def d():
    """C · dark gold: the cold bust cracking open, FEEL IT. STAY."""
    sf, c = dark_bg(1420, 560, 1.15); bust(c, 1500, 560, 1000, 1., .9, 7, 1.); light(c, 1500, 540, 620, .45, (255, 190, 70))
    f = N(800, 190); neon(c, text_path('FEEL IT.', f, 60 + f.measureText('FEEL IT.') / 2, 470), 1, .3, .9); line(c, 'STAY.', f, 60 + f.measureText('STAY.') / 2, 720, WHITE, 1.); return out(sf)


if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); names = ('A_not-cold', 'B_he-ran', 'C_feel-it-stay')
    for n, fn in zip(names, (a, b, d)): cv2.imwrite(f'{o}/{n}.jpg', cv2.resize(np.ascontiguousarray(fn()), (1280, 720), interpolation=cv2.INTER_AREA)[..., ::-1], [1, 93])
    q = [cv2.imread(f'{o}/{n}.jpg') for n in names]; cv2.imwrite(f'{o}/folha.jpg', np.vstack([np.hstack([cv2.resize(i, (720, 405), interpolation=cv2.INTER_AREA) for i in q]), np.hstack([cv2.copyMakeBorder(cv2.resize(i, (320, 180), interpolation=cv2.INTER_AREA), 10, 10, 200, 200, cv2.BORDER_CONSTANT, value=(24, 24, 24)) for i in q])]))
