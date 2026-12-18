---
id: insight-worker
label: insight worker
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - insight-block
  - natural-language-data-agent
  - query-plane
  - answer-shape
---

# Insight worker

## Definition

An insight worker explains a governed number. It does not publish a second number. Commentary, anomaly explanation, and what-if stay outside the governed figure.

## Scope in this org

The Metric Steward spawns the insight worker on the query plane. The worker writes an insight block. The block never replaces the governed number and never changes the metric. The worker uses read-only database tools. It does not stamp freshness and it does not warehouse-write.

## Not this term

- The natural-language data agent returns the answer shape for one metric.
- The insight block is the commentary record. The insight worker is the spawned worker that writes it.
- A report worker emits a parameterized calendar report from a served snapshot.

## Source

Local role. It follows BI practice that keeps narrative beside a governed metric, not inside it.
