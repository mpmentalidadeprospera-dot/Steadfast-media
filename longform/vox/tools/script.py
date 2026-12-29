"""Reads a film's script: scripts/<film>.md. One block per heading "## 1 · name", the text in the paragraph under it.
python3 tools/script.py <film>   → words and expected length of each block"""
import re, sys
from pathlib import Path
VOX = Path(__file__).resolve().parents[1]
STYLE = 'commanding and energetic, rich vocal modulation, strong emphasis, dramatic pauses, full of conviction'


def style(film):
    """A film may set its own direction with a first line <!-- style: ... -->; otherwise the channel's STYLE."""
    m = re.search(r'<!--\s*style:\s*(.+?)\s*-->', (VOX / f'scripts/{film}.md').read_text(encoding='utf-8'))
    return m[1] if m else STYLE


def blocks(film):
    t = (VOX / f'scripts/{film}.md').read_text(encoding='utf-8')
    return {int(m[1]): ' '.join(m[2].split()) for m in re.finditer(r'^## (\d+) · [^\n]+\n\n([^\n#]+(?:\n[^\n#]+)*)', t, re.M) if int(m[1]) > 0}


def words(s): return re.sub(r"[^a-z' ]", ' ', re.sub(r'<[^>]+>', ' ', s).lower().replace('’', "'").replace('-', ' ')).split()


if __name__ == '__main__':
    B = blocks(sys.argv[1]); tot = 0
    for k, s in B.items():
        n = len(words(s)); d = n / 2.35 + .5 * s.count('<short pause>') + .9 * s.count('<long pause>'); tot += d; print(f'{k}: {n} palavras · ~{d:.0f} s' + (' · LONGO: divida (60 a 130 palavras)' if n > 135 else '') + (' · tem número em algarismo: escreva por extenso' if re.search(r'\d', re.sub(r'<[^>]+>', '', s)) else ''))
    print(f'total ~{tot / 60:.1f} min'); sys.exit(0 if B else 'nenhum bloco encontrado')
