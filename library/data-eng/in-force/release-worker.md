---
id: release-worker
label: Release worker
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Pre-deployment CI checks on data pipelines"
  - "Gradual enforcement (warn → fail)"
distinguishes: []
---

# Release worker

## Definition

Pre-deployment checks run the contract tests before a pipeline is promoted. Gradual enforcement starts a new check as a warning and later fails the job, so a rule can be installed without a surprise outage. Both are release practices, not modeling practices.

## Scope in this org

The Release worker runs those checks. Only that worker holds the production promotion tool, and only that worker applies the schema registry.

After the gold-promotion human gate, this worker executes the release. In that execution it applies the approved schema to the schema registry and registers the catalog entry. The Metric Steward sends the version announcement after that execution. The Release worker does not send the announcement.

While a halt is in force, a schema-evolution approval names a registry apply. The file is `library/data-eng/in-force/schema-evolution.md`. This worker updates the schema registry. The halt stays in force. This worker does not register a catalog entry for that approval. The Metric Steward does not announce it.

During an incident, the Reliability Engineer orders the halt, and this worker stops gold promotion. That stop uses the promotion tool this worker already holds. When the error budget is exhausted, this worker does not execute a new gold promotion. The effect of that halt is in `library/data-eng/in-force/gold-promotion.md`. Warn-then-fail does not apply to a number that can move while marked fresh. That case stays fail-closed.

## Not this term

Gold promotion is the gate. The Release worker is the performer after the gate. The version announcement is not this worker’s act. The freshness stamp is not this worker’s act. Stopping gold promotion during an incident is this worker’s act on the Reliability Engineer’s order. A unit that does not match the decision record does not come to this worker.

## Source

CI for data pipelines, and gradual rollout of data-quality rules.
