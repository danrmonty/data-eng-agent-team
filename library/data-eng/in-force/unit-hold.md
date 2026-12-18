---
id: unit-hold
label: unit hold
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - unit-repair
  - rejection
  - send-back
---

# unit hold

## Definition

A hold stops one piece of work from going forward. The rest of the batch that already passed stays in line.

## Scope in this org

A unit hold is the second first-pass mismatch of one unit, after one unit repair, when the mismatch can still be repaired without a promise change. The Supervisor records the unit hold. The Analytics Engineer has recorded the mismatch. The unit does not go to the Release worker. The unit is not returned for a third repair. The debate stays closed.

A sibling unit that matches the decision record stays with the Release worker. The hold does not pull that sibling back. The non-prod authorization stays in force for the units that match. The gold-promotion packet names the held unit and lists the siblings that still match.

A promise change is not a unit hold. That packet goes to the owner.

## Not this term

- Unit repair is the first mismatch of that unit. The file is `library/data-eng/in-force/unit-repair.md`.
- Rejection ends the proposal. A unit hold leaves the proposal open for the units that match.
- Send-back returns a design proposal to the Architect. A unit hold happens after non-prod authorization, and the debate stays closed.
- A voided spawn, when two transform workers are assigned the same table, is the Analytics Engineer refusing the assignment. It is not a unit hold and it is not a rejection.

## Source

Local term. The blast radius follows the pipeline rule that an independent task keeps running.
