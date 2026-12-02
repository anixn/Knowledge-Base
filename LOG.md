- [ ] # LOG

Append-only. Newest at the bottom. Never edit or delete a line.

Format: `date | KIND | what | why`
KIND: `INGEST` · `SCHEMA` · `DECISION` · `LINT` · `REVIEW` · `SYNTHESIS`

---

```
2026-12-02 | DECISION | vault created at D:\Research\Knowledge-Base | Phase 0 setup
2026-12-02 | DECISION | PDFs stay in Zotero, not the vault | avoids a multi-GB vault and duplicate maintenance
2026-12-02 | SCHEMA | added `read` and `provenance` to source notes | a summary you cannot attribute to a reading pass is a fabrication risk
2026-12-02 | SCHEMA | evidence is a stance-tagged list, not prose | makes confidence auditable and lint-able
2026-12-02 | SCHEMA | added `phase` and `theme` to every note | lets the vault be audited against the five-year roadmap
2026-12-02 | SCHEMA | questions live in 06-Gaps as type: question | no new folder; gaps and questions are two forms of absence
2026-12-02 | SCHEMA | datasets live in 01-Sources as kind: dataset | they have DOIs and are citable; no new folder
2026-12-02 | DECISION | ingest touches 3-7 notes, not 10-15 | a rule that is expensive is a rule that gets skipped
2026-12-02 | DECISION | lint is deterministic (lint.py) before it is interpretive (LLM) | reproducibility; an LLM lint is not a check, it is a suggestion
2026-12-02 | INGEST | Smakhtin 2001, Van Loon 2015 | scaffold only: metadata + roadmap annotation, provenance=roadmap, read=pass1
2026-12-02 | INGEST | 17 stubs across 02/03/04 | Phase 0 skeleton
2026-12-02 | DECISION | Zotero data dir is D:\OneDrive\Reference, not %USERPROFILE%\Zotero | the latter is an empty secondary profile
2026-12-02 | DECISION | KB sources live in Zotero collection "Hydrology-KB" (25XESG5X) | cross-cutting canon, additive membership, project collections untouched
2026-12-02 | INGEST | 77 items filed into Hydrology-KB (13 low-flow core, 64 drought core) | keyword screen of 529 top-level items
2026-12-02 | INGEST | 75 source stubs created from the live Zotero API | read: none, provenance: none; abstracts preserved
2026-12-02 | DECISION | zotero_import.py now uses the local HTTP API, not SQLite | live DB is in OneDrive and locked while Zotero runs
2026-12-02 | DECISION | removed `year` from required keys, kept as warning | 3 items have malformed dates in Zotero; fix at source, not in the vault
2026-12-02 | SCHEMA | §1.7: a placeholder is not a locator | `locator:: to confirm` was passing lint because the field merely existed; the vault could hide its own debt
2026-12-02 | LINT | lint.py now detects placeholder locators, locator-less findings, and unsearched gaps; `--state` tests all 7 Phase-0 boxes; `--strict` exits 1 on any open box | 15 real warnings appeared on a vault that had reported "Clean" minutes earlier
2026-12-02 | LINT | missing DOI demoted from warning to record for unread P2/P3 sources | 49 warnings buried the 6 that mattered; a DOI is only needed at citation time
2026-12-02 | SCHEMA | §10 rewritten as a contract with `check_state()`; box 6 changed from "Zotero canon imported" to "20+ sources at priority: P1" | the Zotero half is invisible from the vault; the P1 half is what unblocks Phase 1, and 75 of 77 items are currently P2, which sorts nothing
2026-12-02 | SCHEMA | added `REVIEW` to the LOG kind vocabulary | box 7 records a human act and had nowhere to be recorded
```
