---
type: question
question: "Does the departure of observed recessions from a catchment's master recession curve carry a detectable signal of abstraction or reservoir regulation?"
novelty: 4
feasibility: 3
fit: 4
status: open
phase: 4
created: 2026-12-02
---

## The question

If a catchment drains according to a characteristic curve, then a recession that drains
*faster* than that curve is losing water to something other than evapotranspiration. Pumping
and diversion are the obvious candidates. Can the deviation be measured, and is it large
enough to beat estimation noise?

## Why it is interesting

- It converts an unobservable (abstraction) into a measurable (recession slope anomaly).
- It uses data that already exists: daily discharge, no licences required.
- It directly attacks [[Gap - Anthropogenic signal is unseparated from climate signal]]
  with a method rather than a model.

## Why it is hard

1. **The noise floor.** Recession-derived k has a wide sampling distribution on short segments.
   The anomaly must exceed that, per event, or you need many events per catchment.
2. **Confounding.** A dry catchment also drains differently because the saturated area
   shrinks. Climate produces recession anomalies too.
3. **Confirmation.** Without abstraction data, you can show the anomaly exists but not that
   pumping caused it — unless you find gauges with documented commissioning dates or
   before/after comparisons.

## Feasibility, honestly

Scored 3/5 because the first two obstacles are real and the third is a data-access problem.
The version that is feasible now: a **detection** study — do regulated and unregulated gauges
show systematically different recession-anomaly distributions? That is answerable with
CAMELS-IND plus a regulation flag, and it is a clean first paper.

## Score

`4 × 3 × 4 = 48` — above the 27 threshold, but gated on data access. Do not start before the
gauge screening protocol exists (Phase 2 deliverable).

## Links

- [[Master recession curve]] · [[Recession constant]] · [[Baseflow filter parameter]]
- [[Gap - Anthropogenic signal is unseparated from climate signal]]
