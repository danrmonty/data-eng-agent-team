---
id: blackboard
label: blackboard
status: in-force
aliases: []
retired_aliases:
  - single source of truth
source_terms:
  - "Shared blackboard / shared memory"
  - "Shared team memory"
distinguishes:
  - "blackboard-record"
  - "metric-store"
---

# blackboard

## Definition

A blackboard is a shared working memory that several specialists read and update, rather than a private chat between two of them. The classical form is the Hayes-Roth blackboard architecture.

## Scope in this org

The blackboard is the team's long-term memory and the source of truth for agents. It is not the metric source of truth. Writes to it are blackboard records. The glossary and the governed metric definitions live in the metric store. The KPI hierarchy is the tree of those metric ids, and the Metric Steward serves that tree through the semantic layer. The blackboard keeps the decision record for a metric change and the metric id. It does not keep a second copy of the glossary text or the tree. The natural-language agent sees only the released slice named in its scope.

## Not this term

The metric store is the source of truth for a governed number. A warehouse write changes tables.

## Source

Hayes-Roth blackboard systems. Shared team memory in multi-agent designs.
