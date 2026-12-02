---
type: index
family: duration-curve
input: ["streamflow"]
timescales: ["daily", "monthly"]
phase: 0
status: active
created: 2026-12-02
---

## Definition

The flow-duration curve (FDC): discharge plotted against exceedance probability,
usually on log–log axes. It is the cumulative distribution of the flow record, presented
descriptively. Percentiles Q90, Q95, Q99 are read off it.

## Why it is the workhorse

- Compresses an entire record into one curve that is comparable across catchments.
- The **low tail** is the low-flow regime: its slope indicates whether flow is sustained
  by storage (flat tail) or is event-driven (steep tail).
- Regionalisation is tractable: regress FDC parameters on catchment descriptors, then
  rebuild the curve at an ungauged site.

## What it hides

- **Time.** The FDC discards sequence entirely. Two catchments with identical FDCs can
  have completely different drought behaviour — one dries out for three months, the other
  never drops below Q80. If timing matters, the FDC cannot answer.
- **Non-stationarity.** A multi-decade FDC averages over change.
- **Regulation.** Dams flatten the tail; the curve will look like a well-buffered
  catchment even if the buffering is engineered.

## Construction choices that change the answer

- Empirical vs fitted (log-normal, log-Pearson III, stochastic index-flow models).
- Daily vs monthly aggregation — monthly FDCs are much flatter and flatter the low tail.
- Whether zero-flow days are included, and how they are plotted on a log axis. In Indian
  ephemeral rivers this single choice can dominate the low-flow statistics.

## Links

- [[Q95]] · [[7Q10]] · [[Baseflow index]] · [[Recession constant]]
- [[HBV]] · [[GR4J]]
- [[Gap - Low-flow methods were built for design not drought]]
