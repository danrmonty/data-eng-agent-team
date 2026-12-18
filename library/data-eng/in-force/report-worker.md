---
id: report-worker
label: Report worker
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Parameterized Reports"
distinguishes: []
---

# Report worker

## Definition

A parameterized report is a fixed layout whose period, segment, or filter is an input, so the same definition runs daily, weekly, and monthly. It is not an ad-hoc query.

## Scope in this org

The report worker is on the query plane. It reads the metric store and emits from served snapshots. It does not read the live near-real-time table for a calendar number.

## Not this term

A serving refresh updates the near-real-time surface. A report reads served snapshots.

## Source

BI practice: parameterized reports.
