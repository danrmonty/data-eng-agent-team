---
id: gold-promotion
label: gold promotion
status: in-force
aliases:
  - version announcement
  - Consumer notification
  - Status page
retired_aliases:
  - gold
source_terms: []
distinguishes:
  - gold-layer
  - serving-refresh
  - non-prod-authorization
---

# Gold promotion

## Definition

The release decision that makes a new version of a gold-layer data product visible to consumers. It is a publication event, analogous to promoting a build, not to appending rows.

## Scope in this org

Gold promotion is a human gate. The data product owner approves the release. The packet includes the decision record, the first-pass review, and any unit hold. The packet names this execution. After that approval, the Release worker executes the release. Only that worker holds the production promotion tool. In that execution it applies the approved schema to the schema registry and registers the catalog entry. The Metric Steward then sends the version announcement. Lookup of version announcement opens this file. The Steward does not hold the promotion tool. The Analytics Engineer has no production promotion tool.

The support term list names Consumer notification and Status page. Those bullets are recorded in `library/support/recognized/tickets.md` and `library/support/recognized/tools.md`. They do not define a second announcement. Lookup opens this file. A note this queue sends to an asker is ticket status. The support queue does not send the version announcement. A request to notify a department of a new promise is a handoff packet of class consumer commitment. The file is `library/data-eng/in-force/consumer-commitment.md`. A status page is a tool parameter. It is not a consumer commitment.

That same approval releases the contract. The preview rollout ends when the owner approves and the Release worker executes. The natural-language agent retrieves the contract only after that execution.

During an incident, the Reliability Engineer orders the halt. The Release worker stops gold promotion. The serving worker stamps the affected surface stale or halted. The Metric Steward does not halt gold promotion. A halt of gold promotion stops publication of a new version. It does not by itself freeze serving refresh of a version already promoted. Each micro-batch of an already promoted near-real-time surface is a serving refresh, not a gold promotion.

A non-prod authorization never includes gold promotion.

An exhausted error budget is that same halt of a new gold promotion. The Reliability Engineer orders it and pages the owner. The Release worker does not execute the new promotion. Serving refresh of an already promoted surface keeps running. A healthy grain keeps running. Widening the budget, or changing the SLO, comes to the owner.

## Not this term

- Gold layer is the medallion tier.
- Serving refresh is continuous or micro-batch update of a promoted near-real-time surface.
- The schema apply inside this execution publishes the version the owner approved. It is not a second gate. A registry apply while a halt is in force is a different execution. The file is `library/data-eng/in-force/schema-evolution.md`. That apply updates the schema registry, leaves the halt in force, and waits for a later gold promotion before the catalog entry and the version announcement.
- The version announcement is the Metric Steward’s act, after that execution. It is not the promotion tool.
- The Metric Steward does not halt gold promotion. The Reliability Engineer orders the halt. The Release worker stops it.
- An exhausted error budget is this halt of a new gold promotion. It does not stop serving refresh, and it does not stop a healthy grain.

## Source

Release promotion as used in data and software delivery. The medallion name “gold” is the Databricks layer name. This file keeps gold promotion separate from that layer name.
