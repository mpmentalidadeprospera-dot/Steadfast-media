#!/usr/bin/env python3
"""Publish every queued post whose time has come, on Instagram and YouTube.

    python engine/publish.py --check     # stdlib only: is anything due? (for the workflow)
    python engine/publish.py --dry-run   # show what would be published, publish nothing
    python engine/publish.py             # publish

Runs every 30 minutes from .github/workflows/publish.yml. Each network is
handled on its own: if Instagram fails, YouTube still goes out, and the
failure is retried on the next run (up to ENGINE_MAX_ATTEMPTS times).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from steadfast import config  # noqa: E402
from steadfast.errors import AuthError, PermanentError, StillProcessing, TransientError  # noqa: E402
from steadfast.posts import FINAL_STATUSES, Post, PostState, done_on_direct_networks, load_queue, load_state  # noqa: E402
from steadfast.util import iso, local_str, log, open_issue, set_output, summary, utcnow, warn  # noqa: E402

NETWORK_LABEL = {"instagram": "Instagram", "youtube": "YouTube"}


def pending_work() -> tuple[list[tuple[Post, PostState]], dict[str, list[str]]]:
    posts, problems = load_queue()
    now = utcnow()
    work = []
    for post in posts:
        if post.publish_at > now:
            continue
        state = load_state(post.id)
        if not done_on_direct_networks(post, state):
            work.append((post, state))
    return work, problems


def check() -> int:
    if config.PAUSE_FILE.exists():
        set_output("due", "false")
        log("Motor pausado (engine/PAUSE existe).")
        return 0
    work, problems = pending_work()
    for name, errors in problems.items():
        warn(f"{name}: " + "; ".join(errors))
    set_output("due", "true" if work else "false")
    log(f"Posts para trabalhar agora: {len(work)}")
    return 0


def _failure_issue(post: Post, network: str, exc: Exception, attempts: int) -> None:
    label = NETWORK_LABEL[network]
    detail = getattr(exc, "detail", None)
    body = (
        f"O post **{post.id}** (marcado para {local_str(post.publish_at)}) não foi publicado no {label}.\n\n"
        f"**Motivo:** {exc}\n\n"
        + (f"<details><summary>Detalhe técnico</summary>\n\n```\n{detail}\n```\n</details>\n\n" if detail else "")
        + f"Tentativas: {attempts}.\n\n"
        "**Como tentar de novo:** apague o arquivo "
        f"`engine/state/posts/{post.id}.json` (ou peça ao Claude) e o motor tenta outra vez na próxima rodada."
    )
    open_issue(f"⚠️ Motor: {post.id} não saiu no {label}", body)


def _auth_issue(network: str, exc: Exception) -> None:
    label = NETWORK_LABEL[network]
    detail = getattr(exc, "detail", None)
    body = (
        f"O motor não conseguiu acessar o {label}. Nenhum post vai sair lá até isso ser resolvido "
        "(os posts ficam na fila e saem assim que o acesso voltar).\n\n"
        f"**Mensagem:** {exc}\n\n"
        + (f"```\n{detail}\n```\n\n" if detail else "")
        + "Abra o guia de configuração, refaça o passo do token dessa rede e rode o workflow "
        "**Verificar configuração** na aba Actions."
    )
    open_issue(f"🔑 Motor: acesso ao {label} precisa de atenção", body)


def run(dry_run: bool = False) -> int:
    if config.PAUSE_FILE.exists():
        summary("## ⏸️ Motor pausado\nApague `engine/PAUSE` para voltar a publicar.")
        return 0

    work, problems = pending_work()
    for name, errors in problems.items():
        warn(f"{name} foi ignorado: " + "; ".join(errors))

    if not work:
        summary("Nada para publicar agora.")
        return 0

    needs = {n: any(p.enabled(n) and s.status(n) not in FINAL_STATUSES for p, s in work) for n in config.DIRECT_NETWORKS}
    clients: dict[str, object] = {}
    blocked: dict[str, str] = {}

    if needs["instagram"]:
        if config.instagram_configured():
            from steadfast.instagram import Instagram

            clients["instagram"] = Instagram(config.secret("IG_ACCESS_TOKEN") or "")
        else:
            blocked["instagram"] = "falta o secret IG_ACCESS_TOKEN"
    if needs["youtube"]:
        if config.youtube_configured():
            from steadfast.youtube import YouTube

            clients["youtube"] = YouTube.from_env()
        else:
            blocked["youtube"] = "faltam os secrets do YouTube"

    published = {n: 0 for n in config.DIRECT_NETWORKS}
    rows: list[str] = []

    for post, state in work:
        for network in config.DIRECT_NETWORKS:
            if not post.enabled(network):
                continue
            ns = state.network(network)
            if ns.get("status") in FINAL_STATUSES:
                continue
            label = NETWORK_LABEL[network]
            prefix = f"| {post.id} | {local_str(post.publish_at)} | {label} |"
            if network in blocked:
                rows.append(f"{prefix} ⏳ esperando configuração ({blocked[network]}) |")
                continue
            if published[network] >= config.MAX_PUBLISH_PER_RUN:
                rows.append(f"{prefix} ⏭️ fica para a próxima rodada (limite por rodada) |")
                continue
            if dry_run:
                rows.append(f"{prefix} 🧪 seria publicado agora |")
                continue

            log(f"→ {post.id} no {label}")
            ns["last_try_at"] = iso(utcnow())
            try:
                if network == "instagram":
                    from steadfast.media import check_media_url

                    check_media_url(post.video_url)
                    result = clients["instagram"].publish_reel(post.video_url, post.instagram, ns)  # type: ignore[attr-defined]
                    link = result.get("permalink") or ""
                else:
                    thumb = post.youtube.get("thumbnail")
                    result = clients["youtube"].upload(  # type: ignore[attr-defined]
                        post.video_url, post.youtube, config.media_url(thumb) if thumb else None)
                    link = result.get("url") or ""
                    if result.get("thumbnail_warning"):
                        open_issue(f"🖼️ Motor: thumbnail de {post.id} não entrou",
                                   f"O vídeo subiu ({link}), mas {result['thumbnail_warning']}. "
                                   "Dá para pôr a thumbnail à mão no YouTube Studio.")
                ns.update(result)
                if result.get("privacy_mismatch"):
                    open_issue(
                        f"⚠️ Motor: YouTube deixou {post.id} fora do público",
                        f"O vídeo subiu, mas o YouTube mudou a privacidade ({result['privacy_mismatch']}). "
                        f"Confira em {link} e me avise: pode ser a trava de projetos não verificados, "
                        "que se resolve pedindo a auditoria da API ao YouTube.",
                    )
                ns["status"] = "published"
                ns.pop("last_error", None)
                ns.pop("container_id", None)
                ns.pop("container_created_at", None)
                published[network] += 1
                rows.append(f"{prefix} ✅ publicado {link} |")
                log(f"  ✅ {link}")
            except StillProcessing:
                rows.append(f"{prefix} ⏳ Instagram ainda processando o vídeo; confiro na próxima rodada |")
                log("  ⏳ ainda processando")
            except AuthError as exc:
                ns["last_error"] = str(exc)
                blocked[network] = "acesso recusado"
                rows.append(f"{prefix} 🔑 acesso recusado: {exc} |")
                _auth_issue(network, exc)
            except TransientError as exc:
                ns["attempts"] = int(ns.get("attempts", 0)) + 1
                ns["last_error"] = str(exc)
                if ns["attempts"] >= config.MAX_ATTEMPTS:
                    ns["status"] = "failed"
                    rows.append(f"{prefix} ❌ desisti depois de {ns['attempts']} tentativas: {exc} |")
                    _failure_issue(post, network, exc, ns["attempts"])
                else:
                    rows.append(f"{prefix} ⚠️ falhou ({ns['attempts']}/{config.MAX_ATTEMPTS}), tento de novo: {exc} |")
            except PermanentError as exc:
                ns["attempts"] = int(ns.get("attempts", 0)) + 1
                ns["last_error"] = str(exc)
                ns["status"] = "failed"
                rows.append(f"{prefix} ❌ {exc} |")
                _failure_issue(post, network, exc, ns["attempts"])
            finally:
                state.save()

    table = "| Post | Horário | Rede | Resultado |\n|---|---|---|---|\n" + "\n".join(rows)
    summary("## Publicação\n" + table)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="só diz se há algo para publicar")
    parser.add_argument("--dry-run", action="store_true", help="mostra o que seria publicado")
    args = parser.parse_args(argv)
    if args.check:
        return check()
    return run(dry_run=args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
