#!/usr/bin/env python3
"""Fetch open-licence museum images for the long-form videos, with their licence on record.

    python fetch_assets.py --query "Marcus Aurelius" --limit 12 --out assets/

Sources (only public domain / CC0; we credit them anyway in the video description):
  - Wikimedia Commons (files marked public domain or CC0)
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

UA = {"User-Agent": "SteadfastMedia/1.0 (github.com/mpmentalidadeprospera-dot/Steadfast-media)",
      "AIC-User-Agent": "SteadfastMedia (github.com/mpmentalidadeprospera-dot/Steadfast-media)"}
OPEN = ("public domain", "pd", "cc0", "cc-zero", "cc zero")
MAX_SIDE = 2400


def save(out: Path, key: str, url: str, meta: dict) -> bool:
    folder = out / key
    if (folder / "image.jpg").exists():
        return False
    for attempt in range(4):  # Commons answers 429 when downloads come too fast: wait and retry
        try:
            r = requests.get(url, headers=UA, timeout=60)
        except requests.RequestException as e:
            print(f"  {key}: {type(e).__name__}")
            return False
        if r.status_code != 429:
            break
        time.sleep(6 * (attempt + 1))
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
    if r.status_code != 200:
        print("  " + r.text[:400].replace("\n", " "))
        return 0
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
        url = f"https://www.artic.edu/iiif/2/{a['image_id']}/full/843,/0/default.jpg"
        meta = {"source": "Art Institute of Chicago", "license": "CC0 1.0", "id": a["id"], "title": a.get("title", ""),
                "date": a.get("date_display", ""), "medium": a.get("medium_display", ""),
                "page": f"https://www.artic.edu/artworks/{a['id']}", "query": query}
        n += save(out, f"aic-{a['id']}", url, meta)
    return n


def aic_hd(art_id: str, out: Path) -> int:
    """"aichd:ID": one Art Institute of Chicago work at 1686 px wide (the default search keeps 843 px, too soft for a
    full-screen face or a thumbnail). Saved as aichd-ID."""
    r = requests.get(f"https://api.artic.edu/api/v1/artworks/{art_id}",
                     params={"fields": "id,title,image_id,is_public_domain,date_display,medium_display"}, headers=UA, timeout=30)
    a = (r.json() if r.status_code == 200 else {}).get("data") or {}
    if not a.get("is_public_domain") or not a.get("image_id"):
        print(f"aichd {art_id}: sem imagem em domínio público (HTTP {r.status_code})")
        return 0
    meta = {"source": "Art Institute of Chicago", "license": "CC0 1.0", "id": a["id"], "title": a.get("title", ""),
            "date": a.get("date_display", ""), "medium": a.get("medium_display", ""),
            "page": f"https://www.artic.edu/artworks/{a['id']}", "query": f"aichd:{art_id}"}
    for width in (1686, 1200):
        if save(out, f"aichd-{a['id']}", f"https://www.artic.edu/iiif/2/{a['image_id']}/full/{width},/0/default.jpg", meta):
            return 1
    return 0


def commons(query: str, limit: int, out: Path) -> int:
    """Wikimedia Commons, only files marked public domain or CC0 (no share-alike strings attached)."""
    r = requests.get("https://commons.wikimedia.org/w/api.php", headers=UA, timeout=30, params={
        "action": "query", "format": "json", "generator": "search", "gsrsearch": f"filetype:bitmap {query}",
        "gsrnamespace": 6, "gsrlimit": limit * 6, "prop": "imageinfo", "iiprop": "url|extmetadata|size",
        "iiurlwidth": MAX_SIDE})
    pages = sorted((r.json().get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    print(f"commons '{query}': {len(pages)} arquivos")
    n = 0
    for pg in pages:
        if n >= limit:
            break
        info = (pg.get("imageinfo") or [{}])[0]
        em = info.get("extmetadata", {})
        lic = em.get("LicenseShortName", {}).get("value", "")
        if not lic.lower().startswith(OPEN) or info.get("width", 0) < 900:
            continue
        artist = em.get("Artist", {}).get("value", "")
        import re
        meta = {"source": "Wikimedia Commons", "license": lic, "id": pg["pageid"], "title": pg["title"].removeprefix("File:"),
                "author": re.sub("<[^>]+>", "", artist).strip()[:120], "date": em.get("DateTimeOriginal", {}).get("value", "")[:40],
                "page": info.get("descriptionurl", ""), "query": query}
        n += save(out, f"wc-{pg['pageid']}", info.get("thumburl") or info["url"], meta)
        time.sleep(1.5)
    return n


def youtube_ref(video_id: str, out: Path) -> int:
    """Thumbnail of a reference video, for study only (never used in our art). Lands in <out>/../refs/yt-<id>/."""
    folder = out.parent / "refs" / f"yt-{video_id}"
    if (folder / "thumb.jpg").exists():
        return 0
    for size in ("maxresdefault", "sddefault", "hqdefault"):
        r = requests.get(f"https://i.ytimg.com/vi/{video_id}/{size}.jpg", headers=UA, timeout=30)
        if r.status_code == 200 and len(r.content) > 5000:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "thumb.jpg").write_bytes(r.content)
            meta = {"video": f"https://www.youtube.com/watch?v={video_id}", "size": size,
                    "license": "referência para estudo; não usar em arte nossa"}
            try:
                o = requests.get("https://www.youtube.com/oembed", params={"url": meta["video"], "format": "json"},
                                 headers=UA, timeout=30).json()
                meta.update(title=o.get("title", ""), channel=o.get("author_name", ""))
            except Exception:
                pass
            (folder / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
            print(f"ok ref yt-{video_id}: {meta.get('title', '')[:60]}")
            return 1
    print(f"  yt-{video_id}: sem thumbnail")
    return 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", action="append", required=True, help="repeatable")
    ap.add_argument("--limit", type=int, default=10, help="per query and source")
    ap.add_argument("--sources", default="commons,met,aic")
    ap.add_argument("--out", type=Path, default=Path("assets"))
    args = ap.parse_args()
    total = 0
    for q in args.query:
        if q.startswith("yt:"):          # "yt:VIDEOID": a reference thumbnail to study (see youtube_ref)
            total += youtube_ref(q[3:].strip(), args.out)
            continue
        if q.startswith("aichd:"):       # "aichd:ID": one AIC work at 1686 px (full-screen faces, thumbnails)
            total += aic_hd(q[6:].strip(), args.out)
            continue
        for name, fn in (("met", met), ("aic", aic), ("commons", commons)):
            if name in args.sources:
                try:  # one slow or failing source must not lose the images already saved by the others
                    total += fn(q, args.limit, args.out)
                except Exception as e:  # noqa: BLE001
                    print(f"{name} '{q}': falhou ({type(e).__name__}: {str(e)[:120]})")
    print(f"total novas: {total}")


if __name__ == "__main__":
    main()
