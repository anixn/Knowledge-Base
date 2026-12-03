---
type: index
family: climatic
input: ["precipitation", "potential evapotranspiration"]
timescales: ["mean-annual"]
phase: 0
status: active
created: 2026-12-03
---

## Definition

The aridity index is the ratio of mean-annual potential evapotranspiration to
mean-annual precipitation:

`φ = PET / P`

It is a property of the **background climate**, not of a particular year: it says how much
water the atmosphere could demand relative to what falls. Low φ = humid (energy-limited);
high φ = arid (water-limited). It is the x-axis of the Budyko framework.

Note the sign convention: this is *climatic aridity*, so **larger means drier**. It is not
the same quantity as a drought index, which is standardised and referenced to a baseline.

## What it controls

At the mean-annual timescale φ is a first-order control on how precipitation partitions.
Across 378 US catchments it explains 77% of between-catchment variance in direct runoff,
96% in catchment wetting, and 89% in baseflow. ([[Meira Neto 2020 - An Aridity Index-Based Formulation of Streamflow Com]], p. 9)

That makes φ a candidate predictor of the **baseflow fraction** — i.e. of
[[Baseflow index]] — without any landscape parameter. It is contested: Gnann et al. (2019)
concluded the baseflow fraction cannot be modelled from aridity alone, and Meira Neto
et al. answer that directly. (p. 10)

## Open

- Is φ a *drought* predictor or only a *mean-state* predictor? Meira Neto is mean-annual
  only and says nothing about drought. Zhang et al. (2023) argue the two diverge on
  monthly-to-seasonal scales — abstract only, and that note was pruned from the vault on
  2026-12-03, so this is a lead, not a finding.
- No Indian catchment appears in the 378. Whether φ transfers to monsoon, hard-rock
  catchments is untested here. See [[Gap - No Indian streamflow-drought climatology]].
- Ramachandran et al. (2015), projected vs observed aridity — pruned from the vault on
  2026-12-03. Re-add before using it.

## Links

- [[Baseflow index]] · [[Curve number]] · [[SPEI]]
- [[Meira Neto 2020 - An Aridity Index-Based Formulation of Streamflow Com]]
