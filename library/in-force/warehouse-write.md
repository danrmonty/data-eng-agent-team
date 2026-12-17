---
id: warehouse-write
label: warehouse write
status: in-force
aliases: []
retired_aliases:
  - write
source_terms: []
distinguishes:
  - blackboard-record
  - freshness-stamp
  - gold-promotion
---

# Warehouse write

## Definition

A write that changes bytes in bronze, silver, gold, or another analytical table: an insert, overwrite, merge, or delete. It is not a chat message, a decision record, or a freshness stamp.

## Scope in this org

The Supervisor does not warehouse-write. The model critic has no write tools. Query-plane workers do not warehouse-write. Transform, test, and metric-binding workers write non-prod artifacts only. Rewrites of silver, rewrites of gold history, and replays into a published surface wait on a human gate. Bronze rebuild from immutable source data is allowed and then recorded.

The serving refresh is a warehouse write. The serving worker uses it on one already promoted near-real-time surface. That refresh does not wait on a new human gate, and it does not rewrite a served snapshot. A freshness stamp is not a warehouse write. A blackboard record is not a warehouse write. A lineage record is a blackboard record. Gold promotion is a release tool, not a general warehouse write.

## Not this term

- Blackboard record updates the shared agent memory.
- Freshness stamp updates surface metadata.
- Non-prod artifacts are warehouse writes confined to non-prod.

## Source

Ordinary warehouse DML. The permission split is local.
