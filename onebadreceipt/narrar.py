"""Narração do canal One Bad Receipt pela API gratuita do Gemini (mesma chave, sem cobrança).
python3 onebadreceipt/narrar.py saida   lê onebadreceipt/voz.json; um WAV por voz e por bloco."""
import json, sys, time
from pathlib import Path
R = Path(__file__).resolve().parent
sys.path.insert(0, str(R.parent / 'longform/vox/tools'))
from narrate_gemini import speak
o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=True); d = json.loads((R / 'voz.json').read_text())
for v in d['vozes']:
    for n, t in d['blocos'].items():
        w = speak(t, v, d['estilo']); (o / f'{n}_{v}.wav').write_bytes(w); print(n, v, len(w) // 48000, 's', flush=True); time.sleep(8)
