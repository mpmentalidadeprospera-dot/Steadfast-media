"""Paths, constants and settings shared by every engine script.

Everything that can change without touching code comes from environment
variables (GitHub Actions secrets and variables), so the same code runs in
Actions, in a Claude session, and in the tests.
"""

from __future__ import annotations

import os
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent.parent
REPO_DIR = ENGINE_DIR.parent
QUEUE_DIR = ENGINE_DIR / "queue"
STATE_DIR = ENGINE_DIR / "state"
POST_STATE_DIR = STATE_DIR / "posts"
DATA_DIR = ENGINE_DIR / "data"
PAUSE_FILE = ENGINE_DIR / "PAUSE"

TIMEZONE = "America/Sao_Paulo"

# Networks the engine publishes to directly. TikTok goes through Metricool.
DIRECT_NETWORKS = ("instagram", "youtube")

# Publishing behaviour
MAX_ATTEMPTS = int(os.getenv("ENGINE_MAX_ATTEMPTS", "4"))
MAX_PUBLISH_PER_RUN = int(os.getenv("ENGINE_MAX_PER_RUN", "2"))
IG_POLL_TIMEOUT_S = int(os.getenv("ENGINE_IG_POLL_TIMEOUT", "300"))
IG_POLL_INTERVAL_S = int(os.getenv("ENGINE_IG_POLL_INTERVAL", "15"))
IG_CONTAINER_MAX_AGE_H = 22  # containers expire after 24 h; stay under it

# Media cleanup: delete a video from the media branch this many days after
# its publish date, once every direct network is done with it.
KEEP_MEDIA_DAYS = int(os.getenv("ENGINE_KEEP_MEDIA_DAYS", "10"))

# Metrics window
METRICS_LOOKBACK_DAYS = int(os.getenv("ENGINE_METRICS_LOOKBACK_DAYS", "90"))
RETENTION_LOOKBACK_DAYS = int(os.getenv("ENGINE_RETENTION_LOOKBACK_DAYS", "21"))

IG_API_VERSION = os.getenv("IG_API_VERSION", "v25.0")
# Two ways Meta hands out Instagram access:
#  - "unified": Unified login (the only option for apps created since late Oct 2026).
#    A business-portfolio system-user token (starts with "EAA"), never expires,
#    called on graph.facebook.com with the Instagram account id (IG_USER_ID).
#  - "instagram": the older Instagram login. An Instagram user token (starts with
#    "IG"), valid 60 days and renewed weekly, called on graph.instagram.com.
IG_GRAPH_UNIFIED = f"https://graph.facebook.com/{IG_API_VERSION}"
IG_GRAPH = f"https://graph.instagram.com/{IG_API_VERSION}"
IG_REFRESH_URL = "https://graph.instagram.com/refresh_access_token"


def ig_mode(token: str | None = None) -> str:
    forced = os.getenv("IG_LOGIN_MODE", "").strip().lower()
    if forced in ("unified", "instagram"):
        return forced
    token = token if token is not None else (secret("IG_ACCESS_TOKEN") or "")
    return "instagram" if token.startswith("IG") else "unified"

# Scopes the refresh token should be minted with (OAuth Playground). The engine does not request
# them on refresh (see youtube.py); "youtube" is needed only to put long videos in playlists.
YT_SCOPES = [
    "https://www.googleapis.com/auth/youtube",
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
    "https://www.googleapis.com/auth/yt-analytics.readonly",
]
YT_TOKEN_URI = "https://oauth2.googleapis.com/token"

TEST_VIDEO_PATH = "_teste/teste_motor.mp4"

DEFAULT_REPOSITORY = "mpmentalidadeprospera-dot/Steadfast-media"


def repository() -> str:
    return os.getenv("GITHUB_REPOSITORY") or DEFAULT_REPOSITORY


def media_base_url() -> str:
    """Base URL where the `media` branch is served by GitHub Pages.

    Instagram fetches the video from this URL, so it has to answer with a
    real video content-type. GitHub Pages does; raw.githubusercontent.com
    answers application/octet-stream, which is why it is not used here.
    """
    explicit = os.getenv("MEDIA_BASE_URL", "").strip()
    if explicit:
        return explicit.rstrip("/")
    owner, name = repository().split("/", 1)
    return f"https://{owner.lower()}.github.io/{name}"


def media_url(relative_path: str) -> str:
    return f"{media_base_url()}/{relative_path.lstrip('/')}"


def secret(name: str) -> str | None:
    value = os.getenv(name, "").strip()
    return value or None


def instagram_configured() -> bool:
    return secret("IG_ACCESS_TOKEN") is not None


def youtube_configured() -> bool:
    return all(secret(n) for n in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"))
