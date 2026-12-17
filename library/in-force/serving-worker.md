---
id: serving-worker
label: serving worker
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - "serving-refresh"
  - "freshness-stamp"
  - "query-plane"
---

# serving worker

## Definition

A serving job maintains a published surface as new data arrives. In this org that job is an agent with a narrow write.

## Scope in this org

The serving worker’s only production writes are the serving refresh of one already promoted near-real-time surface, and the freshness stamp. The refresh changes bytes on that near-real-time surface. The stamp is metadata. It is not on the query plane. During an incident, the Reliability Engineer orders the halt, the Release worker stops gold promotion, and this worker stamps the affected surface stale or halted. This worker does not halt gold promotion. The worker does not rewrite a served snapshot. The worker does not stamp a healthy calendar grain because the near-real-time surface is late.

## Not this term

A report worker reads. Gold promotion decides whether a new version can be seen. Halting gold promotion is the Release worker’s act on the Reliability Engineer’s order.

## Source

Local role. Serving is the stream-processing sense of a continuously updated view.
