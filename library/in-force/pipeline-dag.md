---
id: pipeline-dag
label: pipeline DAG
status: in-force
aliases: []
retired_aliases:
  - DAG
source_terms:
  - "DAGs"
distinguishes: []
---

# pipeline DAG

## Definition

A directed acyclic graph has edges that run one way and no cycles. Workflow engines (Airflow, Dagster, Prefect) use this graph for tasks and their dependencies.

## Scope in this org

The Platform Engineer owns pipeline DAGs. When a quality gate fires, the remediation worker fails the task whose check failed. A downstream task that needs that task does not run. A task that does not need it keeps running. The words are pipeline DAG. An agent DAG, a graph of agent nodes, is a recognized framework choice and is not this term.

## Not this term

A unit of work is one task’s table. The pipeline DAG is the graph of those tasks. Failing one task does not fail a task that does not need it. Unqualified DAG is not this term.

## Source

Workflow orchestration as used by Airflow and its peers. The unqualified word is retired.
