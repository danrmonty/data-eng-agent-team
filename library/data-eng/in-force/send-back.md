---
id: send-back
label: send-back
status: in-force
aliases: []
retired_aliases:
  - process close
source_terms: []
distinguishes:
  - non-prod-authorization
  - rejection
  - unit-repair
  - unit-hold
---

# Send-back

## Definition

A send-back returns a design proposal to its author before non-prod authorization. The return happens for one of three reasons. A required input is missing. An input is not yet a falsifiable claim. A design break can be repaired without a promise change. A send-back is a branch in the workflow. It is not permission to build.

## Scope in this org

The Supervisor sends a proposal back in any of these cases:

- An item in the question set is open.
- An assumption is only a preference.
- A playback record is missing after the timeout.
- A playback break or a buildability break that can be repaired without a promise change.
- An alternative that does not change grain, time handling, integration structure, or consumption surface.

The author gets one send-back for an incomplete ledger. The author also gets one send-back for an alternative that does not change grain, time handling, integration structure, or consumption surface. The author gets one send-back for a repairable break. The next failure of that kind is a rejection. A promise change, or accepting a cliff, is not a send-back. That packet goes to the owner.

A send-back grants no new authorization. It authorizes no implementation in non-prod or in production. Do not call this act a close.

A built unit that does not match the decision record is a unit repair. The file is `library/data-eng/in-force/unit-repair.md`.

## Not this term

- Non-prod authorization permits implementation in non-prod.
- Rejection discards the proposal.
- A human gate is a decision for the data product owner. It is not a return for a missing field.
- A missing doubling rate is not a send-back. The growth playback has no date.
- Unit repair is the first mismatch of a built unit. Unit hold is the second. The debate stays closed for both. The files are `library/data-eng/in-force/unit-repair.md` and `library/data-eng/in-force/unit-hold.md`.

## Source

Local term. The behavior follows fail-safe defaults from Saltzer and Schroeder. The default is no permission. A missing check does not grant access. Conditional branching is the workflow form of the same idea.
