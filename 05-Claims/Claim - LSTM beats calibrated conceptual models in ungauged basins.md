---
type: claim
statement: "Large-sample LSTM models outperform calibrated conceptual models for daily streamflow in ungauged basins."
topic: [modelling, computational]
confidence: low
n_support: 1
n_contra: 0
phase: 0
status: contested
last_reviewed: 2026-12-02
created: 2026-12-02
---

## Claim

Large-sample LSTM models outperform calibrated conceptual models for daily streamflow in
ungauged basins.

## Evidence

- [[LSTM rainfall-runoff]] — the large-sample literature reports that regionally trained LSTMs
  beat calibrated conceptual models in ungauged settings; the roster's own summary of
  Kratzert et al. states that LSTMs trained across hundreds of catchments rival calibrated models.
  (stance:: supports) (strength:: weak) (locator:: no source ingested — concept note only) (verified:: false)

## Assessment

**This claim currently has no source-level evidence in the vault.** It is recorded because it
is the central contested claim of the modelling branch, and because leaving it out would hide
the most consequential open question in the programme. Confidence is `low` for that reason, and
`status: contested` signals that it should not be cited until grounded.

Three things need to happen before this claim earns a confidence level:

1. Ingest Kratzert et al. (2019, HESS) and read to pass2.
2. Ingest at least one counter-position — the argument that conceptual models remain competitive
   where data are good and where the metric is low-flow-specific rather than NSE.
3. Scope the claim. "Outperform" on what metric? Daily NSE across all flows is not the same as
   low-flow skill. Most reported LSTM wins are on NSE, which is dominated by high flows —
   precisely the flows that matter least for this programme.

That third point is the one worth developing: the claim as stated is probably true for NSE and
unknown for recession behaviour. Splitting it is a publishable distinction.

## Links

- [[LSTM rainfall-runoff]] · [[GR4J]] · [[HBV]] · [[Recession constant]]
- [[Claim - Recession constant varies between events]]
