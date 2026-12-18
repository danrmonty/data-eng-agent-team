---
id: overwrite-by-partition
label: overwrite-by-partition
status: in-force
aliases: []
retired_aliases:
  - overwrite when the served snapshot must not move
source_terms:
  - Overwrite-by-partition semantics
distinguishes:
  - served-snapshot
  - unit-of-work
  - immutable-partition
---

# Overwrite-by-partition

## Definition

Overwrite-by-partition replaces an entire partition as one atomic write. Rows inside the partition are not updated in place. Re-running the task for that partition yields the same partition contents. This is the write mode functional data engineering pairs with immutable partitions.

## Scope in this org

Overwrite-by-partition is allowed on a partition that is not a served snapshot. It keeps a served snapshot safe from a row update. It is forbidden on a served snapshot. Late facts land in a later snapshot. They do not upsert a month or a day that a consumer already received.

The phrase “overwrite when the served snapshot must not move” is retired. The served snapshot does not move, and therefore it is not the partition you overwrite.

## Not this term

- A served snapshot is the published calendar partition that stays fixed.
- A unit of work is the whole table assigned to one worker.
- An upsert into a served period is the failure this term exists to prevent.

## Source

Functional data engineering (Beauchemin): partition overwrite rather than in-place mutation. The ban on overwriting a served snapshot is the local time policy.
