---
type: model
class: machine-learning
resolution: lumped-per-catchment
timestep: daily
states: ["hidden state (no physical store)"]
lowflow_use: "large-sample prediction; recession learned implicitly, not inspectable"
phase: 0
status: active
created: 2026-12-02
---

## What it is

Long Short-Term Memory networks trained across hundreds of catchments, using static
catchment attributes as embeddings (the Kratzert et al. line of work). The current
large-sample benchmark for rainfall–runoff, and the reason "deep learning is respectable
in hydrology" is no longer a contested statement.

## Structure

Forced by precipitation, temperature, potential evapotranspiration and a few dynamic
inputs; static attributes enter through an embedding layer; a single shared LSTM produces
discharge; trained on many catchments simultaneously so the model learns regional behaviour.

## Low-flow behaviour

There is **no storage concept at all**. Recession is reproduced only insofar as it is
predictable from the input sequence and the catchment embedding. Consequences:

- The model can produce excellent NSE and still get the recession shape wrong, because
  NSE is dominated by high flows. Low-flow metrics (log-NSE, KGE on log flows) tell a
  different story.
- Mass balance is not guaranteed; the model can generate water.
- The learned recession is not interpretable — you cannot read a [[Recession constant]]
  out of it, though you can probe it.

## Where it fails

- Data-sparse regions: performance degrades sharply outside the training distribution.
  This matters for India, where CAMELS-IND is 228 peninsular catchments.
- No mechanism to represent regulation or abstraction unless given as an input.

## Links

- [[Claim - LSTM beats calibrated conceptual models in ungauged basins]]
- [[Recession constant]] · [[GR4J]] · [[HBV]]
