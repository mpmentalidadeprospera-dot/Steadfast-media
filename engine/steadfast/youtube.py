"""YouTube Data API v3 (upload) + YouTube Analytics API v2 (metrics).

Auth is a long-lived refresh token created once in the OAuth Playground with
the engine's own Google Cloud client (see the setup guide). The Google Cloud
app must be "In production"; in "Testing" Google kills the token after 7 days.
"""

from __future__ import annotations

import re
import tempfile
from datetime import date, timedelta
from pathlib import Path
from typing import Any

import requests
from google.auth.exceptions import RefreshError, TransportError
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

from . import config
from .errors import AuthError, EngineError, PermanentError, TransientError
from .util import iso, log, parse_time, register_secret, utcnow

TRANSIENT_REASONS = {
    "quotaExceeded",
    "rateLimitExceeded",
    "userRateLimitExceeded",
    "uploadLimitExceeded",
    "dailyLimitExceeded",
    "backendError",
    "internalError",
}
AUTH_REASONS = {"forbidden", "insufficientPermissions", "authError", "youtubeSignupRequired", "channelNotFound"}

VIDEO_METRICS = [
    "views",
    "engagedViews",
    "estimatedMinutesWatched",
    "averageViewDuration",
    "averageViewPercentage",
    "likes",
    "comments",
    "shares",
    "subscribersGained",
    "subscribersLost",
]
CHANNEL_DAILY_METRICS = [
    "views",
    "engagedViews",
    "estimatedMinutesWatched",
    "subscribersGained",
    "subscribersLost",
    "likes",
    "comments",
    "shares",
]


def _http_error(exc: HttpError) -> Exception:
    status = getattr(exc.resp, "status", 0)
    reasons = set()
    try:
        for detail in exc.error_details or []:
            if isinstance(detail, dict) and detail.get("reason"):
                reasons.add(detail["reason"])
    except Exception:  # noqa: BLE001 - error_details shape varies by library version
        pass
    message = f"YouTube ({status}): {exc.reason if hasattr(exc, 'reason') else exc}"
    if status >= 500 or reasons & TRANSIENT_REASONS or status == 429:
        return TransientError(message, detail=str(exc)[:800])
    if status == 401 or reasons & AUTH_REASONS:
        return AuthError(message, detail=str(exc)[:800])
    if status == 403:
        return AuthError(message, detail=str(exc)[:800])
    return PermanentError(message, detail=str(exc)[:800])


def iso_duration_seconds(value: str | None) -> float | None:
    if not value:
        return None
    match = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?", value)
    if not match:
        return None
    d, h, m, s = match.groups()
    return int(d or 0) * 86400 + int(h or 0) * 3600 + int(m or 0) * 60 + float(s or 0)


class YouTube:
    def __init__(
        self,
        client_id: str,
        client_secret: str,
        refresh_token: str,
        *,
        data_service: Any = None,
        analytics_service: Any = None,
    ):
        register_secret(client_secret)
        register_secret(refresh_token)
        self._creds = Credentials(
            token=None,
            refresh_token=refresh_token,
            client_id=client_id,
            client_secret=client_secret,
            token_uri=config.YT_TOKEN_URI,
            scopes=config.YT_SCOPES,
        )
        self._data = data_service
        self._analytics = analytics_service

    @classmethod
    def from_env(cls) -> "YouTube":
        return cls(
            config.secret("YT_CLIENT_ID") or "",
            config.secret("YT_CLIENT_SECRET") or "",
            config.secret("YT_REFRESH_TOKEN") or "",
        )

    # ------------------------------------------------------------- services

    def _call(self, request: Any) -> Any:
        try:
            return request.execute(num_retries=3)
        except HttpError as exc:
            raise _http_error(exc) from exc
        except RefreshError as exc:
            raise AuthError(
                "O token do YouTube foi recusado pelo Google. Se o app do Google Cloud ainda estiver em 'Teste', "
                "publique-o (Em produção) e gere um token novo no OAuth Playground.",
                detail=str(exc),
            ) from exc
        except TransportError as exc:
            raise TransientError(f"Sem conexão com o Google: {exc}") from exc

    @property
    def data(self) -> Any:
        if self._data is None:
            self._data = build("youtube", "v3", credentials=self._creds, cache_discovery=False)
        return self._data

    @property
    def analytics(self) -> Any:
        if self._analytics is None:
            self._analytics = build("youtubeAnalytics", "v2", credentials=self._creds, cache_discovery=False)
        return self._analytics

    # ---------------------------------------------------------------- basics

    def channel(self) -> dict:
        result = self._call(self.data.channels().list(part="snippet,statistics,contentDetails", mine=True))
        items = result.get("items") or []
        if not items:
            raise AuthError("Esta conta do Google não tem canal do YouTube (ou escolheu o canal errado no login).")
        return items[0]

    # ------------------------------------------------------------ publishing

    def download(self, url: str) -> Path:
        try:
            resp = requests.get(url, stream=True, timeout=120)
        except requests.RequestException as exc:
            raise TransientError(f"Não consegui baixar o vídeo de {url}: {exc}") from exc
        if resp.status_code == 404:
            raise TransientError(f"Vídeo ainda não está no ar em {url} (404). O GitHub Pages pode estar atualizando.")
        if not resp.ok:
            raise TransientError(f"Erro {resp.status_code} ao baixar {url}")
        handle = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False)
        with handle:
            for chunk in resp.iter_content(chunk_size=1 << 20):
                handle.write(chunk)
        path = Path(handle.name)
        if path.stat().st_size < 10_000:
            raise PermanentError(f"O arquivo baixado de {url} é pequeno demais para ser um vídeo.")
        return path

    def find_recent_by_title(self, title: str, hours: int = 48) -> dict | None:
        """Guard against double uploads if a previous run died after uploading."""
        for video in self.recent_uploads(max_items=15):
            published = video.get("published_at")
            if published and parse_time(published) < utcnow() - timedelta(hours=hours):
                break
            if video.get("title", "").strip() == title.strip():
                return video
        return None

    @staticmethod
    def watch_url(video_id: str, block: dict[str, Any]) -> str:
        if block.get("kind") == "long":
            return f"https://www.youtube.com/watch?v={video_id}"
        return f"https://youtube.com/shorts/{video_id}"

    def set_thumbnail(self, video_id: str, thumb_url: str) -> str | None:
        """Custom thumbnail. Returns a warning instead of failing: the video is already up, and the
        usual cause (channel not verified for custom thumbnails) is fixed outside the API."""
        try:
            resp = requests.get(thumb_url, timeout=60)
            resp.raise_for_status()
        except requests.RequestException as exc:
            return f"não consegui baixar a thumbnail ({exc})"
        suffix = ".png" if thumb_url.lower().endswith(".png") else ".jpg"
        handle = tempfile.NamedTemporaryFile(suffix=suffix, delete=False)
        with handle:
            handle.write(resp.content)
        try:
            media = MediaFileUpload(handle.name, mimetype="image/png" if suffix == ".png" else "image/jpeg")
            self._call(self.data.thumbnails().set(videoId=video_id, media_body=media))
            return None
        except (EngineError, HttpError) as exc:
            return f"o YouTube recusou a thumbnail ({exc}); se for permissão, verifique o canal em youtube.com/verify"
        finally:
            Path(handle.name).unlink(missing_ok=True)

    def upload(self, video_url: str, block: dict[str, Any], thumb_url: str | None = None) -> dict:
        title = block["title"].strip()
        existing = self.find_recent_by_title(title)
        if existing:
            log(f"  já existe no canal um vídeo com esse título ({existing['id']}); não vou subir de novo")
            return {
                "video_id": existing["id"],
                "url": self.watch_url(existing["id"], block),
                "published_at": existing.get("published_at") or iso(utcnow()),
            }
        local = self.download(video_url)
        body = {
            "snippet": {
                "title": title,
                "description": block.get("description", ""),
                "tags": block.get("tags", []),
                "categoryId": str(block.get("category_id", "27")),
                "defaultLanguage": block.get("language", "en"),
                "defaultAudioLanguage": block.get("language", "en"),
            },
            "status": {
                "privacyStatus": block.get("privacy", "public"),
                "selfDeclaredMadeForKids": False,
                "containsSyntheticMedia": bool(block.get("synthetic_media", False)),
            },
        }
        media = MediaFileUpload(str(local), mimetype="video/mp4", chunksize=8 * 1024 * 1024, resumable=True)
        request = self.data.videos().insert(
            part="snippet,status",
            body=body,
            media_body=media,
            notifySubscribers=bool(block.get("notify_subscribers", True)),
        )
        try:
            response = None
            while response is None:
                _, response = request.next_chunk(num_retries=5)
        except HttpError as exc:
            raise _http_error(exc) from exc
        except RefreshError as exc:
            raise AuthError("O token do YouTube foi recusado pelo Google.", detail=str(exc)) from exc
        finally:
            local.unlink(missing_ok=True)
        video_id = response["id"]
        result = {
            "video_id": video_id,
            "url": self.watch_url(video_id, block),
            "published_at": iso(utcnow()),
        }
        if thumb_url:
            warning = self.set_thumbnail(video_id, thumb_url)
            if warning:
                result["thumbnail_warning"] = warning
                log(f"  ⚠️ thumbnail: {warning}")
        requested = body["status"]["privacyStatus"]
        got = (response.get("status") or {}).get("privacyStatus")
        if got and got != requested:
            # YouTube locks uploads from unverified API projects to private. The
            # docs say this no longer applies, but if it ever does, say so loudly.
            result["privacy_mismatch"] = f"pedido {requested}, ficou {got}"
        return result

    # --------------------------------------------------------------- metrics

    def recent_uploads(self, max_items: int = 50, since_days: int | None = None) -> list[dict]:
        channel = self.channel()
        uploads = channel["contentDetails"]["relatedPlaylists"]["uploads"]
        ids: list[str] = []
        page_token = None
        cutoff = utcnow() - timedelta(days=since_days) if since_days else None
        while len(ids) < max_items:
            result = self._call(
                self.data.playlistItems().list(
                    part="contentDetails", playlistId=uploads, maxResults=50, pageToken=page_token
                )
            )
            stop = False
            for item in result.get("items", []):
                published = item["contentDetails"].get("videoPublishedAt")
                if cutoff and published and parse_time(published) < cutoff:
                    stop = True
                    break
                ids.append(item["contentDetails"]["videoId"])
            page_token = result.get("nextPageToken")
            if stop or not page_token:
                break
        ids = ids[:max_items]
        videos: list[dict] = []
        for start in range(0, len(ids), 50):
            chunk = ids[start : start + 50]
            result = self._call(
                self.data.videos().list(part="snippet,statistics,contentDetails,status", id=",".join(chunk))
            )
            for item in result.get("items", []):
                stats = item.get("statistics", {})
                videos.append(
                    {
                        "id": item["id"],
                        "title": item["snippet"].get("title", ""),
                        "published_at": item["snippet"].get("publishedAt"),
                        "duration_s": iso_duration_seconds(item.get("contentDetails", {}).get("duration")),
                        "privacy": item.get("status", {}).get("privacyStatus"),
                        "views_public": _int(stats.get("viewCount")),
                        "likes_public": _int(stats.get("likeCount")),
                        "comments_public": _int(stats.get("commentCount")),
                    }
                )
        videos.sort(key=lambda v: v.get("published_at") or "", reverse=True)
        return videos

    def _report(self, **params: Any) -> list[dict]:
        result = self._call(self.analytics.reports().query(ids="channel==MINE", **params))
        headers = [h["name"] for h in result.get("columnHeaders", [])]
        return [dict(zip(headers, row)) for row in result.get("rows", []) or []]

    def _report_with_fallback(self, metrics: list[str], **params: Any) -> list[dict]:
        """engagedViews is newer than the rest; if a report refuses it, ask again without it."""
        try:
            return self._report(metrics=",".join(metrics), **params)
        except PermanentError:
            if "engagedViews" not in metrics:
                raise
            log("  YouTube recusou engagedViews neste relatório; repetindo sem ela")
            return self._report(metrics=",".join(m for m in metrics if m != "engagedViews"), **params)

    def video_analytics(self, video_ids: list[str], start: date, end: date) -> dict[str, dict]:
        out: dict[str, dict] = {}
        for i in range(0, len(video_ids), 200):
            chunk = video_ids[i : i + 200]
            rows = self._report_with_fallback(
                VIDEO_METRICS,
                startDate=start.isoformat(),
                endDate=end.isoformat(),
                dimensions="video",
                filters="video==" + ",".join(chunk),
                sort="-views",
                maxResults=200,
            )
            for row in rows:
                out[row.pop("video")] = row
        return out

    def channel_daily(self, start: date, end: date) -> list[dict]:
        return self._report_with_fallback(
            CHANNEL_DAILY_METRICS,
            startDate=start.isoformat(),
            endDate=end.isoformat(),
            dimensions="day",
            sort="day",
        )

    def retention(self, video_id: str, start: date, end: date) -> list[dict]:
        try:
            return self._report(
                startDate=start.isoformat(),
                endDate=end.isoformat(),
                metrics="audienceWatchRatio,relativeRetentionPerformance",
                dimensions="elapsedVideoTimeRatio",
                filters=f"video=={video_id}",
                sort="elapsedVideoTimeRatio",
            )
        except PermanentError:
            return self._report(
                startDate=start.isoformat(),
                endDate=end.isoformat(),
                metrics="audienceWatchRatio",
                dimensions="elapsedVideoTimeRatio",
                filters=f"video=={video_id}",
                sort="elapsedVideoTimeRatio",
            )

    def traffic_sources(self, video_id: str, start: date, end: date) -> dict[str, int]:
        rows = self._report(
            startDate=start.isoformat(),
            endDate=end.isoformat(),
            metrics="views",
            dimensions="insightTrafficSourceType",
            filters=f"video=={video_id}",
            sort="-views",
        )
        return {row["insightTrafficSourceType"]: row["views"] for row in rows}


def _int(value: Any) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        return None
