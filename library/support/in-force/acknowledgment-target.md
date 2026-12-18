---
id: acknowledgment-target
label: acknowledgment target
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Acknowledgment SLA"
distinguishes:
  - service-level
  - consumer-commitment
---

# acknowledgment target

## Definition

An acknowledgment target is the time allowed for the on-call tier to accept a ticket. It is an internal clock on the queue.

## Scope in this org

The source term is Acknowledgment SLA. Lookup of that source term opens this file. Write acknowledgment target. Record the replacement. Continue.

The bare word SLA is retired. The file is `library/retired-labels.md`. Standing alone, that word is a consumer commitment or an SLO. It is not this clock.

The administration owner sets the number. A change to it is an administration decision. The file is `library/support/in-force/administration-decision.md`. T1 and T2 do not loosen the number to raise a first-contact count.

The target is not a data SLO, not an error budget, and not a consumer commitment. Missing it does not order a halt and does not skip a runbook check. The file is `library/data-eng/in-force/service-level.md`.

## Not this term

An SLO is the data product owner's numeric target for freshness, volume, or availability. A consumer commitment is the promise to a department. This clock is neither.

## Source

On-call practice: time to acknowledge a page. ITIL distinguishes that operational clock from a service-level agreement. This org already retired the label SLA.
