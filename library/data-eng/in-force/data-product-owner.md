---
id: data-product-owner
label: data product owner
status: in-force
aliases: []
retired_aliases:
  - Staff Data Engineer
source_terms:
  - Data Ownership
distinguishes:
  - trust-ownership
  - consumer-commitment
  - metric-steward
---

# Data product owner

## Definition

The named person accountable for a data product: what it means, who can consume it, and whether it is fit to publish. Data mesh practice (Dehghani) puts that accountability in the domain, not in a central backlog. “Data owner” in governance frameworks is the same idea at the level of a data set.

## Scope in this org

You are the data product owner. The diagram node is DataProductOwner. “Staff data engineer” is not a second role. It can be the job title of the person who holds this seat. Agents do not address a staff-engineer seat beside the owner.

The owner holds trust ownership and every human gate. The owner has one agent report, the Supervisor. The owner joins an incident and does not become the incident commander.

## Not this term

- The Metric Steward keeps the definitions. The Steward must not publish a changed KPI without a human gate.
- The Supervisor records non-prod authorization and does not hold trust ownership.
- Named ownership on a data product is this role, written into the product’s contract.

## Source

Zhamak Dehghani, data mesh: domain ownership of data products. DAMA-style data ownership: accountability for a data set, distinct from stewardship of definitions.
