"""Jett's narration through the Gemini API, one file per block: no browser and no computer needed.
GEMINI_API_KEY=... python3 tools/narrate_gemini.py <film> outdir [blocks, e.g. 2,5]
The key comes from a project WITHOUT billing, so it can only use the free quota: over the limit it answers 429, it never charges.
Runs on GitHub through the workflow Narração (engine "gemini", secret GEMINI_API_KEY)."""
import base64, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from script import STYLE, blocks, style
API = 'https://generativelanguage.googleapis.com/v1beta'; MODEL = 'gemini-3.8-flash-tts'; VOICE = 'Jett'


def call(path, body=None):
    r = urllib.request.Request(f'{API}/{path}', data=json.dumps(body).encode() if body else None, headers={'x-goog-api-key': os.environ['GEMINI_API_KEY'], 'Content-Type': 'application/json'})
    for i in range(6):
        try: return json.load(urllib.request.urlopen(r, timeout=300))
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:500]; print(f'  {e.code}: {msg}', flush=True)
            if e.code not in (429, 500, 502, 503, 504): raise SystemExit(f'a API recusou ({e.code})')
        except OSError as e: print('  ', e, flush=True)
        time.sleep(25 * (i + 1))
    raise SystemExit('a API não respondeu depois de 6 tentativas (limite diário grátis?)')


def voice_id():
    v = [q for q in call('voices?' + urllib.parse.urlencode({'search': VOICE, 'page_size': 50})).get('voices', []) if q.get('display_name', '').lower().startswith(VOICE.lower())]
    if not v: raise SystemExit(f'a voz {VOICE} não apareceu na biblioteca da API')
    print('voz', v[0]['id'], v[0].get('description', '')); return v[0]['id']


def speak(text, voice, st=STYLE):
    d = call('interactions', {'model': MODEL, 'input': [{'type': 'user_input', 'content': [{'type': 'text', 'text': text, 'annotations': [{'type': 'speech_metadata', 'style': st}]}]}], 'response_format': {'type': 'audio'}, 'generation_config': {'speech_config': [{'voice': voice}]}})
    a = [c['data'] for s in d.get('steps', []) if s.get('type') == 'model_output' for c in s.get('content', []) if c.get('type') == 'audio']
    if not a: raise SystemExit('resposta sem áudio: ' + json.dumps(d)[:400])
    return base64.b64decode(a[-1])


if __name__ == '__main__':
    film, o = sys.argv[1], Path(sys.argv[2]); o.mkdir(parents=True, exist_ok=True); B = blocks(film); only = [int(k) for k in sys.argv[3].split(',')] if len(sys.argv) > 3 and sys.argv[3] else list(B)
    if not os.environ.get('GEMINI_API_KEY'): raise SystemExit('Falta o secret GEMINI_API_KEY (Settings > Secrets and variables > Actions)')
    v = voice_id()
    for k in only: w = speak(B[k], v, style(film)); (o / f'p{k}.wav').write_bytes(w); print(f'p{k}.wav', len(w) // 48000, 's', flush=True); time.sleep(8)
