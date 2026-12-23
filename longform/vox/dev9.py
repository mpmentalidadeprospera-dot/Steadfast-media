"""Contact sheet for f09 while it is being built: python3 dev9.py out.png t1,t2,... [cols] [scale]"""
import sys, cv2, numpy as np
g = {'__name__': 'f09dev'}; exec(compile(open('f09_father.py').read(), 'f09_father.py', 'exec'), g)
X = g['X']; X.start(sorted(g['EDIT'], key=lambda r: r[0]), still=tuple(g['STILL'])); X.HITS = []
T = [float(x) for x in sys.argv[2].split(',')]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 3; s = float(sys.argv[4]) if len(sys.argv) > 4 else .33; R = []
for t in T:
    f = cv2.resize(X.frame(t), None, fx=s, fy=s, interpolation=cv2.INTER_AREA).copy(); cv2.putText(f, f'{t:.2f}', (8, 22), 0, .6, (200, 30, 30), 2); R.append(f)
while len(R) % n: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(R[i:i + n]) for i in range(0, len(R), n)])[..., ::-1])
