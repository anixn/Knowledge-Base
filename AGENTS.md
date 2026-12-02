# AGENTS.md — Hydrology Knowledge Base

Operating instructions for a small, honest knowledge base on low-flow hydrology,
streamflow drought, and computational hydrology.

Owner: Dr. Ankit Deshmukh (PDEU Gandhinagar)

---

## 0. What this is

A folder of paper notes you can trust. That is the whole design.

Three kinds of note do the work:

| Type | Where | What it holds |
|---|---|---|
| **source** | `Papers/` | one note per paper, with findings and page numbers |
| **claim** | `Notes/` | something you believe, and what it rests on |
| **gap** | `Notes/` | something missing, and how you know it's missing |

That is the whole structure:

```
Papers/   one note per paper          (type: source)
Notes/    everything you write        (claims, gaps, models, indices, synthesis)
Inbox/    unsorted captures, if you ever use them
```

Folders don't matter to Obsidian — links are by note name, not path. So nothing
breaks when a note moves, and nothing here needs maintaining.

---

## 1. The one rule

**A finding needs a page number.**

```markdown
- Recession rate depends primarily on aquifer transmissivity and storativity. (p. 161)
```

If you can't point at it, it is not a finding. Put it under
`## Leads (unverified)` instead, or leave it out. A sentence you cannot locate is a
sentence you cannot defend, and that is the only failure mode this vault exists to
prevent.

That's it. Everything else is convention.

---

## 2. Reading levels

One field, one bit of information:

```yaml
read: none      # not read
read: pass1     # skimmed — no findings allowed
read: pass2     # read — findings with page numbers allowed
```

`pass1` notes must not contain `## Findings`. `lint.py` checks this and the page rule,
and nothing else that matters.

---

## 3. A source note

```yaml
---
type: source
title: "Low flow hydrology: a review"
authors: "Smakhtin, V. U."
year: 2001
read: pass2
---
```

Then:

```markdown
## What it is
## Question it answers
## Findings
## Limits and what I noticed
## Why it matters to me
## Links
```

Only `## Findings` is policed. `## Why it matters to me` is the part no agent can
write — it's yours, and it can be one sentence.

Older notes carry extra fields (`priority`, `rating`, `theme`, `phase`, `provenance`,
`verified`, `zotero`, `doi`). They are harmless. **Do not fill them in on new notes.**
`zotero:` is the exception — it makes the paper findable, so keep it if the import
script supplies it.

---

## 4. A claim note

```markdown
---
type: claim
---

## Claim

The recession constant is not stationary within a catchment.

## Evidence

- [[Smakhtin 2001 - Low flow hydrology a review]] — distinct drainage rates with
  overlapping ranges, so one fitted constant misrepresents the recession. (p. 161)
- [[GR4J]] — single linear store produces one recession timescale by construction.

## Assessment

Why you believe it, what would change your mind, what the strongest objection is.
```

No `confidence` field, no `n_support`, no stance tuples. If you believe something
strongly, say so in `## Assessment` in words. The evidence list is right there; a
number derived from it adds nothing you can't see.

If a source contradicts the claim, add it to the same list and say so. Don't create a
second claim.

---

## 5. A gap note

```markdown
---
type: gap
---

## Gap

No study computes X for region Y.

## Evidence of absence

Searched Web of Science 2026-12-02, query `...`, 0 hits.
```

A gap with no search line is a hunch. That's allowed — say `NOT YET SEARCHED` so you
know it's a hunch. Just don't cite it as a finding.

Questions live here too, as `type: question`.

---

## 6. Naming

`Author Year - short title` for sources. `Claim - assertion`, `Gap - absence` for the
rest. No `: / \ * ? " < > |` in filenames.

---

## 7. Ingesting a paper

1. Get the PDF into Zotero. Import the metadata: `python zotero_import.py --dry-run`,
   then without `--dry-run`.
2. Read it. Write findings, each with a page number.
3. Set `read: pass2`.
4. If it changes what you believe, edit the claim note. One or two notes, not seven.
5. `git commit`.

That's the whole procedure. If it's taking more than a few minutes after you've read
the paper, something is wrong with the paper note, not with you.

---

## 8. Asking the vault a question

Look in `INDEX.md`, follow links, and answer from the notes. If the notes don't
answer it: say so, and write the missing thing as a gap. **An unanswerable question
is a finding** — it tells you what to read next.

Do not fill gaps in the vault from memory. If it isn't in a note with a page number,
you don't know it yet.

---

## 9. History

`git`, not a log file. One commit per session, message = what you read or changed:

```powershell
git add -A
git commit -m "Smakhtin 2001 pass2; recession claim located to p.161"
git log --oneline
```

`git diff` on any note shows what changed and when. Nothing to remember, nothing to
maintain.

---

## 10. Lint

```powershell
python lint.py
```

Checks only: findings have page numbers, `read` gates findings, links resolve, claims
cite something. Advisory. It reports; it does not gate your work, and there is no
checklist to complete.
