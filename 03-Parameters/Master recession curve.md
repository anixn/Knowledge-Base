---
type: parameter
unit: "discharge (m3/s); curve in log Q vs time"
range: "catchment-specific"
estimated_by: "alignment and stacking of recession segments (matching strip, DDM)"
phase: 0
status: active
created: 2026-12-02
---

## Definition

A single characteristic recession curve assembled from many individual recession
segments across a record, representing how the catchment drains as a whole. Where a
single [[Recession constant]] collapses the process to one number, the MRC keeps the
**shape** — the curvature from fast drainage of channel and riparian storage to slow
drainage of the deep aquifer.

## Construction

1. Select recession segments (no rainfall, no obvious regulation).
2. Normalise or shift each segment in time so they overlap.
3. Stack and fit a curve through the lower envelope or the centroid.

Common algorithms: matching strip, Dupuit–Boussinesq based fitting (DDM), and
parameter-fitting of a nonlinear storage–outflow relation.

## Why it matters

- It is the only compact object that captures multi-timescale drainage.
- Deviations from the MRC are diagnostic: a segment that drains **faster** than the
  catchment's characteristic curve suggests abstraction, diversion, or a leaking
  structure. This is the seed of
  [[Question - Does recession behaviour reveal abstraction]].

## Caveat

An MRC is an average of a non-stationary process. If land use, groundwater pumping or
regulation changed mid-record, the MRC is a blurred composite and its deviations are
partly artefact.

## Links

- [[Recession constant]] · [[Baseflow index]] · [[Baseflow filter parameter]]
- [[Smakhtin 2001 - Low flow hydrology a review]]
