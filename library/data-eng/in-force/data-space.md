---
id: data-space
label: data space
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - schema-evolution
  - schema-registry
  - finops
---

# data space

## Definition

A data space is an empty catalog or schema namespace. It has a name, an owning domain, and a quota reference. It has no tables, no data contract, and no catalog entry for a data product.

## Scope in this org

Creating a data space is not schema evolution. The ticket worker creates one empty data space only under a fulfillment that names the data-space runbook, and only inside a quota the Platform Engineer already enforces. The worker does not apply the schema registry and does not register a catalog entry.

A table, a contract, or a schema a consumer will see stays schema evolution or gold promotion. The files are `library/data-eng/in-force/schema-evolution.md` and `library/data-eng/in-force/gold-promotion.md`. The data-product standing seats do not create the data space.

A space that would pass the recorded quota is not created. A quota raise is FinOps. If the owner set that quota as a promise, the raise is a promise change. The file is `library/data-eng/in-force/finops.md`. Do not open a data space to hide a cliff.

## Not this term

Schema evolution changes a schema consumers can see. A schema registry apply is that change. A quota is a FinOps ceiling, not a namespace.

## Source

Platform namespace practice: an empty schema or catalog is a container. Schema-registry compatibility practice is the change to objects inside a container, and it is a different act.
