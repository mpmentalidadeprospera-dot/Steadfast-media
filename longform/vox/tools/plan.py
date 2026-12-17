"""The weekly plan read by the machine. The dawn task only makes what Everson approved here.
python3 longform/vox/tools/plan.py today [AAAA-MM-DD]     → what to do with the film of that day (PRODUZIR, ESPERAR, NADA...)
python3 longform/vox/tools/plan.py set <AAAA-MM-DD> <status> ["note"]   → writes the step and a timestamp (commit it right after)
python3 longform/vox/tools/plan.py check                  → is the next week ready? approved, scripts, narrations
Status: planejado → roteiro → narrado → cenas → renderizado → agendado, or pulado."""
import json, subprocess, sys
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
VOX = Path(__file__).resolve().parents[1]; PL = VOX.parent / 'plano'; TZ = ZoneInfo('America/Sao_Paulo'); now = datetime.now(TZ); ALIVE = 75


def find(day):
    for p in sorted(PL.glob('20*.json'), reverse=True):
        d = json.loads(p.read_text(encoding='utf-8'))
        for q in d.get('longos', []):
            if q['data'] == day: return p, d, q
    return None, None, None


def voice(q):
    sys.path.insert(0, str(Path(__file__).parent)); from script import blocks
    f = q.get('filme', ''); s = VOX / f'scripts/{f}.md'
    if not f or not s.exists(): return 'sem roteiro'
    miss = [k for k in blocks(f) if not (VOX / f'audio/{f}_p{k}.json').exists() or not (VOX / f'audio/{f}_p{k}.flac').exists()]
    return f'faltam os blocos {miss}' if miss else 'ok'


def today(day):
    p, d, q = find(day)
    if not q: return f'NADA: nenhum longo no plano para {day}'
    st = q.get('status', 'planejado'); head = f"{q.get('filme')} · {q['titulo']} · status {st} · {p.name}"
    if st.startswith(('agendado', 'pulado')): return 'NADA: ' + head
    if not d.get('aprovado') or q.get('aprovado') is False: return 'NADA: plano sem o ok do Everson · ' + head
    h = q.get('atualizado_em')
    if h and st in ('cenas', 'renderizado') and now - datetime.fromisoformat(h) < timedelta(minutes=ALIVE): return f'ESPERAR: outra sessão mexeu às {h[11:16]} · ' + head
    v = voice(q); return ('PRODUZIR: ' if v == 'ok' else f'SEM VOZ ({v}): ') + head


def check():
    nxt = [q for p in PL.glob('20*.json') for d in [json.loads(p.read_text(encoding='utf-8'))] for q in d.get('longos', []) if q['data'] >= now.date().isoformat() and 'filme' in q]; out = []
    for q in sorted(nxt, key=lambda q: q['data']): out.append(f"{q['data']} {q['filme']}: {today(q['data']).split(':')[0]} · voz {voice(q)}")
    return '\n'.join(out) or 'nenhum filme planejado daqui para a frente'


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'today': print(today(sys.argv[2] if len(sys.argv) > 2 else now.date().isoformat()))
    elif c == 'check': print(check())
    elif c == 'set':
        p, d, q = find(sys.argv[2]); q['status'] = sys.argv[3]; q['atualizado_em'] = now.isoformat(timespec='seconds')
        if len(sys.argv) > 4: q['nota'] = sys.argv[4]
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8'); print(p.name, q['data'], q['status'])
