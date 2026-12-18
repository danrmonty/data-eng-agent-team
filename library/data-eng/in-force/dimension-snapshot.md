---
id: dimension-snapshot
label: dimension snapshot
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Dimension snapshots (as alternative to classic Type-2 SCDs)"
distinguishes: []
---

# dimension snapshot

## Definition

A dimension snapshot stores a full copy of a dimension as of a period, instead of a Type-2 row per change with effective dates. Beauchemin and others recommend it when Type-2 history becomes a high-cardinality explosion.

## Scope in this org

Playback can prefer a dimension snapshot, or the shared conformed dimension, over a local SCD Type 2 copy. SCD types remain the recognized vocabulary for slowly changing attributes.

## Not this term

A served snapshot is a fact extract that must not move. A dimension snapshot is a technique for dimension history.

## Source

Functional data engineering’s critique of classic Type-2 SCD storage.
