---
id: metric-store
label: metric store
status: in-force
aliases: []
retired_aliases:
  - single source of truth
source_terms:
  - "Metric Store"
  - "Single Source of Truth for Metrics"
distinguishes:
  - "semantic-layer"
  - "blackboard"
---

# metric store

## Definition

A metric store serves governed metric definitions for many consumers. “Single source of truth” here means one definition per metric id, not one copy of every table.

## Scope in this org

The metric store is the metric source of truth. Reports, serving surfaces, and natural-language answers read it. The glossary text and the governed definitions live here. The support knowledge base is not this store. Lookup of Knowledge base opens `library/support/in-force/support-tier.md`. The KPI hierarchy is the tree of metric ids. The Metric Steward serves that tree through the semantic layer. The blackboard keeps the decision record and the metric id. It does not keep a second copy of the glossary or the tree. Unqualified “single source of truth” is retired.

## Not this term

A KPI hierarchy organizes metric ids. It is not the store.

## Source

Metric stores as implemented by semantic-layer products (MetricFlow and peers).
