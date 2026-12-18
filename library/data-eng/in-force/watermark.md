---
id: watermark
label: watermark
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Watermarks"
distinguishes: []
---

# watermark

## Definition

A watermark is a monotonic estimate of event-time progress. The system believes every event with an earlier event time is already in, within a bound. Downstream results can close windows when the watermark passes them.

## Scope in this org

Near-real-time surfaces publish under a watermark. The freshness stamp includes that watermark. Platform checks the watermark when a near-real-time SLO burns.

## Not this term

Processing time is the other clock. A freshness stamp is the metadata that exposes the watermark to consumers.

## Source

Akidau et al., the dataflow model: watermarks.
