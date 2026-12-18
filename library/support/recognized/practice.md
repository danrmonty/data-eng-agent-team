# practice

Recognized ways of working. This plan does not staff each one as a process. A deployer who wants one uses `skills/propose-runbook.md`.

## Change management

id: oc-change-management
status: recognized
redirect: administration-decision
source_terms:
  - "Change management"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/support/in-force/administration-decision.md`. A support change that adds a step is that decision. A product change that a consumer will see stays a human gate. The file is `library/data-eng/in-force/human-gate.md`.

Source: the support term list. The definition is the administration-decision note.

## Alert audit / hygiene

id: oc-alert-audit-hygiene
status: recognized
source_terms:
  - "Alert audit / hygiene"

An alert audit reviews pages and removes the ones that do not name a next step.

This plan does not staff the audit. A later runbook is a proposal. The audit does not silence a product burn alert and does not edit a product monitor.

Source: On-call alert hygiene.

## Postmortem action tracking

id: oc-postmortem-action-tracking
status: recognized
source_terms:
  - "Postmortem action tracking"

Postmortem action tracking keeps each follow-up visible until it is finished or refused.

A support follow-up that is not a published runbook stays a runbook proposal. A product follow-up stays a handoff packet until the data-product org records the decision. Tracking does not execute either one.

Source: Post-incident tracking practice.

## Support metrics (MTTR, MTTA, ticket volume, FCR rate)

id: oc-support-metrics
status: recognized
source_terms:
  - "Support metrics (MTTR, MTTA, ticket volume, FCR rate)"

Support metrics count the queue. MTTR is time to resolve. MTTA is time to acknowledge. Ticket volume is how many arrived. FCR rate is the first-contact share.

These numbers describe the queue. They are not data SLOs. Improving a rate does not loosen an acknowledgment target, a membership rule, or a runbook check. The owner may ask for a report. The report does not authorize a write.

Source: Service-desk metrics.
