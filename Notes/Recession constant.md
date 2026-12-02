---
type: parameter
unit: "days (k) or d^-1 (a) — convention-dependent"
range: "roughly 5-150 days"
estimated_by: "recession analysis, master recession curve, hydrograph fitting"
phase: 0
status: active
created: 2026-12-02
---

## Definition

The rate at which discharge declines when the catchment is draining from storage with
no new input. Two equivalent conventions are in circulation and they are reciprocal,
which is a permanent source of error when reading papers:

- **Linear reservoir:** `dQ/dt = -Q / k` → `Q(t) = Q0 · exp(-t/k)`, k in **days**
- **Exponential decay:** `Q(t) = Q0 · exp(-a·t)`, a in **d^-1**, with `a = 1/k`

Always state which convention a number is in. A "recession constant of 0.05" is
meaningless without units.

## Estimation

- Fit the tail of individual recession segments (log Q vs t). Simple, noisy.
- **Master recession curve** — align and stack many segments to get one characteristic
  curve. See [[Master recession curve]].
- Automated: the Eckhardt filter's recession behaviour, or nonlinear storage–outflow
  fitting on `dQ/dt` vs `Q` (Brutsaert–Nieber). The latter reveals curvature that a
  single k hides.

## Sensitivity

Large. Because k is derived from a short, noisy, often-regulated tail, it varies by an
order of magnitude between events in the same catchment. It is also **not a constant**:
as storage drains, the effective k typically lengthens (or shortens, depending on the
aquifer), so a single value is an average over a curved process.

This is the parameter that makes or breaks low-flow simulation in every conceptual model
in this vault. See [[Claim - Recession constant varies between events]].

At the multi-decade scale it behaves well: Van Loon & Laaha
([[Van Loon 2015 - Hydrological drought severity explained by climate and]]) use BFI
together with the recession constant as the catchment's storage-and-release descriptor, and
find that a single value per catchment explains streamflow drought duration across ~50-year
records. (p. 5, p. 8)

## Links

- [[Master recession curve]] · [[Baseflow index]] · [[Baseflow filter parameter]]
- [[HBV]] · [[GR4J]] · [[SWAT+]]
- [[Smakhtin 2001 - Low flow hydrology a review]]
