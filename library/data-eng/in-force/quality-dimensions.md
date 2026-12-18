---
id: quality-dimensions
label: quality dimension
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Completeness"
  - "Uniqueness"
  - "Validity"
  - "Consistency"
  - "Accuracy"
  - "Completeness (null rates, missing values, coverage ratios)"
  - "Accuracy (value correctness against source of truth or rules)"
  - "Consistency (cross-column, cross-table, cross-system agreement)"
  - "Uniqueness (duplicate detection, primary key violations)"
  - "Validity (format, range, domain, referential integrity)"
  - "Timeliness / Freshness (latency, staleness, SLA compliance)"
distinguishes:
  - "grain"
---

# quality dimension

## Definition

A quality dimension is a named way that data can be wrong. DAMA and Wang and Strong supply the usual set.

This organization uses six dimensions. Completeness means the values are present. Accuracy means the values are correct against a source or a rule. Consistency means agreement across fields and systems.

Uniqueness means one row per key. Validity means the values are inside the allowed domain. Timeliness means the values are available when needed.

Conformity, integrity, precision, reasonableness, and relevance stay recognized.

## Scope in this org

The quality worker checks the six dimensions above. The question set’s veracity item asks which of them, if broken, makes the published number a lie. Timeliness on a published surface is carried by the freshness stamp and the SLO. A break on uniqueness, or a denominator quietly shrunk by quarantine, fails playback when the stamp still says fresh.

## Not this term

Precision / granularity is how fine a value is. Grain is what a row means. Do not swap them. A data SLO is the SLO in `library/data-eng/in-force/service-level.md`. Completeness in this file is missing values. It is not a fourth SLO.

## Source

Wang and Strong, “Beyond Accuracy,” Journal of Management Information Systems (1996), and the DAMA quality dimensions that descend from that work.
