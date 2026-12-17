---
id: condition
label: condition
status: in-force
aliases:
  - survive with condition
retired_aliases: []
source_terms: []
distinguishes:
  - promise-change
  - playback
---

# Condition

## Definition

An extra test that must pass for a design to count as acceptable, attached to a “survive with condition” playback record. In engineering review, a condition is an objective check, not a promise to pay attention later.

## Scope in this org

A condition is a test or a contract clause. It is not an SLO, not an error budget, not a grain, not a metric definition, and not permission to move a served snapshot. Those are promise changes and human gates.

A note that the team will watch it is a break, not a condition. A larger cluster is a condition only when the logical model stays correct at that size. The Architect folds in every condition that keeps the model fail-closed. Two conditions that contradict are a promise change. The Supervisor does not fold both in and does not author a third logical model.

## Not this term

- A promise change alters a standing commitment and goes to the data product owner.
- Break means the playback failed. It does not become a soft condition.

## Source

Local narrowing of a design-review condition. The exclusion of “we will watch it” matches the ordinary meaning of an acceptance criterion.
