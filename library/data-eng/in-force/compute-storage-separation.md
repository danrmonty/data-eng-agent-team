---
id: compute-storage-separation
label: compute-storage separation
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Compute-Storage Separation"
distinguishes: []
---

# compute-storage separation

## Definition

Compute-storage separation keeps storage on an object store. Compute clusters can come and go. One side can scale without a copy of the data in each engine. Lakehouses use this design.

## Scope in this org

The platform provides the separation. This org does not rebuild it and does not fuse a private compute copy of a shared table.

## Not this term

A serverless query engine is a recognized way to buy the compute side. It is not a seat.

## Source

Lakehouse architecture: separated storage and compute.
