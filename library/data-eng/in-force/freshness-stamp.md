---
id: freshness-stamp
label: freshness stamp
status: in-force
aliases:
  - stale stamp
retired_aliases: []
source_terms: []
distinguishes:
  - query-plane
  - serving-refresh
  - warehouse-write
---

# Freshness stamp

## Definition

Metadata on a served surface that states its watermark, grain, and freshness. Consumers and agents read the stamp before they treat a number as current. A missing or stale stamp means the number is not to be used as fresh.

## Scope in this org

The stamp records watermark, grain, and freshness for one surface. Writing a stamp is a metadata write, not a rewrite of facts. The serving worker’s only production writes are the serving refresh of one already promoted near-real-time surface, and the freshness stamp. The refresh changes bytes on that near-real-time surface. The stamp is metadata. Query-plane workers (report, natural-language, insight) are read-only and cannot stamp.

During an incident, the Reliability Engineer orders the halt. The Release worker stops gold promotion. The serving worker stamps the affected surface stale or halted. The Metric Steward does not halt gold promotion. A healthy calendar grain is not stamped stale to match a lagging near-real-time surface. A number that moves while the stamp still says fresh is a playback break.

## Not this term

- A warehouse write changes table bytes.
- Gold promotion changes which version consumers can see.
- Query-plane reads do not include this write.

## Source

Freshness and watermark metadata as used in data SLOs and in stream processing. The tool split is local, so “read-only” and “stamp” are not the same permission.
