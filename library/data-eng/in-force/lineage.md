---
id: lineage
label: lineage
status: in-force
aliases:
  - Downstream impact / lineage
retired_aliases: []
source_terms:
  - "Lineage Tracking (Column-level, Table-level)"
  - "Impact Analysis"
  - "Lineage-aware impact analysis when quality fails"
  - "Lineage as Graph"
  - "Impact Analysis Graph"
  - "Documentation and lineage as code"
distinguishes: []
---

# lineage

## Definition

Lineage records how a column or table was derived from upstream datasets and jobs. Impact analysis walks that graph to see what a break or a change will hit. Column-level lineage is finer than table-level. OpenLineage is the common event model.

## Scope in this org

The support term list names Downstream impact / lineage. That bullet is recorded in `library/support/recognized/tickets.md`. It does not define a second graph. Lookup opens this file. Support T2 may cite the record, and the last failure time of the task that record names. T2 does not write the record and does not retry the task.

Lineage and the impact graph sit on the blackboard. The transform worker writes the lineage record when its table lands. That record is not a warehouse write. A missing record is a unit that does not match the decision record. The Reliability Engineer reads the graph when quality fails and does not write it. The natural-language agent reads the pointer and does not invent one. The pointer goes to the question asker with the number. It shows how that number was derived, so the full response can be triaged later. The owner does not approve the pointer.

## Not this term

A data catalog lists assets. Lineage is the derivation graph, which a catalog can display. The Release worker’s catalog entry is not this record. The Platform Engineer does not write it.

## Source

OpenLineage and warehouse lineage features. Impact analysis is the walk of that graph.
