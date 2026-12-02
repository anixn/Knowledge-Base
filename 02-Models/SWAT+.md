---
type: model
class: conceptual-distributed
resolution: subbasin-hru
timestep: daily
states: ["soil water", "shallow aquifer", "deep aquifer"]
lowflow_use: "poor for low flow; useful when sediment/nutrient coupling is required"
phase: 0
status: active
created: 2026-12-02
---

## What it is

A semi-distributed, process-based watershed model organised into hydrologic response units
(HRUs), descended from SWAT. Very widely used in India for land-use and water-quality work.

## Structure

HRUs are lumped by soil/land-use/slope within subbasins. Surface runoff via a modified
[[Curve number]] or Green–Ampt; percolation to a shallow aquifer; baseflow by a
recession-constant function (ALPHA_BF); groundwater delay; routing via Muskingum.

## Low-flow behaviour

ALPHA_BF and GW_DELAY control the dry-season tail directly, and both are notoriously
unidentifiable from a single hydrograph. SWAT's low-flow performance is a recurring
criticism in the literature: it tends to be calibrated on high flows and then fails the
dry season. Recent work often adds a recession-based calibration constraint to fix this.

## Where it fails

- Over-parameterised relative to available data; equifinality is severe.
- HRU lumping destroys the spatial structure that controls low flow (riparian zones,
  channel–aquifer exchange).
- Reservoir and irrigation operations must be scripted by hand.

## Why it is in this vault anyway

Because Indian basin studies use it, reviewers expect you to have an opinion on it, and
its failures at the dry end are a ready-made argument for low-flow-specific methods.

## Links

- [[Curve number]] · [[Recession constant]] · [[Baseflow index]]
- [[HBV]] · [[GR4J]]
