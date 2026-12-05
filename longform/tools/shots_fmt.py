"""Rewrite a shots.json compactly: one shot per block, one item per line (short to read, cheap to edit).

    python3 longform/tools/shots_fmt.py longform/videos/v03/shots.json
"""

import json
import sys
from pathlib import Path


def dump(spec):
    d = lambda x: json.dumps(x, ensure_ascii=False)
    out = ["{"]
    top = [k for k in spec if k != "shots"]
    for k in top:
        out.append(f"  {d(k)}: {d(spec[k])},")
    out.append('  "shots": [')
    for i, sh in enumerate(spec["shots"]):
        scal = {k: v for k, v in sh.items() if not isinstance(v, list)}
        lists = [(k, v) for k, v in sh.items() if isinstance(v, list)]
        body = "    " + d(scal)[:-1]
        parts = [body]
        for k, v in lists:
            items = ",\n      ".join(d(x) for x in v)
            parts.append(f'     {d(k)}: [\n      {items}]')
        txt = ",\n".join(parts) + "}"
        out.append(txt + ("," if i + 1 < len(spec["shots"]) else ""))
    out.append("  ]")
    out.append("}")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    for f in sys.argv[1:]:
        p = Path(f)
        spec = json.loads(p.read_text())
        txt = dump(spec)
        assert json.loads(txt) == spec
        p.write_text(txt)
        print(f, len(txt.splitlines()), "linhas")
