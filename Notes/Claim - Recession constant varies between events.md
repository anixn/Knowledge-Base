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
- [[Van Loon 2015 - Hydrological drought severity explained by climate and]] — uses one BFI
  and one recession constant per catchment as fixed descriptors of storage and release, and
  those single values explain streamflow drought duration across ~50-year records. (p. 5,
  p. 8) This cuts against the claim's *usefulness* even where the claim is true: if a
  catchment-mean value works this well at the drought-statistic scale, event-scale
  variability may matter less than the claim implies.

## Assessment

The physics is not controversial: as a catchment drains, the dominant flow path shifts from
channel/riparian storage to deeper groundwater, so the effective drainage timescale must
change. What is genuinely contested is **magnitude** — how much of the observed variability
in fitted k is real process, and how much is estimation noise from short, noisy, regulated
tails.

That distinction decides whether "non-stationary recession" is a finding or an artefact. A
paper that separates the two would be a real contribution, and it needs many recession segments
per catchment, not a handful.

**Scope limit, added after Van Loon & Laaha.** The claim is about event-scale k. Their result
is about catchment-mean k over decades, and they find the catchment mean highly informative.
Both can be true — the mean can predict drought statistics while the spread still matters
for any single forecast — but the claim must not be read as "a single k is useless". Stated
precisely: a single k is a good *descriptor* and a poor *predictor for a given event*. Which
of those the programme needs is a decision, not a fact.

## Links

- [[Recession constant]] · [[Master recession curve]] · [[Baseflow filter parameter]]
- [[HBV]] · [[GR4J]] · [[LSTM rainfall-runoff]]
- [[Question - Does recession behaviour reveal abstraction]]
