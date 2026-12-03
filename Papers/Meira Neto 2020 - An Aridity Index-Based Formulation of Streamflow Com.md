---
type: source
kind: article
title: "An Aridity Index‐Based Formulation of Streamflow Components"
authors:
  - "Meira Neto, Antonio Alves"
  - "Roy, Tirthankar"
  - "Oliveira, Paulo Tarso S."
  - "Troch, Peter A."
year: 2020
venue: "Water Resources Research"
doi: "10.1029/2020WR027123"
zotero: "zotero://select/items/P4DPA5ZC"
theme: [lowflow-core, indices]
phase: 0
read: pass2
provenance: fulltext
verified: true
priority: P2
rating: 0
status: active
created: 2026-12-02
---

## What it is

A closed-form, Budyko-style formulation of the L'vovich two-step water balance: the
aridity index φ = PET/P is used to predict mean-annual **direct runoff**, **catchment
wetting** and **baseflow** separately, rather than only total streamflow. Tested on 378
CAMELS catchments in the conterminous US.

The article carries an e-locator (e2020WR027123), so the PDF page *is* the article page —
offset +0. All page numbers below are article pages.

Read to `pass2` on 2026-12-03 from highlights (28 annotations) plus the PDF where the
highlights were silent. Colours were not yet used consistently on this paper, so the
highlight grouping was checked against the text before filing.

## Question it answers

Does the aridity index alone control how mean-annual precipitation splits into direct
runoff, baseflow and evapotranspiration — and can that control be written in closed form?

## Data and study area

- CAMELS data set (Addor et al., 2017): 378 catchments, conterminous United States.
  Daily streamflow and precipitation; meteorology as described in Newman et al. (2015). (p. 6)
- 30 water years, 1 October – 30 September, 1983 to 2013. (p. 6)
- PET from the reference-crop Penman–Monteith formulation, computed daily then aggregated. (p. 6)
- Exclusions: >1% missing streamflow; negative annual evaporation; snow fraction >20%;
  area <20 km². The 378 are therefore a filtered subset of CAMELS, not the full set. (p. 6)

## Method

- L'vovich two-step partitioning: `P = QD + W`, then `W = QB + E`. (p. 3)
- Normalise by P, assume each ratio is a function of φ, impose the limits at φ→0 and
  φ→∞, and derive `fD(φ)` and `fB(φ)` analytically from Budyko's assumptions. (p. 3)
- Fit the exponents by resampling, with calibration and validation subsets, reporting
  mean R² and its coefficient of variation on the validation rounds. (p. 9, Table 1)
- Hydrograph separation: one-parameter recursive low-pass filter (Lyne & Hollick, 1979),
  run once forward, filter parameter fixed at 0.925 for every catchment. A
  forward–backward–forward variant is reported in the supporting information as giving
  similar results. (p. 6)

## Findings

- The aridity index φ = PET/P explains 77% of between-catchment variance in mean-annual
  direct runoff, 96% in catchment wetting, and 89% in baseflow, across 378 US catchments. (p. 9, Table 1)

- Those figures are validation performance, not calibration: mean R² 0.77, 0.97 and 0.89
  with coefficients of variation of 4%, 1% and 2% across resampling rounds. (p. 9, Table 1)

- The fitted exponents are stable (CV 1–9%), and predicted against observed fluxes show a
  low bias of about 7%. (p. 9, Table 1)

- The fitted baseflow-ratio curve `fB(φ)` follows a trajectory similar to Budyko's
  total-runoff curve `f(φ)`, so baseflow and total runoff respond to aridity in a
  comparable way. (p. 9)

- The φ-based functions reproduce L'vovich's two-step partitioning — both the
  `P → QD + W` split and the `W → QB + E` split — at the mean-annual timescale. (p. 9)

- Directly contradicts Gnann et al. (2019), who concluded that the baseflow fraction
  "cannot be modelled as a function of an aridity index alone": the wetting-potential
  storage limit Gnann invoked did not appear in these catchments, and no negative trend
  of baseflow fraction with decreasing aridity was found. (p. 10)

- Wang & Wu (2013)'s `fB` formulation implies that at φ→0 all precipitation becomes
  baseflow and no direct runoff is produced; the data here do not support that limit. (p. 10)

- An event-scale curve-number formulation (Guswa et al., 2018) needs a landscape
  parameter and performs poorly with tabulated CN values, whereas φ needs no landscape
  parameter — offered as the reason a climate index works at the mean-annual scale. (p. 10)

## Limits

- "Direct runoff" and "baseflow" are filter outputs, not process-attributed components:
  one-parameter Lyne–Hollick filter, run once forward, parameter fixed at 0.925 for all
  catchments. The authors state the terms represent the fast and slow dynamics captured
  by the filter, not specific processes. (p. 6)

- Snow-dominated catchments (>20% precipitation as snow), catchments under 20 km², and
  records with >1% missing streamflow were removed, so the sample is a filtered subset
  of CAMELS. (p. 6)

- Conterminous US only. No catchment outside CAMELS' temperate and humid-temperate range
  is tested — no arid, monsoon or hard-rock catchment appears in the validation. (p. 6)

- Mean-annual timescale throughout. The paper says nothing about sub-annual or drought
  behaviour, so it cannot be used directly as evidence about streamflow drought. (p. 1, p. 10)

## Leads (unverified)

- The Gnann et al. (2019) contradiction is the sharpest thing in this paper: two studies,
  overlapping catchments, opposite conclusions about whether baseflow fraction is
  predictable from aridity alone. Worth reading Gnann directly before citing either side.
- L'vovich (1979) is the origin of the two-step framework and is cited throughout but not
  in the vault. Read before using the framework as given.
- Guswa et al. (2018) — SCS-CN with exponential rainfall distribution, 97 US catchments.
  Flagged in your comment as relevant to India Q generation.

## Why it matters to me

## Links

- [[Baseflow index]] · [[Aridity index]] · [[Curve number]]
- [[Claim - Precipitation-only indices cannot represent streamflow drought]]
- [[Gap - No Indian streamflow-drought climatology]]
