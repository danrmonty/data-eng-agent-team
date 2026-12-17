---
id: consumer-commitment
label: consumer commitment
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Named ownership and consumer commitments"
distinguishes:
  - "service-level"
  - "data-contract"
---

# consumer commitment

## Definition

A consumer commitment is a named promise to a downstream user: what they can rely on, and how change will be announced. It is the external agreement. An SLO is the internal numeric target used to keep it.

## Scope in this org

You own consumer commitments. A new commitment is a human gate. A narrower path that a department already uses is also a human gate. Do not call the commitment an SLO. Do not call an SLO an SLA. Use SLA only when this commitment adopts that number as the external agreement.

## Not this term

An SLO is the numeric target. A data contract is the schema and the checks. The commitment is the promise to a department.

## Source

Data mesh: explicit consumer commitments and named ownership. SRE: an SLA is the external agreement, which this org names a consumer commitment.
