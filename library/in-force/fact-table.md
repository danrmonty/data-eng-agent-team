---
id: fact-table
label: fact table
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Fact Tables (Transactional, Periodic Snapshot, Accumulating Snapshot)"
distinguishes:
  - "served-snapshot"
  - "grain"
---

# fact table

## Definition

A fact table stores measurements at a declared grain. Kimball names three kinds. A transactional fact has one row per event. A periodic snapshot has one row per entity per period. An accumulating snapshot has one row per process instance. That row updates as steps complete.

## Scope in this org

This org publishes transactional facts and periodic snapshots. Calendar numbers are periodic snapshots. Accumulating snapshots are defined and are not the default. Two grains in one fact table are a break.

## Not this term

A served snapshot is a periodic snapshot that consumers have already received and that must not move.

## Source

Kimball and Ross, The Data Warehouse Toolkit, chapter on fact table types.
