"""The last door before publishing without anyone watching: every line has to be ok, or the film does not go to the queue.
python3 tools/gate.py <film> final.mp4 [mix.json]   (exit 1 = do not publish)"""
import importlib, json, re, subprocess, sys
from pathlib import Path
VOX = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(VOX))
import cv2, numpy as np
X = importlib.import_module(sys.argv[1]); mp4 = sys.argv[2]; bad = []
def ok(name, cond, val): print(('ok  ' if cond else 'NÃO ') + name + ': ' + str(val)); (None if cond else bad.append(name))
p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', mp4], capture_output=True, text=True).stdout); v = next(s for s in p['streams'] if s['codec_type'] == 'video'); a = next((s for s in p['streams'] if s['codec_type'] == 'audio'), None); dur = float(p['format']['duration']); mb = int(p['format']['size']) / 1e6
ok('imagem', (v['width'], v['height'], v['r_frame_rate']) == (1920, 1080, '30/1'), f"{v['width']}x{v['height']} {v['r_frame_rate']}"); ok('duração', abs(dur - X.DUR) < .25, f'{dur:.1f} s (filme {X.DUR:.1f})'); ok('tamanho', mb < 99.9, f'{mb:.1f} MB (limite 100)'); ok('som', a is not None, a and a['codec_name'])
r = subprocess.run(['ffmpeg', '-nostats', '-i', mp4, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; L = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1]); ok('volume', -16 <= L <= -13, f'{L} LUFS'); ok('pico', P <= -1., f'{P} dBFS')
if len(sys.argv) > 3: m = json.loads([l for l in open(sys.argv[3]) if l.startswith('{')][-1]); ok('música sob a fala', 15 <= m['musica_pct_sob_a_fala'] <= 32, f"{m['musica_pct_sob_a_fala']}% (pedido do Everson: 20 a 30%)")
# two frames a second, small: black screens, frozen stretches and colours that are not ours
q = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', 'fps=2,scale=192:108:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); prev = None; black, still, run, off, n = [], [], 0, 0, 0
while len(b := q.stdout.read(192 * 108 * 3)) == 192 * 108 * 3:
    f = np.frombuffer(b, np.uint8).reshape(108, 192, 3); t = n / 2; g = f.mean()
    if g < 6 and 1 < t < dur - 1.5: black.append(t)
    if prev is not None: run = run + 1 if np.abs(f.astype(int) - prev).mean() < .18 else 0; (still.append(t) if run == 6 else None)
    h = cv2.cvtColor(f, cv2.COLOR_RGB2HSV); off += float(((h[..., 1] > 110) & (h[..., 2] > 70) & ((h[..., 0] > 32) & (h[..., 0] < 172))).mean()); prev = f.astype(int); n += 1
ok('tela preta', len(black) < 3, black[:6]); ok('parado por 3 s', not still, still[:6]); ok('só creme, tinta e dourado', off / max(1, n) < .004, f'{100 * off / max(1, n):.2f}% de verde, azul ou roxo')
gaps = [(round(X.ED[i + 1][0] - X.ED[i][0], 1), X.ED[i][1].__name__) for i in range(len(X.ED) - 1) if X.ED[i + 1][0] - X.ED[i][0] > 22.5]; ok('troca de cena', not gaps, gaps or f'{len(X.ED)} cenas, média {X.DUR / len(X.ED):.1f} s'); print('REPROVADO: ' + ', '.join(bad) if bad else 'APROVADO'); sys.exit(bool(bad))
