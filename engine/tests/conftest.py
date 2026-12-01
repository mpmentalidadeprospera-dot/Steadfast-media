import json
import sys
from pathlib import Path

import pytest

ENGINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ENGINE))

from steadfast import config, metrics  # noqa: E402


@pytest.fixture
def engine_tmp(tmp_path, monkeypatch):
    """Point every engine path at a temporary folder and silence GitHub integration."""
    queue = tmp_path / "queue"
    state = tmp_path / "state"
    data = tmp_path / "data"
    for p in (queue, state / "posts", data):
        p.mkdir(parents=True)
    monkeypatch.setattr(config, "QUEUE_DIR", queue)
    monkeypatch.setattr(config, "STATE_DIR", state)
    monkeypatch.setattr(config, "POST_STATE_DIR", state / "posts")
    monkeypatch.setattr(config, "DATA_DIR", data)
    monkeypatch.setattr(config, "PAUSE_FILE", tmp_path / "PAUSE")
    monkeypatch.setattr(config, "IG_POLL_INTERVAL_S", 0)
    monkeypatch.setattr(metrics, "DATA", data)
    for var in ("GITHUB_TOKEN", "GITHUB_ACTIONS", "GITHUB_STEP_SUMMARY", "GITHUB_OUTPUT", "MEDIA_BASE_URL",
                "IG_USER_ID", "IG_LOGIN_MODE", "IG_ACCESS_TOKEN"):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setenv("GITHUB_REPOSITORY", "mpmentalidadeprospera-dot/Steadfast-media")
    return tmp_path


def make_post(queue_dir: Path, post_id: str, publish_at: str, **overrides) -> dict:
    raw = {
        "id": post_id,
        "video": f"2026-12/{post_id}.mp4",
        "duration_s": 22,
        "publish_at": publish_at,
        "theme": "discipline",
        "format": "light-painting",
        "hook": "You are not tired.",
        "instagram": {"caption": "Line one\nLine two"},
        "youtube": {"title": "You are not tired", "description": "desc", "tags": ["stoicism"]},
        "tiktok": {"via": "metricool"},
    }
    raw.update(overrides)
    (queue_dir / f"{post_id}.json").write_text(json.dumps(raw), encoding="utf-8")
    return raw
