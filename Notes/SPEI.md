---
type: index
family: standardized
input: ["precipitation", "potential evapotranspiration"]
timescales: ["1", "3", "6", "12", "24"]
phase: 0
status: active
created: 2026-12-02
---

## Definition

The Standardized Precipitation–Evapotranspiration Index (Vicente-Serrano et al., 2010).
Same standardisation machinery as [[SPI]], applied to the climatic water balance
`D = P − PET` rather than to P alone.

## Construction

1. Compute `D = P − PET` at the chosen timescale. PET from Penman–Monteith, Hargreaves
   or Thornthwaite — **the choice matters and is often unstated**.
2. Fit a three-parameter log-logistic distribution (the default) to D.
3. Transform to standard normal.

## What it can and cannot represent

**Can:** the demand side of drought. This is the index that captures why warming
intensifies drought even when rainfall is unchanged — the mechanism at the centre of the
Sheffield-vs-Dai debate in the climate literature.

**Cannot:** storage, streamflow, or human withdrawal. It is still a climatic index.

Its sensitivity to PET method is a real vulnerability: Thornthwaite-based SPEI and
Penman–Monteith-based SPEI can disagree substantially on trends, especially in warming
climates. Any SPEI trend statement must name the PET method.

## Indian applications

Widely used for Indian drought monitoring and CMIP6 projections. The demand-side signal
is strong in India because of high evaporative demand in pre-monsoon months.

## Links

- [[SPI]] · [[SRI]] · [[SSI]]
- [[Claim - Precipitation-only indices cannot represent streamflow drought]]
