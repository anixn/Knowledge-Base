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

## Links

- [[Baseflow filter parameter]] · [[Recession constant]] · [[Q95]]
- [[Flow duration curve percentiles]] · [[mHM]]
