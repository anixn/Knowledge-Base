---
type: index
family: standardized
input: ["precipitation"]
timescales: ["1", "3", "6", "12", "24", "48"]
phase: 0
status: active
created: 2026-12-02
---

## Definition

The Standardized Precipitation Index (McKee et al., 1993). Precipitation accumulated
over a chosen window is fitted to a probability distribution (usually gamma), the
cumulative probability is transformed to the standard normal, and the result is
expressed in standard deviations. `SPI = -1.5` means "drier than about 93% of the
historical record for this window and month".

## Construction

1. Accumulate P over the timescale (1, 3, 12 months…).
2. Fit a two-parameter gamma distribution to each calendar month's accumulation.
3. Transform to normal scores.
4. Require a reference period of ~30 years; the fit is period-dependent, so SPI is not
   comparable across different baselines.

## What it can and cannot represent

**Can:** meteorological water supply anomaly, at multiple timescales, with minimal data.
This is why it is the world's default drought index.

**Cannot:** anything about demand, storage, or streamflow. It is precipitation only.
Two catchments with identical SPI can have completely different streamflow because their
storage and evaporation differ. Using SPI to declare a *hydrological* drought is a
category error — see [[Claim - Precipitation-only indices cannot represent streamflow drought]].

Also: gamma fitting is fragile in arid months with many zero values, which is exactly the
Indian dry-season case.

## Indian applications

The default index in IMD and state drought monitoring, and the backbone of the NDMA
triggers. Its dominance is precisely why the hydrological half of Indian drought
monitoring is thin.

## Links

- [[SPEI]] · [[SRI]] · [[SSI]] · [[Soil moisture storage capacity]]
- [[Gap - No Indian streamflow-drought climatology]]
