---
id: distribution-monitor
label: distribution monitor
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Freshness, volume, and distribution monitoring"
  - "Freshness Monitoring"
  - "Volume Monitoring"
  - "Volume Anomalies"
distinguishes: []
---

# distribution monitor

## Definition

A distribution monitor watches the shape of values, not only row counts and arrival time: means, quantiles, or category shares. Freshness monitoring watches lateness. Volume monitoring watches counts. A volume anomaly is a count that moved beyond a band.

## Scope in this org

The Reliability Engineer runs all three. A volume anomaly can quarantine or page. It does not by itself rewrite a served snapshot. A support ticket about freshness or volume does not run this monitor and does not rewrite the snapshot. The handoff class is freshness or data defect.

## Not this term

An SLO is the target. The monitor is the detector. A freshness stamp is what consumers see.

## Source

Data observability practice: freshness, volume, and distribution as the three standard monitor types.
