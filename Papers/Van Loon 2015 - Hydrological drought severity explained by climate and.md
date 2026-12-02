---
type: source
kind: article
title: "Hydrological drought severity explained by climate and catchment characteristics"
authors:
  - "Van Loon, A.F."
  - "Laaha, G."
year: 2015
venue: "Journal of Hydrology"
volume: 526
pages: "3-14"
doi: "10.1016/j.jhydrol.2014.10.059"
zotero: "zotero://select/items/82S783Z7"
theme: [drought-processes]
phase: 0
read: pass2
provenance: fulltext
verified: false
priority: P1
rating: 0
status: active
created: 2026-12-02
---

## What it is

Which catchment and climate properties make a streamflow drought long, and which make it
deep? 44 Austrian catchments, ~50 years of record, and a large set of physiographic
descriptors. The answer splits: **duration is a storage story, deficit is a climate story.**

## Question it answers

What controls the duration and the deficit volume of hydrological droughts — climate,
catchment characteristics, or both, and do they act the same way on each?

## Data and study area

44 catchments in the Greater Alpine Region (Austria), pooled into 13 clusters homogeneous
in climate and hydrological process. Mean record ~50 years of discharge, precipitation and
catchment descriptors (area, elevation, slope, precipitation, geological class, land use,
stream density, BFI, recession constant).

## Method

Variable threshold level method on discharge and precipitation to extract drought events
(duration, deficit volume), then bivariate correlation, heatmaps, multiple regression with
interaction terms, varying-slope models and automatic stepwise regression against the
descriptor set.

## Findings

- Streamflow drought **duration** is controlled primarily by storage, quantified by the
  baseflow index or by the combination of geology and land use that BFI stands for; the
  **deficit** is governed instead by mean annual precipitation and by elevation, the latter
  standing for seasonal storage in snowpack and glaciers. (p. 3)

- Propagation is quantified: discharge carries fewer but longer droughts than
  precipitation — on average 2.2 events per year lasting 35 days, against 4.8 events per
  year lasting about 15 days in precipitation. (p. 6)

- Discharge drought duration operates on longer timescales than precipitation drought
  duration, because short meteorological droughts are pooled into longer streamflow
  droughts by catchment storage. (p. 7)

- Average discharge drought duration correlates most strongly with BFI, and correlates
  much more weakly with the individual storage descriptors — geological classes, aquifer
  types, lakes and wetlands, catchment area. None of those alone is dominant. (p. 8)

- BFI is not an independent catchment property: in this dataset it is itself a composite
  of geology, land use and catchment area, and the information in any one of those
  components is far lower than in BFI. (p. 10)

- The regression work confirms the split: storage dominates duration while climate enters
  only through the duration of dry spells; and once deficit is standardised, the climate
  effect disappears and only catchment control (BFI) remains. (p. 11, p. 12)

- The authors scope their own result: it holds for regions that are relatively uniform in
  climate. On a global scale duration may relate more to climate, and the elevation effect
  on deficit is climate-dependent because snow lines differ. (p. 13)

## Limits and what I noticed

- One country, one continental climate. The 13 clusters are homogeneous *within* Austria;
  the paper says plainly that a drier, multi-year climate (their example is Australia)
  would shift the balance toward climate control. That is an invitation, not a limitation
  to apologise for — it is exactly the Indian question.

- BFI is used as a *proxy* for storage, not as a measurement of it. The paper is careful
  about this, but it means the headline "storage controls duration" is really "a composite
  index that behaves like storage controls duration". Causality is not established.

- The threshold level method makes duration and deficit definitions choice-dependent. No
  sensitivity analysis to threshold percentile is reported in the main text.

- Everything is at the catchment-mean timescale. Nothing here speaks to whether an
  individual recession event behaves like the catchment's long-term BFI — which is the gap
  between this paper and [[Claim - Recession constant varies between events]].

## Why it matters to me

> [!todo] Your judgment — not written yet.

## Links

- [[Baseflow index]] · [[Recession constant]] · [[Soil moisture storage capacity]]
- [[Claim - Precipitation-only indices cannot represent streamflow drought]]
- [[Claim - Recession constant varies between events]]
- [[Smakhtin 2001 - Low flow hydrology a review]]
- [[Gap - No Indian streamflow-drought climatology]]
- [[SRI]] · [[SSI]]
