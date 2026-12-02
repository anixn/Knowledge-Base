---
type: source
kind: software
title: "anixn/drought-intelligence-explorer: Drought Intelligence Explorer v1.0.0 — Initial Public Release"
authors:
  - "Ankit Deshmukh"
year: 2026
venue: ""
doi: "10.5281/ZENODO.24113364"
zotero: "zotero://select/items/XRJ4KT5L"
theme: [drought-processes]
phase: 0
read: none
provenance: none
verified: false
priority: P2
rating: 0
status: active
created: 2026-12-02
---

## What it is

Drought Intelligence Explorer — India

v1.0.0 — Initial Public Release

We are pleased to announce the first official release of the Drought Intelligence Explorer, a fully static, client-side research application for historical drought analysis across Indian districts.

This release provides a complete, browser-based environment to explore 10 drought indicators (SPI, SPEI, Soil-Moisture Anomaly, VCI) at monthly resolution from 1981–2025, derived from a Google Earth Engine pipeline (CHIRPS, ERA5-Land, MODIS). The platform is designed for historical analysis and research communication, not operational monitoring.

Key Features in v1.0.0



Four Analytical Workspaces:


Overview: Snapshot KPIs, interactive district maps, animated drought evolution, and severity ranking.

Historical Analysis: Frequency, duration, severity, non-parametric trends (Mann-Kendall, Sen's slope), and empirical recurrence analysis.

Drought Events: Catalogue of drought episodes from runs analysis, including onset, termination, intensity, and recovery.

Propagation & Relationships: Lagged cross-correlation, correlation heatmaps, and district-wise propagation patterns between indicators.



Scientific Rigor: Built-in uncertainty reporting, data validation, and reproducibility metadata in every CSV export.

Framework-Free Architecture: Built with vanilla JavaScript (ES6+), Leaflet, and Plotly — no backend, database, or API keys required. The app runs entirely in the browser.

Complete Documentation: Integrated "Documentation & Resources" centre covering methodology, data sources, validation, limitations, and a downloadable user guide.


Data & Provenance

The bundled dataset is a historical research extract processed by the reference GEE pipeline (research-gee-1.0.2). Indicator values are model- and observation-based estimates, not official drought declarations. The data layer is a documented, swappable contract; new extracts can be integrated without code changes.

Getting Started



Live Application: https://drought.ankitdeshmukh.com/

User Guide: docs/user-guide.md

Run Locally: Clone the repository and serve index.html with any static file server. No build step is required.


Citation

If you use this software in your research, please cite:



Deshmukh, A. (2026). Drought Intelligence Explorer: An Interactive Geospatial Platform for Drought Monitoring and Analysis in India [computer software]. https://drought.ankitdeshmukh.com/


Full Changelog: v1.0.0

## Question it answers

_Not yet read._

## Data and study area

## Method

## Leads (unverified)

## Why it matters to me

## Links
