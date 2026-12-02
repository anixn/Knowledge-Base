# AGENTS.md — Hydrology Knowledge Base

Operating instructions for an incremental, typed, interlinked knowledge base on
low-flow hydrology, streamflow drought, and computational hydrology.

**This file is the schema.** If a note disagrees with this file, the note is wrong.
Change this file deliberately, with a dated entry in `LOG.md`, and never silently.

Owner: Dr. Ankit Deshmukh (PDEU Gandhinagar) · Established: 2026-12-02

---

## 0. What this is, and what it is not

It is a graph of **judgments**, not a PDF folder.

- Not an archive. PDFs live in Zotero. This vault holds notes and links.
- Not a summary dump. A summary you did not verify is a liability.
- Not a second literature matrix. It **is** the literature matrix (Appendix B of the
  roadmap), upgraded from rows to nodes.

Three layers, strictly separated:

| Layer | Where | Who owns it | Rule |
|---|---|---|---|
| Raw | Zotero (`C:\Users\deshm\Zotero`) | Human | Immutable. Never edited by the LLM. |
| Wiki | `01-` … `07-` folders | LLM-maintained | Markdown, typed, linked. |
| Schema | This file + `lint.py` | Human | Changes require a `LOG.md` entry. |

---

## 1. Non-negotiables

1. **No fabricated findings.** A sentence under `## Findings` must have a locator
   (page, section, table, figure). If you cannot point at it, it does not go there.
   It goes under `## Leads (unverified)` instead.
2. **`read:` gates what may be asserted.** `none`/`abstract`/`pass1` = no findings.
   `pass2` = findings with locators. `pass3` = findings + your own replication result.
3. **Every claim carries a stance per source.** Evidence is not prose. It is a list
   item with `(stance:: supports|contradicts|mixed)` and `(strength:: ...)`.
4. **Confidence is derived, not declared.** `confidence` must follow from the evidence
   inventory. `lint.py` flags violations. You may override, but write why.
5. **Gaps are structural.** A gap note names what is *absent* and what evidence of
   absence you have. "I feel this is understudied" is not a gap; "no study computes X
   for region Y; searched WoS 2026-12-02, 0 hits" is.
6. **Do not add top-level folders without asking.** Ask in chat, propose the name,
   wait for a yes. Current answer for questions: they live in `06-Gaps/` as
   `type: question`. Datasets live in `01-Sources/` as `type: source, kind: dataset`.
7. **A placeholder is not a locator.** `to confirm`, `TBC`, `n/a`, `…` and
   `NOT YET SEARCHED` are *recorded debt*, not evidence. They are allowed to exist —
   hiding them is the failure — but `lint.py` counts them as warnings, `--state`
   reports the total, and no Phase 0 box is satisfied while a note it counts on
   still contains one. If you know the value is missing, say so with a placeholder;
   never invent a page number to make the linter quiet.

---

## 2. Layout

```
Knowledge-Base/
├── AGENTS.md           this file — schema (human-owned)
├── INDEX.md            map of content: the propagation-cascade spine
├── LINT.md             lint dashboard (Dataview queries, read-only)
├── LOG.md              append-only: ingests, schema changes, decisions
├── lint.py             headless linter (no Obsidian required)
├── 00-Inbox/           unsorted captures + templates
├── 01-Sources/         one note per paper/dataset/report
├── 02-Models/          HBV, GR4J, VIC, mHM, SWAT+, LSTM…
├── 03-Parameters/      recession constant, BFI, CN, filter α, S_max…
├── 04-Indices/         SPI, SPEI, SRI, SSI, 7Q10, FDC percentiles…
├── 05-Claims/          atomic assertions with stance-tagged evidence
├── 06-Gaps/            gaps (type: gap) and open questions (type: question)
└── 07-Synthesis/       monthly syntheses, filed answers
```

The conceptual spine of the whole vault is the **propagation cascade**:

> precipitation deficit → soil-moisture deficit → streamflow deficit → groundwater deficit
> — and at each stage, human abstraction, storage and diversion amplify or damp it.

Every note should be locatable on that cascade. `INDEX.md` is organised by it.

---

## 3. Naming

| Note type | Pattern | Example |
|---|---|---|
| Source | `Author Year - short title` | `Smakhtin 2001 - Low flow hydrology a review` |
| Model / parameter / index | the concept name, plain | `Recession constant`, `SPI`, `HBV` |
| Claim | `Claim - short assertion` | `Claim - Recession constant varies between events` |
| Gap | `Gap - short absence` | `Gap - No Indian streamflow-drought climatology` |
| Question | `Question - short question` | `Question - Does recession slope reveal abstraction` |
| Synthesis | `YYYY-MM short title` | `2026-12 Phase 0 baseline` |

Windows-illegal characters (`: / \ * ? " < > |`) never appear in filenames.
Use `aliases:` in frontmatter for the short form you actually type in links.

---

## 4. Schemas

Every note starts with YAML frontmatter. `type` is mandatory and decides the schema.
`created` and `status` are mandatory on all types.

### 4.1 Source

```yaml
---
type: source
kind: article            # article | book | report | dataset | thesis | preprint
title: ""
authors: ["Surname, F."]
year: 2001
venue: ""
doi: ""
zotero: ""               # zotero://select/items/KEY
theme: [lowflow-core]    # roadmap canon themes, see §8
phase: 0                 # 0-5, roadmap phase this source serves
read: pass1              # none | abstract | pass1 | pass2 | pass3
provenance: roadmap      # roadmap | abstract | fulltext — where this note's content came from
verified: false          # metadata checked against Crossref/DOI
priority: P1             # P1 | P2 | P3
rating: 0                # 1-5, your verdict after pass 2
status: active
created: 2026-12-02
---
```

Body sections, in this order:

```
## What it is            (abstract-level; always allowed)
## Question it answers   (one sentence — if you can't write it, you haven't read it)
## Data and study area
## Method                (one line)
## Findings              (pass2+ ONLY; every bullet needs a locator)
## Limits and what I noticed
## Why it matters to me  (your judgment; the part no LLM can supply)
## Links
```

`## Leads (unverified)` may appear when `read < pass2`. It is a parking lot for
"the roadmap/abstract says X". Nothing there may be cited in a claim as evidence
until it is promoted.

### 4.2 Claim

```yaml
---
type: claim
statement: ""            # one sentence; duplicated in the body
topic: [lowflow]         # lowflow | drought | climate | modelling | computational
confidence: medium       # high | medium | low
n_support: 2             # maintained by lint.py
n_contra: 1
phase: 0
status: active           # active | superseded | contested
last_reviewed: 2026-12-02
created: 2026-12-02
---
```

Body:

```
## Claim
[one sentence, falsifiable]

## Evidence
- [[Source note]] — finding, with locator. (stance:: supports) (strength:: strong) (locator:: p. 154)
- [[Source note]] — finding. (stance:: contradicts) (strength:: weak) (locator:: Table 3)

## Assessment
[why this confidence; what would change your mind; what the strongest objection is]

## Links
```

Strength scale: `strong` (direct, quantified, replicated) · `moderate` (direct, single
study) · `weak` (indirect, inferential, or review-level).

### 4.3 Model

```yaml
---
type: model
class: conceptual-lumped   # conceptual-lumped | conceptual-distributed | land-surface | machine-learning
resolution: lumped
timestep: daily
states: ["soil moisture", "groundwater store"]
lowflow_use: ""            # what this model is actually good for at the dry end
phase: 0
status: active
created: 2026-12-02
---
```

Body: `## What it is` · `## Structure` · `## Low-flow behaviour` (the important one:
how it represents recession and storage) · `## Where it fails` · `## Links`

### 4.4 Parameter

```yaml
---
type: parameter
unit: "d^-1"
range: "0.01-0.2"
estimated_by: ""           # method(s)
phase: 0
status: active
created: 2026-12-02
---
```

Body: `## Definition` · `## Estimation` · `## Sensitivity` · `## Links`

### 4.5 Index

```yaml
---
type: index
family: standardized      # standardized | frequency | duration-curve | threshold | composite
input: ["precipitation"]
timescales: ["1", "3", "12"]
phase: 0
status: active
created: 2026-12-02
---
```

Body: `## Definition` · `## Construction` · `## What it can and cannot represent`
· `## Indian applications` · `## Links`

### 4.6 Gap

```yaml
---
type: gap
kind: absence             # absence | contradiction | method-limitation
statement: ""
severity: high            # high | medium | low
evidence_of_absence: ""   # search date, databases, query, hit count
phase: 0
status: active            # active | addressed | abandoned
created: 2026-12-02
---
```

### 4.7 Question

```yaml
---
type: question
question: ""
novelty: 3                # 1-5
feasibility: 4            # 1-5, given actual data access
fit: 5                    # 1-5, fit to the five-year arc
status: open              # open | pursuing | answered | dropped
phase: 0
created: 2026-12-02
---
```

Scoring rule (roadmap §9): `score = novelty × feasibility × fit`. Questions scoring
≥ 27 are candidates for the next paper. `lint.py` ranks them.

### 4.8 Synthesis

```yaml
---
type: synthesis
period: 2026-12
scope: ""
created: 2026-12-02
---
```

Body: what changed this month · what I now believe that I did not · what I still
cannot answer · which gaps moved.

---

## 5. Operations

### Ingest

Triggered by: "ingest <paper>", a new Zotero item, or a PDF dropped in `00-Inbox/`.

1. Metadata first. Import from Zotero (see §6). Verify DOI. Set `verified: true` only
   after a Crossref/DOI check.
2. Take the paper to `pass2` **only if the PDF is actually available**. Read it.
   Fill `Question it answers`, `Data`, `Method`, `Findings` with locators.
3. Update **3–7** existing notes, not 10–15. A paper touching 12 pages is a canon
   paper; that is the exception, not the target. Realistic set: 1–2 models or indices,
   1–2 parameters, 1 claim (new or existing), 1 gap if it exposes one.
4. Contradictions: if a finding contradicts an existing claim, add it to that claim's
   `## Evidence` with `(stance:: contradicts)` — do **not** create a parallel claim.
   If the contradiction is severe, set that claim's `status: contested` and say so
   in `## Assessment`.
5. Append one line to `LOG.md`: date · source · pages touched · claims changed.
6. Create stubs for concepts the source covers that have no note. Stubs are 10 lines,
   not 50.

Never batch-ingest. One paper, fully, beats five papers skimmed.

### Query

1. Navigate `INDEX.md` → topic branch → note → backlinks.
2. Answer **from the wiki only**, with `[[citations]]`. Do not reach into model
   memory to fill cells the wiki does not have.
3. If the wiki cannot answer: say so plainly, name the missing node, and offer to
   create it as a gap or question. **An unanswerable query is a finding.**
4. If the answer is good, file it in `07-Synthesis/` and link it from `INDEX.md`.

### Lint

Run `python lint.py` (deterministic, no Obsidian needed) or open `LINT.md`.
Report as a checklist. **Never auto-fix without confirmation**, except:
adding `created:` to notes missing it, and updating `n_support`/`n_contra`.

Two modes, and they answer different questions:

| Command | Question | Exit 1 when |
|---|---|---|
| `python lint.py` | Is any note malformed or unsupported? | errors exist |
| `python lint.py --state` | Is Phase 0 done? | never, unless `--strict` |
| `python lint.py --state --strict` | ...and fail the build if not | any box unchecked |

`--state` distinguishes **three** verdicts, and the distinction is the point:

- **errors** — schema or integrity violations. Fix or the vault is inconsistent.
- **warnings** — the vault is consistent but under-supported. Placeholder locators,
  unsearched gaps, findings without a locator, evidence resting on unread sources.
  These are the numbers that matter; a vault with zero warnings and zero sources at
  `pass2` is not healthy, it is empty.
- **records** — debt that is honestly declared and not yet due. Missing DOI on an
  unread P2 paper, for instance. Ignorable until you cite the paper.

A warning is never silenced by editing the note to say something vaguer. It is
cleared by reading the paper, or by deleting the assertion.

### Review (monthly)

Pick 5 claims by `last_reviewed` ascending. For each: is the evidence still the
best available? Has anything been superseded? Downgrade or upgrade confidence.
Update `last_reviewed`. Write the monthly synthesis.

---

## 6. Zotero bridge

Zotero data directory: `D:\OneDrive\Reference` (not `%USERPROFILE%\Zotero`).
Local API: `http://localhost:23119/api/users/0` — available while Zotero is open.

- **The KB collection.** All sources for this vault live in the Zotero collection
  **`Hydrology-KB`** (`25XESG5X`). An item may sit in a project collection *and* in
  Hydrology-KB; membership is additive, never a move. That is deliberate: project
  collections stay as they are, and Hydrology-KB is the cross-cutting canon.
- **Item → note.** `python zotero_import.py --collection "Hydrology-KB" --theme X`
  reads the local API (GET only, no key) and writes source stubs. Never overwrites.
  `--dry-run` first, always.
- **Note → item.** Every source note carries `zotero: zotero://select/items/KEY`.
- **No PDFs in the vault.** Zotero storage holds them.
- **Writes are possible but gated.** The local API needs
  `POST /api/local/authorize {appName}` for an API key, plus `Zotero-Server-ID` and
  `If-Unmodified-Since-Version` headers. Keys are short-lived. Do not script writes
  to Zotero without asking first.
- **Better BibTeX:** optional. With a live API it is no longer required for imports;
  keep it only if you want stable `citationKey`s.

The Zotero library is user data. Read freely; write only on explicit instruction.

---

## 7. Division of labour

| Human | LLM |
|---|---|
| Curates sources, sets `pass`, assigns `rating` and `confidence` | Summarises, cross-references, files, maintains `n_support`/`n_contra` |
| Decides what a contradiction means | Surfaces contradictions and drafts the tension |
| Decides what counts as a gap | Records the search evidence, drafts the gap text |
| Writes `## Why it matters to me` and `## Assessment` | Drafts; human edits; never invents judgment |
| Owns this file | Proposes changes to this file, with rationale |

---

## 8. Theme vocabulary (from the roadmap canon)

Use these exact strings in `theme:` so Dataview groups cleanly.

`foundations` · `indices` · `lowflow-core` · `drought-processes` · `climate-attribution`
· `anthropogenic` · `eflows` · `flash-compound` · `ml-eo` · `india` · `data` · `software`

Phases map to the five-year plan:

| phase | Focus |
|---|---|
| 0 | Foundations: canon reading, tools, data acquisition |
| 1 | Systematic review (PRISMA), gap map |
| 2 | National low-flow / streamflow-drought climatology |
| 3 | ML forecasting vs operational baselines |
| 4 | Anthropogenic drought + e-flows |
| 5 | Synthesis, grants, operational deployment |

---

## 9. Change control

Schema changes are entries in `LOG.md`, format:

```
2026-12-02 | SCHEMA | added `provenance` to source | reason: separate roadmap-derived text from read text
```

Additive changes may be made by the LLM and logged. **Removals or renames require
human approval.** Never mass-edit existing notes to fit a new schema without saying
how many files change and getting a yes.

`AGENTS.md` and `lint.py` are one artefact in two files. A rule stated here that
`lint.py` cannot see is a rule that will be broken silently, and a check in `lint.py`
that this file does not describe is an opinion. Change both together, and log it.

---

## 10. Current state

Phase 0 is complete when all seven of these are true. This list is a **contract with
code**: each line is implemented by `check_state()` in `lint.py`. Add a box here and
you add the check there, in the same change, or the linter is lying again.

Verify with `python lint.py --state` (report) or `--state --strict` (enforce).

| # | Box | Satisfied by | Status |
|---|---|---|---|
| 1 | Seven folders exist | `FOLDERS` all present | [x] |
| 2 | 2+ scaffold reviews in `01-Sources/` | 2+ `type: source` notes | [x] |
| 3 | 10–20 stubs in `02`/`03`/`04` | 10–25 model/parameter/index notes | [x] |
| 4 | 1+ claim at `confidence: medium` | a claim note survives `check_claims` | [x] |
| 5 | 2+ sources at `pass2` whose findings **all** carry locators | `## Findings` non-empty, every bullet has `p.`/`§`/`Table`/`Fig.`/`Eq.` | [ ] |
| 6 | 20+ sources triaged to `priority: P1` | 20+ notes at P1 — the canon is chosen, not inherited | [ ] |
| 7 | `INDEX.md` reviewed once by hand | a `REVIEW` line in `LOG.md` mentioning `INDEX` | [ ] |

Box 5 is deliberately stricter than "read: pass2". A note with one located finding
and one unlocated assertion fails the box, because the unlocated one is the one that
will end up in a claim.

Box 6 was previously "Zotero canon folders created + first 20 P1 papers imported".
The Zotero half is not visible from the vault and is checked by the import script;
what the vault can actually verify — and what actually unblocks Phase 1 — is that the
canon has been *chosen*. Today 75 of 77 items are P2, which sorts nothing.

Box 7 records a human act, so it is recorded where all acts are recorded: `LOG.md`.

Also reported, not gated: theme coverage against §8 (currently 9/12 — `eflows`,
`data`, `software` unused), which is the queried evidence that Phase 1's screen has
holes in it.

Historical note: on 2026-12-02 `lint.py --state` reported "Clean" while boxes 5–7 were
open, because it tested five conditions including three that were already satisfied.
It also passed notes with `locator:: to confirm`. Neither is true any more.

