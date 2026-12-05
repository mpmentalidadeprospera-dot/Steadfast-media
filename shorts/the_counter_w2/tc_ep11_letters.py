"""THE COUNTER · Rep 11 — "7 rejections this month. The 8th is open."  (Thu 10/12/2026)
World: an entry hall. Seven letters drop through the mail slot one by one, each closed with an ember seal, and pile up on the
floor; the counter flips 1..7. The eighth he catches and opens. SECOND TURN (~9.8 s): he lets it fall onto the pile, takes a fresh
envelope from his coat and pushes it out through the slot; gold light comes back in through the gap. Seneca: "It is the mind which
makes men rich..." (To Helvia 11, tr. Aubrey Stewart). Loop: he lifts the open eighth letter again; the hook returns.
New vs reps 01-10: entry hall with a door and mail slot, falling letters with ember seals, light through the slot; hook exit
'burn_off', quote 'hot_in' (word by word)."""
import numpy as np, cv2, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tc_w2 import *

EP = 11
FIG_Z = 2.0; WALL_Z = FIG_Z + 0.70
X0 = -0.60
T_RESET = 0.25                               # 05/12: the count starts at once (was 3.0 s of still frame)
RUN = (0.85, 8.4)
N = 7
DROP_T = np.linspace(RUN[0], RUN[1] - 0.5, N)          # each letter leaves the slot
FALL = 0.55
COUNT_T = DROP_T + FALL
T8 = RUN[1] - 0.2                                      # the eighth arrives
TURN = 9.75
SCHED, DUR = schedule(8, 7, 4, RUN[1], TURN, lead=1.5)
NF = int(round(DUR * FPS))
CNT = Counter(N, COUNT_T, T_RESET)
T_LET = (TURN - 0.1, TURN + 0.35)
T_COAT = (TURN + 0.35, TURN + 0.85)
T_POST = (TURN + 0.85, TURN + 1.55)
T_BACK = (DUR - 1.5, DUR - 0.4)
SLOT = np.array([0.98, 0.96])                          # figure coords of the slot (on the door, in the wall plane)
PILE = [np.array([0.86 + 0.07 * ((k * 5) % 7) / 6 * 3, 0.012 + 0.008 * k]) for k in range(N + 1)]
PROT = [((k * 37) % 11 - 5) * 0.06 for k in range(N + 1)]

STAND = F.pose(x=0.0, lean=3.0, chest=-2.0, neck=6.0, head=6.0, n_sh=4, n_el=14, f_sh=-3, f_el=12, n_hip=5, n_kn=3, f_hip=-6, f_kn=2,
               brow=0.45, eyes=0.85)
def reach(target, hand='pinch', head=8.0, lean=8.0, brow=0.3):
    p = F.pose(x=0.0, lean=lean, chest=-1.0, neck=6.0, head=head, f_sh=-3, f_el=12, n_hip=6, n_kn=3, f_hip=-6, f_kn=2, brow=brow, eyes=0.9, n_hand=hand)
    return with_tip(p, target)
READ = reach(np.array([0.34, 1.16]), 'pinch', head=22.0, lean=6.0, brow=0.55)
COAT = reach(np.array([0.10, 1.30]), 'pinch', head=4.0, lean=2.0, brow=0.1)
POST = reach(SLOT + np.array([-0.02, 0.0]), 'pinch', head=2.0, lean=14.0, brow=0.0)
UP = F.pose(x=0.0, lean=3.0, chest=-1.0, neck=4.0, head=-3.0, n_sh=6, n_el=16, f_sh=-3, f_el=12, n_hip=5, n_kn=3, f_hip=-6, f_kn=2, brow=0.0, eyes=1.0)
def pose_at(s):
    if s < T_RESET: return READ
    if s < RUN[0]: return F.blend(READ, STAND, ease(ramp(s, T_RESET, RUN[0])))
    if s < T8: return STAND
    if s < T8 + 0.45: return F.blend(STAND, reach(SLOT + np.array([-0.08, -0.05]), 'pinch'), ease((s - T8) / 0.45))
    if s < T8 + 0.9: return F.blend(reach(SLOT + np.array([-0.08, -0.05]), 'pinch'), READ, ease((s - T8 - 0.45) / 0.45))
    if s < T_LET[0]: return READ
    if s < T_COAT[0]: return F.blend(READ, STAND, ease(ramp(s, *T_LET)))
    if s < T_POST[0]: return F.blend(STAND, COAT, ease(ramp(s, *T_COAT)))
    if s < T_POST[1]: return F.blend(COAT, POST, ease(ramp(s, *T_POST)))
    if s < T_BACK[0]: return F.blend(POST, UP, ease(ramp(s, T_POST[1], T_POST[1] + 0.7)))
    return F.blend(UP, READ, ease(ramp(s, *T_BACK)))
FIG = Fig(x0=X0, z=FIG_Z)
FIG.plan(STAND, (-2.0, -1.0))

def env_pts(c, rot, open_=0.0, w=0.20, h=0.12):
    q = np.array([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2], [-w / 2, -h / 2]])
    flap = np.array([[-w / 2, h / 2], [0.0, h / 2 - 0.06 + 0.13 * open_], [w / 2, h / 2]])
    R2 = np.array([[math.cos(rot), -math.sin(rot)], [math.sin(rot), math.cos(rot)]])
    return [c + q @ R2.T, c + flap @ R2.T], c + np.array([0.0, h / 2 - 0.06]) @ R2.T
def letters(s):
    """-> list of (centre, rot, z, alpha, open, sealed, gold)"""
    out = []
    end_a = 1.0
    for k in range(N + 1):
        if k < N:
            t0 = DROP_T[k]
            if s < T_RESET or s >= T_BACK[1] - 0.05: out.append((PILE[k], PROT[k], WALL_Z - 0.35, 1.0, 0.0, True, False)); continue
            if s < t0:
                a = 1 - ramp(s, T_RESET, T_RESET + 0.15)
                if s >= T_BACK[0]: a = ramp(s, T_BACK[0], T_BACK[0] + 0.5)
                if a > 0.01: out.append((PILE[k], PROT[k], WALL_Z - 0.35, a, 0.0, True, False))
                continue
            u = min(1.0, (s - t0) / FALL)
            c = SLOT + (PILE[k] - SLOT) * np.array([ease(u), u * u]) + np.array([0.06 * math.sin(u * 5), 0.0])
            z = WALL_Z - 0.02 - 0.33 * ease(u)
            out.append((c, PROT[k] * u + 0.4 * math.sin(u * 7) * (1 - u), z, 1.0, 0.0, True, False))
        else:                                                           # the eighth
            if T8 <= s < T_LET[0] or s < T_RESET or s >= T_BACK[0] + 0.3:
                p = pose_at(s); tp = np.array(F.tip(quantize(p), 'n'))
                opn = 1.0 if (s < T_RESET or s >= T8 + 0.6) else 0.0
                if T8 <= s < T8 + 0.45:
                    u = (s - T8) / 0.45; tp = SLOT + (tp - SLOT) * ease(u)
                al = 1.0 if (s < T_BACK[1] - 0.5 or s < T_RESET) else 1.0
                if s >= T_BACK[0] + 0.3: al = ramp(s, T_BACK[0] + 0.3, T_BACK[0] + 0.8)
                out.append((tp + np.array([0.06, 0.04]), 0.25, FIG_Z + 0.03, al, opn, True, False))
            elif T_LET[0] <= s < T_BACK[0] + 0.3:
                u = min(1.0, (s - T_LET[0]) / FALL)
                st = np.array(F.tip(quantize(READ), 'n')) + np.array([0.06, 0.04])
                c = st + (PILE[N] - st) * np.array([ease(u), u * u])
                a = 1.0 - ramp(s, T_BACK[0], T_BACK[0] + 0.3)
                out.append((c, 0.25 + PROT[N] * u, FIG_Z + 0.03 + (WALL_Z - 0.38 - FIG_Z) * ease(u), a, 1.0 - u, True, False))
    if T_COAT[0] <= s < T_POST[1] + 0.35:                               # the gold envelope going out
        p = pose_at(s); tp = np.array(F.tip(quantize(p), 'n'))
        slide = ramp(s, T_POST[1] - 0.15, T_POST[1] + 0.35)
        c = tp + np.array([0.07, 0.03]) + (SLOT - tp - np.array([0.07, 0.03])) * slide
        out.append((c, 0.0, FIG_Z + 0.03 + (WALL_Z - FIG_Z) * slide, 1.0 - slide * 0.95, 0.0, False, True))
    return out
def slot_light(s):
    return ramp(s, T_POST[1], T_POST[1] + 0.4) * (1 - ramp(s, T_BACK[0], T_BACK[1]))

ENV = []
def E(P, v, far=False): ENV.append((np.asarray(P, np.float32), v, far))
room(E, FIG_Z, WALL_Z)
WX = lambda x: X0 + x
DX0, DX1 = 0.62, 1.40
E(rect(WX(DX0), WX(DX1), 0.0, 2.10, WALL_Z - 0.01), 0.30); E(rect(WX(DX0 + 0.05), WX(DX1 - 0.05), 0.0, 2.05, WALL_Z - 0.015), 0.12)
for (y0, y1) in ((1.20, 1.95), (0.15, 0.80)): E(rect(WX(DX0 + 0.14), WX(DX1 - 0.14), y0, y1, WALL_Z - 0.02), 0.12)
E(rect(WX(SLOT[0] - 0.14), WX(SLOT[0] + 0.14), SLOT[1] - 0.025, SLOT[1] + 0.025, WALL_Z - 0.025), 0.40)
E(ringz(WX(DX1 - 0.12), 1.02, WALL_Z - 0.03, 0.03, 14), 0.26)
E(line3((WX(-1.4), 1.75, WALL_Z - 0.03), (WX(-0.6), 1.75, WALL_Z - 0.03), 8), 0.18)                           # a shelf with keys
for k in range(3): E(line3((WX(-1.2 + 0.18 * k), 1.75, WALL_Z - 0.03), (WX(-1.2 + 0.18 * k), 1.62, WALL_Z - 0.03), 4), 0.16)
_dr = np.random.default_rng(1111)
DUST = np.c_[_dr.uniform(-1.8, 1.8, 60), _dr.uniform(0.0, 2.6, 60), _dr.uniform(1.4, 2.8, 60), _dr.uniform(0, 6.28, 60)].astype(np.float32)
CAM = Cam([(0.0, 0.25, 1.70, 4.40, -0.05, 0.02), (3.0, 0.25, 1.70, 4.30, -0.05, 0.02), (8.4, 0.35, 1.66, 4.05, -0.05, 0.02),
           (TURN + 1.6, 0.40, 1.62, 3.85, -0.03, 0.02), (DUR - 1.5, 0.30, 1.68, 4.20, -0.05, 0.02), (DUR, 0.25, 1.70, 4.40, -0.05, 0.02),
           (DUR + 10, 0.25, 1.70, 4.40, -0.05, 0.02)], DUR, sway=(0.006, 0.003), yaw_sway=0.003, Tz=FIG_Z)

def init_text():
    LIGHT, GOLD = B.LIGHT, B.GOLD
    init_shell2(EP, 'REJECTIONS')
    TX['hook'] = word_block([[('7 rejections this month.', 'News-D450', 100, LIGHT, False)],
                             [('The ', 'News-D450', 100, LIGHT, False), ('8th', 'News-D500i', 112, GOLD, True), (' is open.', 'News-D450', 100, LIGHT, False)]], line_gap=1.10)
    TX['quote'] = word_block([[('“It is the ', 'Fell-R', 92, LIGHT, False), ('mind', 'Fell-I', 100, GOLD, True)],
                              [('which makes men ', 'Fell-R', 92, LIGHT, False), ('rich…”', 'Fell-I', 100, GOLD, True)]], line_gap=1.12)
    TX['cite'] = B.label_block('SENECA  ·  TO HELVIA 11', 28, 7, B.GOLD_DIM)
def draw_text(img, t):
    shell_text2(img, t, DUR, SCHED, lambda im, tt, b: burn_off(im, 'hook', HOOK_Y, tt, b, dur=0.65),
                lambda im, tt, a, b: hot_in(im, 'quote', HOOK_Y, tt, a, b, per=0.16), CNT)

def render_layers(s, fi):
    cam = CAM(s); L = new_layers2(); emit = np.zeros((H, W, 3), np.float32)
    p = pose_at(s); strokes, meta = FIG.strokes(p)
    for P, v, far in ENV: put2(L, cam, P, v, 'sf' if far else 's', 1)
    for c, rot, z, al, opn, sealed, gold in letters(s):
        if al <= 0.01: continue
        parts, seal = env_pts(c, rot, opn)
        for j, P2 in enumerate(parts):
            P3 = np.c_[X0 + P2[:, 0], P2[:, 1], np.full(len(P2), z)]
            put2(L, cam, P3, al * (0.9 if j == 0 else 0.6) * (1.3 if gold else 1.0), 'g' if gold else 's', 2 if j == 0 else 1)
        if sealed and opn < 0.5:
            put2(L, cam, ringz(X0 + seal[0], seal[1], z - 0.002, 0.016, 12), 1.1 * al, 'e', 2)
    sl = slot_light(s)
    if sl > 0.01:
        P3 = rect(WX(SLOT[0] - 0.13), WX(SLOT[0] + 0.13), SLOT[1] - 0.012, SLOT[1] + 0.012, WALL_Z - 0.03)
        put2(L, cam, P3, 1.6 * sl, 'g', 3)
        for k in range(7):
            yy = SLOT[1] - 0.01 + 0.004 * (k - 3)
            put2(L, cam, line3((WX(SLOT[0] - 0.12 + 0.04 * k), yy, WALL_Z - 0.03), (WX(SLOT[0] - 0.30 + 0.09 * k), 0.02, WALL_Z - 0.9), 12),
                 np.linspace(0.35, 0.0, 12) * sl, 'g', 1)
    FIG.hide(L, cam, strokes)
    FIG.draw(L, cam, s, strokes, 1.0, ember=0.0, ref=0.12)
    glows = [((WX(SLOT[0]), SLOT[1], WALL_Z), 500, 0.7, (1.0, 0.80, 0.45), 0.16 * sl), ((WX(0.9), 0.1, WALL_Z - 0.4), 600, 1.6, (1.0, 0.45, 0.16), 0.03),
             ((WX(0.2), 1.6, WALL_Z), 900, 0.8, (0.6, 0.68, 0.9), 0.04)]
    bg = background(s, cam, DUR, glows, DUST, np.array([0.3, 1.2, FIG_Z]), 2.6, 1.8)
    return optics2(L, emit, bg)

def setup(): setup_common(); init_text()
import sys as _s; render = make_render(_s.modules[__name__])
if __name__ == '__main__': preview(_s.modules[__name__], sys.argv)
