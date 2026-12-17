---
id: playback
label: playback
status: in-force
aliases:
  - playback record
retired_aliases: []
source_terms: []
distinguishes:
  - condition
  - structural-alternative
  - buildability
---

# Playback

## Definition

A structured rehearsal of a design against named scenarios, with a recorded outcome. Architecture evaluation methods (SEI ATAM) use scenarios the same way: a stimulus, a response, and whether the response is acceptable. Tabletop exercises in incident practice are the operational form.

## Scope in this org

After a structural alternative exists, the Metric Steward, the Platform Engineer, and the Reliability Engineer each play both logical models. They write in parallel. Each playback record is survive, survive-with-condition, or break.

- Steward plays the full consumption range and whether a second number can appear.
- Platform plays 10x and 100x of the baseline on volume, source count, and concurrent consumers. Those multiples are the demand the architecture has to handle whenever that demand arrives. Playback does not multiply cardinality. Changing cardinality is a different logical model. There is no doubling rate, and a missing date is not a send-back. A cliff inside 10x with no condition the team can implement now is a break. Accepting that cliff is a human gate, not a Supervisor choice. Shuffle-key cardinality and a high-cardinality partition stay on the cliff list when that load forces them. They are not a 10x change in the number of keys.
- Reliability injects the fault catalog. A number that moves while marked fresh is a break.

Buildability is a later record, filed by the Analytics Engineer on the revision only. It is not one of the three playback seats. The three seats are standing seats, not spawned workers.

A break blocks non-prod authorization. It does not by itself reject the proposal. A break that can be repaired without a promise change is one send-back. The next failure of that kind is a rejection. A promise change, or accepting a cliff, comes to the owner as one packet. The Supervisor does not reject that packet and does not authorize non-prod.

## Not this term

- The structural alternative is the second logical model. Playback judges both models.
- A fixture is a repeatable script. A playback is a judgment on one proposal.
- A condition is the only legal attachment to survive-with-condition.
- A doubling rate is not an input. Cardinality is not a 10x or 100x load.

## Source

Scenario-based architecture review (SEI ATAM) and incident tabletops. The three outcomes are local.
