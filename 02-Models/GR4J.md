---
type: model
class: conceptual-lumped
resolution: lumped
timestep: daily
states: ["production store", "routing store", "groundwater exchange"]
lowflow_use: "parsimonious benchmark; low flows only after a low-flow-aware variant"
phase: 0
status: active
created: 2026-12-02
---

## What it is

A four-parameter lumped daily model (Genie Rural à 4 paramètres Journalier) from
IRSTEA, implemented in airGR. The canonical "how little structure do you actually
need" model, and the standard French operational benchmark.

## Structure

- **X1** — production store capacity (mm)
- **X2** — groundwater exchange coefficient (mm/day), can be negative (losing) or positive (gaining)
- **X3** — routing store capacity (mm)
- **X4** — unit hydrograph time base (days)

Plus a percolation term and two unit hydrographs. That is the entire model.

## Low-flow behaviour

X3 and X2 set the recession. The routing store is linear, so again the recession is
exponential by construction. GR4J is known to underperform at very low flows; the
GR6J variant adds an **exponential store** precisely to fix the low-flow tail, which
is evidence that the deficiency is structural rather than a calibration problem.

If you are testing whether a model can reproduce recession curvature, GR4J vs GR6J
is a clean, interpretable experiment.

## Where it fails

- No snow routine (there is a snow module, CemaNeige, bolted on).
- Single linear routing store → one recession timescale per catchment.
- X2 is a fudge for exchange processes; it will absorb signal that belongs to
  abstraction or regulation, which is a problem if you are trying to detect those.

## Links

- [[Recession constant]] · [[Baseflow filter parameter]]
- [[HBV]] · [[Claim - Recession constant varies between events]]
