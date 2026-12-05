"""THE COUNTER · Rep 09 — "9 years without crying. He calls it strength."  (Tue 08/12/2026)
World: a gallery at dusk with a far colonnade. The man stands on a plinth as a statue drawn in cold steel; every year a hairline
crack runs through the stone and the counter flips 1..9. SECOND TURN (~9.8 s): the cracks glow gold, the shell splits and the man
steps down off the plinth in warm gold, leaving the empty statue behind; one gold tear falls. Seneca: "We may weep, but we must not
wail." (Letter 63, tr. Gummere). Loop: he fades back into the stone and the hook returns (last frame == frame 0).
New vs reps 01-08: statue/plinth world, cracks through the figure, the man stepping out of his own statue; hook exit 'stutter',
quote 'condense'."""
import numpy as np, cv2, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tc_w2 import *

EP = 9
FIG_Z = 2.0; WALL_Z = FIG_Z + 1.6
PH = 0.42                                    # plinth height
T_RESET = 0.25                               # 05/12: the count starts at once (was 3.0 s of still frame)
RUN = (0.7, 9.0)
N = 9
COUNT_T = np.linspace(RUN[0] + 0.3, RUN[1], N)
TURN = 9.7
SCHED, DUR = schedule(8, 8, 3, RUN[1], TURN, lead=1.4)
NF = int(round(DUR * FPS))
CNT = Counter(N, COUNT_T, T_RESET)
T_SPLIT = (TURN - 0.1, TURN + 0.5)
T_STEP = (TURN + 0.45, TURN + 1.65)
T_TEAR = TURN + 2.1
T_BACK = (DUR - 1.5, DUR - 0.4)

STATUE = F.pose(x=0.0, lean=0.0, chest=-1.0, neck=2.0, head=-1.0, n_sh=3, n_el=6, f_sh=-3, f_el=6, n_hip=3, n_kn=0, f_hip=-3, f_kn=0,
                brow=0.35, eyes=0.85, jaw=0.0)
STEP = F.pose(x=0.0, lean=10.0, chest=1.0, neck=10.0, head=14.0, n_sh=10, n_el=14, f_sh=-12, f_el=12, n_hip=26, n_kn=22, f_hip=-10, f_kn=6,
              brow=0.1, eyes=0.6)
DOWN = F.pose(x=0.0, lean=5.0, chest=-1.0, neck=10.0, head=16.0, n_sh=6, n_el=18, f_sh=-3, f_el=16, n_hip=6, n_kn=4, f_hip=-6, f_kn=3,
              brow=0.0, eyes=0.45)
UP = F.pose(x=0.0, lean=3.0, chest=-1.0, neck=4.0, head=-2.0, n_sh=6, n_el=16, f_sh=-3, f_el=12, n_hip=5, n_kn=3, f_hip=-6, f_kn=2,
            brow=0.0, eyes=1.0)
X0 = -0.30
STAT = FigY(x0=X0, z=FIG_Z, y0=PH)
STAT.plan(STATUE, (-2.0, -1.0))
MAN = FigY(x0=X0, z=FIG_Z - 0.02, y0=PH)
MAN.plan(STATUE, (-2.0, -1.0))
def man_state(s):
    """-> (pose, x offset, y0, alpha)"""
    if s < T_SPLIT[0] or s >= T_BACK[1]: return STATUE, 0.0, PH, 0.0
    if s < T_STEP[0]: return STATUE, 0.0, PH, ramp(s, *T_SPLIT)
    if s < T_STEP[1]:
        u = ease((s - T_STEP[0]) / (T_STEP[1] - T_STEP[0]))
        hop = math.sin(math.pi * u) * 0.06
        p = F.blend(STEP, DOWN, u) if u > 0.5 else F.blend(STATUE, STEP, u * 2)
        return p, 0.62 * u, PH * (1 - u) + hop, 1.0
    if s < T_BACK[0]:
        k = ease(ramp(s, T_STEP[1] + 0.3, T_STEP[1] + 1.6))
        return F.blend(DOWN, UP, k), 0.62, 0.0, 1.0
    u = ease((s - T_BACK[0]) / (T_BACK[1] - T_BACK[0]))
    return UP, 0.62 * (1 - u), PH * u, 1 - u

# cracks: random walks through the torso and head, in figure coords
_cr = np.random.default_rng(909)
def _crack(x, y, n, step, drift):
    pts = [(x, y)]
    for _ in range(n):
        x += step * (0.35 * _cr.standard_normal() + drift[0]); y += step * (0.8 * _cr.standard_normal() * 0.2 + drift[1]); pts.append((x, y))
    return np.array(pts)
CRACKS = [_crack(0.02 + 0.05 * _cr.standard_normal(), 1.55 - 0.13 * k, 7, 0.045, (0.1 * (-1) ** k, -0.9)) for k in range(N)]
def crack_alpha(k, s):
    if s < T_RESET: return 1.0
    if s < COUNT_T[0] - 0.01: return 1.0 - ramp(s, T_RESET, T_RESET + 0.12)
    if s >= T_BACK[0]: return 1.0
    return ramp(s, COUNT_T[k] - 0.05, COUNT_T[k] + 0.15)

ENV = []
def E(P, v, far=False): ENV.append((np.asarray(P, np.float32), v, far))
room(E, FIG_Z, WALL_Z, 0.045, 0.035)
for e in box_edges(X0 - 0.38, X0 + 0.38, 0.0, PH, FIG_Z - 0.25, FIG_Z + 0.25): E(e, 0.30)
E(line3((X0 - 0.42, PH + 0.02, FIG_Z - 0.29), (X0 + 0.42, PH + 0.02, FIG_Z - 0.29), 10), 0.22)
E(line3((X0 - 0.30, 0.18, FIG_Z - 0.26), (X0 + 0.30, 0.18, FIG_Z - 0.26), 10), 0.10)
for x in np.arange(-2.4, 2.6, 0.8):                                   # far colonnade
    E(line3((x, 0.0, WALL_Z + 1.2), (x, 3.2, WALL_Z + 1.2), 16), 0.10, True); E(line3((x + 0.18, 0.0, WALL_Z + 1.2), (x + 0.18, 3.2, WALL_Z + 1.2), 16), 0.10, True)
E(line3((-2.6, 3.3, WALL_Z + 1.2), (2.8, 3.3, WALL_Z + 1.2), 30), 0.12, True)
_dr = np.random.default_rng(919)
DUST = np.c_[_dr.uniform(-1.8, 1.8, 70), _dr.uniform(0.0, 2.8, 70), _dr.uniform(1.4, 3.2, 70), _dr.uniform(0, 6.28, 70)].astype(np.float32)
CAM = Cam([(0.0, 0.05, 1.82, 4.75, -0.04, 0.03), (3.0, 0.05, 1.82, 4.60, -0.04, 0.03), (9.0, 0.10, 1.78, 4.20, -0.05, 0.03),
           (TURN + 2.0, 0.22, 1.70, 4.05, -0.03, 0.02), (DUR - 1.5, 0.15, 1.76, 4.35, -0.04, 0.03), (DUR, 0.05, 1.82, 4.75, -0.04, 0.03),
           (DUR + 10, 0.05, 1.82, 4.75, -0.04, 0.03)], DUR, sway=(0.006, 0.003), yaw_sway=0.003, Tz=FIG_Z)

def init_text():
    LIGHT, GOLD = B.LIGHT, B.GOLD
    init_shell2(EP, 'YEARS')
    TX['hook'] = word_block([[('9 years without crying.', 'News-D450', 100, LIGHT, False)],
                             [('He calls it ', 'News-D450', 100, LIGHT, False), ('strength.', 'News-D500i', 112, GOLD, True)]], line_gap=1.10)
    TX['quote'] = word_block([[('“We may ', 'Fell-R', 92, LIGHT, False), ('weep', 'Fell-I', 100, GOLD, True), (',', 'Fell-R', 92, LIGHT, False)],
                              [('but we must not wail.”', 'Fell-R', 92, LIGHT, False)]], line_gap=1.12)
    TX['cite'] = B.label_block('SENECA  ·  LETTER 63', 28, 7, B.GOLD_DIM)
def draw_text(img, t):
    shell_text2(img, t, DUR, SCHED, lambda im, tt, b: stutter(im, 'hook', HOOK_Y, tt, -9.0, b),
                lambda im, tt, a, b: condense(im, 'quote', HOOK_Y, tt, a, b), CNT)

def render_layers(s, fi):
    cam = CAM(s); L = new_layers2(); emit = np.zeros((H, W, 3), np.float32)
    for P, v, far in ENV: put2(L, cam, P, v, 'sf' if far else 's', 1)
    st_strokes, _ = STAT.strokes(STATUE)
    split = ramp(s, *T_SPLIT) * (1 - ramp(s, T_BACK[0], T_BACK[1])) if s < T_BACK[1] else 0.0
    p, dx, y0, ma = man_state(s)
    MAN.x0, MAN.y0 = X0 + dx, y0
    STAT.hide(L, cam, st_strokes)
    STAT.draw(L, cam, s, st_strokes, 0.75 - 0.25 * split, ember=0.0, ref=0.10, tint='s')
    for k, Cp in enumerate(CRACKS):
        a = crack_alpha(k, s)
        if a > 0.01:
            P3 = STAT.world(Cp); P3[:, 2] -= 0.01
            put2(L, cam, P3, a * (0.9 - 0.3 * split), 's', 1)
            if split > 0.01: put2(L, cam, P3, a * 1.4 * split, 'g', 2)
    if ma > 0.01:
        m_strokes, _ = MAN.strokes(p)
        MAN.hide(L, cam, m_strokes, keys=('s_near', 's_far'), k=0.7 * ma)
        MAN.draw(L, cam, s, m_strokes, ma, ember=0.0, ref=0.16)
        if s >= T_TEAR and s < T_TEAR + 1.2:
            eye = MAN.world(np.array([[0.11, 1.635]]))[0]
            v = s - T_TEAR; drop = eye + np.array([0.004, -0.06 * v - 0.25 * v * v, 0.0], np.float32)
            pen_glow(emit, cam, drop, 0.9 * (1 - v / 1.2), r=2)
    sky = 0.04 + 0.05 * split
    glows = [((0.0, 2.2, WALL_Z + 1.6), 1400, 0.6, (0.55, 0.62, 0.85), 0.06), ((X0 + 0.6, 1.3, FIG_Z), 520, 1.0, (1.0, 0.80, 0.45), 0.10 * ma),
             ((X0, PH + 1.0, FIG_Z), 400, 1.2, (0.6, 0.7, 0.9), sky)]
    bg = background(s, cam, DUR, glows, DUST, np.array([0.0, 1.4, FIG_Z]), 2.8, 2.0)
    return optics2(L, emit, bg)

def setup(): setup_common(); init_text()
render = None
import sys as _s; render = make_render(_s.modules[__name__])
if __name__ == '__main__': preview(_s.modules[__name__], sys.argv)
