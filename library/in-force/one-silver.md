---
id: one-silver
label: one silver
status: in-force
aliases:
  - one silver, many servings
retired_aliases: []
source_terms: []
distinguishes:
  - silver-layer
  - gold-layer
---

# One silver

## Definition

One silver is one cleaned, integrated representation of a source’s facts. More than one serving path sits on top of that representation. Lambda keeps a batch layer and a speed layer, each with its own transform. Kappa treats the log as the only path. In Kappa, batch is a replay of that log. Jay Kreps criticized Lambda because two transform paths drift apart.

## Scope in this org

This domain keeps one silver. Near-real-time gold and calendar gold are servings, not a second copy of the transform. Ingest each source once: a stream where velocity requires it, files where the source is only a batch drop. Do not run a second full copy of every transform. When a source cannot emit a log, record the exception on the blackboard.

Calendar numbers are periodic snapshots from silver or from immutable daily snapshots. They do not read the live near-real-time table.

Lambda and Kappa remain recognized names. Choosing either as a second transform path can change this architecture standard, which is a human gate.

## Not this term

- Silver layer is the medallion tier. One silver is the rule that there is only one such tier for a given integration.
- Serving refresh and served snapshots are the two cadences on top of that tier.

## Source

Nathan Marz’s Lambda architecture. Jay Kreps, “Questioning the Lambda Architecture,” for Kappa. Medallion silver is the Databricks layer name. The local standard is one integration path and many servings.
