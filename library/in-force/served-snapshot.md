---
id: served-snapshot
label: served snapshot
status: in-force
aliases:
  - served month
  - served period
retired_aliases: []
source_terms: []
distinguishes:
  - overwrite-by-partition
  - serving-refresh
  - gold-promotion
---

# Served snapshot

## Definition

A published point-in-time extract of a metric at a declared grain and window. After a consumer receives that extract, late data does not rewrite it. Kimball’s periodic snapshot fact is the usual table shape. Snapshot isolation and time travel are the storage mechanisms that make an old version readable.

## Scope in this org

Daily, weekly, and monthly numbers are served snapshots built from silver or from immutable daily snapshots. They do not read the live near-real-time table. A served snapshot that both restates on late facts and stays fixed is a promise change, not a condition the Supervisor can fold in. Whether a served snapshot can move is a human gate.

Calendar grains roll up from immutable daily snapshots. A streaming fault must not rewrite the monthly figure.

## Not this term

- Serving refresh updates the near-real-time surface under its own SLO.
- Overwrite-by-partition applies to a partition that has not been served.
- Gold promotion is the decision to publish a new version, not the immutability rule for a version already served.

## Source

Kimball periodic snapshot facts. Time travel and snapshot isolation in open table formats. The rule that a served snapshot does not move is local policy on top of those mechanisms.
