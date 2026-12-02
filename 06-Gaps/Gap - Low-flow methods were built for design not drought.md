---
type: gap
kind: method-limitation
statement: "The core low-flow toolkit (FDC percentiles, 7Q10, regional regression) was built for water-supply and dilution design under stationarity, not for characterising drought events, so applying it to drought questions imports assumptions that no longer hold."
severity: medium
evidence_of_absence: "Partly historical argument, partly searchable. Needs: count of low-flow method papers framed around design/permitting vs drought characterisation; and a check of whether any review explicitly makes this framing critique."
phase: 0
status: active
created: 2026-12-02
---

## The absence

Low-flow hydrology and hydrological drought are two literatures that share data and diverge in
purpose. The low-flow canon asks: *what flow can we rely on, at what risk?* Hydrological drought
asks: *when did the deficit begin, how severe was it, and how did it propagate?*

The first question assumes stationarity and independence. The second is about sequences,
duration and non-stationarity. Methods do not transfer cleanly:

| Low-flow method | Assumption it imports | Why it breaks for drought |
|---|---|---|
| [[Q95]] | record is representative | a drought year inside the record shifts Q95 |
| [[7Q10]] | annual minima are iid draws | trends and regulation violate this |
| FDC regionalisation | stationary curve shape | curve shape is exactly what drought changes |

## Why this framing is useful

It explains a pattern that otherwise looks like neglect: hydrologists did not ignore drought,
they used tools designed for a different question. Naming the mismatch is a legitimate
contribution — and it is the kind of argument that a systematic review (Phase 1) can make
rigorously rather than rhetorically.

## Caution

This is a claim about the *framing* of a literature, which is easy to assert and hard to
evidence. Before it goes into a paper it needs a coded sample: N papers, coded by stated
purpose, with a quantitative split. Otherwise it is an opinion with a table attached.

## Links

- [[7Q10]] · [[Q95]] · [[Flow duration curve percentiles]] · [[Recession constant]]
- [[Smakhtin 2001 - Low flow hydrology a review]]
- [[Claim - Precipitation-only indices cannot represent streamflow drought]]
