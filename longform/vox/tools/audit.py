"""Finds words shown in the wrong scene (wrong block or wrong occurrence) and scenes that crash. python3 tools/audit.py <film>"""
import importlib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); X = importlib.import_module(sys.argv[1]); rec = []; w0 = X.w; bad = 0
def w(k, s, n=1): t = w0(k, s, n); rec.append((k, s, n, t)); return t
X.w = w
for i, e in enumerate(X.ED):
    a, b = e[0], X.ED[i + 1][0] if i + 1 < len(X.ED) else X.DUR; seen = set()
    for u in (.02, .3, .6, .95):
        try: e[1](a + (b - a) * u)
        except Exception as ex: print('ERRO', e[1].__name__, f'{a + (b - a) * u:.1f} s', repr(ex)[:140]); bad += 1
    seen = {(k, s, n, round(t, 1)) for k, s, n, t in rec if not a - 1.2 <= t <= b + .9}; rec.clear()
    if seen: print('FORA DA CENA', e[1].__name__, f'{a:.1f}–{b:.1f} s', sorted(seen)); bad += len(seen)
    if b - a > 12.5: print('cena longa', e[1].__name__, f'{b - a:.1f} s: precisa de mais gestos dentro dela')
print(len(X.ED), 'cenas ·', bad, 'avisos para conferir')
