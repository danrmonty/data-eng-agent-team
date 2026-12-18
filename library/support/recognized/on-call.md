# on-call

Recognized terms for the support queue. They do not create a seat, a gate, or a write. An in-force scope note wins where the same idea is also defined there. Collisions with the data-product library are listed in `library/support/conflicts.md`.

## Pager / page

id: oc-pager-page
status: recognized
source_terms:
  - "Pager / page"

A page summons the on-call tier. The tool that sends it is a parameter.

A page on this queue wakes the shift's T1. It does not page the data product owner for a ticket a runbook can close, and it does not order a halt.

Source: On-call paging practice.

## On-call load / fairness

id: oc-on-call-load-fairness
status: recognized
source_terms:
  - "On-call load / fairness"

On-call load is how much of a rotation one person carries. Fairness is the schedule spreading that load.

The administration owner sets the rotation. Load does not add a seat and does not move the supervisor's span. The file is `library/support/in-force/support-tier.md`.

Source: On-call staffing practice.

## Alert fatigue

id: oc-alert-fatigue
status: recognized
source_terms:
  - "Alert fatigue"

Alert fatigue is the dulling that follows pages which do not need a human.

This queue does not retune a product monitor to ease fatigue. A product burn alert stays with the Reliability Engineer. An alert audit, when a deployer builds one, uses `skills/propose-runbook.md`.

Source: On-call and SRE practice.

## Actionable alert

id: oc-actionable-alert
status: recognized
source_terms:
  - "Actionable alert"

An actionable alert names a check a person can run and a next step that check selects.

On this queue the next step is a published runbook, to T2, or a handoff packet. An alert with no such step is not actionable here.

Source: Alert-design practice.

## Non-actionable alert

id: oc-non-actionable-alert
status: recognized
source_terms:
  - "Non-actionable alert"

A non-actionable alert carries no check and no next step.

T1 records it and does not invent a remediation. It does not become a fulfillment.

Source: Alert-design practice.

## Composite / correlated alerts

id: oc-composite-correlated-alerts
status: recognized
source_terms:
  - "Composite / correlated alerts"

A composite alert groups signals that share a cause so a person is paged once.

T1 does not merge two tickets into one fulfillment because the alerts correlate. Each ask stays its own record when the classes differ. The act is two records when one ticket holds two classes.

Source: Alert-correlation practice.

## On-call training / shadowing

id: oc-on-call-training-shadowing
status: recognized
source_terms:
  - "On-call training / shadowing"

Shadowing is a shift spent watching the on-call tier before taking the rotation.

This plan does not staff a training program. A shadow does not get the apply tool and does not add a seat. A later training runbook is a proposal.

Source: On-call training practice.

## Auto-remediation

id: oc-auto-remediation
status: recognized
redirect: remediation-worker
source_terms:
  - "Auto-remediation"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/remediation-worker.md`. The support queue does not spawn that worker and does not drain the store. The only unattended support apply is a published runbook whose checks passed. The file is `library/support/in-force/runbook.md`.

Source: the support term list. The definition is the remediation-worker note.
