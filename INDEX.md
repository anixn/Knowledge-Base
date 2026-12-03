# INDEX

Catalog of the wiki. **The agent maintains this file** — you read it. It is
rebuilt on every ingest, so a paper that is not listed here has not been filed.

Built 2026-12-03 · 3 papers (3 read) · 20 concepts · 3 claims · 5 gaps

---

## Start here

- **A question about low flow or drought?** Search below, open the concept note, then
  follow its backlinks.
- **What do I believe?** *Claims*, and the evidence under each one.
- **What should I read next?** *Papers → unread*, or anything a claim cites.
- **Health report:** `outputs/`.

---

## Claims — what I believe

- [[Claim - LSTM beats calibrated conceptual models in ungauged basins]]
  Large-sample LSTM models outperform calibrated conceptual models for daily streamflow in ungauged basins.
- [[Claim - Precipitation-only indices cannot represent streamflow drought]]
  A precipitation-only index such as SPI cannot represent streamflow drought, because catchment storage and evaporative demand intervene between...
- [[Claim - Recession constant varies between events]]
  The recession constant is not stationary within a catchment: it varies between events and seasons, so a single calibrated value misrepresents low-f...

## Gaps — what is missing

- [[Gap - Anthropogenic signal is unseparated from climate signal]]
  For a given low-flow event, there is no operational method that says: *this much of the deficit is climate, this much is abstraction, this much is...
- [[Gap - Drought termination is understudied]]
  Onset gets the attention; termination gets a paragraph.
- [[Gap - Low-flow methods were built for design not drought]]
  Low-flow hydrology and hydrological drought are two literatures that share data and diverge in purpose.
- [[Gap - No Indian streamflow-drought climatology]]
  No national-scale, methodologically consistent streamflow-drought climatology for India.
- [[Question - Does recession behaviour reveal abstraction]]
  If a catchment drains according to a characteristic curve, then a recession that drains *faster* than that curve is losing water to something other...

---

## Concepts

### Indices

- [[7Q10]] — The lowest 7-day average flow expected to occur once in 10 years, on average — a **return-period** statistic, not a percentile.
- [[Aridity index]] — The ratio of mean-annual PET to mean-annual precipitation, `φ = PET / P` — a property of the background climate, not of a year.
- [[Flow duration curve percentiles]] — The flow-duration curve (FDC): discharge plotted against exceedance probability, usually on log–log axes.
- [[Q95]] — The discharge exceeded 95% of the time — the 5th percentile of the flow-duration curve.
- [[SPEI]] — The Standardized Precipitation–Evapotranspiration Index (Vicente-Serrano et al., 2010).
- [[SPI]] — The Standardized Precipitation Index (McKee et al., 1993).
- [[SRI]] — The Standardized Runoff Index (Shukla & Wood, 2008): the SPI procedure applied to catchment runoff or observed streamflow.
- [[SSI]] — The Standardized Soil Moisture Index (Hao & AghaKouchak, 2013): standardisation applied to soil moisture, typically from a land-surface model or sa...

### Models

- [[GR4J]] — A four-parameter lumped daily model (Genie Rural à 4 paramètres Journalier) from IRSTEA, implemented in airGR.
- [[HBV]] — A family of conceptual bucket models (HBV, HBV-light, and airGR's HBV variant) with snow, soil-moisture and two groundwater reservoirs.
- [[LSTM rainfall-runoff]] — Long Short-Term Memory networks trained across hundreds of catchments, using static catchment attributes as embeddings (the Kratzert et al.
- [[mHM]] — The mesoscale Hydrological Model from UFZ: a distributed, process-based model whose distinguishing idea is **multiscale parameter regionalization (...
- [[SWAT+]] — A semi-distributed, process-based watershed model organised into hydrologic response units (HRUs), descended from SWAT.
- [[VIC]] — A macroscale land-surface/hydrology model (Variable Infiltration Capacity) used for continental-to-national water balance, typically at 0.25°–0.5°.

### Parameters

- [[Baseflow filter parameter]] — The two knobs of the Eckhardt recursive digital filter for baseflow separation: ``` b(t) = [ a · b(t-1) + (1 - a) · BFImax · Q(t) ] / [ 1 - a · BFI...
- [[Baseflow index]] — Long-term ratio of baseflow volume to total streamflow volume: `BFI = Σ baseflow / Σ streamflow` It answers: *what fraction of the water leaving th...
- [[Curve number]] — The NRCS/SCS curve number, an empirical index of runoff potential for a soil–cover complex.
- [[Master recession curve]] — A single characteristic recession curve assembled from many individual recession segments across a record, representing how the catchment drains as...
- [[Recession constant]] — The rate at which discharge declines when the catchment is draining from storage with no new input.
- [[Soil moisture storage capacity]] — The water-holding capacity of the root zone — how much precipitation a catchment can absorb before it starts routing water to streams, and how much...

---

## Papers

### Read

- [[Smakhtin 2001 - Low flow hydrology a review]] (2001)
  The standard review of low-flow hydrology as a technical field: what low flow is, why it happens, how it is measured, and how it is estimated where...
- [[Van Loon 2015 - Hydrological drought severity explained by climate and]] (2015)
  Which catchment and climate properties make a streamflow drought long, and which make it deep?
- [[Meira Neto 2020 - An Aridity Index-Based Formulation of Streamflow Com]] (2020)
  The aridity index alone predicts 77% of mean-annual direct runoff, 96% of catchment wetting and 89% of baseflow across 378 US catchments.

---

## Outputs

- [[lint-2026-12-02]] — first health check: 75 of 77 papers unconnected
- [[sample-highlights-smakhtin]] - nine real passages from Smakhtin 2001, one per colour, for testing the loop
- [[workflow-highlight-ingest]] — how highlighting in Zotero becomes a filed note (colour contract, §4a)

## Synthesis

- [[2026-12 Phase 0 baseline]]
  The vault was established.
