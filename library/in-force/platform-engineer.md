---
id: platform-engineer
label: Platform Engineer
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes: []
---

# Platform Engineer

## Definition

The person or agent accountable for the run of transformations on shared compute: orchestration, placement, and maintenance. Distinct from the engineer who designs the grain.

## Scope in this org

Owns pipeline DAGs, retries, and quality gates on the pipeline DAG, plus placement, partitioning, clustering, compaction, vacuum, statistics, and FinOps quotas. When a gate fires, the remediation worker fails the task whose check failed. A downstream task that needs that task does not run. A task that does not need it keeps running. The words are pipeline DAG. This act is not an agent DAG. Does not command an incident. Does not change allowed lateness.

## Not this term

The self-serve platform is the shared substrate. This seat places domain work on it and does not rebuild it.

## Source

Local seat. Platform engineering for data is the usual name when a team operates the shared analytics substrate.
