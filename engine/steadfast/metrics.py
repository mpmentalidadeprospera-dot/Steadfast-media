"""Collect metrics from every network into ONE place: engine/data/.

Instagram and YouTube come straight from their official APIs (daily, from
GitHub Actions). TikTok comes from Metricool: the weekly Claude run reads it
with the Metricool connector and writes engine/data/tiktok/posts.json in the
format described in engine/README.md. This module then merges all three into
engine/data/unified/posts.csv, the single table every analysis starts from.
"""

from __future__ import annotations

import csv
from datetime import date, datetime, timedelta
from typing import Any

from . import config
from .errors import AuthError, EngineError
from .posts import load_queue, load_state
from .util import LOCAL_TZ, iso, log, parse_time, read_json, utcnow, write_json

DATA = config.DATA_DIR

UNIFIED_COLUMNS = [
    "post_key",
    "network",
    "id",
    "published_local",
    "title",
    "url",
    "duration_s",
    "views",
    "reach",
    "likes",
    "comments",
    "shares",
    "saves",
    "reposts",
    "avg_watch_s",
    "watch_pct",
    "hook_pct",
    "full_watch_pct",
    "rewatch_pct",
    "engagement_pct",
    "share_pct",
    "save_pct",
    "followers_gained",
    "theme",
    "format",
    "hook",
    "collected_at",
]


# ----------------------------------------------------------------- helpers

def _num(value: Any) -> float | None:
    if value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _pct(part: Any, whole: Any) -> float | None:
    p, w = _num(part), _num(whole)
    if p is None or not w:
        return None
    return round(100 * p / w, 2)


def _curve_stats(video_id: str, duration: float | None) -> tuple[float | None, float | None]:
    """From a saved YouTube retention curve: % of viewers still there at the end (the "VTR" creators talk
    about) and, for Shorts, % who replay the start (the "rewatch"; the curve opens above 100% when people loop)."""
    curve = read_json(DATA / "youtube" / "retention" / f"{video_id}.json", default=None)
    if not curve or not isinstance(curve, list):
        return None, None
    pts = sorted((p for p in curve if isinstance(p, dict) and p.get("audienceWatchRatio") is not None),
                 key=lambda p: p.get("elapsedVideoTimeRatio", 0))
    if not pts:
        return None, None
    end = round(100 * float(pts[-1]["audienceWatchRatio"]), 2)
    rewatch = None
    if duration is not None and duration <= 180:
        rewatch = round(max(0.0, 100 * (float(pts[0]["audienceWatchRatio"]) - 1)), 2)
    return end, rewatch


def _as_percent(value: Any) -> float | None:
    """Metrics arrive either as 0-1 fractions or as 0-100 percentages."""
    v = _num(value)
    if v is None:
        return None
    return round(v * 100, 2) if 0 <= v <= 1 else round(v, 2)


def _first_line(text: str | None, limit: int = 90) -> str:
    line = (text or "").strip().splitlines()[0] if (text or "").strip() else ""
    return line[:limit]


def _local_date_str(ts: str | None) -> str:
    if not ts:
        return ""
    return parse_time(ts).astimezone(LOCAL_TZ).strftime("%Y-%m-%d %H:%M")


def queue_index() -> dict[tuple[str, str], dict]:
    """Map (network, native id) -> queue post info, to label posts with theme/format/hook."""
    index: dict[tuple[str, str], dict] = {}
    posts, _ = load_queue()
    for post in posts:
        state = load_state(post.id)
        info = {
            "post_key": post.id,
            "theme": post.raw.get("theme", ""),
            "format": post.raw.get("format", ""),
            "hook": post.raw.get("hook", ""),
            "duration_s": post.raw.get("duration_s"),
        }
        ig_id = (state.data.get("instagram") or {}).get("media_id")
        yt_id = (state.data.get("youtube") or {}).get("video_id")
        if ig_id:
            index[("instagram", str(ig_id))] = info
        if yt_id:
            index[("youtube", str(yt_id))] = info
    return index


# --------------------------------------------------------------- Instagram

def collect_instagram(ig: Any) -> dict[str, Any]:
    me = ig.me()
    today = utcnow().astimezone(LOCAL_TZ).date()

    followers_path = DATA / "instagram" / "followers_daily.json"
    followers = read_json(followers_path, default={}) or {}
    followers[today.isoformat()] = {
        "followers": me.get("followers_count"),
        "following": me.get("follows_count"),
        "media_count": me.get("media_count"),
    }
    write_json(followers_path, dict(sorted(followers.items())))

    daily_path = DATA / "instagram" / "account_daily.json"
    daily = read_json(daily_path, default={}) or {}
    backfill = 7 if not daily else 2  # data can arrive up to 48 h late
    for offset in range(backfill, 0, -1):
        day = today - timedelta(days=offset)
        start = datetime.combine(day, datetime.min.time(), tzinfo=LOCAL_TZ)
        end = start + timedelta(days=1)
        try:
            daily[day.isoformat()] = ig.account_insights(int(start.timestamp()), int(end.timestamp()))
        except AuthError:
            raise
        except EngineError as exc:
            log(f"  Instagram conta {day}: {exc}")
    write_json(daily_path, dict(sorted(daily.items())))

    media = ig.recent_media(limit=100, since_days=config.METRICS_LOOKBACK_DAYS)
    posts = []
    for item in media:
        if item.get("media_product_type") == "STORY":
            continue
        try:
            insights = ig.media_insights(item)
        except AuthError:
            raise
        except EngineError as exc:
            log(f"  Instagram post {item['id']}: {exc}")
            insights = {}
        posts.append(
            {
                "id": item["id"],
                "published_at": item.get("timestamp"),
                "type": item.get("media_product_type"),
                "caption": item.get("caption", ""),
                "permalink": item.get("permalink"),
                "insights": insights,
            }
        )
    write_json(DATA / "instagram" / "posts.json", {"collected_at": iso(utcnow()), "account": me.get("username"), "posts": posts})
    return {"posts": len(posts), "followers": me.get("followers_count")}


# ----------------------------------------------------------------- YouTube

def collect_youtube(yt: Any) -> dict[str, Any]:
    channel = yt.channel()
    stats = channel.get("statistics", {})
    today = utcnow().astimezone(LOCAL_TZ).date()

    subs_path = DATA / "youtube" / "subscribers_daily.json"
    subs = read_json(subs_path, default={}) or {}
    subs[today.isoformat()] = {
        "subscribers": _num(stats.get("subscriberCount")),
        "views_total": _num(stats.get("viewCount")),
        "videos": _num(stats.get("videoCount")),
    }
    write_json(subs_path, dict(sorted(subs.items())))

    try:
        rows = yt.channel_daily(today - timedelta(days=28), today)
        daily_path = DATA / "youtube" / "channel_daily.json"
        daily = read_json(daily_path, default={}) or {}
        for row in rows:
            day = row.pop("day")
            daily[day] = row
        write_json(daily_path, dict(sorted(daily.items())))
    except AuthError:
        raise
    except EngineError as exc:
        log(f"  YouTube diário do canal: {exc}")

    videos = yt.recent_uploads(max_items=100, since_days=config.METRICS_LOOKBACK_DAYS)
    analytics: dict[str, dict] = {}
    if videos:
        earliest = min(parse_time(v["published_at"]).date() for v in videos if v.get("published_at"))
        try:
            analytics = yt.video_analytics([v["id"] for v in videos], earliest, today)
        except AuthError:
            raise
        except EngineError as exc:
            log(f"  YouTube analytics por vídeo: {exc}")

    recent_cut = utcnow() - timedelta(days=config.RETENTION_LOOKBACK_DAYS)
    for video in videos:
        video["analytics"] = analytics.get(video["id"], {})
        published = parse_time(video["published_at"]) if video.get("published_at") else None
        if published and published >= recent_cut:
            start = published.astimezone(LOCAL_TZ).date()
            try:
                curve = yt.retention(video["id"], start, today)
                if curve:
                    write_json(DATA / "youtube" / "retention" / f"{video['id']}.json", curve)
                video["traffic_sources"] = yt.traffic_sources(video["id"], start, today)
            except AuthError:
                raise
            except EngineError as exc:
                log(f"  YouTube retenção/tráfego {video['id']}: {exc}")

    write_json(
        DATA / "youtube" / "posts.json",
        {"collected_at": iso(utcnow()), "channel": channel.get("snippet", {}).get("title"), "videos": videos},
    )
    collect_reach(yt)
    return {"videos": len(videos), "subscribers": stats.get("subscriberCount")}


def _ctr_ratio(value: Any) -> float | None:
    ctr = _num(value)
    if ctr is None:
        return None
    return ctr / 100 if ctr > 1 else ctr


def collect_reach(yt: Any) -> None:
    """Thumbnail impressions and CTR (Reporting API). Optional: any failure is logged, never raised."""
    path = DATA / "youtube" / "reach.json"
    reach = read_json(path, default={}) or {}
    done = set(reach.get("reports_done", []))
    try:
        rows, read, note = yt.reach_rows(done)
    except EngineError as exc:
        reach["note"] = f"não consegui ler o relatório de alcance: {exc}"
        reach["checked_at"] = iso(utcnow())
        write_json(path, reach)
        log(f"  YouTube alcance: {exc}")
        return
    daily = reach.setdefault("daily", {})
    for row in rows:
        video_id, day = row.get("video_id"), row.get("date")
        impressions = _num(row.get("video_thumbnail_impressions"))
        if not video_id or not day or impressions is None:
            continue
        daily.setdefault(video_id, {})[day] = [impressions, _ctr_ratio(row.get("video_thumbnail_impressions_ctr"))]
    reach["reports_done"] = sorted(done | set(read))[-500:]
    reach["note"] = note
    reach["checked_at"] = iso(utcnow())
    write_json(path, reach)
    log(f"  YouTube alcance: {len(read)} arquivo(s) novo(s), {len(rows)} linha(s){'; ' + note if note else ''}")


def reach_totals(video_id: str) -> tuple[float | None, float | None]:
    """(impressions, CTR as %) summed over every day we have for the video."""
    days = ((read_json(DATA / "youtube" / "reach.json", default={}) or {}).get("daily") or {}).get(video_id) or {}
    impressions = clicks = 0.0
    for impr, ctr in days.values():
        impressions += impr or 0
        clicks += (impr or 0) * (ctr or 0)
    if not impressions:
        return None, None
    return impressions, 100 * clicks / impressions


# ------------------------------------------------------------------ unify

def unified_rows() -> list[dict[str, Any]]:
    index = queue_index()
    now = iso(utcnow())
    rows: list[dict[str, Any]] = []

    ig = read_json(DATA / "instagram" / "posts.json", default={}) or {}
    for post in ig.get("posts", []):
        m = post.get("insights") or {}
        info = index.get(("instagram", str(post["id"])), {})
        duration = _num(info.get("duration_s"))
        avg_watch = _num(m.get("ig_reels_avg_watch_time"))
        if avg_watch is not None:  # Instagram reports milliseconds
            avg_watch = avg_watch / 1000
        skip = _as_percent(m.get("reels_skip_rate"))
        views = m.get("views")
        interactions = sum(_num(m.get(k)) or 0 for k in ("likes", "comments", "shares", "saved"))
        rows.append(
            {
                "post_key": info.get("post_key", ""),
                "network": "instagram",
                "id": post["id"],
                "published_local": _local_date_str(post.get("published_at")),
                "title": _first_line(post.get("caption")),
                "url": post.get("permalink", ""),
                "duration_s": duration,
                "views": _num(views),
                "reach": _num(m.get("reach")),
                "likes": _num(m.get("likes")),
                "comments": _num(m.get("comments")),
                "shares": _num(m.get("shares")),
                "saves": _num(m.get("saved")),
                "reposts": _num(m.get("reposts")),
                "avg_watch_s": round(avg_watch, 2) if avg_watch is not None else None,
                "watch_pct": _pct(avg_watch, duration),
                "hook_pct": round(100 - skip, 2) if skip is not None else None,
                "full_watch_pct": None,
                "rewatch_pct": None,
                "engagement_pct": _pct(interactions, views),
                "share_pct": _pct(m.get("shares"), views),
                "save_pct": _pct(m.get("saved"), views),
                "followers_gained": _num(m.get("follows")),
                "theme": info.get("theme", ""),
                "format": info.get("format", ""),
                "hook": info.get("hook", ""),
                "collected_at": ig.get("collected_at", now),
            }
        )

    yt = read_json(DATA / "youtube" / "posts.json", default={}) or {}
    for video in yt.get("videos", []):
        a = video.get("analytics") or {}
        info = index.get(("youtube", str(video["id"])), {})
        views = _num(a.get("views")) if a else _num(video.get("views_public"))
        duration = _num(video.get("duration_s")) or _num(info.get("duration_s"))
        interactions = sum(_num(a.get(k)) or 0 for k in ("likes", "comments", "shares"))
        end_pct, rewatch_pct = _curve_stats(str(video["id"]), duration)
        gained = None
        if a.get("subscribersGained") is not None:
            gained = (_num(a.get("subscribersGained")) or 0) - (_num(a.get("subscribersLost")) or 0)
        rows.append(
            {
                "post_key": info.get("post_key", ""),
                "network": "youtube",
                "id": video["id"],
                "published_local": _local_date_str(video.get("published_at")),
                "title": _first_line(video.get("title")),
                "url": f"https://youtube.com/shorts/{video['id']}",
                "duration_s": duration,
                "views": views,
                "reach": None,
                "likes": _num(a.get("likes", video.get("likes_public"))),
                "comments": _num(a.get("comments", video.get("comments_public"))),
                "shares": _num(a.get("shares")),
                "saves": None,
                "reposts": None,
                "avg_watch_s": _num(a.get("averageViewDuration")),
                "watch_pct": _num(a.get("averageViewPercentage")),
                "hook_pct": _pct(a.get("engagedViews"), a.get("views")),
                "full_watch_pct": end_pct,
                "rewatch_pct": rewatch_pct,
                "engagement_pct": _pct(interactions, views),
                "share_pct": _pct(a.get("shares"), views),
                "save_pct": None,
                "followers_gained": gained,
                "theme": info.get("theme", ""),
                "format": info.get("format", ""),
                "hook": info.get("hook", ""),
                "collected_at": yt.get("collected_at", now),
            }
        )

    tt = read_json(DATA / "tiktok" / "posts.json", default={}) or {}
    for video in tt.get("posts", []):
        views = _num(video.get("views"))
        duration = _num(video.get("duration_s"))
        avg_watch = _num(video.get("avg_watch_s"))
        interactions = sum(_num(video.get(k)) or 0 for k in ("likes", "comments", "shares"))
        rows.append(
            {
                "post_key": video.get("post_key", ""),
                "network": "tiktok",
                "id": video.get("id") or video.get("url", ""),
                "published_local": video.get("published_local", ""),
                "title": _first_line(video.get("description")),
                "url": video.get("url", ""),
                "duration_s": duration,
                "views": views,
                "reach": _num(video.get("reach")),
                "likes": _num(video.get("likes")),
                "comments": _num(video.get("comments")),
                "shares": _num(video.get("shares")),
                "saves": None,
                "reposts": None,
                "avg_watch_s": avg_watch,
                "watch_pct": _pct(avg_watch, duration),
                "hook_pct": None,
                "full_watch_pct": _as_percent(video.get("full_video_watched_rate")),
                "rewatch_pct": None,
                "engagement_pct": _pct(interactions, views),
                "share_pct": _pct(video.get("shares"), views),
                "save_pct": None,
                "followers_gained": None,
                "theme": video.get("theme", ""),
                "format": video.get("format", ""),
                "hook": video.get("hook", ""),
                "collected_at": tt.get("collected_at", ""),
            }
        )

    rows.sort(key=lambda r: (r.get("published_local") or "", r["network"]), reverse=True)
    return rows


def write_unified(rows: list[dict[str, Any]]) -> None:
    out = DATA / "unified"
    out.mkdir(parents=True, exist_ok=True)
    with (out / "posts.csv").open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=UNIFIED_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: ("" if row.get(k) is None else row.get(k)) for k in UNIFIED_COLUMNS})
    write_json(out / "posts.json", rows)

    followers = []
    for network, path, key in (
        ("instagram", DATA / "instagram" / "followers_daily.json", "followers"),
        ("youtube", DATA / "youtube" / "subscribers_daily.json", "subscribers"),
        ("tiktok", DATA / "tiktok" / "followers_daily.json", "followers"),
    ):
        for day, values in (read_json(path, default={}) or {}).items():
            followers.append({"date": day, "network": network, "followers": values.get(key)})
    followers.sort(key=lambda r: (r["date"], r["network"]))
    with (out / "followers.csv").open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["date", "network", "followers"])
        writer.writeheader()
        writer.writerows(followers)


def snapshot(rows: list[dict[str, Any]]) -> None:
    """Keep one small file per day so growth curves per post can be drawn later."""
    today = utcnow().astimezone(LOCAL_TZ).date()
    keep = ("views", "likes", "comments", "shares", "saves", "hook_pct", "watch_pct", "followers_gained")
    compact = {f"{r['network']}:{r['id']}": {k: r.get(k) for k in keep if r.get(k) is not None} for r in rows}
    write_json(DATA / "history" / f"{today:%Y}" / f"{today:%m-%d}.json", compact)


# ----------------------------------------------------------------- report

def _fmt(value: Any, suffix: str = "") -> str:
    v = _num(value)
    if v is None:
        return "—"
    if suffix == "%":
        return f"{v:.0f}%"
    if v >= 1000:
        return f"{v / 1000:.1f}k".replace(".0k", "k")
    return f"{v:.0f}"


def _followers_line(network: str, path: str, key: str) -> str:
    data = read_json(DATA / path, default={}) or {}
    if not data:
        return f"- **{network}:** sem dados ainda"
    days = sorted(data)
    current = _num(data[days[-1]].get(key))
    week_ago_day = (date.fromisoformat(days[-1]) - timedelta(days=7)).isoformat()
    older = [d for d in days if d <= week_ago_day]
    delta = ""
    if older and current is not None:
        before = _num(data[older[-1]].get(key))
        if before is not None:
            diff = current - before
            delta = f" ({'+' if diff >= 0 else ''}{diff:.0f} em 7 dias)"
    return f"- **{network}:** {_fmt(current)}{delta}"


SOURCE_LABEL = {
    "RELATED_VIDEO": "sugeridos", "YT_SEARCH": "busca", "SHORTS": "Shorts", "PLAYLIST": "playlist",
    "SUBSCRIBER": "inscritos", "BROWSE": "início", "YT_CHANNEL": "canal", "END_SCREEN": "tela final",
    "NOTIFICATION": "notificação", "EXT_URL": "externo", "YT_OTHER_PAGE": "outras páginas",
    "NO_LINK_OTHER": "direto/outros", "HASHTAGS": "hashtags",
}
LONG_MIN_SECONDS = 180


def _long_videos_section() -> list[str]:
    data = read_json(DATA / "youtube" / "posts.json", default={}) or {}
    longs = [v for v in data.get("videos", []) if (_num(v.get("duration_s")) or 0) >= LONG_MIN_SECONDS]
    if not longs:
        return []
    lines = [
        "",
        "## Vídeos longos (YouTube)",
        "| Data | Vídeo | Views | Impressões | CTR | Duração média | Retenção | Inscritos | De onde vêm |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for v in sorted(longs, key=lambda v: v.get("published_at") or "", reverse=True)[:12]:
        a = v.get("analytics") or {}
        impressions, ctr = reach_totals(v["id"])
        avg = _num(a.get("averageViewDuration"))
        sources = v.get("traffic_sources") or {}
        total = sum(_num(x) or 0 for x in sources.values())
        top = sorted(sources.items(), key=lambda kv: _num(kv[1]) or 0, reverse=True)[:2]
        where = ", ".join(f"{SOURCE_LABEL.get(k, k.lower())} {100 * (_num(n) or 0) / total:.0f}%" for k, n in top) if total else "—"
        title = (v.get("title") or "").replace("|", "/")[:50]
        lines.append(
            f"| {_local_date_str(v.get('published_at'))[:10]} | [{title}](https://www.youtube.com/watch?v={v['id']}) | "
            f"{_fmt(a.get('views', v.get('views_public')))} | {_fmt(impressions)} | {f'{ctr:.1f}%' if ctr is not None else '—'} | "
            f"{f'{int(avg) // 60}:{int(avg) % 60:02d}' if avg else '—'} | {_fmt(a.get('averageViewPercentage'), '%')} | "
            f"{_fmt(a.get('subscribersGained'))} | {where} |"
        )
    note = (read_json(DATA / "youtube" / "reach.json", default={}) or {}).get("note")
    if note:
        lines.append(f"\n_Impressões e CTR: {note}._")
    lines.append("\n_Views, retenção e inscritos do YouTube chegam com 2 a 3 dias de atraso; CTR é o das thumbnails "
                 "(relatório de alcance). Referência de CTR para canal pequeno: 2–10%._")
    return lines


def write_report(rows: list[dict[str, Any]]) -> str:
    now_local = utcnow().astimezone(LOCAL_TZ)
    cutoff = (now_local - timedelta(days=30)).strftime("%Y-%m-%d")
    recent = [r for r in rows if (r.get("published_local") or "") >= cutoff]
    lines = [
        "# Relatório do Steadfast",
        f"_Atualizado em {now_local:%d/%m/%Y %H:%M} (horário de Brasília). Gerado pelo motor; não edite à mão._",
        "",
        "## Seguidores",
        _followers_line("Instagram", "instagram/followers_daily.json", "followers"),
        _followers_line("YouTube", "youtube/subscribers_daily.json", "subscribers"),
        _followers_line("TikTok", "tiktok/followers_daily.json", "followers"),
        "",
        "## Últimos 30 dias por rede",
        "| Rede | Posts | Views | Média de views | Gancho médio | Retenção média | Chegam ao fim | Reveem | Compart. por 100 views |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for network in ("instagram", "youtube", "tiktok"):
        sub = [r for r in recent if r["network"] == network]
        if not sub:
            lines.append(f"| {network} | 0 | — | — | — | — | — | — | — |")
            continue
        views = [_num(r.get("views")) or 0 for r in sub]

        def avg(key: str) -> float | None:
            vals = [_num(r.get(key)) for r in sub if _num(r.get(key)) is not None]
            return sum(vals) / len(vals) if vals else None

        lines.append(
            f"| {network} | {len(sub)} | {_fmt(sum(views))} | {_fmt(sum(views) / len(sub))} | "
            f"{_fmt(avg('hook_pct'), '%')} | {_fmt(avg('watch_pct'), '%')} | {_fmt(avg('full_watch_pct'), '%')} | "
            f"{_fmt(avg('rewatch_pct'), '%')} | {_fmt(avg('share_pct'), '%')} |"
        )

    top = sorted(recent, key=lambda r: _num(r.get("views")) or 0, reverse=True)[:10]
    lines += [
        "",
        "## Top 10 dos últimos 30 dias",
        "| Data | Rede | Post | Views | Gancho | Retenção | Fim | Reveem | Compart. | Salv. |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in top:
        title = (r.get("hook") or r.get("title") or r.get("post_key") or "").replace("|", "/")[:60]
        link = f"[{title or 'abrir'}]({r['url']})" if r.get("url") else title
        lines.append(
            f"| {(r.get('published_local') or '')[:10]} | {r['network']} | {link} | {_fmt(r.get('views'))} | "
            f"{_fmt(r.get('hook_pct'), '%')} | {_fmt(r.get('watch_pct'), '%')} | {_fmt(r.get('full_watch_pct'), '%')} | "
            f"{_fmt(r.get('rewatch_pct'), '%')} | {_fmt(r.get('shares'))} | {_fmt(r.get('saves'))} |"
        )
    lines += _long_videos_section()
    lines += [
        "",
        "**Como ler:** *Gancho* = % de quem não pulou nos primeiros segundos (Instagram: 100 − taxa de pulo; "
        "YouTube: views engajadas ÷ views), o \"HCR\" dos criadores, referência 70%+. *Retenção* = quanto do vídeo, "
        "em média, foi assistido. *Chegam ao fim* = % que ainda assiste no último segundo (YouTube: curva de retenção; "
        "TikTok: vídeo assistido inteiro), o \"VTR\", referência 65%+ em Shorts. *Reveem* = % que volta ao começo "
        "num Short (a curva abre acima de 100%), o \"RPR\", referência 15–25%. As referências são de mercado, "
        "não oficiais: servem para comparar, não como meta fechada.",
        "",
    ]
    text = "\n".join(lines)
    (DATA / "RELATORIO.md").write_text(text, encoding="utf-8")
    return text
