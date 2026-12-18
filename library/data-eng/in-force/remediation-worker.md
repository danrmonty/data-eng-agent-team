---
id: remediation-worker
label: Remediation worker
status: in-force
aliases:
  - playbook
  - Auto-remediation
  - Backfill
  - Backfill request
retired_aliases: []
source_terms:
  - "Automated remediation and quarantine patterns"
  - "Auto-remediation pipelines (imputation, standardization, rejection)"
distinguishes: []
---

# Remediation worker

## Definition

Automated remediation changes or isolates bad data without a person in the loop. Industry lists include imputation, standardization, and rejection. Those are not equally safe. Imputation invents a value. Rejection and quarantine withhold one.

A playbook is the written procedure the Reliability Engineer uses for that remediation. This worker follows that playbook.

A backfill recomputes history for a window. A backfill proposal is not a backfill. The procedure for a product proposal is `skills/plan-replay.md`.

## Scope in this org

The support term list uses the name Playbook. That bullet is recorded in `library/support/recognized/reliability.md`. It does not define a second procedure. Lookup of Playbook opens this file. A runbook is a different label. Lookup of Runbook opens `library/support/in-force/runbook.md`. A runbook does not drain the store and does not replay a published surface.

The support term list also names Auto-remediation. That bullet is recorded in `library/support/recognized/on-call.md`. It does not define a second repair. Lookup of Auto-remediation opens this file. The support queue does not spawn this worker and does not drain the store. The only unattended support apply is a published runbook whose checks passed.

The support term list names Backfill and Backfill request. Those bullets are recorded in `library/support/recognized/reliability.md` and `library/support/recognized/tickets.md`. They do not define a second replay. Lookup opens this file. A support backfill request is a handoff packet of class pipeline. The support queue does not load `skills/plan-replay.md` and does not run the replay. A replay into a published surface remains a human gate.

Unattended actions are only these:

- quarantine
- fail the failed task in the pipeline DAG
- pause the consumer
- replay from a stream checkpoint or offset
- propose a backfill A downstream task that needs the failed task does not run. A task that does not need it keeps running. This act is not an agent DAG. The Reliability Engineer decides quarantine disposition from a written playbook. This worker drains the store only as that playbook says. Imputation and silent standardization are not unattended. A silver or gold rewrite, or a replay into a published surface, waits on a human gate. That replay is not a playbook disposition. The product source term Auto-remediation pipelines is that broader industry menu, narrowed to the list above.

## Not this term

Quarantine is one allowed action. A backfill proposal is not a backfill. A freshness stamp is not this worker’s act. Failing an agent DAG is not this worker’s act. Failing a task that does not need the failed check is not this worker’s act. Deciding quarantine disposition is not this worker’s act. A support runbook is not this playbook. The file is `library/support/in-force/runbook.md`.

## Source

Data-quality remediation practice. The narrowing against imputation is local and fail-closed.
