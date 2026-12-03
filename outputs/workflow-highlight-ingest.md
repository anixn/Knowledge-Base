# Workflow: highlight-first ingest

**Status:** adopted. §4a of `AGENTS.md` now carries the contract. Two additions since
this was written: `--pdf` reads highlights embedded in a PDF (the local API cannot see
those), and painting highlights into a PDF is allowed only with the owner's say-so.

## What was tested (2026-12-03)

| Check                                          | Result                                                        |
| ---------------------------------------------- | ------------------------------------------------------------- |
| Zotero local API reachable                     | yes, 184 annotations returned                                 |
| Annotations readable with text + colour + page | yes (`zotero_annotations.py`)                                 |
| 184 highlights across                          | 29 papers                                                     |
| …of those papers, already have a note          | 9 (all at `read: none`)                                       |
| Journal page recoverable from PDF footer       | yes — Smakhtin offset +146 verified against the existing note |
| Papers highlighted but with no note at all     | 20 (mostly textbooks)                                         |

Conclusion: the loop works. Highlighting is enough of a signal; the agent can read it.

## The colour contract

Colour is the instruction. You never write "this is a finding" anywhere.

| Colour               | Role    | Lands in                   | Agent does                                  |
| -------------------- | ------- | -------------------------- | ------------------------------------------- |
| **Yellow**           | finding | `## Findings`              | rewrites as a claim, attaches `(p. N)`      |
| **Green**            | data    | `## Data and study area`   | extracts dataset, N, period, region         |
| **Blue**             | method  | `## Method`                | extracts the procedure                      |
| **Red**              | limit   | `## Limits`                | extracts caveat, or a contradiction to flag |
| **Purple**           | concept | `Notes/` page + `## Links` | updates or creates the concept note         |
| **Orange**           | quote   | `## Leads (unverified)`    | keeps verbatim, no page claim needed        |
| Grey / anything else | skip    | —                          | listed as `unmapped`, never guessed         |

Zotero's palette drifts (`#ffd400` vs `#ffff00`, `#5fb236` vs `#b6f2a7`). The script
classifies by hue, not exact hex, so shades of yellow are all yellow.

## Your loop — three steps

1. **Read the PDF in Zotero and highlight.** Yellow for anything you would put in
   Findings. Green for the dataset/sample/period. Blue for method. Red for what the
   paper cannot do. Purple for a term that deserves a note. Orange for a sentence you
   want to quote later.
2. **Add a Zotero comment only when the highlight is ambiguous** — "contradiction!",
   "read this", "not India". The agent reads comments and treats them as your voice.
3. **Say `ingest <paper>`.** That is the whole handoff. Do not copy text into the vault.

If a paper matters but you highlighted nothing, say `ingest <paper>` anyway — the agent
falls back to reading the PDF, at higher cost and lower fidelity.

## Agent loop — what `ingest` does now

1. `python zotero_annotations.py "<paper>" --pages` → highlights grouped by role,
   with journal page numbers resolved from the PDF footer.
2. Open the note. Move each group into its section. **Rewrite** highlights into claims;
   never paste a highlight as a finding. A highlight is a pointer, not a sentence.
3. Where a highlight has no page number and the PDF prints none, it goes to
   `## Leads (unverified)`. This is the one rule that does not bend.
4. Wire the purple items into concept notes; red items into claims as contradictions.
5. `INDEX.md`, `log.md`, commit — unchanged.

## The page-number bridge

Zotero's `pageLabel` is the **PDF page**, not the journal page. The script scans each
PDF's footer for the printed number and reports the offset:

```
Smakhtin: PDF page 15 -> p. 161   (offset +146)
Meira Neto: "1 of 14" -> p. 1     (offset +0)
```

Once per paper, then every highlight converts automatically. If the PDF prints no
number, the finding is reported as `pdf 7` and must not become a journal citation.

## Rules that keep this honest

- **Colour is not evidence.** A yellow highlight on the abstract's claim is still a
  claim about the paper, not the paper's result. The agent must find the section that
  supports it, or demote it to Leads.
- **Old highlights are noise.** Before today, colours were used inconsistently —
  green carries both data and findings, red carries both caveats and methods. The
  contract starts now. Do not trust pre-2026-12-03 colours.
- **One paper, one note.** 20 highlighted papers have no note. Highlighting a textbook
  chapter does not create a paper note; say which paper you mean.
- **Unmapped colour = stop.** The agent lists it and asks. It never picks a section
  for a colour it does not recognise.

## What would change in `AGENTS.md`

Two edits, both in §4:

- Add the colour table as §4a, so the contract lives in the schema, not in this file.
- Change step 2 from "Read it" to "Read the highlights first, the PDF where the
  highlights are silent."

Nothing else. §3 (a finding needs a page number) stands, and is now mechanically
enforced by the offset detector rather than by eye.
