---
type: parameter
unit: dimensionless (0-100)
range: "30-95"
estimated_by: "lookup tables from soil group and land use; calibration"
phase: 0
status: active
created: 2026-12-02
---

## Definition

The NRCS/SCS curve number, an empirical index of runoff potential for a soil–cover
complex. Storage is derived as `S = 25400/CN − 254` (mm), and runoff from
`Q = (P − 0.2S)² / (P + 0.8S)` for `P > 0.2S`.

## Why it is in a low-flow vault

As a **cautionary object**. CN is an event-runoff parameter. It has no representation of
storage drainage, so it says nothing about the dry season, yet it is routinely used in
Indian basin studies to justify low-flow conclusions.

It is also the clearest example in hydrology of a parameter whose value depends on the
answer you want: CN is fitted to storm runoff, and the same catchment can take a range
of defensible CN values.

## Where it fails for low flow

- No time dimension: it predicts a runoff volume from a rainfall depth, not a recession.
- Antecedent moisture is handled by three discrete classes (I, II, III), which is a crude
  proxy for the storage state that actually controls low flow.
- It cannot represent the threshold at which a catchment stops responding at all.

## Links

- [[SWAT+]] · [[Soil moisture storage capacity]] · [[Recession constant]]
