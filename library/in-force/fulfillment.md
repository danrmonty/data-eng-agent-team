---
id: fulfillment
label: fulfillment
status: in-force
aliases:
  - two records
  - void the apply
retired_aliases: []
source_terms: []
distinguishes:
  - provision-request
  - administration-decision
  - gold-promotion
  - non-prod-authorization
---

# fulfillment

## Definition

Fulfillment carries out an access change that a record already allows. Industry service-request practice separates the approval from the apply. The applier does not become the approver.

## Scope in this org

The ticket worker is the only writer, and only while a runbook step is running. The fulfillment record names that runbook id. The administration supervisor records a fulfillment only when one of these is already true:

- A principal matches the written rule of an access group, and that group names a consumer commitment or is marked workspace-only. The group may be a different published group than the one the asker named. When the principal matches and the group record disagrees, the same membership runbook applies again.
- The act is one empty data space inside the recorded quota.
- A leaver disables a principal.
- A mover no longer matches a product group, and the apply removes that membership.
- A provision request names a playbook revoke, a recorded consumer commitment, or a recorded gold-promotion reader list, and the apply is one of the acts above.

A ticket that asks for two of a group change, a data space, and a product change is two records before any fulfillment. The act is two records. T1 writes one record per ask. One fulfillment record contains one apply.

Two ticket workers never receive the same principal on the same group, or the same data space name. The act is void the apply. The tier that owns the ticket voids the second assignment.

Fulfillment grants no consumer commitment, raises no quota, applies no schema registry, and registers no catalog entry. It does not halt gold promotion. A missing rule, a missing field, or a failed check withholds the apply.

## Not this term

A provision request asks for the apply. It is not the apply. An administration decision is an exception the administration owner still has to make. Gold promotion and non-prod authorization are data-product acts.

## Source

ITIL service-request fulfillment: a standard request is applied, and a change that widens access is approved first. Saltzer and Schroeder, fail-safe defaults: a missing check does not grant access.
