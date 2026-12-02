---
type: model
class: land-surface
resolution: gridded
timestep: daily
states: ["soil moisture (3 layers)", "baseflow store"]
lowflow_use: "national water balance and soil-moisture states; weak as a low-flow model"
phase: 0
status: active
created: 2026-12-02
---

## What it is

A macroscale land-surface/hydrology model (Variable Infiltration Capacity) used for
continental-to-national water balance, typically at 0.25°–0.5°. Its main value here is
not streamflow but **soil-moisture states**, which feed [[SSI]] and propagation analysis.

## Structure

Three soil layers; a variable infiltration capacity curve (parameters b, Ws) generating
saturation excess; baseflow from the lowest layer via the ARNO baseflow curve (Dm, Ds);
routing through a separate unit-hydrograph scheme.

## Low-flow behaviour

Baseflow is produced by a nonlinear function of the lowest-layer moisture, with a
maximum drainage Dm and a fraction Ds. This **can** generate a curved recession, unlike
[[HBV]] and [[GR4J]]. In practice VIC low flows are highly sensitive to Ds/Dm, which
are poorly constrained and often tuned to match annual runoff rather than dry-season
behaviour.

## Where it fails

- Grid resolution is much coarser than Indian catchments; a "grid cell low flow" is
  not a gauge low flow.
- Human influence (reservoirs, irrigation) is external, so simulated low flows assume
  a natural regime.
- Parameter identifiability at the dry end is poor — many (Ds, Dm) pairs fit equally.

## Links

- [[SSI]] · [[Soil moisture storage capacity]] · [[Baseflow index]]
- [[mHM]] · [[Gap - Anthropogenic signal is unseparated from climate signal]]
