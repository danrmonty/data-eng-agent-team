---
id: immutable-partition
label: immutable partition
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Immutable partitions"
  - "Write-once, read-many immutable patterns at the partition level"
distinguishes: []
---

# immutable partition

## Definition

An immutable partition is not edited in place. A correction writes a new partition or replaces the partition as a whole. Readers can keep an old version. Write-once, read-many is the storage form of that rule.

## Scope in this org

Partitions that have become served snapshots are immutable. Overwrite-by-partition is allowed only on a partition that is not a served snapshot. Bronze landing data stays immutable so it can be rebuilt.

## Not this term

A unit of work owns every partition of one table. Immutability does not split that table across workers.

## Source

Beauchemin’s functional data engineering, and WORM storage practice.
