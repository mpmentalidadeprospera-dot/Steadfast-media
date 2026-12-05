"""THE COUNTER · Rep 12 — "14 men ahead of you before breakfast."  (Fri 11/12/2026)
World: a long banquet table at dawn. Gold platters glide down the table toward the man, past his empty plate, and line up at the far
left end; he leans and half-reaches for each one, and the counter flips 1..14. SECOND TURN (~9.8 s): one platter stops right in front
of him. He takes a portion with a measured hand, puts it on his own plate and sits back into himself. Epictetus: "Suppose that it
passes by you. Do not detain it." (Encheiridion 15, tr. George Long). Loop: the fifteenth platter slides on, the hook returns.
New vs reps 01-11: banquet table in perspective with gliding platters, the man reaching and then not reaching; hook exit 'condense'
(exit), quote 'echo'."""
import numpy as np, cv2, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tc_w2 import *

EP = 12
FIG_Z = 2.0; WALL_Z = FIG_Z + 1.2
TZ = FIG_Z + 0.32                               # the table's centre line (just behind him)
TY = 0.80
X0 = -0.30
T_RESET = 0.25                               # 05/12: the count starts at once (was 3.0 s of still frame)
RUN = (0.7, 9.0)
N = 14
PASS = 0.85                                     # seconds a platter takes from entry to its parking place
ENTER_T = np.linspace(RUN[0] - 0.3, RUN[1] - PASS + 0.1, N)
COUNT_T = ENTER_T + PASS * 0.55                 # counted as it passes his plate
TURN = 9.75
SCHED, DUR = schedule(7, 10, 3, RUN[1], TURN, lead=1.3)
NF = int(round(DUR * FPS))
CNT = Counter(N, COUNT_T, T_RESET)
PLATE_X = 0.42                                  # his plate (figure coords)
X_IN, X_PARK0 = 2.4, -1.50
T_STOP = (TURN - 0.75, TURN - 0.05)             # the fifteenth glides in and stops
T_TAKE = (TURN + 0.10, TURN + 0.85)
T_BACK = (DUR - 1.5, DUR - 0.4)
def park_x(k): return X_PARK0 + 0.075 * k

def platter_x(k, s):
    t0 = ENTER_T[k]
    if s < T_RESET or s >= T_BACK[1] - 0.05: return park_x(k), 1.0
    if s < t0:
        a = 1 - ramp(s, T_RESET, T_RESET + 0.15)
        if s >= T_BACK[0]: a = ramp(s, T_BACK[0], T_BACK[0] + 0.6)
        return park_x(k), a
    u = min(1.0, (s - t0) / PASS)
    return X_IN + (park_x(k) - X_IN) * (1 - (1 - u) ** 1.6), 1.0
def fifteenth(s):
    if s < T_STOP[0] or s >= T_BACK[1]: return None
    if s < T_STOP[1]:
        u = ease((s - T_STOP[0]) / (T_STOP[1] - T_STOP[0])); return X_IN + (PLATE_X + 0.30 - X_IN) * u, 1.0
    if s < T_BACK[0]: return PLATE_X + 0.30, 1.0
    u = ease((s - T_BACK[0]) / (T_BACK[1] - T_BACK[0])); return PLATE_X + 0.30 + (-2.6 - PLATE_X - 0.30) * u, 1 - u

STAND = F.pose(x=0.0, lean=4.0, chest=-2.0, neck=6.0, head=8.0, n_sh=4, n_el=14, f_sh=-3, f_el=12, n_hip=5, n_kn=3, f_hip=-6, f_kn=2,
               brow=0.40, eyes=0.85)
def reach(x, k=1.0, hand='open'):
    p = F.pose(x=0.0, lean=4 + 14 * k, chest=-1.0, neck=8.0, head=10.0, f_sh=-3, f_el=12, n_hip=6, n_kn=3, f_hip=-6, f_kn=2,
               brow=0.45, eyes=0.9, n_hand=hand)
    return with_tip(p, np.array([0.25 + (x - 0.25) * k, TY + 0.22 - 0.05 * k]))
CALM = F.pose(x=0.0, lean=3.0, chest=-1.0, neck=6.0, head=12.0, n_sh=6, n_el=16, f_sh=-3, f_el=12, n_hip=5, n_kn=3, f_hip=-6, f_kn=2,
              brow=0.0, eyes=0.7)
def pose_at(s):
    if RUN[0] - 0.3 <= s < T_STOP[0]:
        best = 0.0; bx = 0.6
        for k in range(N):
            x, a = platter_x(k, s)
            d = x - (PLATE_X + 0.25)
            if -0.25 < d < 0.55: w = math.exp(-((d - 0.1) / 0.22) ** 2); best, bx = (w, x) if w > best else (best, bx)
        return F.blend(STAND, reach(min(bx, 0.95), 0.85), best * 0.85)
    if s < T_RESET or s >= T_BACK[1]: return STAND
    if T_TAKE[0] <= s < T_TAKE[1]:
        u = (s - T_TAKE[0]) / (T_TAKE[1] - T_TAKE[0])
        x = PLATE_X + 0.30 * (1 - math.sin(math.pi * u) * 0.0) if u < 0.5 else PLATE_X + 0.30 - 0.30 * ease((u - 0.5) * 2)
        return reach(x, 0.75, 'pinch')
    if T_TAKE[1] <= s < T_BACK[0]: return F.blend(reach(PLATE_X, 0.75, 'pinch'), CALM, ease(ramp(s, T_TAKE[1], T_TAKE[1] + 0.6)))
    if s >= T_BACK[0]: return F.blend(CALM, STAND, ease(ramp(s, *T_BACK)))
    return STAND
FIG = Fig(x0=X0, z=FIG_Z)
FIG.plan(STAND, (-2.0, -1.0))

def platter_pts(xw, z, dome=True, r=0.13):
    out = [(ring(xw, TY + 0.005, z, r, 32, r * 0.35), 1.0)]
    if dome:
        a = np.linspace(0, math.pi, 22)
        out.append((np.stack([xw + 0.9 * r * np.cos(a), TY + 0.01 + 0.85 * r * np.sin(a), np.full(22, z)], 1).astype(np.float32), 0.85))
        out.append((ringz(xw, TY + 0.01 + 0.85 * r + 0.018, z, 0.016, 10), 0.8))
    return out

ENV = []
def E(P, v, far=False): ENV.append((np.asarray(P, np.float32), v, far))
room(E, FIG_Z, WALL_Z, 0.04, 0.03)
for e in box_edges(-2.4, 2.9, TY - 0.04, TY, TZ - 0.22, TZ + 0.22): E(e, 0.26)
for xx in (-2.3, -0.8, 0.8, 2.8):
    E(line3((xx, 0.0, TZ - 0.18), (xx, TY - 0.04, TZ - 0.18), 8), 0.18); E(line3((xx, 0.0, TZ + 0.18), (xx, TY - 0.04, TZ + 0.18), 8), 0.14)
for x in np.arange(-2.2, 2.8, 0.45): E(ring(x, TY + 0.002, TZ + 0.16, 0.035, 14, 0.012), 0.10)            # far place settings
for k in range(5):                                                                                       # candles down the table
    x = -2.0 + 1.1 * k; E(line3((x, TY, TZ + 0.05), (x, TY + 0.26, TZ + 0.05), 6), 0.22)
PLATE = ring(X0 + PLATE_X, TY + 0.004, TZ - 0.12, 0.12, 30, 0.045)
E(line3((-2.8, 2.3, WALL_Z), (2.8, 2.3, WALL_Z), 30), 0.06)
_dr = np.random.default_rng(1212)
DUST = np.c_[_dr.uniform(-1.8, 1.8, 60), _dr.uniform(0.0, 2.6, 60), _dr.uniform(1.4, 3.0, 60), _dr.uniform(0, 6.28, 60)].astype(np.float32)
CAM = Cam([(0.0, 0.0, 1.62, 4.20, -0.05, 0.07), (3.0, 0.0, 1.62, 4.10, -0.05, 0.07), (9.0, 0.08, 1.58, 3.85, -0.04, 0.08),
           (TURN + 1.6, 0.12, 1.52, 3.60, -0.03, 0.08), (DUR - 1.5, 0.05, 1.58, 3.95, -0.04, 0.07), (DUR, 0.0, 1.62, 4.20, -0.05, 0.07),
           (DUR + 10, 0.0, 1.62, 4.20, -0.05, 0.07)], DUR, sway=(0.006, 0.003), yaw_sway=0.003, Tz=FIG_Z)

def init_text():
    LIGHT, GOLD = B.LIGHT, B.GOLD
    init_shell2(EP, 'MEN AHEAD OF YOU')
    TX['hook'] = word_block([[('14 men ahead of you', 'News-D450', 100, LIGHT, False)],
                             [('before ', 'News-D450', 100, LIGHT, False), ('breakfast.', 'News-D500i', 112, GOLD, True)]], line_gap=1.10)
    TX['quote'] = word_block([[('“Suppose that it passes by you.', 'Fell-R', 84, LIGHT, False)],
                              [('Do not ', 'Fell-R', 84, LIGHT, False), ('detain it.”', 'Fell-I', 92, GOLD, True)]], line_gap=1.12)
    TX['cite'] = B.label_block('EPICTETUS  ·  ENCHIRIDION 15', 28, 6, B.GOLD_DIM)
def draw_text(img, t):
    shell_text2(img, t, DUR, SCHED, lambda im, tt, b: fade_block(im, 'hook', HOOK_Y, tt, -9.0, b, tin=0.1, tout=0.6),
                lambda im, tt, a, b: echo(im, 'quote', HOOK_Y, tt, a, b), CNT)

def render_layers(s, fi):
    cam = CAM(s); L = new_layers2(); emit = np.zeros((H, W, 3), np.float32)
    p = pose_at(s); strokes, meta = FIG.strokes(p)
    for P, v, far in ENV: put2(L, cam, P, v, 'sf' if far else 's', 1)
    put2(L, cam, PLATE, 0.6, 's', 2)
    if s >= T_TAKE[1] - 0.2 and s < T_BACK[1]:
        k = ramp(s, T_TAKE[1] - 0.2, T_TAKE[1]) * (1 - ramp(s, T_BACK[0], T_BACK[1]))
        put2(L, cam, ring(X0 + PLATE_X, TY + 0.02, TZ - 0.12, 0.04, 16, 0.016), 1.0 * k, 'g', 2)
    for k in range(N):
        x, a = platter_x(k, s)
        if a > 0.01:
            for P3, v in platter_pts(X0 + x, TZ - 0.12 if x > -0.9 else TZ + 0.02, True, 0.16 if x > -0.9 else 0.075): put2(L, cam, P3, v * a * 1.3, 'g', 2)
    f15 = fifteenth(s)
    if f15 is not None:
        x, a = f15
        opened = ramp(s, T_TAKE[0] - 0.3, T_TAKE[0]) * (1 - ramp(s, T_BACK[0] - 0.2, T_BACK[0]))
        for j, (P3, v) in enumerate(platter_pts(X0 + x, TZ - 0.12, opened < 0.5, 0.17)): put2(L, cam, P3, v * a * 1.1, 'g', 2)
    for k in range(5):
        x = -2.0 + 1.1 * k; pen_glow(emit, cam, np.array([x, TY + 0.30, TZ + 0.05], np.float32), 0.6 + 0.1 * math.sin(s * 9 + k), r=2)
    FIG.hide(L, cam, strokes)
    FIG.draw(L, cam, s, strokes, 1.0, ember=0.0, ref=0.12)
    glows = [((0.2, 1.4, TZ + 0.2), 1100, 0.6, (1.0, 0.80, 0.48), 0.07), ((X0 + PLATE_X, TY + 0.2, TZ), 360, 1.0, (1.0, 0.82, 0.5), 0.07 * ramp(s, T_TAKE[1], T_TAKE[1] + 0.5))]
    bg = background(s, cam, DUR, glows, DUST, np.array([0.0, 1.3, FIG_Z]), 2.6, 1.8)
    return optics2(L, emit, bg)

def setup(): setup_common(); init_text()
import sys as _s; render = make_render(_s.modules[__name__])
if __name__ == '__main__': preview(_s.modules[__name__], sys.argv)
