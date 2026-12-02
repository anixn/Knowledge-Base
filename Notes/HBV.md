---
type: model
class: conceptual-lumped
resolution: lumped
timestep: daily
states: ["snow", "soil moisture", "upper zone", "lower zone"]
lowflow_use: "transparent recession and storage experiments; teaching"
phase: 0
status: active
created: 2026-12-02
---

## What it is

A family of conceptual bucket models (HBV, HBV-light, and airGR's HBV variant) with
snow, soil-moisture and two groundwater reservoirs. Roughly a dozen parameters,
regionalisable, widely used in Scandinavia and the Himalayas.

## Structure

Roughly: snow routine → soil moisture accounting (field capacity FC, nonlinearity
BETA) → response routine with a fast upper-zone reservoir (percolation PERC) and a
slow lower-zone reservoir draining by two recession constants, K0 and K1 →
routing by a triangular transform (MAXBAS).

## Low-flow behaviour

The dry end is governed by K1, K2 and PERC. Because the lower zone is linear, HBV
generates an **exponential recession** by construction. Real recessions are usually
not exponential over their full range: they steepen as storage drains. So HBV's
low-flow fit is a compromise, and it is very sensitive to how K1/K2 are calibrated —
which is usually against the whole hydrograph, not the dry tail.

## Where it fails

- One linear store cannot produce a curved recession (no threshold behaviour).
- Calibration on NSE is dominated by high flows; low-flow timing can be badly wrong
  while NSE looks good. See [[LSTM rainfall-runoff]] for the same critique.
- Snow parameters are unidentifiable where snow is rare; in monsoon India this
  matters less, in the Himalaya it dominates.

## Links

- [[Recession constant]] · [[Soil moisture storage capacity]] · [[Baseflow index]]
- [[GR4J]] · [[mHM]] · [[VIC]]
