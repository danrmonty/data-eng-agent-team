---
id: star-schema
label: star schema
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Star Schema"
distinguishes: []
---

# star schema

## Definition

A star schema places a fact table at the center and denormalized dimension tables around it. It is the Kimball presentation model for query and for BI tools.

## Scope in this org

The gold layer is published as a star schema and aggregates. A snowflake schema, which normalizes the dimensions, is recognized and is not the default here.

## Not this term

Grain is what one fact row means. The star is the shape around that grain.

## Source

Kimball and Ross, The Data Warehouse Toolkit.
