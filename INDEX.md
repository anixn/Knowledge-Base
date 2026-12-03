# INDEX

The catalog. **The agent maintains it** — it is rebuilt on every ingest. A paper that is
not listed here has not been filed.

**2026-12-03 · 3 papers (all read) · 20 concepts · 3 claims · 4 gaps · 1 question**

## Start here

| If you want to…      | Go to                                                                                                             |
| -------------------- | ----------------------------------------------------------------------------------------------------------------- |
| know what I believe  | [Claims](#claims) — three, each with its evidence                                                                 |
| know what is missing | [Gaps and questions](#gaps-and-questions)                                                                         |
| look up a term       | [Concepts](#concepts) — indices, models, parameters                                                               |
| see what I have read | [Papers](#papers) — three, all at `pass2`                                                                         |
| add a paper          | put the PDF in the **Hydrology-KB** collection in Zotero, highlight in the six colours, then say `ingest <paper>` |
| forget how it works  | [[CHEATSHEET]] — one page: the six colours, the triggers, the upkeep                                              |

---

## Claims

### [[Claim - Precipitation-only indices cannot represent streamflow drought]]
A precipitation-only index such as SPI cannot represent streamflow drought, because
catchment storage and evaporative demand intervene between rainfall and river flow.

*Evidence:* Smakhtin (p. 161) on storage control; Van Loon & Laaha (p. 6) on propagation
with lag and attenuation; Meira Neto (p. 9) that evaporative demand does most of the
explanatory work — mean-annual only, so it supports the mechanism, not the drought claim
itself. One leg is uncited — Van Loon's *Hydrological drought explained* has no page
number and is no longer in the vault.

### [[Claim - Recession constant varies between events]]
The recession constant is not stationary within a catchment: it varies between events and
seasons, so a single calibrated value misrepresents low-flow behaviour.

*Evidence:* Smakhtin (p. 161) on what shapes recession; Van Loon & Laaha on one BFI per
catchment; GR4J as the counter-case — one linear store, one timescale.

### [[Claim - LSTM beats calibrated conceptual models in ungauged basins]]
Large-sample LSTM models outperform calibrated conceptual models for daily streamflow in
ungauged basins.

*Evidence:* **thin** — the [[LSTM rainfall-runoff]] concept note only. No paper in the
vault yet tests this. Do not cite it until one does.

---

## Gaps and questions

**Gaps** — absences the literature has not filled:

- [[Gap - Anthropogenic signal is unseparated from climate signal]] — no operational method
  splits a low-flow deficit into its climate part and its abstraction part.
- [[Gap - Low-flow methods were built for design not drought]] — two literatures share the
  data and diverge in purpose; Smakhtin is the evidence that they do.
- [[Gap - No Indian streamflow-drought climatology]] — nothing national, nothing
  methodologically consistent, for India.
- [[Gap - Drought termination is understudied]] — onset gets the attention, termination
  gets a paragraph.

**Question** — open, not a gap:

- [[Question - Does recession behaviour reveal abstraction]] — if a catchment drains along
  a characteristic curve, a recession that drains *faster* is losing water to something else.

---

## Concepts

### Indices

| Note | What it is |
|---|---|
| [[SPI]] | Precipitation deficit, standardised (McKee et al., 1993). |
| [[SPEI]] | SPI with evaporative demand added (Vicente-Serrano et al., 2010). |
| [[SRI]] | The SPI procedure applied to runoff or observed streamflow (Shukla & Wood, 2008). |
| [[SSI]] | The same procedure applied to soil moisture (Hao & AghaKouchak, 2013). |
| [[Flow duration curve percentiles]] | Discharge plotted against exceedance probability. |
| [[Q95]] | The discharge exceeded 95% of the time — the 5th percentile of the FDC. |
| [[7Q10]] | Lowest 7-day mean flow expected once in 10 years — a return period, not a percentile. |
| [[Aridity index]] | Mean-annual PET/P — a property of the climate, not of a year. |

### Models

| Note | What it is |
|---|---|
| [[GR4J]] | Four-parameter lumped daily model from IRSTEA (airGR). |
| [[HBV]] | Conceptual bucket family: snow, soil moisture, two groundwater reservoirs. |
| [[VIC]] | Macroscale land-surface model for continental-to-national water balance. |
| [[SWAT+]] | Semi-distributed process model, organised into hydrologic response units. |
| [[mHM]] | Distributed process model built on multiscale parameter regionalization. |
| [[LSTM rainfall-runoff]] | Networks trained across hundreds of catchments, attributes as embeddings. |

### Parameters

| Note | What it is |
|---|---|
| [[Baseflow index]] | Long-term baseflow volume divided by total streamflow volume. |
| [[Baseflow filter parameter]] | The two knobs of the Eckhardt recursive filter. |
| [[Recession constant]] | How fast discharge falls while the catchment drains, with no new input. |
| [[Master recession curve]] | One characteristic curve assembled from many individual recessions. |
| [[Curve number]] | NRCS/SCS empirical index of runoff potential for a soil–cover complex. |
| [[Soil moisture storage capacity]] | How much the root zone holds before it routes water to the stream. |

---

## Papers

| Paper | Year | Why it is here | Findings |
|---|---|---|---|
| [[Smakhtin 2001 - Low flow hydrology a review]] | 2001 | The field's codifying review: recession, baseflow separation, FDC, low-flow frequency, regionalisation. | 5, p. 161 |
| [[Van Loon 2015 - Hydrological drought severity explained by climate and]] | 2015 | Which catchment and climate properties make a streamflow drought long, and which make it deep. | 7, p. 3–13 |
| [[Meira Neto 2020 - An Aridity Index-Based Formulation of Streamflow Com]] | 2020 | The aridity index predicts mean-annual direct runoff, wetting and baseflow — 378 US catchments. | 8, p. 9–10 |

---

## State of the vault

- **Three papers is thin for twenty concepts.** Most concept notes rest on Smakhtin or
  Van Loon & Laaha alone; a second paper touching the same concept is what would make
  them worth keeping (§8 of `AGENTS.md`).
- **No Indian paper.** Meira Neto's 378 catchments contain none, and the absence has its
  own note: [[Gap - No Indian streamflow-drought climatology]].
- **One claim is thin** (LSTM) — its evidence is a concept note, not a paper.

## Outputs

- [[workflow-highlight-ingest]] — how a highlight becomes a filed note: the colour
  contract, the page-offset bridge, the `--pdf` route.
- [[sample-highlights-smakhtin]] — nine real passages, one per colour, used to test the loop.
- [[lint-2026-12-02]] — first health check; historical, written when the vault held 77 stubs.
- [[2026-12 Phase 0 baseline]] — how the vault was set up.
