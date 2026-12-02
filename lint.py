#!/usr/bin/env python3
"""
lint.py - small deterministic checker for the Hydrology Knowledge Base.

Checks four things, all of them things that would make a note untrustworthy:

  1. a finding without a page number
  2. findings in a note that has not been read (read: none / pass1)
  3. a claim whose evidence cites nothing
  4. a [[link]] that points at no note

Nothing else. No phases, no gates, no scores, no auto-fix.

Usage:
    python lint.py
    python lint.py --json

Exit code: 0 always, unless a file cannot be read. This is advisory.
"""

import argparse
import json
import os
import re
import sys

VAULT = os.path.dirname(os.path.abspath(__file__))

FOLDERS = ["Inbox", "Notes", "Papers"]

LINK_RE = re.compile(r"\[\[([^\]\|#]+)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")
FENCE_RE = re.compile(r"```.*?```", re.S)

# "p. 161", "pp. 160-164", "Table 3", "Fig. 5", "Eq. 7", "Sec. 4.2", "§4"
PAGE_RE = re.compile(
    r"(?:\b(?:p\.|pp\.|Sec\.|Table|Tab\.|Fig\.|Eq\.|ch\.|Chapter|Appendix)|§)", re.I)


# ---------------------------------------------------------------- parsing

def parse_frontmatter(text):
    """Tolerant YAML-subset parser: enough for flat scalar fields."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    raw = text[3:end].strip("\n")
    body = text[end + 4:]
    data = {}
    for line in raw.splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$", line)
        if not m:
            continue
        val = m.group(2).strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
            val = val[1:-1]
        data[m.group(1)] = val
    return data, body


class Note:
    def __init__(self, path, text):
        self.rel = os.path.relpath(path, VAULT)
        self.stem = os.path.splitext(os.path.basename(path))[0]
        self.meta, body = parse_frontmatter(text)
        self.body = FENCE_RE.sub("", body)
        self.type = self.meta.get("type", "")
        self.read = self.meta.get("read", "")
        self.aliases = [a.strip() for a in re.split(r"[,\[\]]", self.meta.get("aliases", "")) if a.strip()]
        self.links = [m.group(1).strip() for m in LINK_RE.finditer(self.body)]

    def section(self, name):
        pat = re.compile(r"^##\s+" + re.escape(name) + r"\s*$", re.M | re.I)
        m = pat.search(self.body)
        if not m:
            return ""
        rest = self.body[m.end():]
        nxt = re.search(r"^##\s+", rest, re.M)
        return rest[:nxt.start()] if nxt else rest

    def bullets(self, name):
        """Bullets in `## name`, with wrapped continuation lines joined."""
        out, cur = [], None
        for line in self.section(name).splitlines():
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


def load_notes():
    notes = []
    for folder in FOLDERS:
        d = os.path.join(VAULT, folder)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if not name.endswith(".md"):
                continue
            p = os.path.join(d, name)
            with open(p, encoding="utf-8") as f:
                notes.append(Note(p, f.read()))
    # root-level notes (AGENTS.md, index files) and outputs/ resolve links but are not policed
    for folder in (".", "outputs"):
        d = os.path.join(VAULT, folder)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if not name.endswith(".md"):
                continue
            p = os.path.join(d, name)
            with open(p, encoding="utf-8") as f:
                n = Note(p, f.read())
            n.is_root = True
            notes.append(n)
    return notes


# ---------------------------------------------------------------- checks

def check(notes):
    errors, warnings = [], []
    by_name = {}
    for n in notes:
        for key in [n.stem] + n.aliases:
            by_name.setdefault(key.lower(), n)

    for n in notes:
        if getattr(n, "is_root", False):
            continue
        if not n.type:
            warnings.append(f"{n.rel}: no `type` in frontmatter")

        # 1 + 2: findings must have pages, and must not exist below pass2
        findings = n.bullets("Findings")
        if findings:
            if n.read in ("none", "pass1", ""):
                errors.append(
                    f"{n.rel}: has {len(findings)} finding(s) but read={n.read or 'unset'} "
                    f"— move them to `## Leads (unverified)`")
            for f in findings:
                if not PAGE_RE.search(f):
                    errors.append(f"{n.rel}: finding without a page number: {f[:70]}")

        # 3: a claim that cites nothing
        if n.type == "claim":
            ev = n.bullets("Evidence")
            if not ev:
                warnings.append(f"{n.rel}: claim has no `## Evidence`")
            for b in ev:
                if not LINK_RE.search(b):
                    warnings.append(f"{n.rel}: evidence bullet cites no note: {b[:60]}")

        # 4: links that go nowhere
        for target in n.links:
            if target.lower() not in by_name:
                errors.append(f"{n.rel}: broken link [[{target}]]")

    return errors, warnings


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    notes = load_notes()
    errors, warnings = check(notes)
    src = [n for n in notes if n.type == "source"]
    read2 = [n for n in src if n.read == "pass2"]

    if args.json:
        print(json.dumps({"errors": errors, "warnings": warnings,
                          "sources": len(src), "read_pass2": len(read2)}, indent=2))
        return 0

    print("\nHYDROLOGY KB" + "\n" + "=" * 46)
    if errors:
        print(f"\nPROBLEMS ({len(errors)})")
        for e in errors:
            print(f"  [ ] {e}")
    if warnings:
        print(f"\nNOTES TO SELF ({len(warnings)})")
        for w in warnings:
            print(f"  [~] {w}")
    if not (errors or warnings):
        print("\nNothing to fix.")

    claims = len([n for n in notes if n.type == "claim"])
    gaps = len([n for n in notes if n.type in ("gap", "question")])
    print("\n" + "=" * 46)
    print(f"{len(src)} sources ({len(read2)} read) · {claims} claims · {gaps} gaps/questions")
    print(f"{len(errors)} problem(s) · {len(warnings)} note(s) to self\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
