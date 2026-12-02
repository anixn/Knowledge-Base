---
type: claim
statement: "A precipitation-only index such as SPI cannot represent streamflow drought, because catchment storage and evaporative demand intervene between rainfall and river flow."
topic: [drought, lowflow]
confidence: medium
n_support: 2
n_contra: 0
phase: 0
status: active
last_reviewed: 2026-12-02
created: 2026-12-02
---

## Claim

A precipitation-only index such as [[SPI]] cannot represent streamflow drought, because
catchment storage and evaporative demand intervene between rainfall and river flow.

## Evidence

- [[Van Loon 2015 - Hydrological drought explained]] — a meteorological deficit is
  propagated through catchment storage into streamflow and groundwater deficits, with
  lag and attenuation, so the river signal is not a rescaling of the rainfall signal.
  (stance:: supports) (strength:: moderate) (locator:: propagation section, page to confirm) (verified:: false)
- [[Smakhtin 2001 - Low flow hydrology a review]] - low-flow behaviour is governed by
  storage, recession and geology, not by rainfall amount alone: recession rates depend
  primarily on aquifer transmissivity and storativity and on distance to the basin divide.
  (stance:: supports) (strength:: weak) (locator:: p. 161)

## Assessment

Confidence is **medium**, not high, for two different reasons, and the distinction matters:

1. The *logic* is close to definitional. SPI is a function of precipitation only; streamflow
   is a function of precipitation, storage, evaporation and withdrawal. No amount of
   empirical evidence can make SPI a hydrological index. That part is not really in doubt.
2. The *evidence* is weak. Both supporting sources are at `read: pass1` and neither has been
   read past a roadmap annotation. So the claim rests on an argument plus two unread reviews.

What would make it high: read both to pass2 and confirm the propagation statement with a
page locator, and add one study that shows SPI and streamflow drought diverging in an Indian
basin.

The strongest objection: in strongly precipitation-limited, low-storage catchments (thin
soils, hard rock, fast drainage), SPI may track streamflow drought quite well. If so, the
claim needs a scope condition — it holds where storage is significant, not universally.
That objection is testable, and testing it is close to a paper.

## Links

- [[SPI]] · [[SPEI]] · [[SRI]] · [[SSI]]
- [[Soil moisture storage capacity]] · [[Recession constant]]
- [[Gap - No Indian streamflow-drought climatology]]
