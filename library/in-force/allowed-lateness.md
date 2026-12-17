---
id: allowed-lateness
label: allowed lateness
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Allowed Lateness"
  - "Late-arriving Data"
  - "Late Data Handling"
distinguishes: []
---

# allowed lateness

## Definition

Allowed lateness is how long after a watermark an event can still change a result. Late-arriving data is an event that shows up after the period it belongs to. Handling it is a product rule: drop it, put it in a later period, or restate the old period.

## Scope in this org

The question set states what late data can change. The accepted rule here is that late facts land in a later snapshot and do not upsert a served snapshot. The ingestion worker implements the accepted lateness. It does not widen lateness to clear a lag. The Analytics Engineer and transform workers do not change it to make a build succeed.

## Not this term

A watermark estimates completeness. Allowed lateness is the grace beyond it. A served snapshot is the period that no longer accepts restatement.

## Source

Akidau et al., the dataflow model: allowed lateness and late data.
