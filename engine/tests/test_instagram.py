import json

import pytest
import responses

from steadfast import config
from steadfast.errors import AuthError, PermanentError, StillProcessing, TransientError
from steadfast.instagram import Instagram, refresh_token

G = config.IG_GRAPH


def _me():
    responses.get(f"{G}/me", json={"user_id": "1784", "username": "thesteadfast.co", "account_type": "BUSINESS"})


@responses.activate
def test_full_publish_flow(engine_tmp):
    _me()
    responses.post(f"{G}/1784/media", json={"id": "C1"})
    responses.get(f"{G}/C1", json={"status_code": "IN_PROGRESS"})
    responses.get(f"{G}/C1", json={"status_code": "FINISHED"})
    responses.post(f"{G}/1784/media_publish", json={"id": "M1"})
    responses.get(f"{G}/M1", json={"id": "M1", "permalink": "https://instagram.com/reel/x", "timestamp": "2026-12-01T22:07:10+0000"})
    state = {}
    result = Instagram("IGtok").publish_reel("https://v/x.mp4", {"caption": "hi", "thumb_offset_ms": 1500, "trial": "SS_PERFORMANCE"}, state)
    assert result == {"media_id": "M1", "permalink": "https://instagram.com/reel/x", "published_at": "2026-12-01T22:07:10Z"}
    create = [c for c in responses.calls if c.request.url.startswith(f"{G}/1784/media?")][0]
    body = create.request.body
    assert "media_type=REELS" in body and "thumb_offset=1500" in body and "trial_params" in body
    assert "share_to_feed=true" in body
    assert state["container_id"] == "C1"


@responses.activate
def test_still_processing_keeps_container(engine_tmp, monkeypatch):
    monkeypatch.setattr(config, "IG_POLL_TIMEOUT_S", 0)
    _me()
    responses.post(f"{G}/1784/media", json={"id": "C2"})
    responses.get(f"{G}/C2", json={"status_code": "IN_PROGRESS"})
    state = {}
    with pytest.raises(StillProcessing):
        Instagram("IGtok").publish_reel("https://v/x.mp4", {"caption": "hi"}, state)
    assert state["container_id"] == "C2"


@responses.activate
def test_resume_existing_container(engine_tmp, monkeypatch):
    monkeypatch.setenv("ENGINE_NOW", "2026-12-01T23:00:00Z")
    _me()
    responses.get(f"{G}/C3", json={"status_code": "FINISHED"})
    responses.post(f"{G}/1784/media_publish", json={"id": "M3"})
    responses.get(f"{G}/M3", json={"id": "M3", "permalink": "p", "timestamp": "2026-12-01T23:00:00+0000"})
    state = {"container_id": "C3", "container_created_at": "2026-12-01T22:30:00Z"}
    Instagram("IGtok").publish_reel("https://v/x.mp4", {"caption": "hi"}, state)
    assert not any(c.request.url.startswith(f"{G}/1784/media?") for c in responses.calls)


@responses.activate
def test_container_error_is_permanent(engine_tmp):
    _me()
    responses.post(f"{G}/1784/media", json={"id": "C4"})
    responses.get(f"{G}/C4", json={"status_code": "ERROR", "status": "Error: Media upload has failed with error code 2207026"})
    with pytest.raises(PermanentError, match="2207026"):
        Instagram("IGtok").publish_reel("https://v/x.mp4", {"caption": "hi"}, {})


@responses.activate
def test_published_container_is_found_not_duplicated(engine_tmp, monkeypatch):
    monkeypatch.setenv("ENGINE_NOW", "2026-12-01T23:00:00Z")
    _me()
    responses.get(f"{G}/C5", json={"status_code": "PUBLISHED"})
    responses.get(
        f"{G}/1784/media",
        json={"data": [{"id": "M5", "caption": "My caption here", "timestamp": "2026-12-01T22:10:00+0000"}]},
    )
    responses.get(f"{G}/M5", json={"id": "M5", "permalink": "p5", "timestamp": "2026-12-01T22:10:00+0000"})
    state = {"container_id": "C5", "container_created_at": "2026-12-01T22:00:00Z"}
    result = Instagram("IGtok").publish_reel("https://v/x.mp4", {"caption": "My caption here"}, state)
    assert result["media_id"] == "M5"
    assert not any("media_publish" in c.request.url for c in responses.calls)


@pytest.mark.parametrize(
    "status,payload,kind",
    [
        (400, {"error": {"code": 190, "message": "Invalid OAuth access token"}}, AuthError),
        (400, {"error": {"code": 4, "message": "Application request limit reached"}}, TransientError),
        (500, {"error": {"code": 2, "message": "Service temporarily unavailable"}}, TransientError),
        (400, {"error": {"code": 100, "message": "Invalid parameter", "is_transient": False}}, PermanentError),
        (400, {"error": {"code": 100, "message": "x", "is_transient": True}}, TransientError),
    ],
)
@responses.activate
def test_error_classification(engine_tmp, status, payload, kind):
    responses.get(f"{G}/me", json=payload, status=status)
    with pytest.raises(kind):
        Instagram("IGtok").me()


@responses.activate
def test_insights_fall_back_one_by_one(engine_tmp):
    responses.get(f"{G}/M1/insights", json={"error": {"code": 100, "message": "metric not supported"}}, status=400)

    def by_metric(request):
        metric = request.params["metric"]
        if metric == "reels_skip_rate":
            return 400, {}, json.dumps({"error": {"code": 100, "message": "nope"}})
        return 200, {}, json.dumps({"data": [{"name": metric, "values": [{"value": 7}]}]})

    responses.add_callback(responses.GET, f"{G}/M1/insights", callback=by_metric)
    result = Instagram("IGtok").media_insights({"id": "M1", "media_product_type": "REELS"})
    assert result["views"] == 7
    assert result["reels_skip_rate"] is None


@responses.activate
def test_account_breakdowns_flattened(engine_tmp):
    _me()

    def handler(request):
        p = request.params
        if p.get("breakdown") == "follower_type":
            data = {
                "data": [
                    {
                        "name": "views",
                        "total_value": {
                            "value": 100,
                            "breakdowns": [
                                {"dimension_keys": ["follower_type"], "results": [
                                    {"dimension_values": ["FOLLOWER"], "value": 30},
                                    {"dimension_values": ["NON_FOLLOWER"], "value": 70},
                                ]}
                            ],
                        },
                    }
                ]
            }
            return 200, {}, json.dumps(data)
        if p.get("breakdown"):
            return 400, {}, json.dumps({"error": {"code": 100, "message": "needs 100 followers"}})
        metrics = p["metric"].split(",")
        return 200, {}, json.dumps({"data": [{"name": m, "total_value": {"value": 5}} for m in metrics]})

    responses.add_callback(responses.GET, f"{G}/1784/insights", callback=handler)
    result = Instagram("IGtok").account_insights(1, 2)
    assert result["reach"] == 5
    assert result["views__non_follower"] == 70
    assert "reach__follower" not in result


@responses.activate
def test_refresh_token(engine_tmp):
    responses.get(config.IG_REFRESH_URL, json={"access_token": "new", "token_type": "bearer", "expires_in": 5183944})
    assert refresh_token("old")["access_token"] == "new"


def test_token_never_appears_in_errors_or_issues(engine_tmp, capsys):
    from steadfast.util import open_issue

    token = "IGAAsecret-token-value-123"
    ig = Instagram(token)
    with pytest.raises(TransientError) as info:
        ig.get("https://127.0.0.1:9/v25.0/me")  # connection refused: requests puts the URL in the message
    assert token not in str(info.value)
    assert "***" in str(info.value)
    open_issue("falhou", f"detalhe: {info.value} {token}")
    assert token not in capsys.readouterr().out
