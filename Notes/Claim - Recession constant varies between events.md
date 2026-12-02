---
type: claim
created: 2026-12-02
---

## Claim

The recession constant is not stationary within a catchment: it varies between events and
seasons, so a single calibrated value misrepresents low-flow behaviour.

## Evidence

- [[Smakhtin 2001 - Low flow hydrology a review]] — recession behaviour is shaped by the
  changing mix of flow paths as storage drains: overland flow, interflow and groundwater
  each have distinct recession rates whose ranges overlap, so recession segments are not
  drawn from a single exponential with one constant. (p. 161)
- [[GR4J]] — the model's single linear routing store produces one recession timescale by
  construction; the GR6J variant adds an exponential store specifically to recover the
  low-flow tail. Structural argument, not empirical evidence.

## Assessment

**Medium**, held there deliberately. The physics is not controversial: as a catchment drains, the
dominant flow path shifts from channel/riparian storage to deeper groundwater, so the effective
drainage timescale must change. What is genuinely contested is **magnitude** — how much of the
observed variability in fitted k is real process, and how much is estimation noise from short,
noisy, regulated tails.

That distinction decides whether "non-stationary recession" is a finding or an artefact. A
paper that separates the two would be a real contribution, and it needs many recession segments
per catchment, not a handful.

What would make this strong: a multi-catchment study reporting the distribution of k across
events with uncertainty, and showing that the spread exceeds estimation error.

## Links

- [[Recession constant]] · [[Master recession curve]] · [[Baseflow filter parameter]]
- [[HBV]] · [[GR4J]] · [[LSTM rainfall-runoff]]
- [[Question - Does recession behaviour reveal abstraction]]
