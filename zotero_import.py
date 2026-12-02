#!/usr/bin/env python3
"""
zotero_import.py - generate source-note stubs from Zotero's local API.

Zotero must be running. No API key needed: the local API is read-only by default,
and this script only reads. Nothing is written back to Zotero, ever.

Usage:
    python zotero_import.py --list-collections
    python zotero_import.py --collection "Hydrology-KB" --dry-run
    python zotero_import.py --collection "Hydrology-KB" --theme drought-processes
    python zotero_import.py --limit 20

Existing notes are never overwritten (unless --force, which you should not use).
Imported notes arrive at read: none, provenance: none — placeholders for future passes.
"""

import argparse
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from datetime import date

VAULT = os.path.dirname(os.path.abspath(__file__))
SOURCES = os.path.join(VAULT, "01-Sources")
API = "http://localhost:23119/api/users/0"
UA = "hydrology-kb/1.0"

SAFE = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def api_get(path):
    req = urllib.request.Request(API + path, headers={
        "Zotero-API-Version": "3",
        "User-Agent": UA,
    })
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8")), dict(r.headers)


def require_zotero():
    try:
        api_get("/collections?limit=1")
    except (urllib.error.URLError, OSError) as e:
        sys.exit(
            "Cannot reach Zotero at http://localhost:23119/api\n"
            "Open Zotero and make sure Settings -> Advanced -> "
            "'Allow other applications on this computer to communicate with Zotero' is on.\n"
            f"({e})"
        )


def collections():
    cols, _ = api_get("/collections?limit=100")
    return [(c["key"], c["data"]["name"], c.get("meta", {}).get("numItems", 0)) for c in cols]


def items(collection_key=None, limit=None):
    out, start = [], 0
    base = f"/collections/{collection_key}/items/top" if collection_key else "/items/top"
    while True:
        page, _ = api_get(f"{base}?limit=100&start={start}")
        if not page:
            break
        out.extend(page)
        start += len(page)
        if len(page) < 100 or (limit and len(out) >= limit):
            break
    return out[:limit] if limit else out


def slug(text, maxlen=70):
    text = unicodedata.normalize("NFKD", text or "")
    text = (text.replace("\u2010", "-").replace("\u2011", "-")
                .replace("\u2013", "-").replace("\u2014", "-").replace("\u2212", "-")
                .replace("\u2018", "'").replace("\u2019", "'")
                .replace("\u201c", '"').replace("\u201d", '"'))
    text = text.encode("ascii", "ignore").decode("ascii")
    text = SAFE.sub("", text).replace("&", "and")
    text = re.sub(r"\s+", " ", text).strip().rstrip(".")
    return text[:maxlen].strip()


def extract_year(datestr):
    """Zotero dates are messy: '2001', '2020-07-28', '1/2001', 'Spring 1999'."""
    m = re.search(r"(1[89]\d{2}|20\d{2})", datestr or "")
    return m.group(1) if m else ""


def surname(creators):
    if not creators:
        return "Anon"
    c = creators[0]
    return (c.get("lastName") or c.get("name") or "Anon").strip()


def fmt_authors(creators):
    names = []
    for c in creators:
        if c.get("lastName"):
            names.append(f'{c["lastName"]}, {c.get("firstName", "")}'.strip().rstrip(","))
        elif c.get("name"):
            names.append(c["name"])
    return names


KIND = {
    "journalArticle": "article", "book": "book", "bookSection": "book",
    "report": "report", "thesis": "thesis", "conferencePaper": "preprint",
    "preprint": "preprint", "dataset": "dataset", "computerProgram": "software",
    "manuscript": "preprint",
}


def build_note(item, args):
    d = item["data"]
    creators = d.get("creators", [])
    authors = fmt_authors(creators)
    year = extract_year(d.get("date"))
    title = (d.get("title") or "untitled").replace('"', "'")
    venue = (d.get("publicationTitle") or d.get("bookTitle") or
             d.get("websiteTitle") or d.get("publisher") or "").replace('"', "'")
    abstract = (d.get("abstractNote") or "_No abstract in Zotero._").strip()
    kind = KIND.get(d.get("itemType"), "article")
    author_yaml = "\n".join(f'  - "{a}"' for a in authors) or '  - ""'

    return f"""---
type: source
kind: {kind}
title: "{title}"
authors:
{author_yaml}
year: {year or 'null'}
venue: "{venue}"
doi: "{d.get('DOI', '')}"
zotero: "zotero://select/items/{d['key']}"
theme: [{args.theme}]
phase: {args.phase}
read: none
provenance: none
verified: false
priority: P2
rating: 0
status: active
created: {date.today()}
---

## What it is

{abstract}

## Question it answers

_Not yet read._

## Data and study area

## Method

## Leads (unverified)

## Why it matters to me

## Links
"""


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--list-collections", action="store_true")
    ap.add_argument("--collection", default=None, help="collection name (exact or substring)")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--theme", default="unassigned")
    ap.add_argument("--phase", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="overwrite existing notes (avoid)")
    args = ap.parse_args()

    require_zotero()

    if args.list_collections:
        print(f"{'items':>6}  key        name")
        for key, name, n in sorted(collections(), key=lambda x: -x[2]):
            print(f"{n:>6}  {key}  {name}")
        return 0

    col_key = None
    if args.collection:
        match = [c for c in collections() if c[1].lower() == args.collection.lower()]
        if not match:
            match = [c for c in collections() if args.collection.lower() in c[1].lower()]
        if not match:
            sys.exit(f"No collection matching {args.collection!r}. Try --list-collections.")
        if len(match) > 1:
            sys.exit("Ambiguous: " + ", ".join(c[1] for c in match))
        col_key, col_name = match[0][0], match[0][1]
        print(f"Collection: {col_name} ({col_key})")

    rows = items(col_key, args.limit)
    if not rows:
        print("No items found.")
        return 0

    os.makedirs(SOURCES, exist_ok=True)
    made, skipped = 0, 0

    for item in rows:
        d = item["data"]
        if d.get("itemType") in ("attachment", "note", "annotation"):
            continue
        title = slug(d.get("title", "untitled"))
        year = extract_year(d.get("date"))
        name = slug(f"{surname(d.get('creators', []))} {year} - {title}")
        path = os.path.join(SOURCES, name + ".md")

        if os.path.exists(path) and not args.force:
            skipped += 1
            continue
        if args.dry_run:
            print(f"  would create: {name}.md")
            made += 1
            continue

        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(build_note(item, args))
        print(f"  created: {name}.md")
        made += 1

    print(f"\n{made} created, {skipped} already present")
    if made:
        print("Next: python lint.py — then read, verify DOIs, set read/provenance.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
