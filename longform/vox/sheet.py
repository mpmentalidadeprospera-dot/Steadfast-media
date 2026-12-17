"""python3 sheet.py module out.png 0,1.2,3 [cols] [scale]"""
import importlib, sys, cv2, numpy as np
m = importlib.import_module(sys.argv[1]); T = [float(x) for x in sys.argv[3].split(',')]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 3; s = float(sys.argv[5]) if len(sys.argv) > 5 else .33; R = []
for t in T: f = cv2.resize(m.frame(t), None, fx=s, fy=s, interpolation=cv2.INTER_AREA); f = f.copy(); cv2.putText(f, f'{t:.2f}', (8, 22), 0, .6, (200, 30, 30), 2); R.append(f)
while len(R) % n: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[2], np.vstack([np.hstack(R[i:i + n]) for i in range(0, len(R), n)])[..., ::-1])
