---
type: parameter
unit: "d^-1 (alpha); BFImax dimensionless"
range: "alpha 0.9-0.99; BFImax 0.3-0.9"
estimated_by: "literature defaults by aquifer type, or calibration to tracer/smoothed-minima BFI"
phase: 0
status: active
created: 2026-12-02
---

## Definition

The two knobs of the Eckhardt recursive digital filter for baseflow separation:

```
b(t) = [ a · b(t-1) + (1 - a) · BFImax · Q(t) ] / [ 1 - a · BFImax ]
```

- `a` — the recession/filter constant (`d^-1`). Controls how quickly the filter forgets
  past baseflow.
- `BFImax` — the maximum baseflow index the filter is allowed to reach. Encodes an
  assumption about the aquifer.

The one-parameter Nathan–McMahon filter is the same recursive form with a fixed
smoothing constant and no BFImax.

## Why it matters more than it looks

The filter is a **model**, not a measurement. `a` and `BFImax` jointly determine
[[Baseflow index]], and therefore every downstream number: low-flow regionalisation,
e-flow requirements, drought deficit volumes.

Eckhardt's own guidance ties BFImax to aquifer type (e.g. ~0.8 for porous, ~0.5 for
mixed, ~0.25 for hard rock). In peninsular Indian hard-rock catchments, the default
choice is a substantive assumption that is almost never tested.

## Sensitivity

`a` mainly shifts timing; `BFImax` mainly shifts magnitude. Both are weakly identified
from streamflow alone. If a conclusion depends on BFI, it depends on these two numbers —
say so.

## Links

- [[Baseflow index]] · [[Recession constant]] · [[Flow duration curve percentiles]]
