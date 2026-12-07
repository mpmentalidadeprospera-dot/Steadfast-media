"""The post queue (engine/queue/*.json) and per-post state (engine/state/posts/*.json).

A queue file describes WHAT to publish and WHEN. Claude writes it.
A state file records WHAT HAPPENED on each network. Only the engine writes it.
Keeping them apart means a new week's queue never collides with the
publisher's bookkeeping.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from . import config
from .util import parse_time, read_json, write_json

ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9._-]{2,80}$")
VIDEO_PATTERN = re.compile(r"^[A-Za-z0-9._/-]+\.(mp4|mov)$")

IG_CAPTION_MAX = 2200
YT_TITLE_MAX = 100
YT_DESCRIPTION_MAX = 5000
YT_TAGS_MAX_CHARS = 500

FINAL_STATUSES = {"published", "failed", "skipped"}


@dataclass
class Post:
    id: str
    video: str
    publish_at: datetime
    raw: dict[str, Any]
    path: Path

    @property
    def instagram(self) -> dict[str, Any]:
        return self.raw.get("instagram") or {}

    @property
    def youtube(self) -> dict[str, Any]:
        return self.raw.get("youtube") or {}

    @property
    def tiktok(self) -> dict[str, Any]:
        return self.raw.get("tiktok") or {}

    def enabled(self, network: str) -> bool:
        block = self.raw.get(network)
        return bool(block) and block.get("enabled", True) is not False

    @property
    def video_url(self) -> str:
        return config.media_url(self.video)


@dataclass
class PostState:
    id: str
    data: dict[str, Any] = field(default_factory=dict)

    @property
    def path(self) -> Path:
        return config.POST_STATE_DIR / f"{self.id}.json"

    def network(self, name: str) -> dict[str, Any]:
        return self.data.setdefault(name, {"status": "pending", "attempts": 0})

    def status(self, name: str) -> str:
        return (self.data.get(name) or {}).get("status", "pending")

    def save(self) -> None:
        self.data["id"] = self.id
        write_json(self.path, self.data)


def load_state(post_id: str) -> PostState:
    path = config.POST_STATE_DIR / f"{post_id}.json"
    return PostState(post_id, read_json(path, default={}) or {})


# ------------------------------------------------------------------ validation

def validate_raw(raw: dict[str, Any], filename_stem: str | None = None) -> list[str]:
    """Return a list of problems (in Portuguese). Empty list means valid."""
    errors: list[str] = []
    post_id = raw.get("id")
    if not isinstance(post_id, str) or not ID_PATTERN.match(post_id):
        errors.append("`id` ausente ou inválido (use minúsculas, números, '-', '_' ou '.')")
    elif filename_stem is not None and filename_stem != post_id:
        errors.append(f"o nome do arquivo ({filename_stem}.json) tem que ser igual ao id ({post_id})")

    video = raw.get("video")
    if not isinstance(video, str) or not VIDEO_PATTERN.match(video):
        errors.append("`video` ausente ou inválido (caminho relativo dentro da branch media, terminando em .mp4)")

    publish_at = raw.get("publish_at")
    try:
        if not isinstance(publish_at, str):
            raise ValueError
        parse_time(publish_at)
        if not re.search(r"(Z|[+-]\d{2}:?\d{2})$", publish_at):
            errors.append("`publish_at` precisa ter fuso, ex.: 2026-12-01T19:07:00-03:00")
    except ValueError:
        errors.append("`publish_at` ausente ou fora do formato ISO 8601")

    duration = raw.get("duration_s")
    long_video = (raw.get("youtube") or {}).get("kind") == "long"
    max_dur = 3600 if long_video else 180
    if duration is not None and not (isinstance(duration, (int, float)) and 3 <= duration <= max_dur):
        errors.append(f"`duration_s` deve ser um número entre 3 e {max_dur} (segundos)")
    ig_on = bool(raw.get("instagram")) and (raw.get("instagram") or {}).get("enabled", True) is not False
    if long_video and ig_on:
        errors.append("vídeo longo (youtube.kind = long) não vai para o Instagram: use \"instagram\": {\"enabled\": false}")

    networks = [n for n in ("instagram", "youtube", "tiktok") if raw.get(n)]
    if not networks:
        errors.append("nenhuma rede configurada (instagram, youtube ou tiktok)")

    ig = raw.get("instagram")
    if ig and ig.get("enabled", True) is not False:
        caption = ig.get("caption", "")
        if not isinstance(caption, str):
            errors.append("instagram.caption tem que ser texto")
        elif len(caption) > IG_CAPTION_MAX:
            errors.append(f"instagram.caption passou de {IG_CAPTION_MAX} caracteres ({len(caption)})")
        elif caption.count("#") > 30:
            errors.append("instagram.caption tem mais de 30 hashtags")
        trial = ig.get("trial")
        if trial not in (None, "MANUAL", "SS_PERFORMANCE"):
            errors.append("instagram.trial deve ser null, 'MANUAL' ou 'SS_PERFORMANCE'")
        offset = ig.get("thumb_offset_ms")
        if offset is not None and not (isinstance(offset, int) and offset >= 0):
            errors.append("instagram.thumb_offset_ms deve ser inteiro >= 0")

    yt = raw.get("youtube")
    if yt and yt.get("enabled", True) is not False:
        title = yt.get("title")
        if not isinstance(title, str) or not title.strip():
            errors.append("youtube.title é obrigatório")
        else:
            if len(title) > YT_TITLE_MAX:
                errors.append(f"youtube.title passou de {YT_TITLE_MAX} caracteres ({len(title)})")
            if "<" in title or ">" in title:
                errors.append("youtube.title não pode ter < ou >")
        description = yt.get("description", "")
        if not isinstance(description, str):
            errors.append("youtube.description tem que ser texto")
        elif len(description.encode("utf-8")) > YT_DESCRIPTION_MAX:
            errors.append(f"youtube.description passou de {YT_DESCRIPTION_MAX} bytes")
        elif "<" in description or ">" in description:
            errors.append("youtube.description não pode ter < ou >")
        tags = yt.get("tags", [])
        if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
            errors.append("youtube.tags tem que ser uma lista de textos")
        elif sum(len(t) + (2 if " " in t else 0) for t in tags) + max(len(tags) - 1, 0) > YT_TAGS_MAX_CHARS:
            errors.append(f"youtube.tags passou de {YT_TAGS_MAX_CHARS} caracteres somados")
        if yt.get("kind", "short") not in ("short", "long"):
            errors.append("youtube.kind deve ser 'short' (padrão) ou 'long'")
        thumb = yt.get("thumbnail")
        if thumb is not None and not (isinstance(thumb, str) and re.match(r"^[\w./-]+\.(jpg|jpeg|png)$", thumb)):
            errors.append("youtube.thumbnail deve ser um caminho .jpg/.png dentro da branch media")
        playlist = yt.get("playlist")
        if playlist is not None:
            names = [playlist] if isinstance(playlist, str) else playlist
            if not (isinstance(names, list) and names and all(
                    isinstance(n, str) and 0 < len(n.strip()) <= 150 and "<" not in n and ">" not in n for n in names)):
                errors.append("youtube.playlist deve ser o nome da playlist ou uma lista de nomes (até 150 caracteres, sem < >)")
        category = yt.get("category_id", "27")
        if not (isinstance(category, str) and category.isdigit()):
            errors.append("youtube.category_id deve ser texto numérico, ex.: \"27\" (Educação)")

    tt = raw.get("tiktok")
    if tt and tt.get("via", "metricool") != "metricool":
        errors.append("tiktok.via só aceita 'metricool' por enquanto")

    return errors


def load_post(path: Path) -> tuple[Post | None, list[str]]:
    try:
        raw = read_json(path)
    except ValueError as exc:  # json.JSONDecodeError is a ValueError
        return None, [f"JSON inválido: {exc}"]
    if not isinstance(raw, dict):
        return None, ["o arquivo tem que ser um objeto JSON"]
    errors = validate_raw(raw, path.stem)
    if errors:
        return None, errors
    return Post(raw["id"], raw["video"], parse_time(raw["publish_at"]), raw, path), []


def load_queue() -> tuple[list[Post], dict[str, list[str]]]:
    """Load every queue file. Returns valid posts (sorted) and problems per file."""
    posts: list[Post] = []
    problems: dict[str, list[str]] = {}
    if not config.QUEUE_DIR.exists():
        return posts, problems
    for path in sorted(config.QUEUE_DIR.glob("*.json")):
        post, errors = load_post(path)
        if errors:
            problems[path.name] = errors
        elif post:
            posts.append(post)
    posts.sort(key=lambda p: (p.publish_at, p.id))
    return posts, problems


def done_on_direct_networks(post: Post, state: PostState) -> bool:
    return all(
        state.status(n) in FINAL_STATUSES for n in config.DIRECT_NETWORKS if post.enabled(n)
    )
