---
id: idempotency
label: idempotency
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Idempotency"
  - "Idempotent pipelines"
  - "Idempotent tasks"
distinguishes: []
---

# idempotency

## Definition

An operation is idempotent when doing it twice has the same effect as doing it once. For a pipeline, a retry or a replay must not double-count. Exactly-once delivery is a different claim. Idempotent sinks are how most stacks achieve an effectively-once result under at-least-once transport.

## Scope in this org

Ingestion writes are idempotent. A fixture replays one partition of a table owned by one worker and requires the same result. This org requires idempotency. It does not require a vendor’s exactly-once label.

## Not this term

At-least-once and exactly-once are recognized delivery claims. Deduplication is one way to make a write idempotent.

## Source

Distributed systems: idempotence (Helland and others on exactly-once being “effectively once” via idempotent processing).
