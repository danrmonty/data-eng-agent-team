---
id: medallion-architecture
label: medallion architecture
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Medallion Architecture (Bronze/Silver/Gold)"
distinguishes:
  - "bronze-layer"
  - "silver-layer"
  - "gold-layer"
  - "one-silver"
---

# medallion architecture

## Definition

A medallion architecture stores data in successive layers, conventionally bronze (raw), silver (cleaned and conformed), and gold (business-shaped tables). Databricks popularized the names. The layers are a layout, not a promotion process.

## Scope in this org

This domain uses one bronze landing area, one silver, and a gold layer with more than one serving. Gold layer, gold promotion, and serving refresh stay separate words.

## Not this term

One silver is the rule that the silver integration is not duplicated. Lambda and Kappa are other architectures.

## Source

Databricks medallion architecture.
