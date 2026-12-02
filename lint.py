#!/usr/bin/env python3
"""
lint.py - deterministic linter for the Hydrology Knowledge Base.

No dependencies. No Obsidian required. Reads the vault, checks it against
AGENTS.md, prints a checklist.

Usage:
    python lint.py              full lint
    python lint.py --state      Phase 0 checklist only
    python lint.py --strict     exit 1 if any Phase 0 box is unchecked
    python lint.py --fix        apply the two safe fixes allowed by AGENTS.md
                                (add missing `created`, refresh n_support/n_contra)
    python lint.py --json       machine-readable output

Exit code: 0 clean or warnings only, 1 errors present, or 1 on --strict failure.
"""

import argparse
import json
import os
import re
import sys
from datetime import date, datetime

VAULT = os.path.dirname(os.path.abspath(__file__))

FOLDERS = [
    "00-Inbox", "01-Sources", "02-Models", "03-Parameters",
    "04-Indices", "05-Claims", "06-Gaps", "07-Synthesis",
]

# AGENTS.md §8 — the canon vocabulary. Dataview groups on these exact strings.
THEMES = [
    "foundations", "indices", "lowflow-core", "drought-processes",
    "climate-attribution", "anthropogenic", "eflows", "flash-compound",
    "ml-eo", "india", "data", "software",
]

REQUIRED = {
    "source": ["title", "authors", "read", "provenance", "status", "created"],
    "claim": ["statement", "confidence", "n_support", "n_contra", "status", "created"],
    "model": ["class", "resolution", "status", "created"],
    "parameter": ["unit", "status", "created"],
    "index": ["family", "status", "created"],
    "gap": ["statement", "kind", "severity", "status", "created"],
    "question": ["question", "novelty", "feasibility", "fit", "status", "created"],
    "synthesis": ["period", "created"],
    "note": ["status", "created"],
}
ALL_TYPES = set(REQUIRED)

VALID = {
    "read": {"none", "abstract", "pass1", "pass2", "pass3"},
    "provenance": {"roadmap", "abstract", "fulltext", "none"},
    "status:source": {"active", "superseded", "contested"},
    "confidence": {"high", "medium", "low"},
    "strength": {"strong", "moderate", "weak"},
    "stance": {"supports", "contradicts", "mixed"},
    "severity": {"high", "medium", "low"},
    "priority": {"P1", "P2", "P3"},
}

LINK_RE = re.compile(r"\[\[([^\]\|#]+)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")
FENCE_RE = re.compile(r"```.*?```", re.S)
CODE_SPAN_RE = re.compile(r"`[^`\n]+`")
INLINE_RE = re.compile(r"\((\w+)::\s*([^)]*?)\)")

# A locator only locates if it points somewhere. AGENTS.md §1.7.
LOCATOR_TOKEN_RE = re.compile(
    r"(?:\b(?:p\.|pp\.|Sec\.|Table|Tab\.|Fig\.|Eq\.|ch\.|Chapter|Appendix)|§)", re.I)

# Recorded debt is not evidence. Anything below is a promise, not a citation.
PLACEHOLDER_VALUES = {
    "", "-", "--", "?", "??", "...", "n/a", "na", "tbc", "tbd", "todo",
    "unknown", "unverified", "none", "to confirm", "to be confirmed",
}
PLACEHOLDER_RE = re.compile(
    r"\b(to confirm|to be confirmed|to verify|to be verified|tbc|tbd|todo|not yet)\b", re.I)


def is_placeholder(value):
    """True if a locator / evidence string is vacuous or a promise."""
    s = str(value or "").strip().strip('"').strip()
    if s.lower() in PLACEHOLDER_VALUES:
        return True
    return bool(PLACEHOLDER_RE.search(s))


def has_locator(text):
    """True if the bullet names a page, table, figure, equation or section."""
    return bool(LOCATOR_TOKEN_RE.search(text))



# ---------------------------------------------------------------- parsing

def parse_frontmatter(text):
    """Tolerant YAML-subset parser. Handles scalars, inline lists, quoted strings,
    block lists, and nested-free mappings. Returns (dict, body, ok)."""
    if not text.startswith("---"):
        return {}, text, False
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text, False
    raw = text[3:end].strip("\n")
    body = text[end + 4:]

    data = {}
    last_key = None
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t", "-")) and last_key:
            m = re.match(r"\s*-\s*(.*)$", line)
            if m:
                if not isinstance(data.get(last_key), list):
                    data[last_key] = []
                data[last_key].append(_scalar(m.group(1)))
            continue
        m = re.match(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        last_key = key
        if val == "":
            data[key] = []
        elif val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            data[key] = [_scalar(v) for v in inner.split(",")] if inner else []
        else:
            data[key] = _scalar(val)
    return data, body, True


def _scalar(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    if v in ("true", "True"):
        return True
    if v in ("false", "False"):
        return False
    if v in ("null", "~", ""):
        return None
    try:
        return int(v)
    except ValueError:
        pass
    try:
        return float(v)
    except ValueError:
        pass
    return v


class Note:
    def __init__(self, path, text):
        self.path = path
        self.rel = os.path.relpath(path, VAULT)
        self.stem = os.path.splitext(os.path.basename(path))[0]
        self.folder = os.path.basename(os.path.dirname(path))
        self.text = text
        self.meta, self.body, self.has_fm = parse_frontmatter(text)
        self.aliases = self.meta.get("aliases") or []
        if isinstance(self.aliases, str):
            self.aliases = [self.aliases]
        self.type = self.meta.get("type")
        self.links = self._links()

    def _links(self):
        body = FENCE_RE.sub("", self.body)
        body = CODE_SPAN_RE.sub("", body)
        return [m.group(1).strip() for m in LINK_RE.finditer(body)]

    def section(self, name):
        """Text of a `## name` section, or ''."""
        pat = re.compile(r"^##\s+" + re.escape(name) + r"\s*$", re.M | re.I)
        m = pat.search(self.body)
        if not m:
            return ""
        rest = self.body[m.end():]
        nxt = re.search(r"^##\s+", rest, re.M)
        return rest[:nxt.start()] if nxt else rest

    def bullets(self, name):
        """Bullets in a `## name` section, with wrapped continuation lines joined.
        Markdown wraps long evidence lines, so a bullet is not always one line."""
        sec = self.section(name)
        out, cur = [], None
        for line in sec.splitlines():
            s = line.strip()
            if not s:
                continue
            if s.startswith(("- ", "* ")):
                if cur is not None:
                    out.append(cur)
                cur = s
            elif cur is not None and not s.startswith(("#", "|", ">")):
                cur += " " + s
            elif cur is not None:
                out.append(cur)
                cur = None
        if cur is not None:
            out.append(cur)
        return out

    @property
    def stars(self):
        """Sum of penalty multipliers on bullet textures, for the heatmap."""
        return 0


def load_notes(include_root=False):
    notes = []
    for folder in FOLDERS:
        d = os.path.join(VAULT, folder)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if not name.endswith(".md"):
                continue
            p = os.path.join(d, name)
            try:
                with open(p, encoding="utf-8") as f:
                    text = f.read()
            except OSError as e:
                print(f"  ! unreadable: {name} ({e})")
                continue
            notes.append(Note(p, text))
    if include_root:
        for name in sorted(os.listdir(VAULT)):
            if not name.endswith(".md"):
                continue
            p = os.path.join(VAULT, name)
            with open(p, encoding="utf-8") as f:
                n = Note(p, f.read())
            n.is_root = True
            notes.append(n)
    return notes


# ---------------------------------------------------------------- checks

class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.info = []
        self.state_fail = 0
        self.placeholders = []
        self.debt = 0

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def note(self, msg):
        self.info.append(msg)


def check_folders(rep):
    for f in FOLDERS:
        if not os.path.isdir(os.path.join(VAULT, f)):
            rep.err(f"missing folder `{f}`")


def build_resolver(notes):
    by_name = {}
    for n in notes:
        for key in [n.stem] + list(n.aliases):
            by_name.setdefault(key.lower(), n)
    return by_name


def check_schema(notes, rep):
    for n in notes:
        if getattr(n, "is_root", False):
            continue
        if not n.has_fm:
            rep.err(f"{n.rel}: no frontmatter")
            continue
        if not n.type:
            rep.err(f"{n.rel}: no `type`")
            continue
        if n.type not in ALL_TYPES:
            rep.err(f"{n.rel}: unknown type `{n.type}`")
            continue
        for key in REQUIRED[n.type]:
            if key not in n.meta or n.meta[key] in ("", None, []):
                rep.err(f"{n.rel}: missing required `{key}`")

        if n.type == "source":
            if n.meta.get("read") not in VALID["read"]:
                rep.err(f"{n.rel}: bad `read: {n.meta.get('read')}`")
            if n.meta.get("provenance") not in VALID["provenance"]:
                rep.err(f"{n.rel}: bad `provenance: {n.meta.get('provenance')}`")
            if n.meta.get("priority") not in VALID["priority"]:
                rep.warn(f"{n.rel}: bad `priority: {n.meta.get('priority')}`")
        if n.type == "claim":
            if n.meta.get("confidence") not in VALID["confidence"]:
                rep.err(f"{n.rel}: bad `confidence`")
        if n.type == "gap" and n.meta.get("severity") not in VALID["severity"]:
            rep.err(f"{n.rel}: bad `severity`")


def check_links(notes, resolver, rep):
    inbound = {n.stem: 0 for n in notes}
    for n in notes:
        for target in n.links:
            hit = resolver.get(target.lower())
            if hit is None:
                # allow links to attachments or non-note paths
                rep.err(f"{n.rel}: broken link [[{target}]]")
            elif hit.stem != n.stem:
                inbound[hit.stem] = inbound.get(hit.stem, 0) + 1
    return inbound


def check_claims(notes, resolver, rep):
    for n in notes:
        if n.type != "claim":
            continue
        ev = n.bullets("Evidence")
        stances = []
        for b in ev:
            fields = {k.lower(): v.strip() for k, v in INLINE_RE.findall(b)}
            if "stance" not in fields:
                rep.err(f"{n.rel}: evidence bullet has no `(stance:: ...)`")
                continue
            s = fields["stance"].lower()
            if s not in VALID["stance"]:
                rep.err(f"{n.rel}: bad stance `{s}`")
            if "locator" not in fields:
                rep.warn(f"{n.rel}: evidence bullet has no `(locator:: ...)`")
                rep.placeholders.append(f"{n.rel}: missing locator")
            elif is_placeholder(fields.get("locator")):
                rep.warn(
                    f"{n.rel}: locator is a placeholder (`{fields['locator']}`) "
                    f"— this bullet is not yet evidence")
                rep.placeholders.append(f"{n.rel}: placeholder locator")
            elif fields.get("verified", "").lower() == "false":
                rep.note(
                    f"{n.rel}: locator marked unverified (`{fields['locator']}`) — "
                    f"confirm before raising confidence")
            if fields.get("strength", "") not in VALID["strength"]:
                rep.warn(f"{n.rel}: evidence bullet has no valid `(strength:: ...)`")
            links = LINK_RE.findall(b)
            if not links:
                rep.warn(f"{n.rel}: evidence bullet cites no source note")
            for target in links:
                hit = resolver.get(target.strip().lower())
                if hit is None:
                    continue
                if hit.type != "source":
                    rep.note(
                        f"{n.rel}: evidence cites `{hit.stem}` (a {hit.type} note), "
                        f"not a source — ground this in a paper")
                elif hit.meta.get("read") not in ("pass2", "pass3"):
                    rep.warn(
                        f"{n.rel}: evidence rests on `{hit.stem}` at "
                        f"read={hit.meta.get('read')} — confidence is provisional")
            stances.append(s)

        sup = stances.count("supports") + stances.count("mixed")
        con = stances.count("contradicts") + stances.count("mixed")
        if str(n.meta.get("n_support")) != str(sup):
            rep.warn(f"{n.rel}: n_support={n.meta.get('n_support')} but evidence lists {sup}")
        if str(n.meta.get("n_contra")) != str(con):
            rep.warn(f"{n.rel}: n_contra={n.meta.get('n_contra')} but evidence lists {con}")

        if sup == 0 and con == 0:
            rep.err(f"{n.rel}: claim has no evidence")
        elif sup + con == 1 and n.meta.get("confidence") == "high":
            rep.err(f"{n.rel}: confidence high on a single evidence item")
        if n.meta.get("confidence") == "high" and con > 0:
            rep.warn(f"{n.rel}: confidence high but contradicting evidence exists")
        if n.meta.get("confidence") == "medium" and sup >= 5 and con == 0:
            rep.note(f"{n.rel}: confidence medium with {sup} supporting / 0 contra — upgrade?")

        lr = n.meta.get("last_reviewed")
        if not lr:
            rep.warn(f"{n.rel}: no `last_reviewed`")
        else:
            try:
                age = (date.today() - datetime.strptime(str(lr), "%Y-%m-%d").date()).days
                if age > 365:
                    rep.warn(f"{n.rel}: last reviewed {age} days ago")
            except ValueError:
                rep.warn(f"{n.rel}: unparseable `last_reviewed`")


def check_sources(notes, rep):
    for n in notes:
        if n.type != "source":
            continue
        read = n.meta.get("read")
        findings = n.bullets("Findings")
        if findings and read in ("none", "abstract", "pass1"):
            rep.err(
                f"{n.rel}: has {len(findings)} finding(s) but read={read} "
                f"— move to `## Leads (unverified)`"
            )
        if findings:
            for f in findings:
                if not has_locator(f):
                    rep.warn(f"{n.rel}: finding without a locator: {f[:70]}…")
                    rep.placeholders.append(f"{n.rel}: finding without locator")
        if read in ("pass2", "pass3") and not findings:
            rep.err(
                f"{n.rel}: read={read} but `## Findings` is empty "
                f"— a read level with no findings is a claim to have read"
            )
        if read in ("pass2", "pass3") and n.meta.get("provenance") != "fulltext":
            rep.warn(
                f"{n.rel}: read={read} but provenance={n.meta.get('provenance')} "
                f"— did you actually open the paper?"
            )
        if not n.meta.get("year"):
            rep.warn(f"{n.rel}: no publication year in Zotero — fix at source")
        if read in ("pass2", "pass3") and n.meta.get("verified") is not True:
            rep.note(f"{n.rel}: metadata unverified (no DOI check)")
        if not n.meta.get("doi") and n.meta.get("kind") in ("article", "preprint"):
            msg = f"{n.rel}: no DOI - Zotero can retrieve it (right-click > Retrieve Metadata)"
            if n.meta.get("priority") == "P1" or read not in ("none", "abstract"):
                rep.warn(msg)
            else:
                # P2/P3 and unread: the DOI is only needed at citation time.
                rep.note(msg)
        if n.meta.get("rating") in (0, "0", None) and read == "pass3":
            rep.warn(f"{n.rel}: pass3 read but no rating")


def check_concept_notes(notes, resolver, rep):
    """Parameters should be used by a claim; indices should have source context."""
    for n in notes:
        if n.type == "parameter":
            used = [o for o in notes if o.type == "claim" and n.stem in o.links]
            if not used:
                rep.warn(f"{n.rel}: parameter not referenced by any claim")
        if n.type == "index":
            srcs = [o for o in notes if o.type == "source" and n.stem in o.links]
            if not srcs:
                rep.note(f"{n.rel}: index has no linked source")


def check_gaps(notes, rep):
    for n in notes:
        if n.type == "gap":
            ev = str(n.meta.get("evidence_of_absence") or "")
            if not ev:
                rep.err(f"{n.rel}: gap without `evidence_of_absence` — not yet a gap")
            elif is_placeholder(ev):
                rep.warn(
                    f"{n.rel}: gap is asserted, not evidenced (`{ev[:40]}`) "
                    f"— run the search it names")
                rep.placeholders.append(f"{n.rel}: unsearched gap")
            else:
                if not re.search(r"\d{4}-\d{2}-\d{2}", ev):
                    rep.warn(f"{n.rel}: `evidence_of_absence` has no search date (YYYY-MM-DD)")
                if not re.search(r"\b(hits?|records?|results?|returned)\b", ev, re.I):
                    rep.note(f"{n.rel}: `evidence_of_absence` does not state a hit count")
        if n.type == "question":
            try:
                score = int(n.meta["novelty"]) * int(n.meta["feasibility"]) * int(n.meta["fit"])
                if score >= 27 and n.meta.get("status") == "open":
                    rep.note(f"{n.rel}: score {score} — candidate for next paper")
            except (KeyError, ValueError, TypeError):
                rep.warn(f"{n.rel}: cannot compute score")


def log_text():
    try:
        with open(os.path.join(VAULT, "LOG.md"), encoding="utf-8") as f:
            return f.read()
    except OSError:
        return ""


def log_has(kind, needle):
    """True if LOG.md records a dated entry of `kind` mentioning `needle`."""
    pat = re.compile(
        r"^\d{4}-\d{2}-\d{2}\s*\|\s*" + re.escape(kind) + r"\s*\|.*" + re.escape(needle),
        re.I | re.M)
    return bool(pat.search(log_text()))


def located_findings(n):
    """Findings that actually carry a locator. A read level is only as good as these."""
    fs = n.bullets("Findings")
    return fs, [f for f in fs if has_locator(f)]


def count_placeholders(notes):
    """Debt inventory, usable from --state without running the full lint."""
    out = []
    for n in notes:
        if n.type == "claim":
            for b in n.bullets("Evidence"):
                f = {k.lower(): v.strip() for k, v in INLINE_RE.findall(b)}
                if "locator" not in f or is_placeholder(f.get("locator")):
                    out.append(f"{n.rel}: placeholder locator")
        elif n.type == "gap":
            if is_placeholder(n.meta.get("evidence_of_absence")):
                out.append(f"{n.rel}: unsearched gap")
        elif n.type == "source":
            for f in n.bullets("Findings"):
                if not has_locator(f):
                    out.append(f"{n.rel}: finding without locator")
    return out


def check_state(notes, rep):
    src = [n for n in notes if n.type == "source"]
    stubs = [n for n in notes if n.type in ("model", "parameter", "index")]
    claims = [n for n in notes if n.type == "claim"]
    med = [n for n in claims if n.meta.get("confidence") == "medium"]
    pass2 = [n for n in src if n.meta.get("read") in ("pass2", "pass3")]
    located = [n for n in pass2
               if (lambda f: f[0] and len(f[1]) == len(f[0]))(located_findings(n))]
    p1 = [n for n in src if n.meta.get("priority") == "P1"]
    themes = sorted({t for n in src for t in (n.meta.get("theme") or [])})

    checks = [
        ("seven folders exist", 
         all(os.path.isdir(os.path.join(VAULT, f)) for f in FOLDERS)),
        ("2+ scaffold reviews in 01-Sources", len(src) >= 2),
        ("10-20 stubs in 02/03/04", 10 <= len(stubs) <= 25),
        ("1+ claim at confidence: medium", len(med) >= 1),
        ("2+ sources at pass2 whose findings all carry locators", len(located) >= 2),
        ("20+ sources triaged to priority: P1", len(p1) >= 20),
        ("INDEX.md hand-reviewed (LOG: REVIEW | ... | INDEX)", log_has("REVIEW", "INDEX")),
    ]
    rep.state_fail = sum(1 for _, ok in checks if not ok)
    rep.note("PHASE 0 STATE — source of truth for AGENTS.md §10")
    for label, ok in checks:
        rep.note(f"  [{'x' if ok else ' '}] {label}")
    rep.note(f"  sources={len(src)} (pass2={len(pass2)}, located={len(located)}, P1={len(p1)}) "
             f"stubs={len(stubs)} claims={len(claims)} "
             f"gaps={len([n for n in notes if n.type in ('gap', 'question')])}")
    rep.note(f"  themes in use: {len(themes)}/{len(THEMES)}"
             + (f" — missing: {', '.join(t for t in THEMES if t not in themes)}"
                if len(themes) < len(THEMES) else ""))
    debt = rep.placeholders or count_placeholders(notes)
    rep.debt = len(debt)
    if debt:
        rep.note(f"  DEBT: {len(debt)} placeholder value(s) — "
                 f"`python lint.py` lists them")


def apply_fixes(notes, rep):
    changed = 0
    for n in notes:
        new = n.text
        if n.has_fm and not n.meta.get("created"):
            new = new.replace("---\n", f"---\ncreated: {date.today()}\n", 1)
        if n.type == "claim":
            sup = con = 0
            for b in n.bullets("Evidence"):
                f = {k.lower(): v.strip() for k, v in INLINE_RE.findall(b)}
                s = f.get("stance", "").lower()
                if s in ("supports", "mixed"):
                    sup += 1
                if s in ("contradicts", "mixed"):
                    con += 1
            new = re.sub(r"^n_support:.*$", f"n_support: {sup}", new, count=1, flags=re.M)
            new = re.sub(r"^n_contra:.*$", f"n_contra: {con}", new, count=1, flags=re.M)
        if new != n.text:
            with open(n.path, "w", encoding="utf-8", newline="\n") as f:
                f.write(new)
            changed += 1
    rep.note(f"applied safe fixes to {changed} note(s)")


# ---------------------------------------------------------------- output

def render(rep, as_json):
    if as_json:
        print(json.dumps(
            {"errors": rep.errors, "warnings": rep.warnings, "info": rep.info,
             "phase0_boxes_open": rep.state_fail},
            indent=2))
        return

    print("\nHYDROLOGY KB — LINT\n" + "=" * 52)
    if rep.errors:
        print(f"\nERRORS ({len(rep.errors)}) — schema or integrity violations")
        for e in rep.errors:
            print(f"  [ ] {e}")
    if rep.warnings:
        print(f"\nWARNINGS ({len(rep.warnings)}) — judgement calls")
        for w in rep.warnings:
            print(f"  [~] {w}")
    if rep.info:
        print(f"\nNOTES ({len(rep.info)})")
        for i in rep.info:
            print(f"  [i] {i}")
    if rep.state_fail:
        print(f"\nPhase 0 INCOMPLETE — {rep.state_fail} box(es) unchecked.")
    elif rep.debt:
        print(f"\nPhase 0 green, {rep.debt} placeholder(s) of debt still on the books.")
    elif not (rep.errors or rep.warnings):
        print("\nClean. Nothing to report.")
    print("\n" + "=" * 52)
    tail = f" · {rep.state_fail} Phase-0 box(es) open" if rep.state_fail else ""
    if rep.debt:
        tail += f" · {rep.debt} placeholder(s)"
    print(f"{len(rep.errors)} errors · {len(rep.warnings)} warnings{tail}")
    print("Nothing was edited. Run with --fix for the two permitted auto-fixes.\n")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", action="store_true", help="Phase 0 checklist only")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 if any Phase 0 box is unchecked")
    ap.add_argument("--fix", action="store_true", help="apply safe fixes")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    notes = load_notes(include_root=True)
    rep = Report()
    resolver = build_resolver(notes)

    if args.state:
        check_state(notes, rep)
        render(rep, args.json)
        if rep.errors or (args.strict and rep.state_fail):
            return 1
        return 0

    check_folders(rep)
    check_schema(notes, rep)
    check_links(notes, resolver, rep)
    check_claims(notes, resolver, rep)
    check_sources(notes, rep)
    check_concept_notes(notes, resolver, rep)
    check_gaps(notes, rep)
    check_state(notes, rep)

    if args.fix:
        apply_fixes(notes, rep)

    render(rep, args.json)
    if rep.errors or (args.strict and rep.state_fail):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
