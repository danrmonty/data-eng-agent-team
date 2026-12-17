---
id: conceptual-model
label: conceptual model
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Conceptual Models"
distinguishes: []
---

# conceptual model

## Definition

A conceptual model names the business concepts and the rules that relate them, before keys, tables, or storage. It is the top of the conceptual / logical / physical stack.

## Scope in this org

The Architect owns the conceptual model along with the logical model and the physical layout. The debate opens on the grain and the logical model. The conceptual model is the business language those two must not contradict.

## Not this term

A logical model adds keys and relationships. A physical layout adds an ordinary partition column and files. The cliff list in `logical-model.md` is a logical-model change.

## Source

Standard data-modeling stack, following the three-schema idea (ANSI/SPARC) as taught in enterprise modeling.
