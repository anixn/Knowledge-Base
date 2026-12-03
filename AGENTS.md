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

Triggered by "ingest <paper>", "ingest anything new in Hydrology-KB", a PDF in
`Inbox/`, or a new Zotero item. The `Hydrology-KB` collection is the intake queue: a
paper is in scope when the owner puts it there, and out of scope when they take it out.
Removing an item from the collection does not delete the PDF or the Zotero item.

1. **Locate the PDF.** Zotero storage `D:\OneDrive\Reference\storage\<KEY>\`. If there is
   no PDF, say so and stop — a paper without a PDF cannot go past `pass1`.
2. **Read it.** Extract the argument, not the abstract. Note the journal page numbers.
   Read the highlights first (`python zotero_annotations.py "<paper>" --pages`), the PDF
   only where the highlights are silent. See §4a.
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

### 4a. The colour contract

Colour is the instruction. The human highlights; the colour says which section it goes in.

| Colour | Role | Lands in | Agent does |
|---|---|---|---|
| yellow | finding | `## Findings` | rewrite as a claim with `(p. N)` |
| green | data | `## Data and study area` | extract dataset, N, period, region |
| blue | method | `## Method` | extract the procedure |
| red | limit | `## Limits` | extract caveat; contradictions go to the claim |
| purple | concept | `Notes/` + `## Links` | update or create the concept note |
| orange | quote | `## Leads (unverified)` | keep verbatim, no page claim needed |
| grey / other | skip | — | report as `unmapped`; never guess |

- Zotero's palette drifts (`#ffd400` vs `#ffff00`). Classify by hue, not exact hex.
- A **comment** on a highlight is the human's voice. Treat it as judgment, not evidence.
- A highlight is a pointer, not a sentence. Never paste one into `## Findings` unreviewed.
- Colours before 2026-12-03 were not used consistently. Do not infer meaning from them.
- `pageLabel` is the PDF page. Resolve the journal page from the PDF footer before
  writing `(p. N)`; if the PDF prints no page number, the highlight goes to Leads.
- Highlights reach the note two ways: as Zotero annotations, and as annotations embedded
  in the PDF. The local API is read-only and sees only the first kind. A PDF highlighted
  outside Zotero's reader returns nothing from the API; read it with
  `python zotero_annotations.py --pdf "<path>"`.
- Painting highlights into a PDF is the one exception to raw being immutable. It needs
  the owner's explicit say-so for that file, and a backup taken first.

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

This vault holds 3 papers and 3 claims. The relational machinery that pays off at 500
claims is overhead at 3. So:

- One paper = one note. Do not create a note per section, per figure, or per dataset.
- A concept note earns its place only when a second paper touches it.
- Prefer editing an existing claim to creating a new one.
- If an ingest is taking more than a few minutes of filing, the note is too elaborate.

`git log` is the history. Do not maintain a separate changelog.
