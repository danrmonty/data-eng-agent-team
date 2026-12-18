---
id: logical-model
label: logical model
status: in-force
aliases: []
retired_aliases:
  - the model
source_terms:
  - Logical Models
distinguishes:
  - conceptual-model
  - physical-layout
  - grain
---

# Logical model

## Definition

A logical model names entities, attributes, keys, and relationships. It does not commit to a storage engine, a partition scheme, or a file layout. It sits under a conceptual model and above a physical model. ANSI/SPARC and later data-modeling practice use this three-layer split.

## Scope in this org

The Architect posts the assumption ledger, the grain, and the logical model at the opening. The logical model answers the question set. It can name silver and gold surfaces, keys, and which conformed dimension is joined. It does not name an ordinary partition column or a clustering choice.

These are logical-model changes when a cliff forces them:

- partition count
- small files
- shuffle-key cardinality
- streaming state
- a backfill longer than the freshness SLO
- a high-cardinality partition the grain needs to stay correct
- cost past the FinOps quota
- a schema the natural-language agent can no longer link

They are not physical layout. Clustering does not reclassify them. Accepting that cliff comes to the owner as one packet.

The model critic receives the question set, the ledger, the source list, and the shared conformed dimensions. The critic returns one logical model that differs in grain, time handling, integration structure, or consumption surface. A rename, or a new partition column with the same answers, is not a structural alternative.

“The model,” with no qualifier, is retired in debate records. Write grain, logical model, or physical layout.

## Not this term

- Conceptual model is the business concepts and rules, before keys and tables.
- Physical layout is an ordinary partition column, clustering, or file arrangement. The cliff list in this scope is not physical layout.
- Table layout, as used in the prior org doc, means physical layout.

## Source

The conceptual / logical / physical stack is standard data-modeling practice (ANSI/SPARC three-schema thinking, as taught in enterprise data-modeling texts).
