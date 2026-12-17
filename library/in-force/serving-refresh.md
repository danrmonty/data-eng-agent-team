---
id: serving-refresh
label: serving refresh
status: in-force
aliases: []
retired_aliases:
  - gold
source_terms: []
distinguishes:
  - gold-promotion
  - gold-layer
  - freshness-stamp
  - served-snapshot
---

# Serving refresh

## Definition

An update to an already published serving surface as new data arrives, under that surface’s freshness objective. In stream processing this is a continuous or micro-batch result, not a new product version.

## Scope in this org

Near-real-time gold is a continuous or micro-batch surface with event-time watermarks. Its updates are serving refreshes. They carry a freshness stamp. Calendar numbers do not read this surface. A serving refresh does not rewrite a served snapshot.

The serving worker’s only production writes are the serving refresh of one already promoted near-real-time surface, and the freshness stamp. The refresh changes bytes on that near-real-time surface. The stamp is metadata. That stamp is not a query-plane action and not a gold promotion. During an incident, the serving worker stamps the affected surface stale or halted. That stamp is not a halt of gold promotion.

## Not this term

- Gold promotion publishes a new version a consumer is allowed to see.
- A served snapshot is a calendar extract that stays fixed.
- A warehouse write that changes silver or gold history is remediation and waits on a human gate.

## Source

Stream serving and micro-batch refresh (Akidau et al., the dataflow model: continuous results under a watermark). The separation from promotion is local.
