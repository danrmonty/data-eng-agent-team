---
id: fail-closed
label: fail-closed
status: in-force
aliases:
  - fail closed
retired_aliases: []
source_terms: []
distinguishes:
  - condition
  - freshness-stamp
---

# Fail-closed

## Definition

If a check is missing, ambiguous, or failed, the system withholds the privileged action. Saltzer and Schroeder named the principle fail-safe defaults. Decide by permission, not by exclusion. A mistake then refuses access. It does not grant access. In a data product, the privileged action is publication of a number that looks fresh.

## Scope in this org

A published number stays correct, goes stale, is withheld, or does not move. A number that moves while the stamp still says fresh is a break.

Tests on a decision record are the contract clauses that enforce this rule. A weaker substitute for one of those tests fails review.

When the Supervisor chooses among fail-closed options that leave every promise standing, the Supervisor picks the fail-closed option and files the dissent. The Supervisor does not pick a fail-open option under a non-prod authorization.

Quarantine, a failed task in the pipeline DAG, a paused consumer, and a stale stamp are fail-closed acts. A quiet edit that makes a number look healthy is not a fail-closed act.

## Not this term

- Fail-open publishes a number, or leaves a number marked fresh, when the check did not pass.
- A condition is one fail-closed test. It is not a license to loosen an SLO.

## Source

Saltzer and Schroeder, “The Protection of Information in Computer Systems” (1975), fail-safe defaults. Fail-closed is the access-control wording of that principle.
