"""THE COUNTER · Rep 08 — "Alone for 4 hours. 41 phone checks."  (Mon 07/12/2026)
World: a room at night. A wall clock sweeps from 9 to 1 while the man stands with his head bowed into his phone; the screen lights
his face 41 times and the counter flips with it. SECOND TURN (~9.5 s): he lays the phone face down on the side table, the light
dies, he lights the oil lamp beside it and lifts his head. Seneca: "...you are communing with a bad man!" (Letter 10, tr. Gummere),
laid over the lamplight. Loop: the lamp fades, the phone comes back up and the hook returns (last frame == frame 0).
New vs reps 01-07: night room with a sweeping wall clock, phone-light on the face, oil lamp ignition; hook exit 'scan-out',
quote 'scan'."""
import numpy as np, cv2, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tc_shell2 import *

EP = 8
FIG_Z = 2.0; WALL_Z = FIG_Z + 0.95
X0 = -0.45
T_RESET = 0.25                               # 05/12: the count starts at once (was 3.0 s of still frame)
RUN = (0.7, 9.0)
N = 41
u_ = np.linspace(0, 1, N)
COUNT_T = RUN[0] + (RUN[1] - RUN[0]) * u_ ** 1.15
TURN = 9.8
SCHED, DUR = schedule(7, 7, 3, RUN[1], TURN, lead=1.15)
NF = int(round(DUR * FPS))
CNT = Counter(N, COUNT_T, T_RESET)
TABLE = (0.42, 0.92, 0.74)                  # figure x0, x1, top y
LAMP = np.array([0.74, TABLE[2]])
PHONE_DOWN = np.array([0.55, TABLE[2] + 0.012])
T_DOWN = (TURN - 0.15, TURN + 0.55)          # hand travels to the table
T_LIGHT = (TURN + 0.65, TURN + 1.25)         # hand to the lamp, flame catches at the end
T_UP = (TURN + 1.25, TURN + 2.0)             # head lifts
T_BACK = (DUR - 1.35, DUR - 0.35)            # loop return: phone back up, lamp out

# ===================================================================== the man
def hold(dip=0.0):
    p = F.pose(x=0.0, lean=6.0, chest=-3.0, neck=14.0 + 4 * dip, head=22.0 + 6 * dip, f_sh=-3, f_el=14, n_hip=4, n_kn=2, f_hip=-5, f_kn=2,
               brow=0.25, eyes=0.70, n_hand='relaxed')
    return with_tip(p, np.array([0.27, 1.10 + 0.01 * dip]))
def with_tip(p, target, bend=1.0, side='n'):
    q = F.ik_arm(p, side, target, bend); tgt = np.asarray(target, float); w = tgt.copy()
    for _ in range(5):
        err = tgt - F.tip(q, side); w = w + err; q = F.ik_arm(p, side, w, bend)
    return q
def put_down(u):
    p = F.pose(x=0.0, lean=6.0 + 8 * u, chest=-3.0, neck=12.0, head=18.0, f_sh=-3, f_el=14, n_hip=5, n_kn=3, f_hip=-5, f_kn=2,
               brow=0.2, eyes=0.75, n_hand='open')
    a = np.array([0.27, 1.10]); b = PHONE_DOWN + np.array([0.02, 0.03])
    return with_tip(p, a + (b - a) * ease(u))
def light(u):
    p = F.pose(x=0.0, lean=12.0, chest=-2.0, neck=8.0, head=10.0, f_sh=-3, f_el=14, n_hip=5, n_kn=3, f_hip=-5, f_kn=2,
               brow=0.05, eyes=0.9, n_hand='pinch')
    a = PHONE_DOWN + np.array([0.02, 0.03]); b = LAMP + np.array([-0.04, 0.17])
    return with_tip(p, a + (b - a) * ease(u))
UPRIGHT = F.pose(x=0.0, lean=3.0, chest=-1.0, neck=4.0, head=-3.0, n_sh=6, n_el=16, f_sh=-3, f_el=12, n_hip=5, n_kn=3, f_hip=-6, f_kn=2,
                 brow=0.0, eyes=1.0)
def pose_at(s):
    if s < T_DOWN[0]:
        n, last = CNT.value(s)
        dip = math.exp(-(s - last) / 0.12) if (last is not None and s >= RUN[0]) else 0.0
        return hold(0.6 * dip)
    if s < T_DOWN[1]: return F.blend(hold(), put_down(1.0), ease((s - T_DOWN[0]) / (T_DOWN[1] - T_DOWN[0])))
    if s < T_LIGHT[0]: return put_down(1.0)
    if s < T_LIGHT[1]: return light(ease((s - T_LIGHT[0]) / (T_LIGHT[1] - T_LIGHT[0])))
    if s < T_UP[1]: return F.blend(light(1.0), UPRIGHT, ease((s - T_UP[0]) / (T_UP[1] - T_UP[0])))
    if s < T_BACK[0]: p = dict(UPRIGHT); p['chest'] += 0.6 * math.sin(2 * math.pi * 2 * s / DUR); return p
    return F.blend(UPRIGHT, hold(), ease((s - T_BACK[0]) / (T_BACK[1] - T_BACK[0])))
FIG = Fig(x0=X0, z=FIG_Z)
FIG.plan(hold(), (-2.0, -1.0))

def phone_state(s):
    """-> (centre in figure coords, angle deg, screen light 0..1, on table)"""
    if T_DOWN[1] <= s < T_BACK[0] + 0.5:
        return PHONE_DOWN, 0.0, 0.0, True
    p = pose_at(s); tp = np.array(F.tip(quantize(p), 'n'))
    ang = 62.0
    if T_DOWN[0] <= s < T_DOWN[1]: ang = 62.0 * (1 - ease((s - T_DOWN[0]) / (T_DOWN[1] - T_DOWN[0])))
    if s >= T_BACK[0] + 0.5: ang = 62.0 * ease((s - T_BACK[0] - 0.5) / 0.5)
    lit = 0.55
    if s < T_RESET or s >= T_BACK[1]: lit = 0.75
    elif RUN[0] <= s < T_DOWN[0]:
        n, last = CNT.value(s); lit = 0.35 + 0.65 * math.exp(-(s - last) / 0.10) if last is not None else 0.4
    elif s >= T_DOWN[0] and s < T_BACK[0]: lit = 0.55 * (1 - ease((s - T_DOWN[0]) / 0.5))
    elif s >= T_BACK[0]: lit = 0.75 * ramp(s, T_BACK[0] + 0.3, T_BACK[1])
    return tp + np.array([0.0, 0.02]), ang, lit, False
def phone_pts(c, ang):
    w, h = 0.075, 0.14
    q = np.array([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2], [-w / 2, -h / 2]])
    if ang == 0.0: q = np.array([[-h / 2, 0], [h / 2, 0], [h / 2, 0.012], [-h / 2, 0.012], [-h / 2, 0]])
    a = math.radians(ang - 90); R2 = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    return c + (q @ R2.T if ang else q)
def flame_k(s):
    on = ramp(s, T_LIGHT[1] - 0.05, T_LIGHT[1] + 0.35)
    off = ramp(s, T_BACK[0], T_BACK[1])
    return on * (1 - off) if s >= T_LIGHT[0] else 0.0

# ===================================================================== world
ENV = []
def E(P, v, far=False): ENV.append((np.asarray(P, np.float32), v, far))
WX = lambda x: X0 + x
for z in (1.3, 1.65, 2.0, 2.35, 2.7): E(line3((-2.8, 0, z), (2.8, 0, z), 40), 0.05)
for x in np.arange(-2.6, 2.8, 0.45): E(line3((x, 0, 1.2), (x, 0, WALL_Z), 14), 0.04)
E(line3((-2.8, 0.0, WALL_Z), (2.8, 0.0, WALL_Z), 40), 0.14)
def rect(x0, x1, y0, y1, z): return np.array([[x0, y0, z], [x1, y0, z], [x1, y1, z], [x0, y1, z], [x0, y0, z]], np.float32)
# a door frame on the left of the wall (closed), a skirting line
E(rect(WX(1.25), WX(1.95), 0.0, 2.05, WALL_Z), 0.18); E(rect(WX(1.30), WX(1.90), 0.05, 2.00, WALL_Z - 0.01), 0.08)
E(ringz(WX(1.37), 1.02, WALL_Z - 0.02, 0.022, 12), 0.2)
E(line3((-2.8, 0.10, WALL_Z - 0.01), (2.8, 0.10, WALL_Z - 0.01), 40), 0.06)
# side table (top, apron, legs)
TZ0, TZ1 = FIG_Z - 0.05, FIG_Z + 0.40
for e in box_edges(WX(TABLE[0]), WX(TABLE[1]), TABLE[2] - 0.03, TABLE[2], TZ0, TZ1): E(e, 0.28)
for xx in (WX(TABLE[0]) + 0.04, WX(TABLE[1]) - 0.04):
    for zz in (TZ0 + 0.04, TZ1 - 0.04): E(line3((xx, 0.0, zz), (xx, TABLE[2] - 0.03, zz), 8), 0.20)
# oil lamp: base, reservoir, chimney, wick
LX, LZ = WX(LAMP[0]), FIG_Z + 0.10
E(ring(LX, TABLE[2] + 0.005, LZ, 0.07, 24), 0.32); E(ring(LX, TABLE[2] + 0.06, LZ, 0.055, 24), 0.30)
E(line3((LX - 0.07, TABLE[2] + 0.005, LZ), (LX - 0.055, TABLE[2] + 0.06, LZ), 4), 0.26); E(line3((LX + 0.07, TABLE[2] + 0.005, LZ), (LX + 0.055, TABLE[2] + 0.06, LZ), 4), 0.26)
E(ring(LX, TABLE[2] + 0.08, LZ, 0.03, 18), 0.26)
for sgn in (-1, 1): E(np.array([[LX + sgn * 0.03, TABLE[2] + 0.08, LZ], [LX + sgn * 0.05, TABLE[2] + 0.15, LZ], [LX + sgn * 0.035, TABLE[2] + 0.24, LZ]], np.float32), 0.24)
E(ring(LX, TABLE[2] + 0.24, LZ, 0.035, 18), 0.22)
FLAME = np.array([LX, TABLE[2] + 0.135, LZ], np.float32)
# wall clock
CK = np.array([WX(-0.85), 1.42, WALL_Z - 0.02], np.float32); CR = 0.21
E(ringz(CK[0], CK[1], CK[2], CR, 60), 0.32); E(ringz(CK[0], CK[1], CK[2], CR - 0.025, 60), 0.12)
for h in range(12):
    a = math.radians(h * 30); ln = 0.045 if h % 3 == 0 else 0.025
    E(line3((CK[0] + (CR - 0.03) * math.sin(a), CK[1] + (CR - 0.03) * math.cos(a), CK[2]),
            (CK[0] + (CR - 0.03 - ln) * math.sin(a), CK[1] + (CR - 0.03 - ln) * math.cos(a), CK[2]), 3), 0.30)
def clock_hours(s):
    """21:00 -> 01:00 across the run; frame 0 and the loop show 01:00"""
    if s < T_RESET: return 13.0
    if s < RUN[0]: return 9.0
    return 9.0 + 4.0 * ease(min(1.0, (s - RUN[0]) / (RUN[1] - RUN[0])))
_dr = np.random.default_rng(808)
DUST = np.c_[_dr.uniform(-1.8, 1.8, 60), _dr.uniform(0.0, 2.6, 60), _dr.uniform(1.4, 2.9, 60), _dr.uniform(0, 6.28, 60)].astype(np.float32)

CAM = Cam([(0.0, 0.05, 1.40, 4.00, -0.06, 0.03), (3.0, 0.05, 1.40, 3.85, -0.06, 0.03), (8.6, 0.08, 1.36, 3.60, -0.05, 0.03),
           (TURN + 1.5, 0.14, 1.30, 3.30, -0.03, 0.02), (DUR - 1.4, 0.10, 1.36, 3.70, -0.05, 0.03), (DUR, 0.05, 1.40, 4.00, -0.06, 0.03),
           (DUR + 10, 0.05, 1.40, 4.00, -0.06, 0.03)], DUR, sway=(0.006, 0.003), yaw_sway=0.003, Tz=FIG_Z)

# ===================================================================== text
def init_text():
    LIGHT, GOLD = B.LIGHT, B.GOLD
    init_shell2(EP, 'PHONE CHECKS')
    TX['hook'] = word_block([[('Alone for 4 hours.', 'News-D450', 100, LIGHT, False)],
                             [('41 ', 'News-D500i', 112, GOLD, True), ('phone checks.', 'News-D450', 100, LIGHT, False)]], line_gap=1.10)
    TX['quote'] = word_block([[('“…you are communing', 'Fell-R', 88, LIGHT, False)],
                              [('with a ', 'Fell-R', 88, LIGHT, False), ('bad man!”', 'Fell-I', 96, GOLD, True)]], line_gap=1.12)
    TX['cite'] = B.label_block('SENECA  ·  LETTER 10', 28, 7, B.GOLD_DIM)

def draw_text(img, t):
    shell_text2(img, t, DUR, SCHED, lambda im, tt, b: fade_block(im, 'hook', HOOK_Y, tt, -9.0, b, tin=0.1, tout=0.5),
                lambda im, tt, a, b: scan(im, 'quote', HOOK_Y, tt, a, b, dur=1.0, tout=0.45), CNT)

# ===================================================================== render
def render_layers(s, fi):
    cam = CAM(s); L = new_layers2(); emit = np.zeros((H, W, 3), np.float32)
    p = pose_at(s); strokes, meta = FIG.strokes(p)
    for P, v, far in ENV: put2(L, cam, P, v, 'sf' if far else 's', 1)
    hrs = clock_hours(s)
    for frac, ln, th, val in ((hrs / 12.0, CR * 0.55, 2, 0.55), ((hrs % 1.0), CR * 0.80, 1, 0.45)):
        a = 2 * math.pi * frac
        put2(L, cam, line3(CK, (CK[0] + ln * math.sin(a), CK[1] + ln * math.cos(a), CK[2]), 6), val, 's', th)
    c, ang, lit, down = phone_state(s)
    P2 = phone_pts(c, ang); P3 = np.c_[X0 + P2[:, 0], P2[:, 1], np.full(len(P2), FIG_Z + 0.02)]
    put2(L, cam, P3, 0.55 + 0.6 * lit, 's', 2)
    fk = flame_k(s)
    if fk > 0.01:
        fl = 0.04 * (1 + 0.15 * math.sin(s * 23) + 0.1 * math.sin(s * 37))
        drop = np.array([[FLAME[0], FLAME[1] - 0.02, FLAME[2]], [FLAME[0] - 0.012, FLAME[1] + fl * 0.4, FLAME[2]], [FLAME[0], FLAME[1] + fl, FLAME[2]],
                         [FLAME[0] + 0.012, FLAME[1] + fl * 0.4, FLAME[2]], [FLAME[0], FLAME[1] - 0.02, FLAME[2]]], np.float32)
        put2(L, cam, drop, 1.3 * fk, 'g', 2)
        pen_glow(emit, cam, FLAME, 1.2 * fk, r=4)
    FIG.hide(L, cam, strokes)
    FIG.draw(L, cam, s, strokes, 1.0, ember=0.0, ref=0.12)
    face = FIG.world(np.array([[0.12, 1.62]]))[0]
    glows = [((c[0] + X0, c[1] + 0.05, FIG_Z), 260, 1.0, (0.55, 0.68, 0.95), 0.10 * lit),
             (tuple(face), 300, 1.0, (0.55, 0.68, 0.95), 0.05 * lit),
             (tuple(FLAME), 700, 0.9, (1.0, 0.78, 0.42), 0.14 * fk), ((WX(0.2), 1.2, WALL_Z), 900, 0.8, (1.0, 0.75, 0.40), 0.05 * fk)]
    bg = background(s, cam, DUR, glows, DUST, np.array([0.3, 1.2, FIG_Z]), 2.6, 1.8)
    return optics2(L, emit, bg)

def setup(): setup_common(); init_text()
def render(fi, t=None):
    setup()
    if fi is not None and fi >= NF - 1 and t is None: return render(0)
    if t is None: t = fi / FPS
    fi = 0 if fi is None else min(fi, NF - 1)
    return finish(render_layers(t, fi), fi, t, draw_text)

if __name__ == '__main__':
    setup(); outs = []
    for tt in [float(x) for x in sys.argv[2:]] or [0.0]:
        outs.append(cv2.resize(render(None, tt)[..., ::-1], (432, 768)))
    cv2.imwrite(sys.argv[1], np.hstack(outs) if len(outs) > 1 else outs[0])
