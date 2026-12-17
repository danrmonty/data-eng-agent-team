---
id: blackboard-record
label: blackboard record
status: in-force
aliases: []
retired_aliases:
  - write
source_terms: []
distinguishes:
  - warehouse-write
  - blackboard
  - decision-record
---

# Blackboard record

## Definition

An entry written onto the shared blackboard: a decision, a playback outcome, a contract version, a stamp policy, or an incident note. In the classical blackboard architecture, specialists write structured hypotheses to a common store. The write is to that store, not to the warehouse tables.

## Scope in this org

The Supervisor can write blackboard records and must not perform a warehouse write. Seats write their playback records and the decision record. “The Supervisor does not write” means no warehouse write. The authorization, the dissent, and open decisions are blackboard records, and the Supervisor writes those.

A delay catalog is the blackboard record for one stale requested window. The natural-language agent appends to that record. The append is not a warehouse write. The record stores the count of requests handled for that window. The Supervisor notifies the owner when the record opens. The natural-language agent does not notify the owner. A later request for the same window increments the count. The Supervisor does not send another notice.

A lineage record is the blackboard record the transform worker writes when its table lands. It is not a warehouse write. The Reliability Engineer reads it and does not write it. The natural-language agent reads the pointer and does not invent one.

A fixture result is the blackboard record the fixture worker writes. The Supervisor does not rewrite a failure into a pass.

A playback record is one of: survive, survive-with-condition, break. A note that the team will watch it is a break, not a record of survive.

## Not this term

- A warehouse write changes bronze, silver, gold, or a published surface.
- The decision record is the specific blackboard record that captures one debate’s outcome and dissent.
- Incident memory is the timeline of an incident, also stored on the blackboard.

## Source

Blackboard systems (Hayes-Roth): a shared working memory that specialists update. The ban on treating that update as a data-warehouse write is local.
