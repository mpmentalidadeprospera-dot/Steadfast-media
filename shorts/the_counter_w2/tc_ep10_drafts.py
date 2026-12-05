"""THE COUNTER · Rep 10 — "14 drafts of the text you'll send him."  (Wed 09/12/2026)
World: a dark hallway at night. The man types; each draft rises out of the phone as a message bubble and stacks above him in a
leaning column, colder at first and ember-hot by the last; the counter flips 1..14. SECOND TURN (~9.8 s): he holds the delete key;
the whole column burns from the top down into falling ash, he pockets the phone and straightens. Marcus Aurelius: "The best way of
avenging thyself is not to become like [the wrong-doer]." (Meditations 6.6, tr. George Long). Loop: the drafts stack back up and
the hook returns (last frame == frame 0).
New vs reps 01-09: hallway with a coat hook and a long mirror frame, message bubbles stacking into a column, burn-down of the stack;
hook exit 'quake', quote 'knock'."""
import numpy as np, cv2, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tc_w2 import *

EP = 10
FIG_Z = 2.0; WALL_Z = FIG_Z + 0.85
X0 = -0.55
T_RESET = 0.25                               # 05/12: the count starts at once (was 3.0 s of still frame)
RUN = (0.7, 9.0)
N = 14
COUNT_T = np.linspace(RUN[0] + 0.25, RUN[1], N) ** 1.0
TURN = 9.75
SCHED, DUR = schedule(8, 15, 4, RUN[1], TURN, lead=1.9)
NF = int(round(DUR * FPS))
CNT = Counter(N, COUNT_T, T_RESET)
T_BURN = (TURN, TURN + 1.3)
T_POCKET = (TURN + 1.0, TURN + 1.8)
T_BACK = (DUR - 1.45, DUR - 0.35)

def typing(tap=0.0):
    p = F.pose(x=0.0, lean=5.0, chest=-3.0, neck=12.0, head=18.0 + 3 * tap, f_sh=6, f_el=70, n_hip=4, n_kn=2, f_hip=-5, f_kn=2,
               brow=0.75, eyes=0.75, jaw=0.15, n_hand='relaxed', f_hand='relaxed')
    return with_tip(p, np.array([0.26, 1.13 - 0.008 * tap]))
POCKET = F.pose(x=0.0, lean=2.0, chest=-1.0, neck=4.0, head=-2.0, n_sh=-8, n_el=30, n_hand='relaxed', f_sh=-3, f_el=12,
                n_hip=5, n_kn=3, f_hip=-6, f_kn=2, brow=0.05, eyes=1.0, jaw=0.0)
def pose_at(s):
    if s < TURN:
        n, last = CNT.value(s); tap = math.exp(-(s - last) / 0.10) if (last is not None and s >= RUN[0]) else 0.0
        return typing(tap)
    if s < T_POCKET[0]: return typing(0.0)
    if s < T_BACK[0]:
        p = F.blend(typing(0.0), POCKET, ease(ramp(s, *T_POCKET))); p['chest'] += 0.5 * math.sin(2 * math.pi * 2 * s / DUR); return p
    return F.blend(POCKET, typing(0.0), ease((s - T_BACK[0]) / (T_BACK[1] - T_BACK[0])))
FIG = Fig(x0=X0, z=FIG_Z)
FIG.plan(typing(), (-2.0, -1.0))

BW, BH = 0.26, 0.062
def slot(k):
    """resting place of draft k in the column (figure coords), leaning a little more as it grows"""
    return np.array([0.60 + 0.010 * k + 0.0015 * k * k, 0.98 + k * 0.074])
def bubble_pts(c, k):
    x, y = c; w, h = BW * (0.9 + 0.1 * ((k * 7) % 3) / 2), BH
    q = []
    for a in np.linspace(0, 2 * math.pi, 41):
        r = 0.035; cx = x + (w / 2 - r) * np.sign(math.cos(a)); cy = y + (h / 2 - r) * np.sign(math.sin(a))
        q.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    tail = np.array([(x - w * 0.30, y - h / 2), (x - w * 0.38, y - h / 2 - 0.03), (x - w * 0.22, y - h / 2)])
    lines = [np.array([(x - w * 0.36, y + 0.012), (x + w * (0.30 - 0.1 * (k % 3)), y + 0.012)]),
             np.array([(x - w * 0.36, y - 0.012), (x + w * (0.12 + 0.08 * (k % 2)), y - 0.012)])]
    return [np.array(q), tail] + lines
def bubble_state(k, s):
    """-> (centre, alpha, heat 0..1, burn 0..1) or None"""
    tk = COUNT_T[k]; heat = k / (N - 1)
    if s < T_RESET or s >= T_BACK[1] - 0.05: return slot(k), 1.0, heat, 0.0
    if s < tk - 0.35: return None
    if s >= T_BACK[0]:
        u = ramp(s, T_BACK[0] + 0.04 * k, T_BACK[0] + 0.04 * k + 0.35)
        return (slot(k), u, heat, 0.0) if u > 0 else None
    u = ramp(s, tk - 0.35, tk)
    phone = np.array([0.30, 1.16])
    c = phone + (slot(k) - phone) * ease(u)
    burn = 0.0
    if s >= T_BURN[0]:
        order = (N - 1 - k) / (N - 1)
        burn = ramp(s, T_BURN[0] + order * 0.8, T_BURN[0] + order * 0.8 + 0.45)
        if burn >= 1: return None
    return c, min(1.0, u * 3), heat, burn

ENV = []
def E(P, v, far=False): ENV.append((np.asarray(P, np.float32), v, far))
room(E, FIG_Z, WALL_Z)
WX = lambda x: X0 + x
E(rect(WX(-0.95), WX(-0.45), 0.25, 2.0, WALL_Z - 0.01), 0.20); E(rect(WX(-0.91), WX(-0.49), 0.29, 1.96, WALL_Z - 0.015), 0.07)   # long mirror
for xx in (WX(1.35), WX(1.55)): E(ringz(xx, 1.72, WALL_Z - 0.03, 0.02, 10), 0.24); E(line3((xx, 1.72, WALL_Z - 0.03), (xx + 0.05, 1.66, WALL_Z - 0.08), 4), 0.24)
E(np.array([[WX(1.33), 1.70, WALL_Z - 0.06], [WX(1.28), 1.30, WALL_Z - 0.10], [WX(1.42), 1.05, WALL_Z - 0.12], [WX(1.60), 1.12, WALL_Z - 0.10], [WX(1.58), 1.68, WALL_Z - 0.06]], np.float32), 0.16)  # a coat
E(line3((-2.8, 0.10, WALL_Z - 0.01), (2.8, 0.10, WALL_Z - 0.01), 40), 0.06)
_dr = np.random.default_rng(1010)
DUST = np.c_[_dr.uniform(-1.8, 1.8, 60), _dr.uniform(0.0, 2.6, 60), _dr.uniform(1.4, 2.8, 60), _dr.uniform(0, 6.28, 60)].astype(np.float32)
ASH = np.c_[_dr.uniform(-0.15, 0.15, 90), _dr.uniform(0.0, 1.0, 90), _dr.uniform(0, 1, 90)].astype(np.float32)
CAM = Cam([(0.0, 0.10, 1.78, 4.55, -0.05, 0.02), (3.0, 0.10, 1.78, 4.45, -0.05, 0.02), (9.0, 0.14, 1.95, 4.35, -0.05, 0.02),
           (TURN + 1.8, 0.10, 1.65, 4.10, -0.04, 0.03), (DUR - 1.45, 0.10, 1.72, 4.40, -0.05, 0.02), (DUR, 0.10, 1.78, 4.55, -0.05, 0.02),
           (DUR + 10, 0.10, 1.78, 4.55, -0.05, 0.02)], DUR, sway=(0.006, 0.003), yaw_sway=0.003, Tz=FIG_Z)

def init_text():
    LIGHT, GOLD = B.LIGHT, B.GOLD
    init_shell2(EP, 'DRAFTS')
    TX['hook'] = word_block([[('14 drafts of the text', 'News-D450', 100, LIGHT, False)],
                             [('you’ll ', 'News-D450', 100, LIGHT, False), ('send him.', 'News-D500i', 112, GOLD, True)]], line_gap=1.10)
    TX['quote'] = word_block([[('“The best way of avenging thyself', 'Fell-R', 76, LIGHT, False)],
                              [('is ', 'Fell-R', 76, LIGHT, False), ('not to become like', 'Fell-I', 82, GOLD, True), (' [the wrong-doer].”', 'Fell-R', 76, LIGHT, False)]], line_gap=1.10)
    TX['cite'] = B.label_block('MARCUS AURELIUS  ·  MEDITATIONS 6.6', 26, 6, B.GOLD_DIM)
def draw_text(img, t):
    shell_text2(img, t, DUR, SCHED, lambda im, tt, b: quake(im, 'hook', HOOK_Y, tt, -9.0, b, amp=0.0),
                lambda im, tt, a, b: knock(im, 'quote', HOOK_Y, tt, a, b, per=0.12), CNT)

def render_layers(s, fi):
    cam = CAM(s); L = new_layers2(); emit = np.zeros((H, W, 3), np.float32)
    p = pose_at(s); strokes, meta = FIG.strokes(p)
    for P, v, far in ENV: put2(L, cam, P, v, 'sf' if far else 's', 1)
    phone_on = s < T_POCKET[0] + 0.3 or s >= T_BACK[0] + 0.6
    if phone_on:
        tp = np.array(F.tip(quantize(p), 'n')) + np.array([0.0, 0.02])
        q = np.array([[-0.035, -0.065], [0.035, -0.065], [0.035, 0.065], [-0.035, 0.065], [-0.035, -0.065]])
        a = math.radians(-28); R2 = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        P2 = tp + q @ R2.T; put2(L, cam, np.c_[X0 + P2[:, 0], P2[:, 1], np.full(5, FIG_Z + 0.02)], 0.9, 's', 2)
    heat_glow = 0.0
    for k in range(N):
        st = bubble_state(k, s)
        if st is None: continue
        c, al, heat, burn = st
        for j, P2 in enumerate(bubble_pts(c, k)):
            P3 = np.c_[X0 + P2[:, 0], P2[:, 1], np.full(len(P2), FIG_Z + 0.06)]
            v = (0.85 if j < 2 else 0.45) * al * (1 - burn)
            if heat < 0.999: put2(L, cam, P3, v * (1 - heat * 0.8), 's', 2 if j < 2 else 1)
            put2(L, cam, P3, v * heat * 0.9 + 1.2 * burn * math.sin(math.pi * burn) * al, 'e', 2 if j < 2 else 1)
        heat_glow = max(heat_glow, heat * al * (1 - burn))
        if burn > 0:
            for ax, ay, ph in ASH[k::N]:
                pa = np.array([X0 + c[0] + ax, c[1] - 0.6 * burn * (0.4 + ay), FIG_Z + 0.06], np.float32)
                put2(L, cam, np.array([pa, pa + np.array([0.004, -0.006, 0], np.float32)]), 0.9 * (1 - burn), 'e', 1)
    FIG.hide(L, cam, strokes)
    FIG.draw(L, cam, s, strokes, 1.0, ember=0.35 * heat_glow if s < TURN + 0.8 else 0.0, ref=0.12)
    top = slot(N - 1)
    glows = [((X0 + 0.7, 1.8, FIG_Z), 700, 1.4, (1.0, 0.45, 0.16), 0.07 * heat_glow), ((X0 + 0.3, 1.2, FIG_Z), 260, 1.0, (0.55, 0.68, 0.95), 0.06 if phone_on else 0.0),
             ((X0 + 0.2, 1.6, WALL_Z), 900, 0.8, (0.9, 0.78, 0.55), 0.04 * ramp(s, TURN + 1.2, TURN + 2.2) * (1 - ramp(s, T_BACK[0], T_BACK[1])))]
    bg = background(s, cam, DUR, glows, DUST, np.array([0.0, 1.4, FIG_Z]), 2.6, 1.8)
    return optics2(L, emit, bg)

def setup(): setup_common(); init_text()
import sys as _s; render = make_render(_s.modules[__name__])
if __name__ == '__main__': preview(_s.modules[__name__], sys.argv)
