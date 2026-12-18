---
id: quality-worker
label: quality worker
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Inline / Write-time validation (reject, quarantine, or transform on ingest)"
distinguishes: []
---

# quality worker

## Definition

Write-time validation accepts, rejects, quarantines, or transforms a record as it lands. The defect is not found only after publication.

## Scope in this org

The quality worker checks the six quality dimensions inline, in batch gates, and continuously on the stream. Transform-on-ingest that imputes a value is not allowed. Reject or quarantine is the fail-closed pair. Each check writes a result on the blackboard: the metric id or the contract id, the window, pass or fail, the quality dimension, and the check id. The result has no governed value. Support T2 may cite that result. T2 does not run the check.

## Not this term

A quality gate fails that task in the pipeline DAG later. The remediation worker is the worker that fails the task. Inline validation acts at the write.

## Source

Data-quality practice: inline versus batch validation. The ban on imputing at ingest is local.
