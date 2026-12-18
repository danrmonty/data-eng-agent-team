---
id: conformed-dimension
label: conformed dimension
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Conformed Dimensions"
distinguishes: []
---

# conformed dimension

## Definition

A conformed dimension is a dimension shared across fact tables with the same meaning and the same keys, so that separate facts can be compared. Kimball’s bus matrix is the planning tool. A local copy that drifts is not conformed.

## Scope in this org

This domain consumes shared conformed dimensions and does not remodel them. Service-only attributes sit beside the shared key. A local SCD2 copy of a conformed customer is a playback defect when other departments already rely on the shared dimension.

## Not this term

A star schema is the fact-plus-dimension shape. A dimension snapshot is an alternative to a Type-2 copy.

## Source

Kimball and Ross, The Data Warehouse Toolkit: conformed dimensions.
