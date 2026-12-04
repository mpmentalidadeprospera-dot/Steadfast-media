#!/usr/bin/env python3
"""Validate every file in engine/queue. Exit code 1 if any is invalid.

    python engine/validate_queue.py                      # schema only
    python engine/validate_queue.py --media-dir ../media # also check the video files exist locally

Run it before every push that adds posts. The workflow "Validar fila" runs
it on GitHub too.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from steadfast.posts import load_queue  # noqa: E402
from steadfast.util import local_str, summary, utcnow  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--media-dir", type=Path, help="checkout local da branch media")
    args = parser.parse_args(argv)

    posts, problems = load_queue()
    if args.media_dir:
        for post in posts:
            if not (args.media_dir / post.video).exists():
                problems.setdefault(f"{post.id}.json", []).append(f"vídeo não encontrado: {post.video}")
            thumb = post.youtube.get("thumbnail") if post.enabled("youtube") else None
            if thumb and not (args.media_dir / thumb).exists():
                problems.setdefault(f"{post.id}.json", []).append(f"thumbnail não encontrada: {thumb}")

    lines = []
    for post in posts:
        if f"{post.id}.json" in problems:
            continue
        nets = [n for n in ("instagram", "youtube", "tiktok") if post.enabled(n)]
        when = "já passou" if post.publish_at <= utcnow() else local_str(post.publish_at)
        lines.append(f"- ✅ `{post.id}` · {when} · {', '.join(nets)}")
    for name, errors in problems.items():
        lines.append(f"- ❌ `{name}`: " + "; ".join(errors))
    summary("## Fila de posts\n" + ("\n".join(lines) if lines else "Fila vazia."))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
