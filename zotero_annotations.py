#!/usr/bin/env python3
"""
zotero_annotations.py - read Zotero highlights, grouped by colour.

Read-only. Nothing is written back to Zotero, ever. Zotero must be running
(local API, same as zotero_import.py).

The convention: the colour you highlight in IS the instruction to the agent.

    yellow   finding    -> ## Findings          (a claim, needs a page)
    green    data       -> ## Data and study area
    blue     method     -> ## Method
    red      limit      -> ## Limits
    purple   concept    -> a Notes/ page, or ## Links
    orange   quote      -> verbatim, ## Leads (unverified)

Anything unmapped is listed, never guessed at. Colour is classified by hue, so
shades drift (#ffff00 and #ffd400 are both yellow) without breaking the scheme.

Usage:
    python zotero_annotations.py --list
    python zotero_annotations.py "Meira"
    python zotero_annotations.py "Meira" --pages
    python zotero_annotations.py --key P4DPA5ZC --markdown
"""

import argparse
import colorsys
import glob
import json
import os
import re
import sys
import urllib.error
import urllib.request

VAULT = os.path.dirname(os.path.abspath(__file__))
SOURCES = os.path.join(VAULT, "Papers")
STORAGE = r"D:\OneDrive\Reference\storage"
API = "http://localhost:23119/api/users/0"
UA = "hydrology-kb/1.0"

# hue band -> role. Zotero's own palette sits inside these bands.
ROLES = [
    ("finding", "yellow", 45, 70),
    ("data", "green", 70, 165),
    ("method", "cyan", 165, 195),
    ("method", "blue", 195, 245),
    ("concept", "purple", 245, 290),
    ("quote", "magenta", 290, 345),
    ("limit", "red", 345, 360),
    ("limit", "red", 0, 15),
    ("quote", "orange", 15, 45),
]
ORDER = ["finding", "data", "method", "limit", "concept", "quote", "unmapped"]
HEAD = {
    "finding": "## Findings",
    "data": "## Data and study area",
    "method": "## Method",
    "limit": "## Limits",
    "concept": "## Links",
    "quote": "## Leads (unverified)",
    "unmapped": "## Unmapped colours",
}


# ---------------------------------------------------------------- zotero

def api_get(path):
    req = urllib.request.Request(API + path, headers={
        "Zotero-API-Version": "3", "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def require_zotero():
    try:
        api_get("/collections?limit=1")
    except (urllib.error.URLError, OSError) as e:
        sys.exit("Cannot reach Zotero at http://localhost:23119/api\n"
                 "Open Zotero; Settings -> Advanced -> allow other applications "
                 f"on this computer to communicate with Zotero.\n({e})")


def all_annotations():
    return sweep("annotation")


def top_items():
    out, start = [], 0
    while True:
        page = api_get(f"/items/top?limit=100&start={start}")
        if not page:
            break
        out.extend(page)
        start += len(page)
        if len(page) < 100:
            break
    return out


def sweep(item_type):
    """Every item of one type, paginated. Two sweeps beat one call per paper."""
    out, start = [], 0
    while True:
        page = api_get(f"/items?itemType={item_type}&limit=100&start={start}")
        if not page:
            break
        out.extend(page)
        start += len(page)
    return out


def parent_map():
    """attachment key -> parent paper key."""
    m = {}
    for a in sweep("attachment"):
        d = a["data"]
        if d.get("parentItem"):
            m[a["key"]] = d["parentItem"]
    return m


def resolve(query):
    """Paper key, zotero:// link, or a title substring."""
    m = re.search(r"items/([A-Z0-9]{8})", query)
    if m:
        return m.group(1), query
    if re.fullmatch(r"[A-Z0-9]{8}", query.strip()):
        return query.strip(), query
    q = query.lower()
    hits = [i for i in top_items() if q in (i["data"].get("title") or "").lower()]
    if not hits:
        sys.exit(f"No item matching {query!r}. Try --list.")
    if len(hits) > 1:
        sys.exit("Ambiguous: " + " | ".join(h["data"]["title"][:60] for h in hits))
    return hits[0]["key"], hits[0]["data"]["title"]


def vault_note(key):
    for f in glob.glob(os.path.join(SOURCES, "*.md")):
        try:
            t = open(f, encoding="utf-8").read()
        except OSError:
            continue
        if f"items/{key}" in t:
            r = re.search(r"^read:\s*(\S+)", t, re.M)
            return os.path.basename(f), (r.group(1) if r else "?")
    return None, None


# ---------------------------------------------------------------- colour

def role_of(hexcol):
    h = (hexcol or "").lstrip("#")
    if len(h) != 6:
        return "unmapped"
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, ss, vv = colorsys.rgb_to_hsv(r, g, b)
    if ss < 0.15:                      # grey: deliberate "skip"
        return "unmapped"
    deg = hh * 360
    for role, _name, lo, hi in ROLES:
        if lo <= deg < hi:
            return role
    return "unmapped"


# ---------------------------------------------------------------- pages

FOOT = [re.compile(r"^(\d{1,4})$"),
        re.compile(r"^(\d{1,4})\s*(?:of|/)\s*\d{1,4}$"),
        re.compile(r"^(?:page|p\.?)\s*(\d{1,4})$", re.I)]


def printed_pages(pdf):
    """pageIndex -> printed page number, from the footer. {} if the PDF has none."""
    try:
        import pymupdf
    except ImportError:
        return {}
    doc = pymupdf.open(pdf)
    found = {}
    for i in range(doc.page_count):
        lines = [l.strip() for l in doc[i].get_text().splitlines() if l.strip()]
        for line in (lines[-3:] + lines[:3]):
            for pat in FOOT:
                m = pat.match(line)
                if m:
                    found[i] = int(m.group(1))
                    break
            if i in found:
                break
    return found


def page_offsets(printed):
    """Most common (printed - pdf_page) across the document."""
    from collections import Counter
    c = Counter(v - (k + 1) for k, v in printed.items())
    return c.most_common(1)[0][0] if c else None


# ---------------------------------------------------------------- render

def collect(paper_key):
    pm = parent_map()
    atts = [k for k, v in pm.items() if v == paper_key]
    anns = [a for a in all_annotations() if a["data"].get("parentItem") in set(atts)]
    anns.sort(key=lambda a: a["data"].get("annotationSortIndex") or "")
    return atts, anns


def pdffile_annots(path):
    """Highlights embedded in a PDF file, in Zotero's annotation shape.

    Lets a highlighted copy be ingested without Zotero: the colour is in the
    annotation, the page is the PDF page, and the text is read off the page.
    """
    import pymupdf
    doc = pymupdf.open(path)
    out = []
    for pno in range(doc.page_count):
        for a in doc[pno].annots() or []:
            if a.type[1] not in ("Highlight", "Underline", "Squiggly", "StrikeOut"):
                continue
            col = a.colors.get("stroke")
            hexcol = "#%02X%02X%02X" % tuple(int(round(c * 255)) for c in col) if col else None
            try:
                txt = a.info.get("content") or ""
            except Exception:
                txt = ""
            if not txt.strip():
                txt = doc[pno].get_textbox(a.rect)
            out.append({"data": {
                "annotationColor": hexcol,
                "annotationText": txt,
                "annotationPageLabel": str(pno + 1),
                "annotationSortIndex": "%05d" % pno,
                "annotationComment": "",
            }})
    return out


def show(paper_key, title, anns, atts, want_pages, as_markdown, pdf_path=None):
    groups = {r: [] for r in ORDER}
    for a in anns:
        d = a["data"]
        groups[role_of(d.get("annotationColor"))].append(d)

    # page mapping: pdf page label -> printed page, when the PDF prints numbers
    offset, note = None, ""
    if want_pages:
        pdfs = [pdf_path] if pdf_path else \
            [p for k in atts for p in glob.glob(os.path.join(STORAGE, k, "*.pdf"))]
        if pdfs:
            printed = printed_pages(pdfs[0])
            offset = page_offsets(printed)
            note = f"  (PDF: {os.path.basename(pdfs[0])}, offset {offset:+d})" if offset is not None \
                else "  (PDF prints no page numbers)"

    print(f"\n{title}\n{paper_key}{note}")
    print(f"{len(anns)} annotations\n")
    for role in ORDER:
        rows = groups[role]
        if not rows:
            continue
        print(f"{HEAD[role]}  [{len(rows)}]")
        for d in rows:
            pg = d.get("annotationPageLabel") or "?"
            if offset is not None and str(pg).isdigit():
                pg = f"p. {int(pg) + offset}"
            else:
                pg = f"pdf {pg}"
            txt = " ".join((d.get("annotationText") or "").split())
            com = " ".join((d.get("annotationComment") or "").split())
            print(f"  - [{pg}] {txt}")
            if com:
                print(f"        note: {com}")
        print()


def listing():
    anns = all_annotations()
    pm = parent_map()
    titles = {i["key"]: i["data"]["title"] for i in top_items()}

    by_paper = {}
    for a in anns:
        paper = pm.get(a["data"]["parentItem"])
        if paper:
            by_paper.setdefault(paper, []).append(a)

    rows = []
    for key, mine in by_paper.items():
        note, read = vault_note(key)
        roles = {}
        for a in mine:
            r = role_of(a["data"].get("annotationColor"))
            roles[r] = roles.get(r, 0) + 1
        rows.append((len(mine), key, titles.get(key, "?"), note, read, roles))
    rows.sort(key=lambda x: -x[0])

    print(f"{'anns':>5}  {'read':<6} {'note':<44} colours")
    for n, key, title, note, read, roles in rows:
        label = (note[:42] if note else "*** no note *** " + title[:26])
        print(f"{n:>5}  {(read or '-'):<6} {label:<44} "
              + " ".join(f"{k}:{v}" for k, v in sorted(roles.items())))
    print(f"\n{len(rows)} papers highlighted · {len(anns)} annotations · "
          f"{sum(1 for r in rows if r[3])} already have a note")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("paper", nargs="?", help="title substring, item key, or zotero:// link")
    ap.add_argument("--key", help="Zotero item key")
    ap.add_argument("--list", action="store_true", help="papers that have highlights")
    ap.add_argument("--pages", action="store_true", help="resolve journal page numbers from the PDF")
    ap.add_argument("--markdown", action="store_true", help="emit note sections")
    ap.add_argument("--pdf", help="read highlights embedded in a PDF file instead of Zotero")
    args = ap.parse_args()

    if args.pdf:
        anns = pdffile_annots(args.pdf)
        if not anns:
            print(f"No embedded highlights in {args.pdf}")
            return 0
        show("(pdf)", os.path.basename(args.pdf), anns, [], True, args.markdown,
             pdf_path=args.pdf)
        return 0

    require_zotero()
    if args.list or not (args.paper or args.key):
        listing()
        return 0

    key, title = resolve(args.key or args.paper)
    atts, anns = collect(key)
    if not anns:
        print(f"No highlights on {title}.")
        return 0
    show(key, title, anns, atts, args.pages or args.markdown, args.markdown)
    return 0


if __name__ == "__main__":
    sys.exit(main())
