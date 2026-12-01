"""Small helpers: time, JSON files, logging and GitHub integration."""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

from . import config

LOCAL_TZ = ZoneInfo(config.TIMEZONE)

# --------------------------------------------------------------------- secrets
# Tokens travel in URLs (Instagram) and network errors print those URLs.
# Everything the engine prints, raises or posts as an issue (the repo is
# public) goes through scrub(), so a token can never leak that way.

_SECRETS: set[str] = set()


def register_secret(value: str | None) -> None:
    if value and len(value) >= 8:
        _SECRETS.add(value)
        mask(value)


def scrub(text: str | None) -> str:
    out = "" if text is None else str(text)
    for value in _SECRETS:
        out = out.replace(value, "***")
    return out


# --------------------------------------------------------------------- time

def utcnow() -> datetime:
    override = os.getenv("ENGINE_NOW")  # used by tests and dry runs
    if override:
        return parse_time(override)
    return datetime.now(timezone.utc)


def parse_time(value: str) -> datetime:
    """Parse an ISO 8601 timestamp. Naive values are read as São Paulo time."""
    text = value.strip().replace("Z", "+00:00")
    # Instagram returns offsets like +0000 without a colon.
    if len(text) >= 5 and text[-5] in "+-" and text[-4:].isdigit() and ":" not in text[-5:]:
        text = f"{text[:-2]}:{text[-2:]}"
    dt = datetime.fromisoformat(text)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=LOCAL_TZ)
    return dt.astimezone(timezone.utc)


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def local_str(dt: datetime) -> str:
    return dt.astimezone(LOCAL_TZ).strftime("%d/%m %H:%M")


def days_ago(days: float) -> datetime:
    return utcnow() - timedelta(days=days)


# --------------------------------------------------------------------- files

def read_json(path: Path, default: Any = None) -> Any:
    if not path.exists():
        return default
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2, sort_keys=False)
        fh.write("\n")
    tmp.replace(path)


# --------------------------------------------------------------------- logging

def log(message: str) -> None:
    print(scrub(message), flush=True)


def warn(message: str) -> None:
    message = scrub(message)
    if os.getenv("GITHUB_ACTIONS"):
        print(f"::warning::{message}", flush=True)
    else:
        print(f"AVISO: {message}", file=sys.stderr, flush=True)


def mask(value: str) -> None:
    """Hide a secret value from GitHub Actions logs."""
    if value and os.getenv("GITHUB_ACTIONS"):
        print(f"::add-mask::{value}", flush=True)


def summary(markdown: str) -> None:
    """Append to the run summary shown on the Actions page (or print locally)."""
    markdown = scrub(markdown)
    path = os.getenv("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(markdown.rstrip() + "\n\n")
    else:
        print(markdown)


def set_output(name: str, value: str) -> None:
    path = os.getenv("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(f"{name}={value}\n")
    else:
        print(f"[output] {name}={value}")


# --------------------------------------------------------------------- issues

def open_issue(title: str, body: str) -> None:
    """Open a GitHub issue (the repo owner gets an e-mail). Skips duplicates.

    Needs GITHUB_TOKEN with `issues: write`. Outside Actions it only prints.
    """
    title, body = scrub(title), scrub(body)
    token = os.getenv("GITHUB_TOKEN")
    repo = os.getenv("GITHUB_REPOSITORY")
    if not token or not repo:
        log(f"[issue] {title}\n{body}")
        return
    import requests  # imported here so stdlib-only scripts can use this module

    api =f"https://api.github.com/repos/{repo}/issues"
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    try:
        existing = requests.get(api, headers=headers, params={"state": "open", "per_page": 100}, timeout=30)
        if existing.ok and any(item.get("title") == title for item in existing.json()):
            log(f"[issue] já existe aberto: {title}")
            return
        run_url = ""
        if os.getenv("GITHUB_RUN_ID"):
            run_url = f"\n\nExecução: {os.getenv('GITHUB_SERVER_URL', 'https://github.com')}/{repo}/actions/runs/{os.getenv('GITHUB_RUN_ID')}"
        resp = requests.post(api, headers=headers, json={"title": title, "body": body + run_url}, timeout=30)
        if not resp.ok:
            warn(f"Não consegui abrir o aviso '{title}': {resp.status_code} {resp.text[:200]}")
    except requests.RequestException as exc:
        warn(f"Não consegui abrir o aviso '{title}': {exc}")
