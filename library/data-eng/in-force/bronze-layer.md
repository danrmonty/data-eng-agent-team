---
id: bronze-layer
label: bronze layer
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes: []
---

# bronze layer

## Definition

Bronze is the raw landing layer in a medallion layout. It keeps source data as landed, append-only or otherwise immutable, so a later layer can be rebuilt.

## Scope in this org

Service-unique raw data lands in an immutable bronze layer. A bronze rebuild from immutable source data is allowed and then recorded. Bronze is not published to executives.

## Not this term

Silver is the contracted, integrated layer. A warehouse write to gold is not a bronze rebuild.

## Source

Databricks medallion: bronze as the raw layer.
