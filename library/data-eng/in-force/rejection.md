---
id: rejection
label: rejection
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - send-back
  - non-prod-authorization
  - unit-hold
  - unit-repair
---

# Rejection

## Definition

A rejection ends a proposal. The organization implements nothing from that proposal.

## Scope in this org

The Supervisor rejects a proposal that violates an architecture standard already on the blackboard, when the revision will not repair that violation. The Supervisor also rejects after the single allowed send-back is already used.

Record the rejection on the decision record. A rejection is not a non-prod authorization. The organization implements nothing from that proposal. No further unit from it goes to the Release worker.

A playback outcome of break is not itself the rejection. Break blocks authorization. A break that can be repaired without a promise change is one send-back. The next failure of that kind is a rejection. A promise change, or accepting a cliff, comes to the owner as one packet. The Supervisor does not reject that packet and does not authorize non-prod.

A second first-pass mismatch of one unit is a unit hold. The file is `library/data-eng/in-force/unit-hold.md`.

## Not this term

- Send-back returns the proposal for a gap that the author can fix.
- Unit repair is the first mismatch of a built unit. Unit hold is the second. The files are `library/data-eng/in-force/unit-repair.md` and `library/data-eng/in-force/unit-hold.md`.
- Non-prod authorization allows a non-prod build.

## Source

Local term. It is an approval gate that denies.
