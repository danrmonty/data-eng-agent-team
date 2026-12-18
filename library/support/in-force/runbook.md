---
id: runbook
label: runbook
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Runbook"
  - "Runbook ownership and review"
distinguishes:
  - fulfillment
  - remediation-worker
  - administration-decision
---

# runbook

## Definition

A runbook is a versioned procedure for a known request or a known question. It has inputs, checks, and a closed list of steps. A template is a runbook whose passing checks end in one fulfillment.

## Scope in this org

The administration supervisor records the required runbooks: membership, empty data space, leaver, mover, group hygiene, incident attachment, and research reply. T1 and T2 do not author them on a ticket.

The [fulfillment scope](../../in-force/fulfillment.md) limits each template to one permitted action. The hygiene runbook requires a complete group record. If either a commitment ID or a workspace-only mark exists, the worker must not disable the group.

When the asker says a governed number is wrong, that research reply cites the record that explains the surprise, or the check fails and the act is to T2. The class split is `skills/route-seam.md`.

The administration owner owns the runbook set. A review that adds a step, an apply, or a readable source is an administration decision. The file is `library/support/in-force/administration-decision.md`. The supervisor records the approved text. T1 and T2 do not review a runbook into a new step during a ticket.

The ticket worker executes one runbook at a time. A failed check stops that runbook. T1 records to T2 once. T2 follows the [membership procedure](../../../skills/route-seam.md#membership-requests) for a failed membership check. The administration supervisor writes a handoff packet only for a product class.

Lookup of Runbook opens this file. A playbook is a different label. Lookup of Playbook opens `library/data-eng/in-force/remediation-worker.md`.

A runbook does not add a consumer commitment, apply the schema registry, register a catalog entry, raise a quota, change a metric, or promote gold. Executing a runbook does not drain quarantine and does not replay a published surface. Those acts stay on the playbook.

A fulfillment record names the runbook id. A fulfillment without that id is not recorded.

## Not this term

Fulfillment is the apply a template may reach. It is not the procedure. A product playbook is the Reliability Engineer's remediation procedure. An administration decision approves a new runbook. It is not a step inside a ticket.

## Source

ITIL known-error and standard-request procedures. SRE runbooks are the same pattern for a named operational task. This queue uses them for questions and templated requests.
