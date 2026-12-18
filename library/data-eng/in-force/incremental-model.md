---
id: incremental-model
label: incremental model
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Incremental Models"
distinguishes: []
---

# incremental model

## Definition

An incremental model processes new or changed input and writes only the affected output. It does not rebuild the whole table on every run. Tools such as dbt use the term for that build strategy.

## Scope in this org

Incremental strategy is a choice a non-prod authorization can settle when no promise changes. The time policy still holds: an incremental run must not restate a served snapshot.

## Not this term

A full refresh is the opposite strategy. Overwrite-by-partition is the write mode inside the incremental run.

## Source

dbt incremental models, and the general incremental-maintenance idea in databases.
