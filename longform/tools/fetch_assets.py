#!/usr/bin/env python3
"""Fetch open-licence museum images for the long-form videos, with their licence on record.

    python fetch_assets.py --query "Marcus Aurelius" --limit 12 --out assets/

Sources (both CC0, no attribution required, but we credit them anyway in the description):
  - The Metropolitan Museum of Art Open Access (collectionapi.metmuseum.org)
  - Art Institute of Chicago (api.artic.edu, IIIF images)
Each image lands in <out>/<source>-<id>/ as image.jpg (longest side <= 2400 px) and meta.json.
Runs on GitHub Actions: the Claude sandbox cannot reach these sites.
"""

from __future__ import annotations

import argparse
import io
import json
import time
from pathlib import Path

import requests
from PIL import Image

UA = {"User-Agent": "SteadfastMedia/1.0 (github.com/mpmentalidadeprospera-dot/Steadfast-media)"}
MAX_SIDE = 2400


def save(out: Path, key: str, url: str, meta: dict) -> bool:
    folder = out / key
    if (folder / "image.jpg").exists():
        return False
    r = requests.get(url, headers=UA, timeout=60)
    if r.status_code != 200 or not r.headers.get("content-type", "").startswith("image"):
        print(f"  {key}: imagem HTTP {r.status_code} {r.headers.get('content-type')}")
        return False
    img = Image.open(io.BytesIO(r.content)).convert("RGB")
    img.thumbnail((MAX_SIDE, MAX_SIDE))
    folder.mkdir(parents=True, exist_ok=True)
    img.save(folder / "image.jpg", quality=90)
    meta.update({"width": img.width, "height": img.height, "image_url": url})
    (folder / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print(f"ok {key}: {meta['title'][:70]}")
    return True


def met(query: str, limit: int, out: Path) -> int:
    r = requests.get("https://collectionapi.metmuseum.org/public/collection/v1/search",
                     params={"q": query, "hasImages": "true"}, headers=UA, timeout=30)
    print(f"met '{query}': HTTP {r.status_code}, {r.headers.get('content-type')}, {len(r.content)} bytes")
    try:
        ids = (r.json().get("objectIDs") or [])[: limit * 4]
    except ValueError:
        print(r.text[:300])
        return 0
    print(f"met '{query}': {len(ids)} ids")
    n = 0
    for oid in ids:
        if n >= limit:
            break
        ro = requests.get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}", headers=UA, timeout=30)
        try:
            o = ro.json()
        except ValueError:
            print(f"  {oid}: HTTP {ro.status_code} sem JSON")
            continue
        if not o.get("isPublicDomain") or not o.get("primaryImage"):
            print(f"  {oid}: pulado (domínio público={o.get('isPublicDomain')}, imagem={bool(o.get('primaryImage'))})")
            continue
        meta = {"source": "The Metropolitan Museum of Art", "license": "CC0 1.0 (Open Access)", "id": oid,
                "title": o.get("title", ""), "date": o.get("objectDate", ""), "culture": o.get("culture", ""),
                "medium": o.get("medium", ""), "page": o.get("objectURL", ""), "query": query}
        n += save(out, f"met-{oid}", o["primaryImage"], meta)
        time.sleep(0.2)
    return n


def aic(query: str, limit: int, out: Path) -> int:
    r = requests.get("https://api.artic.edu/api/v1/artworks/search",
                     params={"q": query, "limit": limit * 3, "fields": "id,title,image_id,is_public_domain,date_display,medium_display"},
                     headers=UA, timeout=30)
    print(f"aic '{query}': HTTP {r.status_code}")
    try:
        data = r.json().get("data", [])
    except ValueError:
        print(r.text[:300])
        return 0
    print(f"aic '{query}': {len(data)} obras")
    n = 0
    for a in data:
        if n >= limit:
            break
        if not a.get("is_public_domain") or not a.get("image_id"):
            continue
        url = f"https://www.artic.edu/iiif/2/{a['image_id']}/full/1686,/0/default.jpg"
        meta = {"source": "Art Institute of Chicago", "license": "CC0 1.0", "id": a["id"], "title": a.get("title", ""),
                "date": a.get("date_display", ""), "medium": a.get("medium_display", ""),
                "page": f"https://www.artic.edu/artworks/{a['id']}", "query": query}
        n += save(out, f"aic-{a['id']}", url, meta)
    return n


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", action="append", required=True, help="repeatable")
    ap.add_argument("--limit", type=int, default=10, help="per query and source")
    ap.add_argument("--sources", default="met,aic")
    ap.add_argument("--out", type=Path, default=Path("assets"))
    args = ap.parse_args()
    total = 0
    for q in args.query:
        if "met" in args.sources:
            total += met(q, args.limit, args.out)
        if "aic" in args.sources:
            total += aic(q, args.limit, args.out)
    print(f"total novas: {total}")


if __name__ == "__main__":
    main()
