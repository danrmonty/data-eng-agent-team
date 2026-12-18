---
id: metric
label: metric
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Metric Definitions (Measures, Dimensions, Filters)"
distinguishes: []
---

# metric

## Definition

A metric definition binds a measure, the dimensions it can be cut by, and the filters that decide which rows count. Changing any of the three changes the number.

## Scope in this org

The Steward holds the definition. The metric-binding worker fails if the SQL works only when that definition changes. Which event types a named metric counts is a human gate.

## Not this term

A KPI hierarchy is a tree of metrics. An insight block is commentary beside the number.

## Source

Semantic-layer practice: a metric as measure, dimensions, and filters.
