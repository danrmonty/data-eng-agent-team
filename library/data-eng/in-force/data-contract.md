---
id: data-contract
label: data contract
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Data Contracts"
  - "Data Contracts as Code"
  - "Data Product Contracts"
  - "Data contracts with embedded quality rules"
distinguishes: []
---

# data contract

## Definition

A data contract is the agreed schema, semantics, and quality checks between a producer and a consumer, preferably stored as code and versioned. Breaking it is an explicit change, not a surprise column.

## Scope in this org

The Architect writes contracts onto the blackboard. Tests on the decision record are the contract clauses. A weaker test fails review. The natural-language agent retrieves released contracts only. It does not retrieve a draft. A draft contract is visible only to a preview audience during a phased rollout. The data product owner approves the release. The Release worker executes it. The rollout ends when that execution finishes.

## Not this term

A consumer commitment is the promise to a department. The contract is the technical shape of what was promised. Schema evolution is how the contract changes.

## Source

Data contracts as code, as practiced in recent data-platform engineering (schema plus quality rules in version control).
