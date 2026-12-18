---
id: access-group
label: access group
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - consumer-commitment
  - column-level-security
  - row-level-security
  - tool-permissioning
---

# access group

## Definition

An access group is a named set of principals. Membership follows a written rule. The group is bound to one permission that already exists: a consumer commitment, or a workspace role that cannot read a published surface. Role-based access control grants the role, not a one-off exception on the person.

## Scope in this org

A runbook step writes the group record. The step copies the reader class from a recorded consumer commitment, or it marks the group workspace-only after an administration decision. A workspace-only group names no catalog entry, no published surface, and no row or column policy. The ticket worker does not compose a new rule. A rule that is only a preference is not a rule.

The ticket worker adds or removes a principal only under a fulfillment that names the runbook. A match means that the principal's attributes meet the written rule. The [fulfillment rules](../../in-force/fulfillment.md) specify the separate hygiene action and the evidence it requires.

For an existing rule, T2 uses the [membership procedure](../../../skills/route-seam.md#membership-requests) before a failed-clause reply. A request to widen a consumer commitment requires the data product owner's decision. The group record cannot create a commitment. The platform enforces row and column policies under [federated governance](federated-governance.md).

An access group does not grant tools to a data-product worker. Credential scope for those workers stays unnamed.

## Not this term

A consumer commitment is the promise to a department. The group is the principal list that implements a promise already approved. Column-level security and row-level security are platform predicates, not group records. Tool permissioning is which tools an agent holds.

## Source

NIST role-based access control: grant a role to a principal, and review membership against the role. Saltzer and Schroeder, least privilege. A wider grant is a new promise, which this org already names a consumer commitment.
