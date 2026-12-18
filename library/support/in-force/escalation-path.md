---
id: escalation-path
label: escalation path
status: in-force
aliases:
  - Severity levels (SEV1, SEV2, SEV3, SEV4)
retired_aliases: []
source_terms:
  - "Escalation policy"
  - "Escalation path"
  - "Severity-based routing"
distinguishes:
  - handoff-packet
  - support-tier
  - incident-commander
---

# escalation path

## Definition

An escalation path is the ordered list of who receives a ticket when the current tier cannot close it. An escalation policy is that list written down. Severity-based routing chooses a place on the list from the ticket's severity.

Severity levels rank impact so the queue can be ordered. SEV1 is the highest rank in the usual four-step scale. Lookup of Severity levels (SEV1, SEV2, SEV3, SEV4) opens this file.

## Scope in this org

The path is T1, then to T2 once, then a handoff packet to the data-product Supervisor. The file is `library/in-force/handoff-packet.md`. There is no tier-3 seat on this span.

The support term-list bullet is recorded in `library/support/recognized/incident.md`. It does not define a second rank. Severity changes the order of the queue. It does not skip a runbook check, does not grant access, does not exhaust an error budget, and does not order a halt. A data incident keeps the Reliability Engineer as incident commander. The file is `library/data-eng/in-force/incident-commander.md`.

The administration supervisor records the path. T1 does not write a handoff packet. A page follows this path. It does not page the data product owner for a ticket a runbook can close.

## Not this term

To T2 is the one move inside this org. A handoff packet leaves the org. Incident command is not a rung on this path.

## Source

ITIL escalation and on-call escalation policies. Severity routing is the same list, chosen by impact. This org's rungs are local.
