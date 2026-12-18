---
id: unit-of-work
label: unit of work
status: in-force
aliases: []
retired_aliases:
  - partition group
source_terms:
  - Unit of work (one task → one table or one partition)
distinguishes:
  - overwrite-by-partition
  - immutable-partition
  - grain
---

# Unit of work

## Definition

In functional data engineering, a unit of work is one task that writes one table or one partition, with no side effects outside that write. Maxime Beauchemin’s statement of the idea is that a partition is the atomic, immutable result of a pure task.

## Scope in this org

This org narrows the industry sentence. A unit of work is one table, including every partition of that table, assigned to one transform worker. A second worker does not receive the same table. Partition-level parallelism across workers is not a unit of work here.

The narrower rule is the one the org’s fixture already enforces. Overwrite-by-partition remains the write mode inside the table. It is not a license to split the table across workers.

Shared conformed dimensions are inputs. They are not a unit of work and they are not rebuilt.

A unit that does not match the decision record, and can be repaired without a promise change, is one unit repair. The next mismatch of that kind is a unit hold. The files are `library/data-eng/in-force/unit-repair.md` and `library/data-eng/in-force/unit-hold.md`. A mismatch that needs a promise change comes to the owner as one packet. A quiet SQL edit does not change a promise.

## Not this term

- Overwrite-by-partition replaces one unserved partition inside the owned table.
- Grain is what the row means, not who is assigned to write the table.
- A pipeline DAG is the graph of tasks. The unit is one node’s write.
- The Data Vault glossary does not use this term. That file is `library/data-eng/recognized/data-vault.md`.

## Source

Maxime Beauchemin, “Functional Data Engineering — a modern paradigm for batch data processing” (the pure task, immutable partition, one task to one table or partition). The one-table-per-worker narrowing is local.
