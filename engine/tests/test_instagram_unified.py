"""Unified login: system-user token (EAA…), graph.facebook.com, account id from IG_USER_ID."""

import pytest
import responses

from steadfast import config
from steadfast.errors import PermanentError
from steadfast.instagram import Instagram

F = config.IG_GRAPH_UNIFIED


def test_mode_follows_the_token(monkeypatch):
    assert config.ig_mode("IGAAxyz") == "instagram"
    assert config.ig_mode("EAAxyz") == "unified"
    monkeypatch.setenv("IG_LOGIN_MODE", "instagram")
    assert config.ig_mode("EAAxyz") == "instagram"


@responses.activate
def test_unified_publish_flow_uses_facebook_host_and_account_id(engine_tmp, monkeypatch):
    monkeypatch.setenv("IG_USER_ID", "17841400000000001")
    responses.post(f"{F}/17841400000000001/media", json={"id": "C1"})
    responses.get(f"{F}/C1", json={"status_code": "FINISHED"})
    responses.post(f"{F}/17841400000000001/media_publish", json={"id": "M1"})
    responses.get(f"{F}/M1", json={"id": "M1", "permalink": "https://instagram.com/reel/x", "timestamp": "2026-12-01T22:07:10+0000"})
    ig = Instagram("EAAsystemuser")
    assert ig.mode == "unified" and not ig.token_expires
    result = ig.publish_reel("https://v/x.mp4", {"caption": "hi"}, {})
    assert result["media_id"] == "M1"
    assert all(c.request.url.startswith(F) for c in responses.calls)


@responses.activate
def test_unified_me_reads_the_account(engine_tmp, monkeypatch):
    monkeypatch.setenv("IG_USER_ID", "1784")
    responses.get(f"{F}/1784", json={"id": "1784", "username": "thesteadfast.co", "followers_count": 120})
    me = Instagram("EAAx").me()
    assert me["username"] == "thesteadfast.co"
    assert "account_type" not in responses.calls[0].request.url


@responses.activate
def test_unified_discovers_account_when_id_missing(engine_tmp):
    responses.get(f"{F}/me/assigned_instagram_accounts", status=400, json={"error": {"code": 100, "message": "nope"}})
    responses.get(f"{F}/me/accounts", json={"data": [{"instagram_business_account": {"id": "1799", "username": "thesteadfast.co"}}]})
    assert Instagram("EAAx").user_id == "1799"


@responses.activate
def test_unified_without_id_says_what_to_do(engine_tmp):
    responses.get(f"{F}/me/assigned_instagram_accounts", status=400, json={"error": {"code": 100, "message": "nope"}})
    responses.get(f"{F}/me/accounts", json={"data": []})
    with pytest.raises(PermanentError) as info:
        Instagram("EAAx").user_id
    assert "IG_USER_ID" in str(info.value)


@responses.activate
def test_refresh_job_only_checks_unified_token(engine_tmp, monkeypatch, capsys):
    import refresh_ig_token

    monkeypatch.setenv("IG_ACCESS_TOKEN", "EAAx")
    monkeypatch.setenv("IG_USER_ID", "1784")
    responses.get(f"{F}/1784", json={"id": "1784", "username": "thesteadfast.co"})
    assert refresh_ig_token.main() == 0
    assert not any("refresh_access_token" in c.request.url for c in responses.calls)
    assert "não vence" in capsys.readouterr().out
