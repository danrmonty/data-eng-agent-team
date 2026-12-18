---
id: shift-handoff
label: shift handoff
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Handoff"
distinguishes:
  - handoff-packet
---

# shift handoff

## Definition

A shift handoff is the status one on-call tier gives the next tier at a rotation boundary. It names open tickets and the runbook each one is on. It does not assign a new decision.

## Scope in this org

The source term is Handoff. Lookup of that bare word opens this file. Write shift handoff. Record the replacement. Continue. The administration supervisor records the shift handoff. The incoming primary on-call is the next shift's T1. The record grants nothing, fulfills nothing, and does not move a ticket to T2.

A handoff packet is a different label. The file is `library/in-force/handoff-packet.md`. Agent handoff / delegation is a different label. The file is `library/data-eng/recognized/agents.md`. Those labels keep their names.

## Not this term

A handoff packet asks the data-product Supervisor for one decision. A shift handoff only carries queue status across a rotation boundary.

## Source

On-call practice: the outgoing shift tells the incoming shift what is open. The cross-team record keeps the name handoff packet. The file is `library/in-force/handoff-packet.md`.
