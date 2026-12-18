---
id: physical-layout
label: physical layout
status: in-force
aliases:
  - table layout
retired_aliases: []
source_terms:
  - Physical Models
distinguishes:
  - logical-model
  - grain
  - unit-of-work
---

# Physical layout

## Definition

A physical model specifies how a logical model is stored: partition columns, clustering, file size, sort order, and indexes. It is legitimate only after the logical model is stable. Changing it must not change what a row means.

## Scope in this org

Physical layout waits until each question-set item has two answers. The model critic does not see the proposed physical layout and has no write tools. Clustering, an ordinary partition choice, and incremental strategy are choices a non-prod authorization can settle. This is true when no promise changes and none of the logical-model cliff list is forced.

A dissent that is only physical layout does not page the data product owner. These items are not this term:

- partition count
- small files
- shuffle-key cardinality
- streaming state
- a backfill longer than the freshness SLO
- a high-cardinality partition the grain needs to stay correct
- cost past the FinOps quota
- a schema the natural-language agent can no longer link

Those are logical-model changes. If the grain is wrong without a partition column, that column is not only physical. The grain is then the decision.

## Not this term

- Grain is what one row means.
- Logical model is entities, keys, and relationships.
- Unit of work assigns one table to one worker. It is not a partition scheme.

## Source

Physical data modeling is the layer under the logical model. Partitioning and clustering are physical techniques. See those recognized entries for engine mechanics.
