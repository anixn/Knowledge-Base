# log

Append-only. The agent writes here, the human never does. Newest at the bottom.

Format: `## [YYYY-MM-DD] operation | subject | what changed`
Parse with: `grep "^## \[" log.md | tail -5`

Git is the real history; this is the readable timeline.

---

## [2026-12-02] schema | adopted the LLM-wiki pattern | wiki layer is agent-maintained from here
## [2026-12-02] index | rebuilt | 77 papers, 19 concepts, 3 claims, 5 gaps
## [2026-12-02] lint | first pass | 75 of 77 papers have no inbound or outbound links
## [2026-12-02] ingest | Smakhtin 2001 | pass2, 5 findings p.161-162, claim 1-2 located
## [2026-12-02] ingest | Van Loon & Laaha 2015 | pass2, 7 findings p.3-13; touched Baseflow index, Recession constant, claims 1 and 2
## [2026-12-03] schema | added §4a colour contract | highlight colour is the instruction; zotero_annotations.py reads it
## [2026-12-03] ingest | Meira Neto 2020 | pass2 from 28 highlights, 8 findings p.9-10; created Aridity index; touched Baseflow index, claim 2
## [2026-12-03] prune | Papers/ | kept 3 read papers (Smakhtin, Van Loon & Laaha, Meira Neto); removed 74 unread stubs; 4 links de-linked to plain text in Aridity index, Claim - Precipitation-only, Gap - Drought termination
## [2026-12-03] raw | Smakhtin PDF annotated in place | owner authorised editing the Zotero attachment: 9 highlights, six colours, written into EX5X8LIP; Zotero annotation DB unchanged, so `--pdf` is the readable path
