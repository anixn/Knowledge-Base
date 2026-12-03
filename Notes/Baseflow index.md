---
type: parameter
unit: dimensionless (0-1)
range: "0.15-0.95 in humid temperate catchments; often lower in hard-rock India"
estimated_by: "digital filtering (Nathan-McMahon, Eckhardt), smoothing, tracer methods"
phase: 0
status: active
created: 2026-12-02
---

## Definition

Long-term ratio of baseflow volume to total streamflow volume:

`BFI = Σ baseflow / Σ streamflow`

It answers: *what fraction of the water leaving this catchment came from storage rather
than from the current event?* High BFI = a catchment that buffers; low BFI = a flashy
catchment with little groundwater contribution.

In drought work BFI is also used as the catchment's storage descriptor. It turns out to be
the single best predictor of streamflow **drought duration** in the Austrian dataset, and a
better predictor than any of its own ingredients — geology, land use, area — individually.
See [[Van Loon 2015 - Hydrological drought severity explained by climate and]] (p. 8, p. 10).

## Estimation

- **Digital filters** — the default. Nathan–McMahon (one parameter) and Eckhardt
  (two parameters: `a` and `BFImax). See [[Baseflow filter parameter]].
- **Smoothed minima / UKIH** — the classic index, still used operationally in the UK.
- **Tracers** (isotopes, EC) — ground truth, rarely available.

The filter method **defines** the answer. Two filters on the same record give different
BFI, and neither is wrong. Report the method with the number, always.

## Sensitivity

Very high, and it propagates: BFI feeds low-flow regionalisation, e-flow rules, and
any statement of "how much of the dry-season flow is groundwater". A BFI computed with
default filter parameters is a number, not a measurement.

## Climate control

At the mean-annual timescale the baseflow fraction is largely set by climate: the aridity
index φ = PET/P explains 89% of between-catchment variance in baseflow across 378 US
catchments, with no landscape parameter in the formulation.
([[Meira Neto 2020 - An Aridity Index-Based Formulation of Streamflow Com]], p. 9)

This is contested, not settled. Gnann et al. (2019) concluded the baseflow fraction
"cannot be modelled as a function of an aridity index alone"; Meira Neto et al. answer
that the wetting-potential storage limit Gnann invoked did not appear in their 378
catchments. (p. 10) Read Gnann before citing either side.

## Links

- [[Baseflow filter parameter]] · [[Recession constant]] · [[Q95]]
- [[Flow duration curve percentiles]] · [[mHM]]
- [[Aridity index]] · [[Meira Neto 2020 - An Aridity Index-Based Formulation of Streamflow Com]]
