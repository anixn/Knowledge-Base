# INDEX

Catalog of the wiki. **The agent maintains this file** — you read it. It is
rebuilt on every ingest, so a paper that is not listed here has not been filed.

Built 2026-12-03 · 77 papers (3 read) · 20 concepts · 3 claims · 5 gaps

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

### Unread (74)

Stubs from Zotero: metadata and abstract only, no findings. Do not cite them.

- [[Agarwal 2025 - Integrated Remote Sensing for Enhanced Drought Assessme]] (2025)
- [[AghaKouchak 2014 - Global warming and changes in risk of concurrent cl]] (2014)
- [[Alodah 2019 - Assessment of Climate Change Impacts on Extreme High and]] (2019)
- [[Anderson 2025 - What is a drought-to-flood transition Pitfalls and rec]] (2025)
- [[Ankit Deshmukh 2026 - anixndrought-intelligence-explorer Drought Intel]] (2026)
- [[Avanzi 2020 - Climate elasticity of evapotranspiration shifts the wate]] (2020)
- [[Bhardwaj 2020 - Propagation of Meteorological to Hydrological Droughts]] (2020)
- [[Brouziyne 2020 - Assessing Hydrological Vulnerability to Future Drough]] (2020)
- [[Brunner 2021 - Increasing importance of temperature as a contributor t]] (2021)
- [[Brunner 2023 - Floods and droughts a multivariate perspective]] (2023)
- [[Cheng 2025 - Blending gauge, multi-satellite and atmospheric reanalysi]] (2025)
- [[Condon 2020 - Evapotranspiration depletes groundwater under warming ov]] (2020)
- [[Cook 2020 - Twenty-First Century Drought Projections in the CMIP6 Forc]] (2020)
- [[Danandeh Mehr 2020 - Climate change impacts on meteorological drought]] (2020)
- [[Deshmukh - A Sustainable Framework for Drought Modeling using Meteorol]] (null)
- [[Deshmukh 2022 - The impact of climate change on meteorological drought]] (2022)
- [[Deshmukh 2026 - Drought Intelligence Explorer a 45-year district-level]] (2026)
- [[Eckhardt 2005 - How to construct recursive digital filters for baseflo]] (2005)
- [[Fleig 2006 - A global evaluation of streamflow drought characteristics]] (2006)
- [[Fowler 2021 - Towards more realistic runoff projections by removing li]] (2021)
- [[Funk 2020 - Drought early warning and forecasting theory and practice]] (2020)
- [[Ganguli 2022 - Observational Evidence for Multivariate Drought Hazard]] (2022)
- [[Hao 2015 - Drought characterization from a multivariate perspective A]] (2015)
- [[He 2020 - Lagged Compound Occurrence of Droughts and Pluvials Globally]] (2020)
- [[Jeyaseelan - Droughts and Floods assessment and monitoring using Remot]] (null)
- [[John 2021 - Robust Climate Change Adaptation for Environmental Flows i]] (2021)
- [[Khan 2020 - Prediction of droughts over Pakistan using machine learnin]] (2020)
- [[Kunnath-Poovakka 2021 - Parameter uncertainty of a hydrologic model ca]] (2021)
- [[Li 2022 - Relationship between meteorological and hydrological drought]] (2022)
- [[Li 2026 - Spatiotemporal variability of drought-flood abrupt alternati]] (2026)
- [[Liu 2019 - Analysis of changes in reference evapotranspiration, pan ev]] (2019)
- [[Lu 2005 - A COMPARISON OF SIX POTENTIAL EVAPOTRANSPIRATION METHODS FOR]] (2005)
- [[Mancosu 2015 - Water scarcity and future challenges for food productio]] (2015)
- [[McKee 1993 - The relationship of drought frequency and duration to tim]] (1993)
- [[Meresa 2023 - Propagation and Characteristics of Hydrometeorological D]] (2023)
- [[Mishra 2010 - A review of drought concepts]] (2010)
- [[Mishra 2011 - Drought modeling - A review]] (2011)
- [[Mishra 2022 - Benchmark worst droughts during the summer monsoon in In]] (2022)
- [[Mukherjee 2022 - A Multivariate Flash Drought Indicator for Identifyin]] (2022)
- [[Olukayode Oladipo 1985 - A comparative performance analysis of three m]] (1985)
- [[Potop 2014 - Observed spatiotemporal characteristics of drought on var]] (2014)
- [[Ramachandran 2015 - Projected and observed aridity and climate change]] (2015)
- [[Saharwardi 2022 - Understanding spatiotemporal variability of drought]] (2022)
- [[Sall 2021 - Estimating inundation of small waterbodies with sub-pixel]] (2021)
- [[Samantaray 2025 - Assessment of nonstationary drought frequency under]] (2025)
- [[Senaut 2015 - Applied drought modeling, prediction, and mitigation]] (2015)
- [[Shah 2020 - Integrated Drought Index (IDI) for Drought Monitoring and]] (2020)
- [[Sheffield 2008 - Global Trends and Variability in Soil Moisture and Dr]] (2008)
- [[Sheffield 2012 - Little change in global drought over the past 60 year]] (2012)
- [[Shiau 2006 - Fitting drought duration and severity with two-dimensiona]] (2006)
- [[Spinoni 2018 - Will drought events become more frequent and severe in]] (2018)
- [[Stagge - Standardized precipitation-evapotranspiration index (SPEI) Se]] (null)
- [[Tallaksen 2023 - Hydrological drought processes and estimation methods]] (2023)
- [[Tiwari 2022 - Sub-Seasonal Prediction of Drought and Streamflow Anomal]] (2022)
- [[Ullah 2022 - Projected changes in increased drought risks over South A]] (2022)
- [[Urquijo 2017 - A methodology to assess drought management as applied t]] (2017)
- [[Van Lanen 2013 - Hydrological drought across the world impact of clima]] (2013)
- [[Van Loon 2015 - Hydrological drought explained]] (2015)
- [[Vicente-Serrano 2010 - A multiscalar drought index sensitive to global]] (2010)
- [[Vicente-Serrano 2012 - Performance of Drought Indices for Ecological,]] (2012)
- [[Vinke 2017 - Climatic risks and impacts in South Asia extremes of wate]] (2017)
- [[Wang 2011 - Climate change impact on meteorological, agricultural, and]] (2011)
- [[Wang 2023 - Projection of drought-flood abrupt alternation in a humid]] (2023)
- [[Wardlow 2012 - Remote sensing of drought innovative monitoring approac]] (2012)
- [[Wilhite 1985 - Understanding the drought phenomenon the role of defini]] (1985)
- [[Wilhite 2018 - Drought and water crises integrating science, managemen]] (2018)
- [[Xie 2025 - Exploring the combined effects of drought and drought-flood]] (2025)
- [[Yan 2025 - Bridging rarity of drought-flood abrupt alternation events]] (2025)
- [[Yevjevich 1967 - An objective approach to definitions and investigatio]] (1967)
- [[Yuan 2017 - Drought Assessment and Projection under Climate Change A C]] (2017)
- [[Zargar 2011 - A review of drought indices]] (2011)
- [[Zhang 2023 - Analysis of the Difference between Climate Aridity Index]] (2023)
- [[Zhang 2025 - A comprehensive review of recent progress on the drought-]] (2025)
- [[Zhao 2025 - A systematic review of methods for identifying drought-flo]] (2025)

---

## Outputs

- [[lint-2026-12-02]] — first health check: 75 of 77 papers unconnected
- [[workflow-highlight-ingest]] — how highlighting in Zotero becomes a filed note (colour contract, §4a)

## Synthesis

- [[2026-12 Phase 0 baseline]]
  The vault was established.
