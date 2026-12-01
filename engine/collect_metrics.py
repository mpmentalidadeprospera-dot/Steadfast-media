#!/usr/bin/env python3
"""Collect today's metrics and rebuild the unified table and the report.

    python engine/collect_metrics.py            # collect from the APIs, then unify
    python engine/collect_metrics.py --unify    # only rebuild unified files + report
                                                 # (use after writing tiktok/posts.json)
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from steadfast import config  # noqa: E402
from steadfast.errors import AuthError, EngineError  # noqa: E402
from steadfast.metrics import snapshot, unified_rows, write_report, write_unified  # noqa: E402
from steadfast.util import log, open_issue, summary, warn  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--unify", action="store_true", help="não chama APIs; só junta e gera o relatório")
    args = parser.parse_args(argv)

    lines: list[str] = []
    if not args.unify:
        if config.instagram_configured():
            from steadfast.instagram import Instagram
            from steadfast.metrics import collect_instagram

            try:
                result = collect_instagram(Instagram(config.secret("IG_ACCESS_TOKEN") or ""))
                lines.append(f"- Instagram: {result['posts']} posts, {result['followers']} seguidores ✅")
            except AuthError as exc:
                lines.append(f"- Instagram: 🔑 {exc}")
                open_issue("🔑 Motor: acesso ao Instagram precisa de atenção", f"A coleta de métricas falhou: {exc}")
            except EngineError as exc:
                lines.append(f"- Instagram: ⚠️ {exc}")
        else:
            lines.append("- Instagram: ⏳ sem token configurado")

        if config.youtube_configured():
            from steadfast.metrics import collect_youtube
            from steadfast.youtube import YouTube

            try:
                result = collect_youtube(YouTube.from_env())
                lines.append(f"- YouTube: {result['videos']} vídeos, {result['subscribers']} inscritos ✅")
            except AuthError as exc:
                lines.append(f"- YouTube: 🔑 {exc}")
                open_issue("🔑 Motor: acesso ao YouTube precisa de atenção", f"A coleta de métricas falhou: {exc}")
            except EngineError as exc:
                lines.append(f"- YouTube: ⚠️ {exc}")
        else:
            lines.append("- YouTube: ⏳ sem token configurado")

    rows = unified_rows()
    write_unified(rows)
    if not args.unify:
        snapshot(rows)
    report = write_report(rows)
    log(f"Tabela unificada: {len(rows)} linhas")
    summary("## Coleta de métricas\n" + "\n".join(lines) + "\n\n" + report)
    if any("⚠️" in line for line in lines):
        warn("Alguma coleta teve problema; veja o resumo da execução.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
