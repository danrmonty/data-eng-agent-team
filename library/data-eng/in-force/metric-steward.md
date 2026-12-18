---
id: metric-steward
label: Metric Steward
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Data Stewardship"
  - "Metric Governance"
distinguishes: []
---

# Metric Steward

## Definition

A data steward is accountable for the meaning and quality rules of data, under an owner who remains accountable for the product. Metric governance is that stewardship applied to measures: one definition, a named owner, and a ban on unpublished variants.

## Scope in this org

The Metric Steward services the semantic layer, the metric store, the glossary, the metric ontology, and headless BI. The metric store is the metric source of truth. The Steward spawns query-plane workers and the serving worker. A changed KPI waits on a human gate. After the Release worker executes a gold promotion, the Steward sends the version announcement. Lookup of that announcement opens `library/data-eng/in-force/gold-promotion.md`. Consumer notification and a status page are not this act. A registry apply while a halt is in force is not that execution. The Steward does not announce it. The file is `library/data-eng/in-force/schema-evolution.md`. The Steward does not apply the schema registry, does not hold the promotion tool, and does not halt gold promotion.

## Not this term

The data product owner holds the human gate. The Analytics Engineer implements a metric and does not redefine it. Halting gold promotion is not this seat’s act. The support knowledge base does not replace the glossary or the metric store. Lookup opens `library/support/in-force/support-tier.md`. A support reply cites those records. It does not publish a second definition.

## Source

DAMA stewardship, and metric governance as practiced in semantic-layer products.
