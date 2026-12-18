---
id: test-worker
label: Test worker
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Testing as a first-class practice (schema, data, and business logic tests)"
distinguishes: []
---

# Test worker

## Definition

Analytics engineering treats tests as part of the model. The tests are schema tests, data tests, and business-logic tests. The tests are versioned with the SQL. The dbt test types are the usual reference.

## Scope in this org

One test worker runs beside each transform worker, on that worker’s table. The tests are the contract clauses on the decision record. Replacing a uniqueness check with a weaker one is a unit that does not match the decision record. That mismatch is one unit repair. The file is `library/data-eng/in-force/unit-repair.md`. The debate stays closed.

## Not this term

A quality gate runs a test inside the pipeline DAG. The test worker writes the test. When the gate fires, the remediation worker fails that task. A task that does not need it keeps running.

## Source

dbt and analytics-engineering practice: schema, data, and business-logic tests.
