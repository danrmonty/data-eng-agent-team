---
id: guardrail
label: guardrail
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Guardrails"
  - "Guardrails for Query Safety (Read-only, Cost Limits, Row Limits)"
distinguishes: []
---

# guardrail

## Definition

A guardrail is a constraint that blocks or shapes an agent output. Examples are a read-only connection, a maximum cost, a maximum number of rows, and a schema that the answer must match. A guardrail is not a substitute for a correct metric definition.

## Scope in this org

Query-plane workers run with read-only database tools, a cost limit, and a row limit. Row-level and column-level security stay on the platform. A guardrail does not let a worker stamp freshness or promote gold.

## Not this term

Tool permissioning chooses the tool. The guardrail bounds its use.

## Source

Query-safety practice for text-to-SQL agents.
