---
type: parameter
unit: "mm"
range: "50-500 mm (effective root-zone storage)"
estimated_by: "soil texture and depth, calibration, remote sensing (SMAP), satellite gravimetry"
phase: 0
status: active
created: 2026-12-02
---

## Definition

The water-holding capacity of the root zone — how much precipitation a catchment can
absorb before it starts routing water to streams, and how much it must evaporate before
a rainfall deficit reaches the river.

## Why it is the key parameter for propagation

This parameter sets the **time lag** in the cascade drawn in [[INDEX]]. A large storage
capacity turns a one-month rainfall deficit into no streamflow deficit at all; a small
capacity transmits it almost immediately. That is why drought propagation timing differs
between a deep-soil Deccan catchment and a thin-soil Himalayan one, with the same rainfall
anomaly.

It is also the parameter that anthropogenic change alters fastest: irrigation raises
effective storage, land degradation lowers it.

## Estimation

- Pedotransfer from soil texture and depth (the default, and crude).
- Calibration of a bucket model ([[HBV]] FC, [[VIC]] Ws).
- Satellite soil moisture (SMAP) — surface only; root-zone requires assimilation.
- GRACE terrestrial water storage — total column, integrates groundwater, so it constrains
  the sum rather than this term alone.

## Sensitivity

High for propagation timing, low for annual runoff. That asymmetry is why models
calibrated on annual water balance can get propagation badly wrong.

## Links

- [[SSI]] · [[SPI]] · [[SPEI]]
- [[HBV]] · [[VIC]] · [[SWAT+]] · [[Curve number]]
