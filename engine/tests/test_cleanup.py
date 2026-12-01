from conftest import make_post

import cleanup_media
from steadfast import config
from steadfast.posts import load_state


def test_cleanup_only_removes_old_finished_videos(engine_tmp, monkeypatch, tmp_path):
    monkeypatch.setenv("ENGINE_NOW", "2026-12-20T12:00:00Z")
    media = tmp_path / "media"
    for rel in ("2026-12/old-done.mp4", "2026-12/old-pending.mp4", "2026-12/recent-done.mp4", "2026-12/unknown.mp4", "_teste/teste_motor.mp4"):
        (media / rel).parent.mkdir(parents=True, exist_ok=True)
        (media / rel).write_bytes(b"x")
    make_post(config.QUEUE_DIR, "old-done", "2026-12-01T19:00:00-03:00")
    make_post(config.QUEUE_DIR, "old-pending", "2026-12-01T19:00:00-03:00")
    make_post(config.QUEUE_DIR, "recent-done", "2026-12-15T19:00:00-03:00")
    for pid in ("old-done", "recent-done"):
        st = load_state(pid)
        st.network("instagram")["status"] = "published"
        st.network("youtube")["status"] = "failed"
        st.save()
    st = load_state("old-pending")
    st.network("instagram")["status"] = "published"
    st.save()

    cleanup_media.main(["--media-dir", str(media)])
    remaining = sorted(p.relative_to(media).as_posix() for p in media.rglob("*.mp4"))
    assert remaining == ["2026-12/old-pending.mp4", "2026-12/recent-done.mp4", "2026-12/unknown.mp4", "_teste/teste_motor.mp4"]
