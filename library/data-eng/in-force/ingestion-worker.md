---
id: ingestion-worker
label: ingestion worker
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Streaming Ingestion"
  - "Batch Ingestion"
distinguishes: []
---

# ingestion worker

## Definition

Streaming ingestion lands events continuously. Batch ingestion lands files or extracts on a schedule. The choice follows the source, not a preference for one engine.

## Scope in this org

The ingestion worker uses batch for slow sources and CDC or streaming where velocity requires it. Writes are idempotent. It can dead-letter and quarantine. It implements the accepted event time, watermark, allowed lateness, and stream checkpoint. It does not widen allowed lateness to clear a lag, and it does not run a second full copy of a transform.

## Not this term

CDC is a recognized capture technique the worker can use. The worker is not itself a source database.

## Source

Standard ingestion split: batch versus streaming.
