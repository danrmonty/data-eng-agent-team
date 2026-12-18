# reliability

Recognized reliability words. The data-product org already owns the numeric targets and the remediation writes. This queue does not take those writes.

## Toil

id: oc-toil
status: recognized
source_terms:
  - "Toil"

Toil is operational work that is manual, repetitive, and devoid of enduring value. Google SRE uses that definition.

On this queue, toil is a reason to propose a runbook, not a reason to skip a check. The proposal path is `skills/propose-runbook.md`.

Source: Google SRE, toil.

## Toil budget / 50% cap

id: oc-toil-budget
status: recognized
source_terms:
  - "Toil budget / 50% cap"

A toil budget caps how much of a team's time is toil. A common SRE target is under half.

This plan does not staff that cap. A later runbook is a proposal. The cap is not a data error budget and does not order a halt. The product file is `library/data-eng/in-force/service-level.md`.

Source: Google SRE, toil budgets.

## Error budget

id: oc-error-budget
status: recognized
redirect: service-level
source_terms:
  - "Error budget"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/service-level.md`. There the label is error budget, an alias of SLO. This queue does not spend, widen, or restate that budget. A toil cap is not that number.

Source: the support term list. The definition is the data-product SLO note.

## SLO / SLI

id: oc-slo-sli
status: recognized
redirect: service-level
source_terms:
  - "SLO / SLI"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/service-level.md`. The acknowledgment target is a different clock. The file is `library/support/in-force/acknowledgment-target.md`.

Source: the support term list. The definition is the data-product SLO note.

## Burn-rate alerting

id: oc-burn-rate-alerting
status: recognized
redirect: service-level
source_terms:
  - "Burn-rate alerting"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/service-level.md`. The Reliability Engineer uses that alert. This queue does not add a second burn alert and does not clear one.

Source: the support term list. The definition is the SLO note.

## Data SLO (freshness, volume, completeness)

id: oc-data-slo
status: recognized
redirect: service-level
source_terms:
  - "Data SLO (freshness, volume, completeness)"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/service-level.md`. The owner sets freshness, volume, and availability. Completeness on this bullet is the quality dimension in `library/data-eng/in-force/quality-dimensions.md`. A ticket that reports a breach is a handoff packet. This queue does not edit the SLO.

Source: the support term list. The definition is the data-product SLO note.

## Pipeline failure modes

id: oc-pipeline-failure-modes
status: recognized
source_terms:
  - "Pipeline failure modes"

A pipeline failure mode is a named way a pipeline stops or corrupts data.

T2 may cite the product record that names the mode. Repair stays on the product operate loop. The handoff class is pipeline.

Source: Data-pipeline operations.

## Schema drift

id: oc-schema-drift
status: recognized
redirect: schema-evolution
source_terms:
  - "Schema drift"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/schema-evolution.md`. On this queue it is a handoff packet of class schema change. This queue does not apply the registry.

Source: the support term list. The definition is the schema-evolution note.

## Backfill

id: oc-backfill
status: recognized
redirect: remediation-worker
source_terms:
  - "Backfill"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/remediation-worker.md`. On this queue a backfill request is a handoff packet of class pipeline. This queue does not load `skills/plan-replay.md` and does not run the replay.

Source: the support term list. The definition is the remediation-worker note.

## Quarantine / dead-letter handling

id: oc-quarantine-dead-letter
status: recognized
redirect: quarantine
source_terms:
  - "Quarantine / dead-letter handling"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/quarantine.md`. On this queue, citing the reason closes the ticket. A request to drain the store or to change disposition is a handoff packet. This queue does not drain the store and does not decide disposition.

Source: the support term list. The definition is the quarantine note.

## Playbook

id: oc-playbook
status: recognized
redirect: remediation-worker
source_terms:
  - "Playbook"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/remediation-worker.md`. The Reliability Engineer writes that procedure. This queue's procedure is a runbook. The file is `library/support/in-force/runbook.md`.

Source: the support term list. The definition is the remediation-worker note.

## Game day / incident simulation

id: oc-game-day
status: recognized
source_terms:
  - "Game day / incident simulation"

A game day practices an incident on a schedule, before a real one.

This plan does not staff a game day. A later exercise is a runbook proposal. The exercise does not waive a human gate, a halt, or a runbook check, and it does not write into a published surface.

Source: SRE game-day practice.
