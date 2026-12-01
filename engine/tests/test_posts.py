from conftest import make_post

from steadfast import config
from steadfast.posts import load_queue, load_state, validate_raw


def test_valid_post_loads(engine_tmp):
    make_post(config.QUEUE_DIR, "2026-12-01_reel27", "2026-12-01T19:07:00-03:00")
    posts, problems = load_queue()
    assert problems == {}
    assert len(posts) == 1
    post = posts[0]
    assert post.publish_at.isoformat() == "2026-12-01T22:07:00+00:00"
    assert post.video_url == "https://mpmentalidadeprospera-dot.github.io/Steadfast-media/2026-12/2026-12-01_reel27.mp4"
    assert post.enabled("instagram") and post.enabled("youtube") and post.enabled("tiktok")


def test_media_base_url_override(engine_tmp, monkeypatch):
    monkeypatch.setenv("MEDIA_BASE_URL", "https://cdn.example.com/x/")
    assert config.media_url("a/b.mp4") == "https://cdn.example.com/x/a/b.mp4"


def test_filename_must_match_id(engine_tmp):
    raw = make_post(config.QUEUE_DIR, "2026-12-01_reel27", "2026-12-01T19:07:00-03:00")
    (config.QUEUE_DIR / "2026-12-01_reel27.json").rename(config.QUEUE_DIR / "other.json")
    posts, problems = load_queue()
    assert posts == []
    assert "other.json" in problems
    assert any("nome do arquivo" in e for e in problems["other.json"])
    assert raw["id"] == "2026-12-01_reel27"


def test_validation_catches_common_mistakes():
    raw = {
        "id": "Bad ID!",
        "video": "x.gif",
        "publish_at": "2026-12-01T19:07:00",
        "instagram": {"caption": "#" * 31, "trial": "MAYBE"},
        "youtube": {"title": "x" * 101 + "<", "tags": ["a"] * 300, "category_id": 27},
    }
    errors = " | ".join(validate_raw(raw))
    for fragment in ("`id`", "`video`", "fuso", "hashtags", "trial", "youtube.title passou", "< ou >", "tags", "category_id"):
        assert fragment in errors, fragment


def test_network_can_be_disabled(engine_tmp):
    make_post(
        config.QUEUE_DIR,
        "2026-12-02_reel28",
        "2026-12-02T19:07:00-03:00",
        youtube={"enabled": False, "title": "t"},
    )
    posts, _ = load_queue()
    assert not posts[0].enabled("youtube")


def test_queue_sorted_by_time(engine_tmp):
    make_post(config.QUEUE_DIR, "b-post", "2026-12-03T10:00:00-03:00")
    make_post(config.QUEUE_DIR, "a-post", "2026-12-04T10:00:00-03:00")
    make_post(config.QUEUE_DIR, "c-post", "2026-12-01T10:00:00-03:00")
    posts, _ = load_queue()
    assert [p.id for p in posts] == ["c-post", "b-post", "a-post"]


def test_state_roundtrip(engine_tmp):
    state = load_state("abc")
    state.network("instagram")["status"] = "published"
    state.save()
    again = load_state("abc")
    assert again.status("instagram") == "published"
    assert again.status("youtube") == "pending"
