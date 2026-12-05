"""THE COUNTER · Rep 13 — "3 Saturdays left this year. This is one."  (Sat 12/12/2026)
World: a bare wall with the year drawn as 52 small squares, one per Saturday. The man stands in front of it; the pen strikes the
Saturdays out one by one, faster and faster, and the counter runs 1..49. Three squares are left, lit gold. SECOND TURN (~9.8 s): the
first of the three flares (today); he turns from the wall to the door, it opens on daylight and he steps toward it. Marcus Aurelius:
"...regulate every act and thought accordingly." (Meditations 2.11, tr. George Long). Loop: the door swings shut and he is back at
the wall as the hook returns (last frame == frame 0).
New vs reps 01-12: wall-calendar grid struck out by the pen at accelerating speed, door opening on daylight; hook exit 'fade (drop)',
quote 'breath_in'."""
import numpy as np, cv2, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tc_w2 import *

EP = 13
FIG_Z = 2.0; WALL_Z = FIG_Z + 0.75
X0 = -0.95
T_RESET = 0.25                               # 05/12: the count starts at once (was 3.0 s of still frame)
RUN = (0.7, 8.9)
N = 49
u_ = np.linspace(0, 1, N)
COUNT_T = RUN[0] + (RUN[1] - RUN[0]) * (1 - (1 - u_) ** 1.8)
TURN = 9.75
SCHED, DUR = schedule(8, 6, 4, RUN[1], TURN, lead=1.6)
NF = int(round(DUR * FPS))
CNT = Counter(N, COUNT_T, T_RESET)
T_FLARE = (TURN - 0.4, TURN + 0.2)
T_TURN = (TURN + 0.1, TURN + 0.8)
T_DOOR = (TURN + 0.5, TURN + 1.3)
T_WALK = (TURN + 0.9, TURN + 2.2)
T_BACK = (DUR - 1.5, DUR - 0.4)
GX0, GY0, CELL, GAP = 0.05, 1.02, 0.072, 0.018              # grid (figure coords): 13 columns x 4 rows
def cell_xy(i):
    r, c = divmod(i, 13); return np.array([GX0 + c * (CELL + GAP), GY0 + (3 - r) * (CELL + GAP)])
DOOR = (1.55, 2.25)                                           # door x range (figure coords)

FACE = F.pose(x=0.0, lean=2.0, chest=-1.0, neck=2.0, head=-8.0, n_sh=4, n_el=14, f_sh=-3, f_el=12, n_hip=5, n_kn=3, f_hip=-6, f_kn=2,
              brow=0.30, eyes=0.95)
LOOK = F.pose(x=0.0, lean=4.0, chest=-1.0, neck=4.0, head=0.0, n_sh=6, n_el=16, f_sh=-3, f_el=12, n_hip=5, n_kn=3, f_hip=-6, f_kn=2,
              brow=0.0, eyes=1.0)
STRIDE = F.pose(x=0.0, lean=8.0, chest=0.0, neck=4.0, head=0.0, n_sh=-18, n_el=14, f_sh=20, f_el=18, n_hip=24, n_kn=10, f_hip=-16, f_kn=12,
                brow=0.0, eyes=1.0)
def man_state(s):
    """-> (pose, x shift)"""
    if s < T_TURN[0]: return FACE, 0.0
    if s < T_WALK[0]: return F.blend(FACE, LOOK, ease(ramp(s, *T_TURN))), 0.0
    if s < T_WALK[1]:
        u = (s - T_WALK[0]) / (T_WALK[1] - T_WALK[0])
        return F.blend(LOOK, STRIDE, math.sin(math.pi * u)), 0.55 * ease(u)
    if s < T_BACK[0]: return LOOK, 0.55
    u = ease((s - T_BACK[0]) / (T_BACK[1] - T_BACK[0]))
    return F.blend(LOOK, FACE, u), 0.55 * (1 - u)
FIG = Fig(x0=X0, z=FIG_Z)
FIG.plan(FACE, (-2.0, -1.0))
def door_open(s):
    return ease(ramp(s, *T_DOOR)) * (1 - ease(ramp(s, T_BACK[0], T_BACK[1])))
def struck(i, s):
    if i >= N: return 0.0
    if s < T_RESET or s >= T_BACK[1] - 0.02: return 1.0
    if s < COUNT_T[0] - 0.01: return 1 - ramp(s, T_RESET, T_RESET + 0.12)
    return ramp(s, COUNT_T[i] - 0.06, COUNT_T[i])

ENV = []
def E(P, v, far=False): ENV.append((np.asarray(P, np.float32), v, far))
room(E, FIG_Z, WALL_Z)
WX = lambda x: X0 + x
CELLS = []
for i in range(52):
    c = cell_xy(i); CELLS.append(c)
    E(rect(WX(c[0]), WX(c[0] + CELL), c[1], c[1] + CELL, WALL_Z - 0.01), 0.16 if i < N else 0.0)
E(rect(WX(GX0 - 0.05), WX(GX0 + 13 * (CELL + GAP) + 0.03), GY0 - 0.06, GY0 + 4 * (CELL + GAP) + 0.10, WALL_Z - 0.005), 0.10)
E(line3((WX(GX0), GY0 + 4 * (CELL + GAP) + 0.05, WALL_Z - 0.01), (WX(GX0 + 0.45), GY0 + 4 * (CELL + GAP) + 0.05, WALL_Z - 0.01), 6), 0.22)  # a title rule
E(rect(WX(DOOR[0]), WX(DOOR[1]), 0.0, 2.05, WALL_Z - 0.01), 0.30)
_dr = np.random.default_rng(1313)
DUST = np.c_[_dr.uniform(-1.8, 1.8, 60), _dr.uniform(0.0, 2.6, 60), _dr.uniform(1.4, 2.8, 60), _dr.uniform(0, 6.28, 60)].astype(np.float32)
CAM = Cam([(0.0, 0.05, 1.66, 4.30, -0.05, 0.03), (3.0, 0.05, 1.66, 4.20, -0.05, 0.03), (8.9, 0.10, 1.64, 3.95, -0.05, 0.03),
           (TURN + 2.0, 0.40, 1.60, 4.00, -0.02, 0.03), (DUR - 1.5, 0.25, 1.64, 4.15, -0.04, 0.03), (DUR, 0.05, 1.66, 4.30, -0.05, 0.03),
           (DUR + 10, 0.05, 1.66, 4.30, -0.05, 0.03)], DUR, sway=(0.006, 0.003), yaw_sway=0.003, Tz=FIG_Z)

def init_text():
    LIGHT, GOLD = B.LIGHT, B.GOLD
    init_shell2(EP, 'SATURDAYS GONE')
    TX['hook'] = word_block([[('3 Saturdays left this year.', 'News-D450', 100, LIGHT, False)],
                             [('This is ', 'News-D450', 100, LIGHT, False), ('one.', 'News-D500i', 112, GOLD, True)]], line_gap=1.10)
    TX['quote'] = word_block([[('“…regulate every act', 'Fell-R', 92, LIGHT, False)],
                              [('and thought ', 'Fell-R', 92, LIGHT, False), ('accordingly.”', 'Fell-I', 100, GOLD, True)]], line_gap=1.12)
    TX['cite'] = B.label_block('MARCUS AURELIUS  ·  MEDITATIONS 2.11', 26, 6, B.GOLD_DIM)
def draw_text(img, t):
    shell_text2(img, t, DUR, SCHED, lambda im, tt, b: fade_block(im, 'hook', HOOK_Y + 20, tt, -9.0, b, tin=0.1, tout=0.5),
                lambda im, tt, a, b: breath_in(im, 'quote', HOOK_Y, tt, a, b, per=0.45, tin=0.75, tout=0.45), CNT)

def render_layers(s, fi):
    cam = CAM(s); L = new_layers2(); emit = np.zeros((H, W, 3), np.float32)
    p, dx = man_state(s); FIG.x0 = X0 + dx
    strokes, meta = FIG.strokes(p)
    for P, v, far in ENV: put2(L, cam, P, v, 'sf' if far else 's', 1)
    z = WALL_Z - 0.015
    for i in range(N):
        k = struck(i, s)
        if k <= 0.01: continue
        c = CELLS[i]; a = np.array([WX(c[0]) + 0.012, c[1] + 0.012, z]); b = np.array([WX(c[0] + CELL) - 0.012, c[1] + CELL - 0.012, z])
        put2(L, cam, np.array([a, a + (b - a) * k], np.float32), 0.75, 's', 1)
        if k > 0.5:
            a2 = np.array([WX(c[0] + CELL) - 0.012, c[1] + 0.012, z]); b2 = np.array([WX(c[0]) + 0.012, c[1] + CELL - 0.012, z])
            put2(L, cam, np.array([a2, a2 + (b2 - a2) * (k - 0.5) * 2], np.float32), 0.75, 's', 1)
    if RUN[0] <= s < RUN[1] + 0.05:
        n, last = CNT.value(s); i = min(N - 1, max(0, n - 1)); c = CELLS[i]
        pen_glow(emit, cam, np.array([WX(c[0] + CELL / 2), c[1] + CELL / 2, z], np.float32), 1.0, w_steel=0.5)
    flare = math.exp(-max(0.0, s - T_FLARE[1]) / 1.2) * ramp(s, *T_FLARE) if s < T_BACK[0] else 0.0
    for j, i in enumerate((49, 50, 51)):
        c = CELLS[i]; boost = (1.0 + 2.0 * flare) if j == 0 else 1.0
        put2(L, cam, rect(WX(c[0]), WX(c[0] + CELL), c[1], c[1] + CELL, z), 1.0 * boost, 'g', 2)
    op = door_open(s)
    wdoor = DOOR[1] - DOOR[0]
    put2(L, cam, rect(WX(DOOR[0]), WX(DOOR[0] + wdoor * (1 - 0.85 * op)), 0.02, 2.02, z - 0.01), 0.35, 's', 1)
    if op > 0.01:
        gap = rect(WX(DOOR[0] + wdoor * (1 - 0.85 * op)), WX(DOOR[1]) - 0.02, 0.02, 2.02, z - 0.02)
        put2(L, cam, gap, 1.4 * op, 'g', 2)
        for k in range(9):
            xx = WX(DOOR[0] + wdoor * (1 - 0.85 * op) + (0.85 * op * wdoor) * (k + 0.5) / 9)
            put2(L, cam, line3((xx, 0.01, z - 0.02), (xx - 0.3 - 0.06 * k, 0.005, FIG_Z - 0.6), 10), np.linspace(0.5, 0.0, 10) * op, 'g', 1)
    FIG.hide(L, cam, strokes)
    FIG.draw(L, cam, s, strokes, 1.0, ember=0.0, ref=0.12)
    glows = [((WX((DOOR[0] + DOOR[1]) / 2), 1.0, WALL_Z), 900, 0.7, (1.0, 0.86, 0.60), 0.20 * op),
             ((WX(0.6), 1.2, WALL_Z), 700, 1.0, (1.0, 0.82, 0.5), 0.04 + 0.06 * flare)]
    bg = background(s, cam, DUR, glows, DUST, np.array([0.0, 1.3, FIG_Z]), 2.6, 1.8)
    return optics2(L, emit, bg)

def setup(): setup_common(); init_text()
import sys as _s; render = make_render(_s.modules[__name__])
if __name__ == '__main__': preview(_s.modules[__name__], sys.argv)
