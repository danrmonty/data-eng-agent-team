---
id: provision-request
label: provision request
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - handoff-packet
  - gold-promotion
  - non-prod-authorization
  - human-gate
---

# provision request

## Definition

A provision request asks data administration to apply an identity change or to create one empty data space. The product decision is already recorded, or the act is a leaver disable, or the act is a playbook revoke.

## Scope in this org

The data-product Supervisor writes the request. Seats do not write it. The request names the source record, and one apply: a group membership change, a principal disable, or one empty data space. A space request names the quota id. A reader binding names the catalog entry id. When the apply finishes an open support ticket, the request also names that ticket id.

The administration supervisor uses the three acts in `library/in-force/handoff-packet.md`. Accept the packet is allowed when the apply is a fulfillment under a published runbook. The ticket worker executes that runbook after the act. The data-product Supervisor does not apply the identity change and does not create the data space.

A new consumer commitment is a human gate first. A request that arrives before that gate is a refuse. A request that asks for a table, a schema-registry apply, a catalog entry, or a quota raise is a refuse. The act is refuse the packet.

## Not this term

A handoff packet moves work toward the data-product org. Gold promotion is the human gate that lets a consumer see a new gold-layer version. Non-prod authorization permits a build no consumer can see. A human gate is the data product owner's decision. This request does not replace any of them.

## Source

Separation of duty in access control: the role that approves a grant is not the role that applies it. ITIL standard change is the pre-approved apply. A wider grant stays a change that still needs the owner.
