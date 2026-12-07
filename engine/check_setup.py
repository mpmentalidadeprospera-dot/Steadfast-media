#!/usr/bin/env python3
"""Check every piece of the setup and print a ✅/❌ table in Portuguese.

Run it from the Actions tab ("Verificar configuração" → Run workflow) after
each setup step. It publishes NOTHING: for Instagram it creates a test
container from the test video and checks that Instagram accepts it, then
leaves it unpublished (Instagram discards it after 24 h).
"""

from __future__ import annotations

import os
import subprocess
import sys
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from steadfast import config  # noqa: E402
from steadfast.errors import EngineError, StillProcessing  # noqa: E402
from steadfast.posts import load_queue  # noqa: E402
from steadfast.util import LOCAL_TZ, summary, utcnow  # noqa: E402

rows: list[tuple[str, str, str]] = []


def add(item: str, ok: bool | None, detail: str) -> None:
    icon = "✅" if ok else ("⏳" if ok is None else "❌")
    rows.append((item, icon, detail.replace("|", "/").replace("\n", " ")))


def check_secrets() -> None:
    needed = {
        "IG_ACCESS_TOKEN": "token do Instagram",
        "YT_CLIENT_ID": "ID do cliente Google",
        "YT_CLIENT_SECRET": "chave secreta do cliente Google",
        "YT_REFRESH_TOKEN": "token do YouTube",
    }
    if config.ig_mode() == "unified":
        needed["IG_USER_ID"] = "número da conta do Instagram"
    else:
        needed["GH_SECRETS_PAT"] = "token do GitHub para renovar o do Instagram"
    missing = [f"{name} ({desc})" for name, desc in needed.items() if not config.secret(name)]
    add("Secrets no GitHub", not missing, "todos cadastrados" if not missing else "faltam: " + ", ".join(missing))


def check_pages() -> bool:
    from steadfast.media import check_media_url

    url = config.media_url(config.TEST_VIDEO_PATH)
    try:
        info = check_media_url(url)
        add("GitHub Pages (vídeos públicos)", True, f"{url} responde {info['content_type']}")
        return True
    except EngineError as exc:
        add("GitHub Pages (vídeos públicos)", False, f"{exc} — ligue o Pages na branch media (passo 1 do guia)")
        return False


def check_instagram(pages_ok: bool) -> None:
    if not config.instagram_configured():
        add("Instagram", None, "token ainda não cadastrado")
        return
    from steadfast.instagram import Instagram

    ig = Instagram(config.secret("IG_ACCESS_TOKEN") or "")
    try:
        me = ig.me()
        kind = "Unified login, chave que não vence" if ig.mode == "unified" else me.get("account_type")
        add(
            "Instagram: conta",
            me.get("account_type") in ("BUSINESS", "MEDIA_CREATOR", None),
            f"@{me.get('username')} ({kind}), {me.get('followers_count')} seguidores, conta {ig.user_id}",
        )
    except EngineError as exc:
        add("Instagram: conta", False, str(exc))
        return
    try:
        limit = ig.publishing_limit()
        used = limit.get("quota_usage", 0)
        total = (limit.get("config") or {}).get("quota_total", "?")
        add("Instagram: permissão de publicar", True, f"{used} de {total} posts usados nas últimas 24 h")
    except EngineError as exc:
        add("Instagram: permissão de publicar", False, f"{exc} — falta a permissão de publicar (instagram_content_publish)?")
    try:
        today = utcnow().astimezone(LOCAL_TZ).replace(hour=0, minute=0, second=0, microsecond=0)
        start = today - timedelta(days=1)
        ig.get(
            f"{ig.user_id}/insights",
            metric="reach",
            period="day",
            metric_type="total_value",
            since=int(start.timestamp()),
            until=int(today.timestamp()),
        )
        add("Instagram: permissão de métricas", True, "consigo ler as métricas da conta")
    except EngineError as exc:
        add("Instagram: permissão de métricas", False, f"{exc} — falta a permissão de métricas (instagram_manage_insights)?")
    if not pages_ok:
        add("Instagram: aceita nossos vídeos", None, "depende do GitHub Pages")
        return
    try:
        container = ig.create_reel_container(
            config.media_url(config.TEST_VIDEO_PATH), {"caption": "teste do motor (não publicado)"}
        )
        code = ig.wait_until_ready(container, timeout_s=240)
        add("Instagram: aceita nossos vídeos", True, f"vídeo de teste processado ({code}); nada foi publicado")
    except StillProcessing:
        add("Instagram: aceita nossos vídeos", None, "o Instagram ainda está processando o teste; rode de novo em 5 min")
    except EngineError as exc:
        add("Instagram: aceita nossos vídeos", False, str(exc))


def check_youtube() -> None:
    if not config.youtube_configured():
        add("YouTube", None, "secrets ainda não cadastrados")
        return
    from steadfast.youtube import YouTube

    yt = YouTube.from_env()
    try:
        channel = yt.channel()
        stats = channel.get("statistics", {})
        add(
            "YouTube: canal",
            True,
            f"{channel['snippet']['title']} ({channel['id']}), {stats.get('subscriberCount', '?')} inscritos",
        )
    except EngineError as exc:
        add("YouTube: canal", False, str(exc))
        return
    try:
        today = utcnow().astimezone(LOCAL_TZ).date()
        yt.channel_daily(today - timedelta(days=7), today)
        add("YouTube: permissão de métricas", True, "consigo ler o YouTube Analytics")
    except EngineError as exc:
        add("YouTube: permissão de métricas", False, f"{exc} — a YouTube Analytics API está ativada no projeto?")
    try:
        yt._call(yt.reporting.reportTypes().list())
        add("YouTube: relatório de alcance (impressões e CTR)", True, "a YouTube Reporting API responde")
    except EngineError as exc:
        add("YouTube: relatório de alcance (impressões e CTR)", False,
            f"{exc} — ative a 'YouTube Reporting API' no mesmo projeto do Google Cloud (o resto do motor segue normal)")
    scopes = yt.granted_scopes()
    if scopes is None:
        add("YouTube: permissões do token", None, "não consegui ler as permissões do token")
        return
    upload_ok = any(s.endswith(("/youtube", "/youtube.upload", "/youtube.force-ssl")) for s in scopes)
    add("YouTube: permissão de enviar vídeo", upload_ok,
        "o token pode subir vídeos" if upload_ok else "falta o escopo youtube.upload no token")
    playlists_ok = any(s.endswith(("/youtube", "/youtube.force-ssl")) for s in scopes)
    add("YouTube: permissão de playlists", playlists_ok,
        "o motor põe cada longo na playlist da série" if playlists_ok else
        "falta o escopo https://www.googleapis.com/auth/youtube no token: gere um token novo no OAuth "
        "Playground marcando também esse escopo e troque o secret YT_REFRESH_TOKEN (os vídeos sobem mesmo assim)")


def check_pat() -> None:
    if config.instagram_configured() and config.ig_mode() == "unified":
        add("GitHub: token para renovar o Instagram", True, "não é necessário: a chave do Instagram não vence")
        return
    pat = config.secret("GH_SECRETS_PAT")
    if not pat:
        add("GitHub: token para renovar o Instagram", None, "GH_SECRETS_PAT ainda não cadastrado")
        return
    env = dict(os.environ, GH_TOKEN=pat)
    try:
        subprocess.run(
            ["gh", "secret", "list", "--repo", config.repository()],
            env=env,
            check=True,
            capture_output=True,
            timeout=60,
        )
        add("GitHub: token para renovar o Instagram", True, "consegue mexer nos secrets do repositório")
    except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired) as exc:
        stderr = getattr(exc, "stderr", b"") or b""
        add(
            "GitHub: token para renovar o Instagram",
            False,
            f"não consegue ler os secrets ({stderr.decode(errors='ignore')[:120] or exc}). "
            "Confira se o token dá acesso a este repositório com 'Secrets: Read and write'.",
        )


def check_clock() -> None:
    """Is something firing motor.yml every ~30 min?

    The main clock is external (cron-job.org calls workflow_dispatch with a key that can
    only start this repo's workflows); GitHub's own schedule stays as a backup, since it
    proved to fire only a few times a day on this repo.
    """
    name = "Relógio do motor"
    token, repo = os.getenv("GITHUB_TOKEN"), os.getenv("GITHUB_REPOSITORY")
    if not token or not repo:
        add(name, None, "só dá para conferir rodando no GitHub")
        return
    import requests

    try:
        resp = requests.get(
            f"https://api.github.com/repos/{repo}/actions/workflows/motor.yml/runs",
            headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"},
            params={"per_page": 30},
            timeout=30,
        )
        resp.raise_for_status()
        runs = [r for r in resp.json().get("workflow_runs", []) if r.get("event") in ("schedule", "workflow_dispatch")]
    except requests.RequestException as exc:
        add(name, None, f"não consegui consultar: {exc}")
        return
    if not runs:
        add(name, False, "nenhuma rotina rodou ainda. Confira os despertadores no cron-job.org (passo 7 do guia).")
        return
    from steadfast.util import parse_time

    last = runs[0]
    minutes = (utcnow() - parse_time(last["created_at"])).total_seconds() / 60
    source = "agenda do GitHub" if last["event"] == "schedule" else "relógio externo"
    if minutes <= 90:
        add(name, True, f"última rotina há {minutes:.0f} min ({source})")
    else:
        add(
            name,
            False,
            f"a última rotina foi há {minutes / 60:.0f} h; deveria rodar a cada 30 min. "
            "Confira no cron-job.org se os despertadores estão ativos e se a chave relogio-motor venceu (passo 7).",
        )


def check_queue() -> None:
    posts, problems = load_queue()
    if problems:
        detail = "; ".join(f"{name}: {', '.join(errs)}" for name, errs in problems.items())
        add("Fila de posts", False, detail)
    else:
        upcoming = [p for p in posts if p.publish_at > utcnow()]
        add("Fila de posts", True, f"{len(posts)} na fila, {len(upcoming)} agendados para o futuro")


def main() -> int:
    check_secrets()
    pages_ok = check_pages()
    check_instagram(pages_ok)
    check_youtube()
    check_pat()
    check_clock()
    check_queue()
    table = "| Item | | Detalhe |\n|---|---|---|\n" + "\n".join(f"| {a} | {b} | {c} |" for a, b, c in rows)
    failed = any(icon == "❌" for _, icon, _ in rows)
    head = "## ❌ Tem coisa para ajustar" if failed else "## ✅ Tudo certo até aqui"
    summary(f"{head}\n\n{table}\n\n✅ ok · ⏳ ainda não configurado ou aguardando · ❌ precisa de ajuste")
    if os.getenv("GITHUB_STEP_SUMMARY"):  # also in the log, so it can be read without opening the run page
        print(head)
        for item, icon, detail in rows:
            print(f"{icon} {item}: {detail}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
