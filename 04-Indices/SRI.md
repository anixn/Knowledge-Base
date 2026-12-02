---
type: index
family: standardized
input: ["streamflow"]
timescales: ["1", "3", "6", "12"]
phase: 0
status: active
created: 2026-12-02
---

## Definition

The Standardized Runoff Index (Shukla & Wood, 2008): the [[SPI]] procedure applied to
catchment runoff or observed streamflow. Accumulated flow over a window is fitted to a
distribution and transformed to a normal score.

## Construction

Identical machinery to [[SPI]], but on Q instead of P. Two practical problems:

1. **Zero flows.** Indian dry-season records contain exact zeros. Gamma fitting breaks;
   empirical or mixed distributions are needed.
2. **Regulation.** A reservoir upstream imposes an artificial flow regime, so the
   standardisation is against a modified baseline, not a natural one.

## What it can and cannot represent

**Can:** streamflow anomaly relative to the record's own climatology — closer to
hydrological drought than [[SPI]] or [[SPEI]], which is the point.

**Cannot:** distinguish natural deficit from managed deficit. If abstraction caused the
low flow, SRI reports a drought; ecologically and legally that may be a different thing
entirely. This is the core of
[[Gap - Anthropogenic signal is unseparated from climate signal]].

Also cannot be computed for ungauged basins without a model, which reintroduces every
model error discussed for [[HBV]], [[GR4J]] and [[mHM]].

## Links

- [[SSI]] · [[SPI]] · [[SPEI]] · [[7Q10]] · [[Flow duration curve percentiles]]
- [[Claim - Precipitation-only indices cannot represent streamflow drought]]
