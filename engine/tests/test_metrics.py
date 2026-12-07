import json

from steadfast import metrics as metrics_mod  # noqa: E402
import csv

from conftest import make_post

from steadfast import config
from steadfast.metrics import snapshot, unified_rows, write_report, write_unified
from steadfast.posts import load_state
from steadfast.util import write_json


def seed(engine_tmp):
    make_post(config.QUEUE_DIR, "2026-12-01_reel27", "2026-12-01T19:07:00-03:00")
    st = load_state("2026-12-01_reel27")
    st.network("instagram").update({"status": "published", "media_id": "M1"})
    st.network("youtube").update({"status": "published", "video_id": "V1"})
    st.save()
    data = config.DATA_DIR
    write_json(
        data / "instagram" / "posts.json",
        {
            "collected_at": "2026-12-02T09:23:00Z",
            "posts": [
                {
                    "id": "M1",
                    "published_at": "2026-12-01T22:07:10+0000",
                    "type": "REELS",
                    "caption": "You are not tired.\nmore",
                    "permalink": "https://instagram.com/reel/x",
                    "insights": {"views": 1000, "reach": 800, "likes": 50, "comments": 5, "shares": 20, "saved": 25,
                                 "ig_reels_avg_watch_time": 11000, "reels_skip_rate": 0.4},
                }
            ],
        },
    )
    write_json(
        data / "youtube" / "posts.json",
        {
            "collected_at": "2026-12-02T09:23:00Z",
            "videos": [
                {"id": "V1", "title": "You are not tired", "published_at": "2026-12-01T22:08:00Z", "duration_s": 22,
                 "analytics": {"views": 400, "engagedViews": 300, "averageViewDuration": 15, "averageViewPercentage": 68.2,
                               "likes": 10, "comments": 1, "shares": 4, "subscribersGained": 6, "subscribersLost": 1}}
            ],
        },
    )
    write_json(
        data / "tiktok" / "posts.json",
        {
            "collected_at": "2026-12-02T10:00:00Z",
            "posts": [
                {"post_key": "2026-12-01_reel27", "id": "T1", "url": "https://tiktok.com/@x/video/1", "published_local": "2026-12-01 19:30",
                 "description": "You are not tired", "duration_s": 22, "views": 2000, "likes": 100, "comments": 3, "shares": 30,
                 "reach": 1800, "full_video_watched_rate": 0.21, "avg_watch_s": 9.5}
            ],
        },
    )
    write_json(data / "youtube" / "retention" / "V1.json",
               [{"elapsedVideoTimeRatio": 0.01, "audienceWatchRatio": 1.18},
                {"elapsedVideoTimeRatio": 0.5, "audienceWatchRatio": 0.7},
                {"elapsedVideoTimeRatio": 1.0, "audienceWatchRatio": 0.41}])
    write_json(data / "instagram" / "followers_daily.json", {"2026-11-24": {"followers": 100}, "2026-12-02": {"followers": 130}})


def test_unified_rows(engine_tmp, monkeypatch):
    monkeypatch.setenv("ENGINE_NOW", "2026-12-02T12:00:00Z")
    seed(engine_tmp)
    rows = {r["network"]: r for r in unified_rows()}
    ig, yt, tt = rows["instagram"], rows["youtube"], rows["tiktok"]
    assert ig["post_key"] == yt["post_key"] == tt["post_key"] == "2026-12-01_reel27"
    assert ig["theme"] == "discipline" and ig["format"] == "light-painting"
    assert ig["avg_watch_s"] == 11.0 and ig["watch_pct"] == 50.0
    assert ig["hook_pct"] == 60.0
    assert ig["engagement_pct"] == 10.0 and ig["share_pct"] == 2.0 and ig["save_pct"] == 2.5
    assert ig["published_local"] == "2026-12-01 19:07"
    assert yt["hook_pct"] == 75.0 and yt["watch_pct"] == 68.2 and yt["followers_gained"] == 5
    assert tt["full_watch_pct"] == 21.0 and tt["share_pct"] == 1.5
    assert yt["full_watch_pct"] == 41.0 and yt["rewatch_pct"] == 18.0
    assert ig["rewatch_pct"] is None


def test_write_outputs(engine_tmp, monkeypatch):
    monkeypatch.setenv("ENGINE_NOW", "2026-12-02T12:00:00Z")
    seed(engine_tmp)
    rows = unified_rows()
    write_unified(rows)
    snapshot(rows)
    report = write_report(rows)
    with (config.DATA_DIR / "unified" / "posts.csv").open() as fh:
        table = list(csv.DictReader(fh))
    assert len(table) == 3
    assert (config.DATA_DIR / "history" / "2026" / "12-02.json").exists()
    assert "+30 em 7 dias" in report
    assert "| instagram | 1 | 1k |" in report
    assert (config.DATA_DIR / "RELATORIO.md").exists()


def test_unify_without_any_data(engine_tmp):
    rows = unified_rows()
    write_unified(rows)
    assert rows == []
    assert "sem dados ainda" in write_report(rows)


class FakeReachYT:
    def __init__(self, rows, read, note="", fail=None):
        self.rows, self.read, self.note, self.fail = rows, read, note, fail
        self.asked_done = None

    def reach_rows(self, done):
        self.asked_done = set(done)
        if self.fail:
            raise self.fail
        return self.rows, self.read, self.note


def test_reach_is_stored_and_shown_for_long_videos(engine_tmp, monkeypatch):
    from steadfast.util import write_json

    monkeypatch.setenv("ENGINE_NOW", "2026-12-07T12:00:00Z")
    data = config.DATA_DIR
    write_json(data / "youtube" / "posts.json", {"videos": [
        {"id": "LONG1", "title": "The 3 Rules", "published_at": "2026-12-04T13:07:56Z", "duration_s": 579,
         "analytics": {"views": 139, "averageViewDuration": 137, "averageViewPercentage": 23.8, "subscribersGained": 1},
         "traffic_sources": {"RELATED_VIDEO": 129, "YT_SEARCH": 10}},
        {"id": "SHORT1", "title": "Rep 07", "published_at": "2026-12-06T13:03:00Z", "duration_s": 19},
    ]})
    rows = [
        {"date": "20261204", "channel_id": "UC1", "video_id": "LONG1", "video_thumbnail_impressions": "1000",
         "video_thumbnail_impressions_ctr": "0.05"},
        {"date": "20261205", "channel_id": "UC1", "video_id": "LONG1", "video_thumbnail_impressions": "1000",
         "video_thumbnail_impressions_ctr": "0.03"},
    ]
    metrics_mod.collect_reach(FakeReachYT(rows, ["R1", "R2"]))
    impressions, ctr = metrics_mod.reach_totals("LONG1")
    assert impressions == 2000 and abs(ctr - 4.0) < 1e-9

    yt = FakeReachYT([], [])
    metrics_mod.collect_reach(yt)
    assert yt.asked_done == {"R1", "R2"}

    text = metrics_mod.write_report([])
    assert "## Vídeos longos (YouTube)" in text
    assert "2k | 4.0% | 2:17 | 24% | 1 | sugeridos 93%, busca 7% |" in text
    assert "Rep 07" not in text.split("## Vídeos longos")[1]


def test_reach_failure_never_breaks_collection(engine_tmp):
    from steadfast.errors import AuthError

    metrics_mod.collect_reach(FakeReachYT([], [], fail=AuthError("YouTube (403): accessNotConfigured")))
    reach = json.loads((config.DATA_DIR / "youtube" / "reach.json").read_text())
    assert "accessNotConfigured" in reach["note"]
