import sys,importlib,cv2,numpy as np
m=importlib.import_module(sys.argv[1]); T=[float(x) for x in sys.argv[3].split(',')]; n=int(sys.argv[4]) if len(sys.argv)>4 else 8
L=[cv2.resize(m.frame(t),(300,533),interpolation=cv2.INTER_AREA) for t in T]
for im,t in zip(L,T): cv2.putText(im,f'{t:.2f}',(6,526),0,.6,(255,60,60),2)
while len(L)%n: L.append(np.zeros_like(L[0]))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)])[...,::-1])
