---
id: remediation-worker
label: Remediation worker
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Automated remediation and quarantine patterns"
  - "Auto-remediation pipelines (imputation, standardization, rejection)"
distinguishes: []
---

# Remediation worker

## Definition

Automated remediation changes or isolates bad data without a person in the loop. Industry lists include imputation, standardization, and rejection. Those are not equally safe. Imputation invents a value. Rejection and quarantine withhold one.

## Scope in this org

Unattended actions are only these:

- quarantine
- fail the failed task in the pipeline DAG
- pause the consumer
- replay from a stream checkpoint or offset
- propose a backfill A downstream task that needs the failed task does not run. A task that does not need it keeps running. This act is not an agent DAG. The Reliability Engineer decides quarantine disposition from a written playbook. This worker drains the store only as that playbook says. Imputation and silent standardization are not unattended. A silver or gold rewrite, or a replay into a published surface, waits on a human gate. That replay is not a playbook disposition. The source list’s auto-remediation bullet is recognized as the broader industry menu and narrowed here.

## Not this term

Quarantine is one allowed action. A backfill proposal is not a backfill. A freshness stamp is not this worker’s act. Failing an agent DAG is not this worker’s act. Failing a task that does not need the failed check is not this worker’s act. Deciding quarantine disposition is not this worker’s act.

## Source

Data-quality remediation practice. The narrowing against imputation is local and fail-closed.
