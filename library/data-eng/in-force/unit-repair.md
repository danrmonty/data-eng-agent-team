---
id: unit-repair
label: unit repair
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - send-back
  - unit-hold
  - rejection
---

# unit repair

## Definition

A repair sends one built unit back to the builder for a fix that stays inside the decision already recorded.

## Scope in this org

A unit repair is the first time a built unit does not match the decision record, when the mismatch can be repaired without a promise change. The Analytics Engineer records the mismatch. The Supervisor records the unit repair and does not review the SQL. The unit returns to the Analytics Engineer. The unit does not go to the Release worker on that pass. The debate stays closed. The Architect is not recalled.

The repair uses the non-prod authorization already recorded. The unit repair grants no new authorization.

One unit gets one unit repair. The next mismatch of that kind is a unit hold. The file is `library/data-eng/in-force/unit-hold.md`.

A promise change is not a unit repair. That packet goes to the owner. A quiet SQL edit does not change a promise.

## Not this term

- Send-back returns a design proposal before non-prod authorization. The debate is still open.
- Unit hold is the second mismatch. The unit leaves this revision.
- Rejection ends the proposal.
- Two transform workers assigned the same table are a voided spawn. The Analytics Engineer does not record that as a unit repair, and the Supervisor does not record a rejection.

## Source

Local term. It is the first-pass form of a fail-safe return. The default is that the unit does not advance.
