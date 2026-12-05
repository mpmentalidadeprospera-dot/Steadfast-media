"""THE COUNTER week 2 sound (no voice): one engine, a different palette per rep (key, room tone, the sound of each count, the
sound of the second turn). Shell cues kept: split-flap clack per count, low bell when the count lands, a short chime on the CTA.
usage: python3 tc_w2_audio.py <rep module> <out.wav>"""
import numpy as np, sys, importlib, math
import w48_audio_kit as A
note = A.note; SR = A.SR

PAL = {
    8: dict(key=('A2', 'E3', 'A3', 'C4', 'E4'), turn_key=('A2', 'E3', 'A3', 'C#4', 'E4'), tone=(60, 300, 0.05), count='buzz', turn='lamp', seed=8),
    9: dict(key=('E2', 'B2', 'E3', 'G3', 'B3'), turn_key=('E2', 'B2', 'E3', 'G#3', 'B3'), tone=(80, 900, 0.045), count='crack', turn='shatter', seed=9),
    10: dict(key=('C2', 'G2', 'C3', 'Eb3', 'G3'), turn_key=('C2', 'G2', 'C3', 'E3', 'G3'), tone=(55, 250, 0.05), count='type', turn='burn', seed=10),
    11: dict(key=('F2', 'C3', 'F3', 'Ab3', 'C4'), turn_key=('F2', 'C3', 'F3', 'A3', 'C4'), tone=(70, 500, 0.045), count='letter', turn='post', seed=11),
    12: dict(key=('G2', 'D3', 'G3', 'Bb3', 'D4'), turn_key=('G2', 'D3', 'G3', 'B3', 'D4'), tone=(90, 1200, 0.035), count='glide', turn='stop', seed=12),
    13: dict(key=('Bb1', 'F2', 'Bb2', 'Db3', 'F3'), turn_key=('Bb1', 'F2', 'Bb2', 'D3', 'F3'), tone=(50, 400, 0.05), count='strike', turn='door', seed=13),
}

def build(R, out):
    P = PAL[R.EP]; m = A.Mix2(R.DUR, P['seed'])
    lo, hi, g = P['tone']; bed = m.cnoise(lo, hi) * g + m.cnoise(2500, 7000) * 0.0015
    m.L += bed; m.R += bed * 0.97
    k0 = P['key']; turn = R.TURN
    # 05/12 (REGRAS_RETENCAO.md): no silence in the first second. The drone is there from frame 0 and an impact lands on it,
    # closing the end-of-loop swell; the first second used to sit ~13 dB under the rest of the track.
    m.add(m.bowed(note(k0[0]), R.DUR, 0.028, 0.06, 1.5), 0.0, 0.0, 1.0, 0.5)
    m.add(m.drum(0.45, 52, 0.45), 0.0, 0.0, 1.0, 0.3)
    m.add(m.bell(note(k0[1]), 0.07, 1.6), 0.0, 0.0, 1.0, 0.5)
    m.add(m.sweep(0.35, 900, 3200, 0.02), 0.0, 0.0, 1.0, 0.3)
    m.add(m.bowed(note(k0[3]), turn + 0.4, 0.016, 1.5, 0.8), 0.0, 0.1, 1.0, 0.5)            # the tension, resolved at the turn
    m.add(m.bowed(note(k0[3]), 1.3, 0.012, 1.0, 0.2), R.DUR - 1.3, 0.1, 1.0, 0.5)           # creeping back for the loop
    m.add(m.sweep(0.5, 2200, 800, 0.03), R.SCHED['hook'][1], 0.0, 1.0, 0.3)                 # hook exit
    m.add(m.woodtick(0.12, 900), R.T_RESET, 0.0, 1.0, 0.2)
    T = np.asarray(R.COUNT_T); n = len(T)
    gain = 1.0 if n <= 16 else 0.55
    for i, t in enumerate(T):
        pan = -0.4 + 0.8 * i / max(1, n - 1)
        c = P['count']
        if c == 'buzz': m.add(m.buzz(0.12, 0.05, 170), t, pan, gain, 0.05); m.add(m.tick(0.03, 3200), t, pan, gain, 0.1)
        elif c == 'crack': m.add(m.crackle(0.25, 40, 0.05), t, pan, 1.0, 0.3); m.add(m.drum(0.20, 55, 0.6), t, 0.0, 1.0, 0.3)
        elif c == 'type':
            for j in range(3): m.add(m.tick(0.025, 2400 + 300 * j), t - 0.25 + 0.07 * j, 0.2, 1.0, 0.05)
            m.add(m.crackle(0.2 + 0.03 * i, 15 + 2 * i, 0.012 + 0.003 * i), t, 0.1, 1.0, 0.2)
        elif c == 'letter': m.add(m.tear(0.06, 0.03), t - R.FALL, 0.3, 1.0, 0.2); m.add(m.swell(R.FALL, 1500, 6000, 0.018, 1.0), t - R.FALL, 0.3, 1.0, 0.2); m.add(m.drum(0.09, 95, 0.3), t, 0.3, 1.0, 0.2)
        elif c == 'glide': m.add(m.sweep(0.5, 500, 1500, 0.025), t - 0.3, 0.6 - 1.2 * (i / n), 1.0, 0.2); m.add(m.glass(note('D6'), 0.012, 0.8, 0.005), t, 0.0, 1.0, 0.3)
        elif c == 'strike': m.add(m.tick(0.04, 2000 + 20 * i), t, pan, gain, 0.1)
        m.add(m.woodtick(0.10 if n <= 16 else 0.05, 1300), t + 0.01, 0.0, 1.0, 0.15)         # split-flap clack (shell)
    m.add(m.bell(note(k0[1]), 0.15, 2.6), T[-1] + 0.05, 0.0, 1.0, 0.5)
    tk = P['turn']
    if tk == 'lamp':
        m.add(m.drum(0.18, 110, 0.4), R.T_DOWN[1], 0.2, 1.0, 0.2); m.add(m.crackle(0.5, 60, 0.05), R.T_LIGHT[1] - 0.05, 0.3, 1.0, 0.3)
        m.add(m.swell(1.4, 300, 2500, 0.03, 1.5), R.T_LIGHT[1], 0.2, 1.0, 0.4)
    elif tk == 'shatter':
        m.add(m.rattle(0.6, 0.06), turn, 0.0, 1.0, 0.4); m.add(m.crackle(0.8, 50, 0.06), turn, 0.0, 1.0, 0.4); m.add(m.drum(0.35, 60, 1.0), R.T_STEP[1], 0.2, 1.0, 0.3)
        m.add(m.glass(note('B5'), 0.04, 2.5, 0.02), R.T_TEAR, 0.2, 1.0, 0.6)
    elif tk == 'burn':
        m.add(m.swell(1.4, 400, 5000, 0.04, 1.2), turn, 0.2, 1.0, 0.3); m.add(m.crackle(1.6, 70, 0.07), turn, 0.2, 1.0, 0.3)
        m.add(m.breath(1.6, 0.07, False, 300, 2000), turn + 1.2, 0.0, 1.0, 0.3)
    elif tk == 'post':
        m.add(m.tear(0.12, 0.04), R.T_COAT[1], -0.1, 1.0, 0.2); m.add(m.swell(0.6, 800, 4000, 0.02, 1.2), R.T_POST[1] - 0.3, 0.3, 1.0, 0.2)
        m.add(m.woodtick(0.12, 700), R.T_POST[1], 0.3, 1.0, 0.3); m.add(m.glass(note('C6'), 0.04, 2.6, 0.03), R.T_POST[1] + 0.1, 0.3, 1.0, 0.6)
    elif tk == 'stop':
        m.add(m.glass(note('G5'), 0.05, 2.0, 0.005), R.T_STOP[1], 0.1, 1.0, 0.5); m.add(m.pluck(note('D5'), 0.06, 1.2), R.T_TAKE[1], 0.0, 1.0, 0.5)
    elif tk == 'door':
        m.add(m.sweep(0.8, 180, 420, 0.03), R.T_DOOR[0], 0.4, 1.0, 0.3); m.add(m.swell(1.6, 500, 7000, 0.035, 1.6), R.T_DOOR[0] + 0.3, 0.4, 1.0, 0.4)
        m.add(m.bell(note('F4'), 0.08, 2.2), R.T_FLARE[1] - 0.1, 0.0, 1.0, 0.5)
    q0 = R.SCHED['quote'][0]; kt = P['turn_key']
    for (nm, d, gg) in ((kt[0], -0.2, 0.024), (kt[1], 0.1, 0.022), (kt[2], 0.5, 0.020), (kt[3], 0.9, 0.016), (kt[4], 1.3, 0.012)):
        m.add(m.bowed(note(nm), R.SCHED['quote'][1] - q0 + 1.2, gg, 1.2, 1.6), turn + 0.2 + d, 0.0, 1.0, 0.6)
    for nm, d in ((kt[4], 0.6), (kt[3], 1.9), (kt[2], 3.2)):
        f = note(nm) * 2; m.add(m.glass(f, 0.03, 2.6, 0.03), q0 + d, 0.1, 1.0, 0.7)
    c0 = R.SCHED['cta'][0]
    for i, nm in enumerate((kt[2], kt[3], kt[4])): m.add(m.pluck(note(nm) * 2, 0.06, 1.3), c0 + 0.15 * i, -0.2 + 0.2 * i, 1.0, 0.6)
    m.add(m.chime(note(kt[4]) * 4, 0.04, 1.4), c0 + 0.45, 0.2, 1.0, 0.7)
    m.add(m.swell(0.55, 600, 5000, 0.022, 2.0), R.DUR - 0.55, 0.0, 1.0, 0.3)
    m.master(out, peak_db=-5.0)

if __name__ == '__main__':
    build(importlib.import_module(sys.argv[1]), sys.argv[2])
