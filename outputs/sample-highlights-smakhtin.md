# Sample highlight set — Smakhtin 2001

**Status:** demonstration set, drafted 2026-12-03. Not findings. These are nine real
passages from the PDF, chosen to exercise all six colours of the contract in §4a of
`AGENTS.md`. Highlight them in Zotero, say `ingest Smakhtin`, and the loop runs for real.

The paper is `6AHG9CDF`, PDF `EX5X8LIP`, 40 pages, printed 147-186, **offset +146**.
The note already carries five findings, all from §4.6 (p. 161). Every passage below is
from a part of the paper the note does not yet cover.

## What to highlight

| # | Colour (Zotero name / hex) | Lands in | Journal page | PDF page | Passage |
|---|---|---|---|---|---|
| 1 | **Yellow** `#FFD400` | Findings | 148 | 2 | Droughts include low-flow periods, but a continuous seasonal low-flow event does not necessarily constitute a drought, although some researchers refer to a continuous low-flow period in one year as an annual drought. |
| 2 | **Orange** `#F19837` | Leads (unverified) | 148 | 2 | Drought is therefore a more general phenomenon, and may be characterized by more factors than by just low streamflows. |
| 3 | **Red** `#FF6666` | Limits | 151 | 5 | The literature which specifically relates to experimental studies of various low-flow generating mechanisms is rather limited. |
| 4 | **Blue** `#2EA8E5` | Method | 154 | 8 | A FDC is constructed by reassembling the flow time series values in decreasing order of magnitude, assigning flow values to class intervals and counting the number of occurrences (time steps) within each class interval. |
| 5 | **Red** `#FF6666` | Limits | 156 | 10 | The available observed flow records are normally insufficient for reliable frequency quantification of extreme low-flows events. |
| 6 | **Blue** `#2EA8E5` | Method | 156 | 10 | LFFC is normally constructed on the basis of a series of annual flow minima (daily or monthly minimum discharges or flow volumes), which are extracted from the available original continuous flow series (one value from every year of record). |
| 7 | **Green** `#5FB236` | Data and study area | 163 | 17 | The study used the database of low-flow indices calculated from the observed records of more than 200 rivers in South Africa. |
| 8 | **Purple** `#A28AE5` | Links | 163 | 17 | 7Q10, as an index, of more extreme low-flow conditions was found to be exceeded by 95-99.5% of the time and consequently, better correlated with Q95. |
| 9 | **Yellow** `#FFD400` | Findings | 162 | 16 | For unsustained, quickly receding baseflows, HFP may be in the range of 7-21 days, while for slowly receding streams it may be as large as 120-150 days. |

Passages 7 and 8 are one sentence apart in §4.7, on the Smakhtin & Toulouse (1998)
study; 1 and 2 are adjacent on p. 148, which is deliberate — it shows one paragraph
yielding both a finding and a quote.

## What each one is for

- **1 (yellow)** — the definitional distinction the vault needs: a low-flow event is not
  a drought. Feeds [[Claim - Precipitation-only indices cannot represent streamflow drought]].
- **2 (orange)** — kept verbatim, no page claim needed. Same idea as 1, in the author's voice.
- **3 (red)** — a stated gap in the *literature*, not in the paper. Maps to
  [[Gap - Low-flow methods were built for design not drought]] only loosely; expect it to land
  under Limits unless it is promoted.
- **4, 6 (blue)** — FDC and LFFC construction, the two procedures the note discusses but
  never spells out.
- **5 (red)** — why distributions get fitted to short records. A real limit on any 7Q10.
- **7 (green)** — 200+ rivers, South Africa. Note this is *cited* data, not the review's
  own; it should read as Smakhtin & Toulouse's sample, not Smakhtin's.
- **8 (purple)** — 7Q10 sits near Q95 by construction. Updates [[7Q10]] and [[Q95]].
- **9 (yellow)** — HFP ranges, 7-21 vs 120-150 days. Feeds [[Recession constant]] and
  [[Master recession curve]].

## Verified dry run

The nine passages were pushed through `role_of()`, `printed_pages()` and `show()` against
the real PDF (no Zotero writes). Every colour classified as intended, every page resolved
from the footer, as `--pages` would print it:

```
6AHG9CDF  (PDF: Smakhtin - 2001 - Low flow hydrology a review.pdf, offset +146)
9 annotations

## Findings  [2]            p. 148, p. 162
## Data and study area  [1] p. 163
## Method  [2]              p. 154, p. 156
## Limits  [2]              p. 151, p. 156
## Links  [1]               p. 163
## Leads (unverified)  [1]  p. 148
```

## Two things the ingest would change in the note

1. **There is no `## Limits` section** in the Smakhtin note — the two red passages would
   create it. Same for `## Findings`, which exists, but §4.2/4.3/4.7 are not represented.
2. `## Data and study area` currently says "Review — no original data. Global in scope."
   Passage 7 is second-hand data from a reviewed study, so that line needs a caveat rather
   than a replacement.
