---
type: model
class: conceptual-distributed
resolution: gridded
timestep: daily
states: ["snow", "soil moisture", "upper/lower groundwater", "routing"]
lowflow_use: "regionalised parameters at national scale; drought-projection heritage"
phase: 0
status: active
created: 2026-12-02
---

## What it is

The mesoscale Hydrological Model from UFZ: a distributed, process-based model whose
distinguishing idea is **multiscale parameter regionalization (MPR)** — parameters are
regionalised from catchment attributes through transfer functions, rather than calibrated
per cell. That is exactly the transferability property you need for ungauged Indian basins.

## Structure

Tile-based (land cover × soil) with a HBV-like bucket structure, a linear reservoir cascade
for routing, and a geological index that controls baseflow.

## Low-flow behaviour

The geological setting enters via a baseflow-related parameter derived from a geology index,
which is conceptually close to [[Baseflow index]]. Recession comes from a cascade of linear
reservoirs, so again exponential by construction, though the cascade allows a spectrum of
timescales rather than a single one — a meaningful improvement over [[GR4J]].

## Where it fails

- Regionalised parameters are only as good as the transfer functions, which were largely
  trained in temperate Europe. Indian geology and monsoon seasonality are out of domain.
- Computational cost at national scale with long records is nontrivial.
- Like [[VIC]], no representation of abstraction or reservoir operation.

## Links

- [[Baseflow index]] · [[Recession constant]] · [[VIC]]
- [[Gap - Anthropogenic signal is unseparated from climate signal]]
