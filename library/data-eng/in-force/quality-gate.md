---
id: quality-gate
label: quality gate
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Quality gates in orchestration (fail DAG on threshold breach)"
distinguishes: []
---

# quality gate

## Definition

A quality gate stops a task in the pipeline DAG when a check crosses a threshold. Bad data does not load. An alert alone is not the result. The remediation worker fails the task whose check failed. A downstream task that needs that task does not run. A task that does not need it keeps running. The words are pipeline DAG. This act is not an agent DAG.

## Scope in this org

The Platform Engineer puts gates on the pipeline DAG. When a gate fires, the remediation worker fails the task whose check failed. A gate that only warns is gradual enforcement’s first step, not the steady state for a published surface.

## Not this term

A playback condition is a test the design must carry. A quality gate is that test installed on one task in the pipeline DAG. Unqualified DAG is not this term. An agent DAG is not this term.

## Source

DataOps and orchestration practice: fail the job on a broken data check.
