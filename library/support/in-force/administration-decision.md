---
id: administration-decision
label: administration decision
status: in-force
aliases:
  - Change management
retired_aliases: []
source_terms: []
distinguishes:
  - human-gate
---

# administration decision

## Definition

An administration decision is one choice by the administration owner on an administrative exception. The agent prepares the packet. The agent does not take the decision.

## Scope in this org

The support term list names Change management. That bullet is recorded in `library/support/recognized/practice.md`. It does not define a second path. Lookup opens this file. A support change that adds a step, an apply, or a readable source is this decision. A product change that a consumer will see stays a human gate. The file is `library/data-eng/in-force/human-gate.md`. This queue does not run that product change as a runbook step.

The administration supervisor sends the packet. The packet is one decision. The list is:

- Extend a break-glass grant past the time box already written on its runbook. A grant inside that time box is a fulfillment.
- Approve a workspace-only access group when the principal does not match the written rule. The group still cannot read a published surface.
- Approve a new runbook, or a change that adds a step, an apply, or a readable source. The runbooks already required by `library/support/in-force/runbook.md` are not this decision.
- Change the acknowledgment target. That number is not a data SLO. The file is `library/support/in-force/acknowledgment-target.md`.
- Classify a ticket that both supervisors have refused.

The decision does not approve a consumer commitment, a wider row or column grant, a quota raise, a schema evolution, a gold promotion, or a metric. Those stay human gates of the data product owner. The file is `library/data-eng/in-force/human-gate.md`.

## Not this term

A human gate is the data product owner's decision. The gate list in that note is unchanged. Fulfillment applies a record that already allows the act. It is not this decision.

## Source

Separation of duty. The administrative exception list is local. It is not the product human-gate list.
