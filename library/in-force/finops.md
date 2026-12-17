---
id: finops
label: FinOps
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "FinOps for Data Platforms"
  - "Cost Attribution"
  - "Resource Quotas"
distinguishes: []
---

# FinOps

## Definition

FinOps assigns cloud cost to owners. The owners then decide what the spend is for. Cost attribution tags usage to a team or a product. A resource quota is a ceiling on that usage. The ceiling can be hard or soft.

## Scope in this org

The Platform Engineer enforces quotas and attribution. A playback cliff includes cost past the FinOps quota.

A quota is a promise only when the owner set that quota as a promise. In that case, a quota raise is a promise change.

If the owner did not set the quota as a promise, a larger quota is a condition only when the logical model stays correct. If the logical model does not stay correct, the result is a break.

Do not raise a quota to hide a cliff.

## Not this term

Query cost estimation is a recognized optimizer output. It feeds FinOps. It is not the FinOps practice.

## Source

The FinOps Foundation: cloud financial operations. Data-platform cost attribution is the same practice on warehouse spend.
