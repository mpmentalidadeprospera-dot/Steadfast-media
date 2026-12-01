#!/usr/bin/env python3
"""Remove published videos from a checkout of the `media` branch.

    python engine/cleanup_media.py --media-dir media_wt [--dry-run]

A video is removed when every queue post that uses it is done on Instagram
and YouTube and its publish date is more than ENGINE_KEEP_MEDIA_DAYS old.
Videos no queue post mentions are left alone, and so is _teste/.
The workflow then rewrites the media branch as a single commit, so old
videos stop counting against the repository size.
"""

from __future__ import annotations

import argparse
import sys
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from steadfast import config  # noqa: E402
from steadfast.posts import done_on_direct_networks, load_queue, load_state  # noqa: E402
from steadfast.util import log, set_output, summary, utcnow  # noqa: E402


def removable(media_dir: Path) -> list[Path]:
    posts, _ = load_queue()
    by_video: dict[str, list] = {}
    for post in posts:
        by_video.setdefault(post.video, []).append(post)
    cutoff = utcnow() - timedelta(days=config.KEEP_MEDIA_DAYS)
    out: list[Path] = []
    for path in sorted(media_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in (".mp4", ".mov"):
            continue
        rel = path.relative_to(media_dir).as_posix()
        if rel.startswith("_teste/"):
            continue
        users = by_video.get(rel)
        if not users:
            continue
        if all(p.publish_at < cutoff and done_on_direct_networks(p, load_state(p.id)) for p in users):
            out.append(path)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--media-dir", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    files = removable(args.media_dir)
    for path in files:
        log(f"remover: {path.relative_to(args.media_dir)}")
        if not args.dry_run:
            path.unlink()
    set_output("removed", str(len(files)))
    summary(f"## Limpeza de vídeos\n{len(files)} vídeo(s) já publicados removidos da branch media.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
