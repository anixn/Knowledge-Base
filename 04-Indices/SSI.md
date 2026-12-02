---
type: index
family: standardized
input: ["soil moisture"]
timescales: ["1", "3", "6", "12"]
phase: 0
status: active
created: 2026-12-02
---

## Definition

The Standardized Soil Moisture Index (Hao & AghaKouchak, 2013): standardisation applied
to soil moisture, typically from a land-surface model or satellite product rather than
observation.

## Construction

Accumulated or level soil moisture → fitted distribution (empirical, beta, or normal) →
normal score. Because soil moisture is bounded and often skewed, the empirical CDF is
usually preferred over a parametric fit.

## What it can and cannot represent

**Can:** the agricultural-drought stage of the cascade — the link between rainfall deficit
and the point where vegetation stress begins. This is the stage where [[Soil moisture storage capacity]]
determines the lag.

**Cannot:** groundwater or streamflow. Nor can it escape the model that produced the
moisture: SSI computed on [[VIC]] or GLDAS inherits that model's bias, and the index
hides it by standardising it away. A standardised index always looks well-behaved.

## Methodological caution

Standardisation removes the mean and scale, which is what makes indices comparable —
and also what makes bias invisible. Two models with different absolute soil moisture can
produce nearly identical SSI. Never use SSI to compare *water amounts* across products;
only anomalies.

## Links

- [[Soil moisture storage capacity]] · [[VIC]] · [[SRI]] · [[SPI]]
