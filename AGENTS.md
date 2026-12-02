# AGENTS.md — Hydrology Wiki

Operating instructions for a personal knowledge base on low-flow hydrology,
streamflow drought, and computational hydrology.
Owner: Dr. Ankit Deshmukh (PDEU Gandhinagar).

This vault follows the **LLM-wiki pattern** (Karpathy, 2026): the agent writes and
maintains the wiki; the human curates sources, directs the reading, and supplies judgment.
Read this whole file before touching the vault.

---

## 1. Three layers

| Layer | Where | Who owns it | Rule |
|---|---|---|---|
| **raw** | Zotero (`D:\OneDrive\Reference`) + `Inbox/` | human | immutable; never edited by the agent |
| **wiki** | `Papers/`, `Notes/` | **agent** | created and maintained by the agent |
| **schema** | this file | human + agent | changes need the human's yes |

PDFs live in Zotero, never in the vault. The Zotero item is the source of truth for a
paper; the note in `Papers/` is the agent's summary of it.

```
Papers/    one note per paper            type: source
Notes/     claims, gaps, concepts        type: claim | gap | question | index | model | parameter
Inbox/     web clips and PDFs to ingest
outputs/   lint reports, filed answers   not part of the wiki
INDEX.md   catalog                        agent rebuilds on every ingest
log.md     chronological record           agent appends; never rewritten
```

---

## 2. Division of labour

| The agent does | The human does |
|---|---|
| read the PDF and write `## Findings` with page numbers | decide what to read next |
| wire the paper into concept notes and claims | decide what counts as a contradiction |
| rebuild `INDEX.md`, append to `log.md` | edit `## Why it matters to me` |
| run lint and file the report | accept or reject a gap |
| keep links and headings consistent | set `read:` after checking the findings |

**Do not invent the human's judgment.** `## Why it matters to me` and the `## Assessment`
of a claim are drafts until the human edits them. If they are empty, leave them empty.

---

## 3. The one domain rule

**A finding needs a page number.**

```markdown
- Recession rate depends primarily on aquifer transmissivity and storativity. (p. 161)
```

Journal page, not PDF page — record the offset in the note when they differ. If you
cannot point at it, it goes under `## Leads (unverified)` or nowhere. A finding with a
plausible but wrong page number is worse than no finding: it is unfalsifiable by the
person who trusts it.

`read:` gates this. `none`/`pass1` = no findings. `pass2` = findings allowed.

---

## 4. Ingest — the main operation

Triggered by "ingest <paper>", a PDF in `Inbox/`, or a new Zotero item.

1. **Locate the PDF.** Zotero storage `D:\OneDrive\Reference\storage\<KEY>\`. If there is
   no PDF, say so and stop — a paper without a PDF cannot go past `pass1`.
2. **Read it.** Extract the argument, not the abstract. Note the journal page numbers.
3. **Write the source note** in `Papers/`: `## What it is`, `## Question it answers`,
   `## Data and study area`, `## Method`, `## Findings`, `## Limits`, `## Links`.
   Leave `## Why it matters to me` empty for the human.
4. **Wire it in.** Update the concept notes it touches (a parameter, an index, a model)
   and any claim it supports or contradicts. Two to five notes is normal; do not touch
   ten. Add the `[[source]]` link to each one you edited.
5. **Rebuild `INDEX.md`.** Regenerate it from the vault; never hand-edit.
6. **Append to `log.md`:** `## [2026-12-02] ingest | Smakhtin 2001 | pages touched: ...`
7. **Commit:** `git add -A && git commit -m "ingest: Smakhtin 2001 (pass2)"`

If a finding contradicts an existing claim, add it to that claim's `## Evidence` and say
so in the claim body. Never create a parallel claim to avoid the conflict.

---

## 5. Query

1. Read `INDEX.md` first. It is the catalog; it is cheaper than reading the vault.
2. Open the pages it points at and answer from them, with `[[links]]` and page numbers.
3. If the vault cannot answer: say so plainly, name the missing note, and write it as a
   gap. **An unanswerable question is a finding** — it tells you what to read.
4. If the answer is worth keeping, file it in `outputs/` and link it from `INDEX.md`.
   Do not leave a good synthesis in the chat log.

Never fill a gap from model memory. If it is not in a note with a page number, it is not
known.

---

## 6. Lint

Triggered by "lint the wiki" or after every ~10 ingests. Write the report to
`outputs/lint-YYYY-MM-DD.md`. Look for:

- **Orphans** — pages with no inbound links. A paper nothing links to has not been filed,
  only stored.
- **Contradictions** — two notes asserting incompatible things. Quote both, with pages.
- **Missing pages** — concepts discussed but never given a note (`GR6J` today).
- **Thin claims** — a claim whose evidence is a concept note, not a paper.
- **Unread dependencies** — a claim resting on a paper at `read: none` or `pass1`.
- **Reading suggestions** — which unread paper would most change a claim.

Then run `python lint.py` for the mechanical checks (page numbers, read gating, broken
links, uncited claims). The script is the floor, not the report.

---

## 7. Naming and format

`Author Year - short title` for papers. `Claim - assertion`, `Gap - absence`,
`Question - question` for the rest. No `: / \ * ? " < > |` in filenames.

Frontmatter is minimal: `type`, plus `read` and `year` on papers. Older notes carry
`priority`, `rating`, `theme`, `phase`, `provenance`, `verified` — leave them, do not add
them. `zotero:` is worth keeping because it links back to the PDF.

---

## 8. Keeping it small

This vault holds 77 papers and 3 claims. The relational machinery that pays off at 500
claims is overhead at 3. So:

- One paper = one note. Do not create a note per section, per figure, or per dataset.
- A concept note earns its place only when a second paper touches it.
- Prefer editing an existing claim to creating a new one.
- If an ingest is taking more than a few minutes of filing, the note is too elaborate.

`git log` is the history. Do not maintain a separate changelog.
