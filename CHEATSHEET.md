# Cheat sheet

One page. You highlight, you say a sentence, the vault keeps itself.

## The idea

**Colour is the instruction.** You never write "this is a finding" anywhere. You pick a
colour, and the colour tells me where the sentence goes.

<p>
<span style="display:inline-block;width:34px;height:16px;border-radius:3px;background:#FFD400;border:1px solid #d9b600;margin-right:5px;"></span>
<span style="display:inline-block;width:34px;height:16px;border-radius:3px;background:#5FB236;border:1px solid #4e972c;margin-right:5px;"></span>
<span style="display:inline-block;width:34px;height:16px;border-radius:3px;background:#2EA8E5;border:1px solid #247fb0;margin-right:5px;"></span>
<span style="display:inline-block;width:34px;height:16px;border-radius:3px;background:#FF6666;border:1px solid #cc5252;margin-right:5px;"></span>
<span style="display:inline-block;width:34px;height:16px;border-radius:3px;background:#A28AE5;border:1px solid #826eb8;margin-right:5px;"></span>
<span style="display:inline-block;width:34px;height:16px;border-radius:3px;background:#F19837;border:1px solid #c47a2c;margin-right:5px;"></span>
<span style="display:inline-block;width:34px;height:16px;border-radius:3px;background:#AAAAAA;border:1px solid #888888;"></span>
</p>

## The loop — three steps

1. Put the PDF in the **Hydrology-KB** collection in Zotero.
2. Read it and highlight it, using the colours below.
3. Say: `ingest <paper>`.

That is the whole workflow. **Do not copy text into the vault** — that is my job, and
nothing you paste is trusted until it has a page number.

## The colours

| | Colour | Means | Ends up in |
|---|---|---|---|
| <span style="display:inline-block;width:28px;height:15px;border-radius:3px;background:#FFD400;border:1px solid #d9b600;"></span> | **Yellow** `#FFD400` | The paper's claim or result | `## Findings`, with a page number |
| <span style="display:inline-block;width:28px;height:15px;border-radius:3px;background:#5FB236;border:1px solid #4e972c;"></span> | **Green** `#5FB236` | Dataset, sample size, period, region | `## Data and study area` |
| <span style="display:inline-block;width:28px;height:15px;border-radius:3px;background:#2EA8E5;border:1px solid #247fb0;"></span> | **Blue** `#2EA8E5` | How they did it | `## Method` |
| <span style="display:inline-block;width:28px;height:15px;border-radius:3px;background:#FF6666;border:1px solid #cc5252;"></span> | **Red** `#FF6666` | What the paper cannot do, or leaves out | `## Limits` |
| <span style="display:inline-block;width:28px;height:15px;border-radius:3px;background:#A28AE5;border:1px solid #826eb8;"></span> | **Purple** `#A28AE5` | A term that deserves its own note | a note in `Notes/`, linked from `## Links` |
| <span style="display:inline-block;width:28px;height:15px;border-radius:3px;background:#F19837;border:1px solid #c47a2c;"></span> | **Orange** `#F19837` | A sentence to keep word for word | `## Leads (unverified)` |
| <span style="display:inline-block;width:28px;height:15px;border-radius:3px;background:#AAAAAA;border:1px solid #888888;"></span> | **Grey / anything else** | Skip | listed as unmapped, never guessed |

Wrong colour is not a disaster. I check the text before filing; if the colour and the
sentence disagree, the sentence wins and I say so.

Old highlights (before 3 Dec 2026) were not coloured this way. I treat them as bookmarks,
not instructions.

## The one rule

**Every finding needs a page number.** If a PDF prints none, the line goes to
`## Leads (unverified)` instead. I never make a page number up.

You never have to note the page yourself. The PDF already prints it; I read it off the
footer.

## What happens after `ingest`

I write or update the paper note, link it into two to five concept or claim notes, rebuild
`INDEX.md`, add a line to `log.md`, and commit to git. Then `read:` becomes `pass2`.

## Things to say

| Say this | You get |
|---|---|
| `ingest <paper>` | One paper, full job |
| `ingest anything new in Hydrology-KB` | Everything with highlights that has no note yet |
| `check Hydrology-KB` | A report only — which papers have highlights, no writing |
| `lint the wiki` | A health check of the whole vault |
| `prune` | Remove papers that are no longer in the collection |

## Maintaining it — this is the simple part

There are only three habits, and none of them is filing:

1. **Adding a paper:** put it in Hydrology-KB, highlight, say `ingest`.
2. **Removing a paper:** right-click it in the collection and choose **Remove from
   Collection** (not *Delete Items*). Then say `prune`.
3. **Adding a new colour role:** do not. Six is the whole system.

No folders to sort. No tags to keep tidy. No index to update by hand. `git` remembers
everything, so a mistake is one undo away.

## If the highlights do not show up

- You highlighted **inside Zotero's reader** → I can read it directly. Nothing to do.
- You highlighted in **Acrobat, Edge or another app** and saved the PDF → Zotero's
  database cannot see those. I read the file itself instead.
- The PDF tab was **already open** while highlights were added → close it and reopen it.

## Where things live

| Path | What |
|---|---|
| `Papers/` | one note per paper |
| `Notes/` | claims, gaps, questions, concepts |
| `outputs/` | reports, not part of the wiki |
| `INDEX.md` | the catalog — start here |
| `log.md` | what happened, newest at the bottom |
| `AGENTS.md` | the full rules, if you ever need them |

## Right now

Three papers, twenty concepts, three claims, four gaps, one question. Thinnest spot: no
Indian streamflow-drought paper yet.
