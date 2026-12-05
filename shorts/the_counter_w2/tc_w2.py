"""Shared bits for THE COUNTER week 2 (Reps 08-13): room geometry, IK helper, a figure placed at a height, render boilerplate."""
import numpy as np, math
from tc_shell2 import *

def rect(x0, x1, y0, y1, z): return np.array([[x0, y0, z], [x1, y0, z], [x1, y1, z], [x0, y1, z], [x0, y0, z]], np.float32)
def with_tip(p, target, bend=1.0, side='n'):
    q = F.ik_arm(p, side, target, bend); tgt = np.asarray(target, float); w = tgt.copy()
    for _ in range(5):
        err = tgt - F.tip(q, side); w = w + err; q = F.ik_arm(p, side, w, bend)
    return q
def room(E, fig_z, wall_z, floor_v=0.05, wall_v=0.04):
    for z in (1.3, 1.65, 2.0, 2.35, 2.7): E(line3((-2.8, 0, z), (2.8, 0, z), 40), floor_v)
    for x in np.arange(-2.6, 2.8, 0.45): E(line3((x, 0, 1.2), (x, 0, wall_z), 14), wall_v)
    E(line3((-2.8, 0.0, wall_z), (2.8, 0.0, wall_z), 40), 0.14)
class FigY(Fig):
    """a Fig that can stand at a height (a plinth) and slide along x"""
    def __init__(self, x0=0.0, z=2.0, y0=0.0):
        super().__init__(x0=x0, z=z); self.y0 = y0
    def world(self, P2):
        P2 = np.asarray(P2, float)
        return np.c_[self.x0 + self.sgn * P2[:, 0], P2[:, 1] + self.y0, np.full(len(P2), self.z)].astype(np.float32)
def make_render(mod):
    def render(fi, t=None):
        mod.setup()
        if fi is not None and fi >= mod.NF - 1 and t is None: return render(0)
        if t is None: t = fi / FPS
        fi = 0 if fi is None else min(fi, mod.NF - 1)
        return finish(mod.render_layers(t, fi), fi, t, mod.draw_text)
    return render
def preview(mod, argv):
    mod.setup(); outs = []
    for tt in [float(x) for x in argv[2:]] or [0.0]:
        outs.append(cv2.resize(mod.render(None, tt)[..., ::-1], (432, 768)))
    cv2.imwrite(argv[1], np.hstack(outs) if len(outs) > 1 else outs[0])
