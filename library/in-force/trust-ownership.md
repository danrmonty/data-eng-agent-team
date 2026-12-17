---
id: trust-ownership
label: trust ownership
status: in-force
aliases: []
retired_aliases:
  - systems design
source_terms:
  - Shift from pipeline mechanics to systems design and trust ownership
  - Tactical vs strategic work disruption by AI
distinguishes:
  - data-product-owner
  - non-prod-authorization
---

# Trust ownership

## Definition

Accountability for whether a published number can be believed: its meaning, its grain, its freshness promise, and the decision to let consumers see a change. The industry note this org starts from is that AI takes tactical pipeline work and leaves systems judgment and trust with the accountable human.

## Scope in this org

The data product owner keeps trust ownership. Agents take tactical execution: drafts, runs, monitors, and first-pass review. “Systems design stays with the owner” is retired as a blanket sentence. The Architect drafts conceptual, logical, and physical design. The Supervisor can grant non-prod authorization for reversible, fail-closed choices that leave every promise standing. Promise changes stay with the owner.

Tactical work includes SQL, orchestration, stamps, quarantine, and playback. It does not include redefining a metric or moving a served snapshot.

## Not this term

- Non-prod authorization is a bounded build permission, not ownership of the number.
- Metric governance is the Steward’s custody of definitions under the owner’s gate.

## Source

The role-shift wording in the data-engineering term list, matched to the data-mesh split between domain accountability and platform execution.
