import pytest
from conftest import make_post

import publish
from steadfast import config, instagram, media, youtube
from steadfast.errors import AuthError, PermanentError, StillProcessing, TransientError
from steadfast.posts import load_state


class FakeIG:
    calls = []
    behaviour = "ok"

    def __init__(self, token):
        pass

    def publish_reel(self, url, block, state):
        FakeIG.calls.append(url)
        b = FakeIG.behaviour
        if b == "ok":
            return {"media_id": f"M{len(FakeIG.calls)}", "permalink": "https://instagram.com/reel/x", "published_at": "2026-12-01T22:08:00Z"}
        if b == "processing":
            state["container_id"] = "C9"
            raise StillProcessing("C9")
        if b == "transient":
            raise TransientError("rate limit")
        if b == "permanent":
            raise PermanentError("formato não suportado")
        if b == "auth":
            raise AuthError("token inválido")
        raise AssertionError(b)


class FakeYT:
    calls = []

    @classmethod
    def from_env(cls):
        return cls()

    def upload(self, url, block, thumb_url=None):
        FakeYT.calls.append(url)
        return {"video_id": "V1", "url": "https://youtube.com/shorts/V1", "published_at": "2026-12-01T22:08:00Z"}


@pytest.fixture
def fakes(engine_tmp, monkeypatch):
    FakeIG.calls, FakeYT.calls, FakeIG.behaviour = [], [], "ok"
    monkeypatch.setattr(instagram, "Instagram", FakeIG)
    monkeypatch.setattr(youtube, "YouTube", FakeYT)
    monkeypatch.setattr(media, "check_media_url", lambda url: {"content_type": "video/mp4", "size": 1})
    monkeypatch.setenv("IG_ACCESS_TOKEN", "IGtok")
    monkeypatch.setenv("YT_CLIENT_ID", "id")
    monkeypatch.setenv("YT_CLIENT_SECRET", "secret")
    monkeypatch.setenv("YT_REFRESH_TOKEN", "refresh")
    monkeypatch.setenv("ENGINE_NOW", "2026-12-01T22:10:00Z")
    issues = []
    monkeypatch.setattr(publish, "open_issue", lambda title, body: issues.append(title))
    return issues


def test_only_due_posts_are_published(fakes):
    make_post(config.QUEUE_DIR, "due-post", "2026-12-01T19:07:00-03:00")
    make_post(config.QUEUE_DIR, "future-post", "2026-12-02T19:07:00-03:00")
    publish.run()
    assert FakeIG.calls == ["https://mpmentalidadeprospera-dot.github.io/Steadfast-media/2026-12/due-post.mp4"]
    assert len(FakeYT.calls) == 1
    st = load_state("due-post")
    assert st.status("instagram") == "published" and st.status("youtube") == "published"
    assert st.data["instagram"]["permalink"] == "https://instagram.com/reel/x"
    assert not (config.POST_STATE_DIR / "future-post.json").exists()


def test_published_posts_are_not_repeated(fakes):
    make_post(config.QUEUE_DIR, "due-post", "2026-12-01T19:07:00-03:00")
    publish.run()
    publish.run()
    assert len(FakeIG.calls) == 1 and len(FakeYT.calls) == 1


def test_check_reports_due(fakes, monkeypatch, tmp_path):
    out = tmp_path / "out.txt"
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))
    make_post(config.QUEUE_DIR, "future-post", "2026-12-02T19:07:00-03:00")
    publish.check()
    assert out.read_text().strip() == "due=false"
    make_post(config.QUEUE_DIR, "due-post", "2026-12-01T19:07:00-03:00")
    publish.check()
    assert out.read_text().strip().splitlines()[-1] == "due=true"


def test_transient_failures_retry_then_give_up(fakes, monkeypatch):
    monkeypatch.setattr(config, "MAX_ATTEMPTS", 3)
    FakeIG.behaviour = "transient"
    make_post(config.QUEUE_DIR, "due-post", "2026-12-01T19:07:00-03:00")
    for expected in (1, 2):
        publish.run()
        st = load_state("due-post")
        assert st.data["instagram"]["attempts"] == expected
        assert st.status("instagram") == "pending"
    publish.run()
    st = load_state("due-post")
    assert st.status("instagram") == "failed"
    assert fakes == ["⚠️ Motor: due-post não saiu no Instagram"]
    assert st.status("youtube") == "published"  # YouTube is independent


def test_permanent_failure_stops_immediately(fakes):
    FakeIG.behaviour = "permanent"
    make_post(config.QUEUE_DIR, "due-post", "2026-12-01T19:07:00-03:00")
    publish.run()
    assert load_state("due-post").status("instagram") == "failed"
    assert len(fakes) == 1


def test_auth_error_blocks_network_without_burning_attempts(fakes):
    FakeIG.behaviour = "auth"
    make_post(config.QUEUE_DIR, "post-a", "2026-12-01T18:00:00-03:00")
    make_post(config.QUEUE_DIR, "post-b", "2026-12-01T19:00:00-03:00")
    publish.run()
    assert len(FakeIG.calls) == 1  # second post not even tried
    assert load_state("post-a").data["instagram"]["attempts"] == 0
    assert load_state("post-a").status("instagram") == "pending"
    assert fakes == ["🔑 Motor: acesso ao Instagram precisa de atenção"]


def test_processing_is_resumed_later(fakes):
    FakeIG.behaviour = "processing"
    make_post(config.QUEUE_DIR, "due-post", "2026-12-01T19:07:00-03:00")
    publish.run()
    st = load_state("due-post")
    assert st.status("instagram") == "pending"
    assert st.data["instagram"]["container_id"] == "C9"
    assert st.data["instagram"]["attempts"] == 0
    FakeIG.behaviour = "ok"
    publish.run()
    st = load_state("due-post")
    assert st.status("instagram") == "published"
    assert "container_id" not in st.data["instagram"]


def test_max_per_run(fakes, monkeypatch):
    monkeypatch.setattr(config, "MAX_PUBLISH_PER_RUN", 1)
    make_post(config.QUEUE_DIR, "post-a", "2026-12-01T18:00:00-03:00")
    make_post(config.QUEUE_DIR, "post-b", "2026-12-01T19:00:00-03:00")
    publish.run()
    assert len(FakeIG.calls) == 1
    publish.run()
    assert len(FakeIG.calls) == 2


def test_missing_secrets_wait(fakes, monkeypatch):
    monkeypatch.delenv("YT_REFRESH_TOKEN")
    make_post(config.QUEUE_DIR, "due-post", "2026-12-01T19:07:00-03:00")
    publish.run()
    st = load_state("due-post")
    assert st.status("instagram") == "published"
    assert st.status("youtube") == "pending"
    assert FakeYT.calls == []


def test_pause_file(fakes):
    make_post(config.QUEUE_DIR, "due-post", "2026-12-01T19:07:00-03:00")
    config.PAUSE_FILE.write_text("pausa")
    publish.run()
    assert FakeIG.calls == []


def test_dry_run_publishes_nothing(fakes):
    make_post(config.QUEUE_DIR, "due-post", "2026-12-01T19:07:00-03:00")
    publish.run(dry_run=True)
    assert FakeIG.calls == [] and FakeYT.calls == []


def test_disabled_network_is_skipped(fakes):
    make_post(config.QUEUE_DIR, "ig-only", "2026-12-01T19:07:00-03:00", youtube={"enabled": False, "title": "x"})
    publish.run()
    assert FakeYT.calls == []
    assert load_state("ig-only").status("instagram") == "published"
