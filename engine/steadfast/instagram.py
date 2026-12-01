"""Instagram API, with Unified login (graph.facebook.com) or Instagram login (graph.instagram.com).

The mode is picked from the token (see config.ig_mode); every call below is the
same in both, only the host and the account lookup differ.

Publishing a reel is three calls: create a container from a public video URL,
wait until Instagram has processed it, then publish the container.
Docs: https://developers.facebook.com/docs/instagram-platform/content-publishing/
"""

from __future__ import annotations

import json
import time
from datetime import timedelta
from typing import Any

import requests

from . import config
from .errors import AuthError, PermanentError, StillProcessing, TransientError
from .util import iso, log, parse_time, register_secret, utcnow

TRANSIENT_CODES = {1, 2, 4, 9, 17, 32, 341, 368, 613, -1, -2}
AUTH_CODES = {10, 102, 190, 463, 467} | set(range(200, 300))

REEL_METRICS = [
    "views",
    "reach",
    "likes",
    "comments",
    "shares",
    "saved",
    "reposts",
    "total_interactions",
    "ig_reels_avg_watch_time",
    "ig_reels_video_view_total_time",
    "reels_skip_rate",
]
FEED_METRICS = ["views", "reach", "likes", "comments", "shares", "saved", "total_interactions", "profile_visits", "follows"]

ACCOUNT_TOTAL_METRICS = [
    "reach",
    "views",
    "accounts_engaged",
    "total_interactions",
    "likes",
    "comments",
    "shares",
    "saves",
    "reposts",
    "profile_links_taps",
]


def _raise_for_graph_error(resp: requests.Response) -> None:
    if resp.ok:
        return
    try:
        err = resp.json().get("error", {})
    except ValueError:
        err = {}
    code = err.get("code")
    message = err.get("error_user_msg") or err.get("message") or resp.text[:300]
    detail = json.dumps(err, ensure_ascii=False)[:800] if err else resp.text[:800]
    if resp.status_code >= 500 or err.get("is_transient") or code in TRANSIENT_CODES:
        raise TransientError(f"Instagram (temporário): {message}", detail=detail)
    if resp.status_code in (401, 403) or code in AUTH_CODES:
        raise AuthError(f"Instagram (acesso): {message}", detail=detail)
    raise PermanentError(f"Instagram: {message}", detail=detail)


class Instagram:
    def __init__(self, token: str, session: requests.Session | None = None, user_id: str | None = None):
        register_secret(token)
        self.token = token
        self.http = session or requests.Session()
        self._user: dict[str, Any] | None = None
        self.mode = config.ig_mode(token)
        self.base = config.IG_GRAPH_UNIFIED if self.mode == "unified" else config.IG_GRAPH
        self._user_id = user_id or config.secret("IG_USER_ID")

    @property
    def token_expires(self) -> bool:
        return self.mode == "instagram"

    # ---------------------------------------------------------------- basics

    def _request(self, method: str, path: str, *, params: dict | None = None, data: dict | None = None) -> dict:
        url = path if path.startswith("http") else f"{self.base}/{path.lstrip('/')}"
        params = dict(params or {})
        params["access_token"] = self.token
        try:
            resp = self.http.request(method, url, params=params, data=data, timeout=60)
        except requests.RequestException as exc:
            raise TransientError(f"Instagram fora do ar ou sem rede: {exc}") from exc
        _raise_for_graph_error(resp)
        return resp.json()

    def get(self, path: str, **params: Any) -> dict:
        return self._request("GET", path, params=params)

    def post(self, path: str, **data: Any) -> dict:
        return self._request("POST", path, data=data)

    def me(self) -> dict:
        if self._user is None:
            if self.mode == "unified":
                self._user = self.get(self.user_id, fields="id,username,followers_count,follows_count,media_count")
            else:
                self._user = self.get(
                    "me", fields="user_id,username,account_type,followers_count,follows_count,media_count"
                )
        return self._user

    @property
    def user_id(self) -> str:
        if self.mode == "unified":
            if not self._user_id:
                self._user_id = self.discover_user_id()
            if not self._user_id:
                raise PermanentError(
                    "Falta o número da conta do Instagram: cadastre o secret IG_USER_ID "
                    "(é o número que aparece ao lado da @thesteadfast.co na tela onde você gerou o token)."
                )
            return self._user_id
        user = self.me()
        return str(user.get("user_id") or user["id"])

    def discover_user_id(self) -> str | None:
        """Best effort for Unified login: find the Instagram account this token was given."""
        for path, params in (
            ("me/assigned_instagram_accounts", {"fields": "id,username"}),
            ("me/accounts", {"fields": "instagram_business_account{id,username}"}),
        ):
            try:
                data = self.get(path, **params)
            except (PermanentError, TransientError, AuthError):
                continue
            for item in data.get("data", []):
                account = item.get("instagram_business_account") or item
                if account.get("id"):
                    log(f"  conta do Instagram encontrada: @{account.get('username')} ({account['id']})")
                    return str(account["id"])
        return None

    def publishing_limit(self) -> dict:
        data = self.get(f"{self.user_id}/content_publishing_limit", fields="quota_usage,config")
        return (data.get("data") or [{}])[0]

    # ------------------------------------------------------------ publishing

    def create_reel_container(self, video_url: str, block: dict[str, Any]) -> str:
        data: dict[str, Any] = {
            "media_type": "REELS",
            "video_url": video_url,
            "caption": block.get("caption", ""),
            "share_to_feed": "true" if block.get("share_to_feed", True) else "false",
        }
        if block.get("thumb_offset_ms") is not None:
            data["thumb_offset"] = str(block["thumb_offset_ms"])
        if block.get("cover_url"):
            data["cover_url"] = block["cover_url"]
        if block.get("trial"):
            data["trial_params"] = json.dumps({"graduation_strategy": block["trial"]})
        if block.get("ai_generated"):
            data["is_ai_generated"] = "true"
        result = self.post(f"{self.user_id}/media", **data)
        return str(result["id"])

    def container_status(self, container_id: str) -> tuple[str, str]:
        data = self.get(container_id, fields="status_code,status")
        return data.get("status_code", "UNKNOWN"), data.get("status", "")

    def wait_until_ready(self, container_id: str, timeout_s: int | None = None) -> str:
        """Poll a container. Returns its final status_code or raises StillProcessing."""
        timeout_s = config.IG_POLL_TIMEOUT_S if timeout_s is None else timeout_s
        deadline = time.monotonic() + timeout_s
        while True:
            code, status = self.container_status(container_id)
            if code in ("FINISHED", "PUBLISHED"):
                return code
            if code == "ERROR":
                raise PermanentError(
                    "Instagram recusou o vídeo ao processar. " + (status or ""),
                    detail=f"container {container_id}: {status}",
                )
            if code == "EXPIRED":
                raise TransientError("O container do Instagram expirou; vou criar outro.")
            if time.monotonic() >= deadline:
                raise StillProcessing(container_id)
            time.sleep(config.IG_POLL_INTERVAL_S)

    def publish_container(self, container_id: str) -> str:
        result = self.post(f"{self.user_id}/media_publish", creation_id=container_id)
        return str(result["id"])

    def media_info(self, media_id: str) -> dict:
        return self.get(media_id, fields="id,permalink,timestamp,media_product_type,caption")

    def find_recent_by_caption(self, caption: str, hours: int = 48) -> dict | None:
        """Used when a container says PUBLISHED but we never saw the media id."""
        since = utcnow() - timedelta(hours=hours)
        head = (caption or "").strip()[:60]
        for item in self.recent_media(limit=25):
            ts = item.get("timestamp")
            if ts and parse_time(ts) < since:
                break
            if head and (item.get("caption") or "").strip().startswith(head):
                return item
        return None

    def publish_reel(self, video_url: str, block: dict[str, Any], state: dict[str, Any]) -> dict:
        """Run (or resume) the full publish flow. Mutates `state` as it goes.

        Raises StillProcessing when Instagram needs more time; the container id
        is kept in `state` so the next run picks it up instead of starting over.
        """
        container_id = state.get("container_id")
        created_at = state.get("container_created_at")
        if container_id and created_at:
            age = utcnow() - parse_time(created_at)
            if age > timedelta(hours=config.IG_CONTAINER_MAX_AGE_H):
                log(f"  container {container_id} velho demais; criando outro")
                container_id = None
        if not container_id:
            container_id = self.create_reel_container(video_url, block)
            state["container_id"] = container_id
            state["container_created_at"] = iso(utcnow())
            log(f"  container criado: {container_id}")

        try:
            code = self.wait_until_ready(container_id)
        except TransientError:
            state.pop("container_id", None)
            state.pop("container_created_at", None)
            raise

        if code == "PUBLISHED":
            found = self.find_recent_by_caption(block.get("caption", ""))
            if not found:
                raise PermanentError(
                    "O Instagram diz que este post já foi publicado, mas não achei o post no perfil. Confira manualmente."
                )
            media_id = str(found["id"])
        else:
            media_id = self.publish_container(container_id)

        info = self.media_info(media_id)
        return {
            "media_id": media_id,
            "permalink": info.get("permalink"),
            "published_at": iso(parse_time(info["timestamp"])) if info.get("timestamp") else iso(utcnow()),
        }

    # --------------------------------------------------------------- metrics

    def recent_media(self, limit: int = 50, since_days: int | None = None) -> list[dict]:
        fields = "id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count"
        items: list[dict] = []
        data = self.get(f"{self.user_id}/media", fields=fields, limit=min(limit, 50))
        cutoff = utcnow() - timedelta(days=since_days) if since_days else None
        while True:
            for item in data.get("data", []):
                if cutoff and item.get("timestamp") and parse_time(item["timestamp"]) < cutoff:
                    return items
                items.append(item)
                if len(items) >= limit:
                    return items
            next_url = (data.get("paging") or {}).get("next")
            if not next_url:
                return items
            try:
                resp = self.http.get(next_url, timeout=60)
            except requests.RequestException as exc:
                raise TransientError(str(exc)) from exc
            _raise_for_graph_error(resp)
            data = resp.json()

    def _insights(self, path: str, metrics: list[str], **params: Any) -> dict[str, Any]:
        """Ask for many metrics at once; if Instagram rejects the batch, ask one by one.

        Some metrics are 'in development' or need 100+ followers, and one bad
        metric makes the whole request fail. Falling back keeps the good ones.
        """
        try:
            data = self.get(path, metric=",".join(metrics), **params)
            return _flatten_insights(data)
        except (PermanentError, TransientError) as exc:
            if len(metrics) == 1:
                raise
            log(f"  insights em lote falharam ({exc}); tentando uma a uma")
        result: dict[str, Any] = {}
        for metric in metrics:
            try:
                result.update(_flatten_insights(self.get(path, metric=metric, **params)))
            except (PermanentError, TransientError):
                result[metric] = None
        return result

    def media_insights(self, media: dict) -> dict[str, Any]:
        product = media.get("media_product_type")
        metrics = REEL_METRICS if product == "REELS" else FEED_METRICS
        return self._insights(f"{media['id']}/insights", metrics)

    def account_insights(self, since_ts: int, until_ts: int) -> dict[str, Any]:
        base = dict(period="day", metric_type="total_value", since=since_ts, until=until_ts)
        totals = self._insights(f"{self.user_id}/insights", ACCOUNT_TOTAL_METRICS, **base)
        extra: dict[str, Any] = {}
        for metric, breakdown in (("views", "follower_type"), ("reach", "follow_type"), ("follows_and_unfollows", "follow_type")):
            try:
                data = self.get(f"{self.user_id}/insights", metric=metric, breakdown=breakdown, **base)
                extra.update(_flatten_breakdown(data))
            except (PermanentError, TransientError, AuthError):
                pass  # unavailable under 100 followers, or not offered for this account
        totals.update(extra)
        return totals


def _value_of(entry: dict) -> Any:
    if "total_value" in entry:
        return (entry["total_value"] or {}).get("value")
    values = entry.get("values") or []
    if values:
        return values[-1].get("value")
    return None


def _flatten_insights(data: dict) -> dict[str, Any]:
    return {entry["name"]: _value_of(entry) for entry in data.get("data", []) if "name" in entry}


def _flatten_breakdown(data: dict) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for entry in data.get("data", []):
        name = entry.get("name")
        total = entry.get("total_value") or {}
        for breakdown in total.get("breakdowns", []) or []:
            for result in breakdown.get("results", []) or []:
                key = "_".join(str(v).lower() for v in result.get("dimension_values", []))
                out[f"{name}__{key}"] = result.get("value")
    return out


def refresh_token(token: str, session: requests.Session | None = None) -> dict:
    register_secret(token)
    http = session or requests.Session()
    try:
        resp = http.get(
            config.IG_REFRESH_URL,
            params={"grant_type": "ig_refresh_token", "access_token": token},
            timeout=60,
        )
    except requests.RequestException as exc:
        raise TransientError(f"Sem conexão com o Instagram: {exc}") from exc
    _raise_for_graph_error(resp)
    data = resp.json()
    register_secret(data.get("access_token"))
    return data
