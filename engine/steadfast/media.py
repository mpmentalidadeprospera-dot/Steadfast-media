"""Checks on the public video URLs served by GitHub Pages."""

from __future__ import annotations

import requests

from .errors import PermanentError, TransientError


def check_media_url(url: str) -> dict:
    """Make sure the video is reachable and served as a video before Instagram fetches it."""
    try:
        resp = requests.head(url, allow_redirects=True, timeout=30)
    except requests.RequestException as exc:
        raise TransientError(f"Não consegui acessar {url}: {exc}") from exc
    if resp.status_code == 404:
        raise TransientError(
            f"O vídeo ainda não está no ar ({url} deu 404). Ou o GitHub Pages está atualizando, "
            "ou o arquivo não foi enviado para a branch media."
        )
    if not resp.ok:
        raise TransientError(f"O endereço do vídeo respondeu {resp.status_code}: {url}")
    content_type = resp.headers.get("Content-Type", "")
    size = int(resp.headers.get("Content-Length") or 0)
    if not content_type.startswith("video/"):
        raise PermanentError(
            f"O endereço do vídeo responde '{content_type or 'sem tipo'}' em vez de vídeo. "
            "Confira se o GitHub Pages está ligado na branch media."
        )
    if size and size > 300 * 1024 * 1024:
        raise PermanentError("O vídeo passa de 300 MB, o máximo que o Instagram aceita para reels.")
    return {"content_type": content_type, "size": size}
