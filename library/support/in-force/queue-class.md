---
id: queue-class
label: queue class
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Ticket triage"
  - "Service request vs incident"
distinguishes:
  - fulfillment
  - handoff-packet
  - incident-commander
---

# queue class

## Definition

Ticket triage sorts a request before work starts. A service request asks for something a published procedure already allows. An incident says a service is broken or a consumer is hurt.

## Scope in this org

T1 classifies each ticket as one queue class. A service request is a published template whose checks can pass: membership, an empty data space, a leaver, a mover drop, or a research reply. That class ends in a fulfillment or a cited reply. The file is `library/in-force/fulfillment.md`.

A complaint that a governed number is wrong stays a research reply when `skills/route-seam.md` says a published record already explains it. Otherwise the check fails and the act is to T2. T1 does not write the handoff packet. The class, when T2 still cannot close on a runbook, is the one that skill names.

An incident class on this queue is an incident attachment or a handoff packet. The handoff classes are the list in `library/in-force/handoff-packet.md`. A freshness breach uses freshness. A volume anomaly or a pipeline failure uses data defect or pipeline. A data-quality ticket whose contract check already passed, or whose quarantine reason accounts for the surprise, stays a research reply. A failed check, or a missing check, uses data defect. A request to drain quarantine uses pipeline. A schema change request uses schema change. A backfill request uses pipeline. A query that needs a quota change uses FinOps quota. A request to notify a department of a new promise uses consumer commitment. T1 does not fulfill an incident class. The Reliability Engineer commands a data incident. This class does not open a second command.

A ticket that asks for both a service request and an incident is two records before either moves. The act is two records.

## Not this term

A product incident is the Reliability Engineer's command. A service request is not permission to repair a pipeline, drain quarantine, or run a backfill.

## Source

ITIL separates a service request from an incident. The queue classes are the local map onto fulfillment and the handoff packet.
