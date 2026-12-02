# INDEX — Hydrology Knowledge Base

Map of content. Start here, go down the cascade.

Schema: [[AGENTS]] · Lint: [[LINT]] · History: [[LOG]]

---

## The spine: the propagation cascade

Every note in this vault sits somewhere on this chain. If a note doesn't fit
anywhere, that is a signal — either the note is not yet knowledge, or the spine
needs a branch.

```
  PRECIPITATION DEFICIT            meteorological drought          → [[SPI]] · [[SPEI]]
            │
            ▼  weeks
  SOIL-MOISTURE DEFICIT            agricultural drought           → [[SSI]] · [[Soil moisture storage capacity]]
            │
            ▼  months — storage drains
  STREAMFLOW DEFICIT               hydrological drought           → [[SRI]] · [[7Q10]] · [[Flow duration curve percentiles]]
            │                                                     → [[Recession constant]] · [[Baseflow index]]
            ▼  years
  GROUNDWATER DEFICIT              long-memory drought            → (no note yet — gap)
```

At **every** arrow, human decisions intervene: abstraction, reservoir storage,
diversion, irrigation. That is why [[Gap - Anthropogenic signal is unseparated from climate signal]]
exists — the cascade as drawn is the natural-system version, and Indian rivers
are mostly not that.

**Mechanism at the dry end:** recession is the physical process that converts
storage into low flow. If you understand [[Recession constant]] and
[[Baseflow index]], you understand why streamflow drought lags rainfall drought.
Everything else at the dry end is bookkeeping around those two.

---

## Branch 1 — Low flow and the dry end of the regime

| Node | What it gives you |
|---|---|
| [[Flow duration curve percentiles]] | The static picture of how often a flow is exceeded |
| [[Q95]] | The standard low-flow statistic; the number most regulations use |
| [[7Q10]] | The frequency-based design statistic |
| [[Baseflow index]] | How much of the dry-season flow is stored water |
| [[Recession constant]] | How fast that stored water drains |
| [[Baseflow filter parameter]] | The knob that decides your BFI, and therefore your conclusions |
| [[Master recession curve]] | (stub needed) the catchment's characteristic drainage signature |

Models that represent this explicitly: [[HBV]] · [[GR4J]] · [[mHM]]
Models that mostly do not: [[LSTM rainfall-runoff]] (learns it implicitly, cannot show it to you)

## Branch 2 — Drought indices and monitoring

[[SPI]] → [[SPEI]] → [[SRI]] → [[SSI]]

The chain is a progression of *what you standardise*: rain, rain minus demand,
runoff, soil moisture. Each step buys realism and costs data. [[SPI]] is the
cheapest and the most abused: it is a meteorological index that is routinely
used to make hydrological claims. See
[[Claim - Precipitation-only indices cannot represent streamflow drought]].

## Branch 3 — Models

| Model | Class | Why it is here |
|---|---|---|
| [[HBV]] | conceptual, lumped | Transparent storage; the teaching model |
| [[GR4J]] | conceptual, lumped | 4 parameters; the benchmark for parsimony |
| [[VIC]] | land surface, gridded | National-scale water balance and soil-moisture states |
| [[mHM]] | distributed, multi-scale | Regionalised parameters; drought-projection heritage |
| [[SWAT+]] | semi-distributed, process | Sediment/nutrient coupling; over-specified for low flow |
| [[LSTM rainfall-runoff]] | machine learning | The current large-sample benchmark |

The question that matters for this programme is not "which model is best" but
"which model gets the **recession** right". None of them were calibrated for it.

## Branch 4 — Open questions and gaps

[[Gap - No Indian streamflow-drought climatology]]
[[Gap - Anthropogenic signal is unseparated from climate signal]]
[[Gap - Drought termination is understudied]]
[[Question - Does recession behaviour reveal abstraction]]

## Branch 5 — What I currently believe

[[Claim - Recession constant varies between events]]
[[Claim - Precipitation-only indices cannot represent streamflow drought]]
[[Claim - LSTM beats calibrated conceptual models in ungauged basins]]

---

## Live dashboards

Requires the **Dataview** community plugin. Without it these render as code blocks;
`lint.py` gives the same information from the terminal.

### Reading queue (highest priority first)

```dataview
TABLE year, venue, read, priority, phase
FROM "01-Sources"
WHERE status = "active"
SORT priority ASC, year DESC
```

### Sources not yet read to pass 2

```dataview
TABLE read, provenance, verified
FROM "01-Sources"
WHERE read != "pass2" AND read != "pass3"
SORT priority ASC
```

### Claims by confidence, with evidence counts

```dataview
TABLE confidence, n_support, n_contra, last_reviewed
FROM "05-Claims"
WHERE status != "superseded"
SORT confidence ASC, n_support DESC
```

### Contested claims

```dataview
TABLE statement, n_support, n_contra
FROM "05-Claims"
WHERE status = "contested" OR (n_support > 0 AND n_contra > 0)
```

### Questions ranked by score

```dataview
TABLE novelty, feasibility, fit, (novelty * feasibility * fit) AS score
FROM "06-Gaps"
WHERE type = "question" AND status = "open"
SORT score DESC
```

### Everything by roadmap phase

```dataview
TABLE type, status
FROM ""
WHERE phase != null
SORT phase ASC, type ASC
```

---

## How to read this vault

- A **source** note is evidence. It is only as good as its `read:` level.
- A **claim** note is a judgment. Its confidence is only as good as its evidence list.
- A **parameter** or **index** note is a tool description. It should never contain
  an argument; arguments belong in claims.
- A **gap** is a research opportunity with evidence of absence attached.
- A **question** is a gap turned into something answerable.

If you find yourself writing an argument inside a parameter note, stop: that is a
claim looking for a home.
