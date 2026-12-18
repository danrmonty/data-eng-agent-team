---
id: grain
label: grain
status: in-force
aliases:
  - grain of the fact
retired_aliases: []
source_terms: []
distinguishes:
  - physical-layout
  - logical-model
  - quality-dimensions
---

# Grain

## Definition

The grain of a fact table is the business event or state that one row represents. Kimball’s rule is to declare the grain in one sentence. Declare it before you choose dimensions or facts. A second grain in the same table is a modeling error, not a convenience.

## Scope in this org

The Architect states the grain in the ledger. The team keeps one grain per published metric. Two grains averaged into one table are a playback break. Changing the grain is a human gate. A transform worker, an ingestion worker, and the Analytics Engineer do not change grain to make a build succeed.

Precision / granularity, the quality dimension, is how fine a stored value is. It is not this term. A “day grain” means one row per day (or per entity per day), not the number of decimal places.

## Not this term

- Physical layout is how bytes are partitioned and clustered.
- Logical model is the entities, keys, and relationships that realize a grain.
- A unit of work is one table assigned to one worker, not a definition of what the row means.
- A natural key is the column set the contract names for one row of that grain. The rule is `library/data-eng/in-force/natural-key.md`.

## Source

Ralph Kimball and Margy Ross, *The Data Warehouse Toolkit*: declare the grain first.
