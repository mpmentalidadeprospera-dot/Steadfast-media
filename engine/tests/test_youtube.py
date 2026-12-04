import json
from types import SimpleNamespace

import pytest
import responses
from googleapiclient.errors import HttpError

from steadfast.errors import AuthError, PermanentError, TransientError
from steadfast.youtube import YouTube, _http_error, iso_duration_seconds


def http_error(status, reason):
    content = json.dumps({"error": {"code": status, "message": reason, "errors": [{"reason": reason}]}}).encode()
    return HttpError(SimpleNamespace(status=status, reason=reason), content)


@pytest.mark.parametrize(
    "status,reason,kind",
    [
        (403, "quotaExceeded", TransientError),
        (403, "uploadLimitExceeded", TransientError),
        (503, "backendError", TransientError),
        (401, "authError", AuthError),
        (403, "forbidden", AuthError),
        (400, "invalidTitle", PermanentError),
    ],
)
def test_http_error_mapping(status, reason, kind):
    assert isinstance(_http_error(http_error(status, reason)), kind)


def test_iso_duration():
    assert iso_duration_seconds("PT22S") == 22
    assert iso_duration_seconds("PT1M5S") == 65
    assert iso_duration_seconds("P0D") == 0
    assert iso_duration_seconds(None) is None


class Req:
    def __init__(self, result):
        self.result = result

    def execute(self, num_retries=0):
        return self.result


class FakeData:
    def __init__(self, uploads):
        self.uploads = uploads
        self.inserted = []
        self.privacy_back = "public"

    def channels(self):
        return SimpleNamespace(
            list=lambda **kw: Req(
                {"items": [{"id": "UC1", "snippet": {"title": "The Steadfast"}, "statistics": {"subscriberCount": "12"},
                            "contentDetails": {"relatedPlaylists": {"uploads": "UU1"}}}]}
            )
        )

    def playlistItems(self):
        items = [{"contentDetails": {"videoId": v["id"], "videoPublishedAt": v["publishedAt"]}} for v in self.uploads]
        return SimpleNamespace(list=lambda **kw: Req({"items": items}))

    def videos(self):
        data = self

        class Videos:
            def list(self, **kw):
                return Req({"items": [
                    {"id": v["id"], "snippet": {"title": v["title"], "publishedAt": v["publishedAt"]},
                     "statistics": {"viewCount": "5"}, "contentDetails": {"duration": "PT20S"}, "status": {"privacyStatus": "public"}}
                    for v in data.uploads
                ]})

            def insert(self, **kw):
                data.inserted.append(kw)
                return SimpleNamespace(next_chunk=lambda num_retries=0: (None, {"id": "NEW1", "status": {"privacyStatus": data.privacy_back}}))

        return Videos()


@responses.activate
def test_upload(monkeypatch):
    monkeypatch.setenv("ENGINE_NOW", "2026-12-01T22:10:00Z")
    responses.get("https://v/x.mp4", body=b"0" * 20000, content_type="video/mp4")
    data = FakeData(uploads=[])
    yt = YouTube("id", "secret", "refresh", data_service=data)
    result = yt.upload("https://v/x.mp4", {"title": "Title", "description": "d", "tags": ["a"]})
    assert result["video_id"] == "NEW1"
    body = data.inserted[0]["body"]
    assert body["snippet"]["categoryId"] == "27"
    assert body["status"]["privacyStatus"] == "public"
    assert body["status"]["selfDeclaredMadeForKids"] is False


def test_upload_skips_duplicate_title(monkeypatch):
    monkeypatch.setenv("ENGINE_NOW", "2026-12-01T22:10:00Z")
    data = FakeData(uploads=[{"id": "OLD1", "title": "Title", "publishedAt": "2026-12-01T22:00:00Z"}])
    yt = YouTube("id", "secret", "refresh", data_service=data)
    result = yt.upload("https://v/x.mp4", {"title": "Title"})
    assert result["video_id"] == "OLD1"
    assert data.inserted == []


@responses.activate
def test_download_404_is_transient():
    responses.get("https://v/missing.mp4", status=404)
    yt = YouTube("id", "secret", "refresh", data_service=FakeData([]))
    with pytest.raises(TransientError):
        yt.download("https://v/missing.mp4")


@responses.activate
def test_upload_flags_privacy_lock(monkeypatch):
    monkeypatch.setenv("ENGINE_NOW", "2026-12-01T22:10:00Z")
    responses.get("https://v/x.mp4", body=b"0" * 20000, content_type="video/mp4")
    data = FakeData(uploads=[])
    data.privacy_back = "private"
    result = YouTube("id", "secret", "refresh", data_service=data).upload("https://v/x.mp4", {"title": "T"})
    assert result["privacy_mismatch"] == "pedido public, ficou private"


def test_long_video_gets_watch_link_and_thumbnail_warning_does_not_fail(monkeypatch):
    from steadfast.youtube import YouTube

    assert YouTube.watch_url("abc", {"kind": "long"}) == "https://www.youtube.com/watch?v=abc"
    assert YouTube.watch_url("abc", {}) == "https://youtube.com/shorts/abc"


def test_long_video_validation():
    from steadfast.posts import validate_raw

    base = {"id": "long01", "video": "2026-12/long01.mp4", "publish_at": "2026-12-04T10:00:00-03:00", "duration_s": 571,
            "youtube": {"title": "T", "kind": "long", "thumbnail": "2026-12/x.jpg"}, "instagram": {"enabled": False}}
    assert validate_raw(base, "long01") == []
    short = dict(base, youtube={"title": "T"})
    assert any("entre 3 e 180" in e for e in validate_raw(short, "long01"))
    with_ig = dict(base, instagram={"caption": "hi"})
    assert any("não vai para o Instagram" in e for e in validate_raw(with_ig, "long01"))
