#!/usr/bin/env python3
"""Renew the Instagram token (valid 60 days) and save the new one in the repo secrets.

With Unified login the token never expires, so this only checks it still works.

Runs weekly. Instagram only renews a token that is at least 24 hours old and
still valid, so the first run right after setup may say "too new"; that is fine.
Saving the new token needs GH_SECRETS_PAT (a GitHub token allowed to write
this repository's secrets). Without it a new token cannot be stored, so the
run opens an issue instead.
"""

from __future__ import annotations

import os
import subprocess
import sys
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from steadfast import config  # noqa: E402
from steadfast.errors import AuthError, EngineError  # noqa: E402
from steadfast.instagram import refresh_token  # noqa: E402
from steadfast.util import iso, local_str, log, mask, open_issue, summary, utcnow, write_json  # noqa: E402

TOKEN_INFO = config.STATE_DIR / "ig_token.json"


def save_secret(value: str) -> None:
    pat = config.secret("GH_SECRETS_PAT")
    if not pat:
        raise RuntimeError("falta o secret GH_SECRETS_PAT")
    env = dict(os.environ, GH_TOKEN=pat)
    subprocess.run(
        ["gh", "secret", "set", "IG_ACCESS_TOKEN", "--repo", config.repository()],
        input=value.encode(),
        env=env,
        check=True,
        capture_output=True,
    )


def check_unified(token: str) -> int:
    """Unified-login tokens never expire: there is nothing to renew, only check it still works."""
    from steadfast.instagram import Instagram

    try:
        me = Instagram(token).me()
        summary(f"## Token do Instagram\n✅ @{me.get('username')}: a chave não vence (Unified login). Nada a renovar.")
    except AuthError as exc:
        open_issue(
            "🔑 Motor: acesso ao Instagram precisa de atenção",
            f"A chave do Instagram foi recusada: {exc}\n\n"
            "Ela para de valer se o app sair do portfólio ou se a conta mudar de portfólio. "
            "Gere uma chave nova (passo 2 do guia) e troque o secret IG_ACCESS_TOKEN.",
        )
        summary(f"## Token do Instagram\n🔑 {exc}")
    except EngineError as exc:
        summary(f"## Token do Instagram\n⚠️ {exc}")
    return 0


def main() -> int:
    token = config.secret("IG_ACCESS_TOKEN")
    if not token:
        summary("Sem IG_ACCESS_TOKEN configurado; nada para renovar.")
        return 0
    if config.ig_mode(token) == "unified":
        return check_unified(token)
    try:
        result = refresh_token(token)
    except AuthError as exc:
        from steadfast.instagram import Instagram

        try:
            Instagram(token).me()
            summary(
                "## Token do Instagram\nO token atual funciona, mas o Instagram não deixou renovar agora "
                f"(normal se ele tem menos de 24 h). Tento semana que vem. Detalhe: {exc}"
            )
            return 0
        except EngineError:
            pass
        open_issue(
            "🔑 Motor: token do Instagram vencido ou recusado",
            f"Não consegui renovar o token do Instagram: {exc}\n\n"
            "Gere um token novo no painel da Meta (passo do Instagram no guia) e cole no secret IG_ACCESS_TOKEN.",
        )
        summary(f"## Token do Instagram\n🔑 {exc}")
        return 0
    except EngineError as exc:
        text = str(exc)
        if "24" in text or "too new" in text.lower() or "recently" in text.lower():
            summary("## Token do Instagram\nToken novo demais para renovar (precisa ter 24 h). Tento semana que vem.")
            return 0
        summary(f"## Token do Instagram\n⚠️ {exc}")
        return 0

    new_token = result["access_token"]
    mask(new_token)
    expires_at = utcnow() + timedelta(seconds=int(result.get("expires_in", 0)))
    write_json(TOKEN_INFO, {"refreshed_at": iso(utcnow()), "expires_at": iso(expires_at)})

    if new_token == token:
        summary(f"## Token do Instagram\n✅ Renovado. Vale até {local_str(expires_at)}.")
        return 0
    try:
        save_secret(new_token)
        summary(f"## Token do Instagram\n✅ Renovado e salvo. Vale até {local_str(expires_at)}.")
    except (RuntimeError, subprocess.CalledProcessError) as exc:
        stderr = getattr(exc, "stderr", b"") or b""
        log(f"falha ao salvar: {exc} {stderr.decode(errors='ignore')[:300]}")
        open_issue(
            "🔑 Motor: não consegui salvar o token novo do Instagram",
            "O Instagram gerou um token novo, mas não consegui gravar no secret IG_ACCESS_TOKEN "
            f"({exc}). Confira o secret GH_SECRETS_PAT (passo do GitHub no guia). "
            "O token atual continua valendo até completar 60 dias desde que foi gerado ou renovado pela última vez.",
        )
        summary("## Token do Instagram\n⚠️ Renovado, mas não consegui salvar o novo. Abri um aviso.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
