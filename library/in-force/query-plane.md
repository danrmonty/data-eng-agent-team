---
id: query-plane
label: query plane
status: in-force
aliases: []
retired_aliases:
  - read plane
  - read-plane
  - serve plane
  - serve-plane
source_terms: []
distinguishes:
  - freshness-stamp
  - serving-worker
  - guardrail
---

# Query plane

## Definition

The set of agent tools that can run queries and must not write data or metadata. Guardrails for query safety in current practice are read-only database tools, a cost limit, and a row limit.

## Scope in this org

Report workers, natural-language data agents, and insight workers are the query plane. Their database tools are read-only. The delay catalog is a blackboard record. It is not a database write. The Supervisor notifies the owner when that record opens. A query-plane worker does not notify the owner. They read the metric store, gold-layer surfaces, the glossary in the metric store, and released contracts. They do not see credentials, unreleased transforms, draft contracts, or production write tools.

The serving worker is not on the query plane. Its production writes are the serving refresh and the freshness stamp. There is no “serve plane” and no “read plane.” Those labels are retired.

## Not this term

- Freshness stamp is the metadata write reserved to the serving worker.
- Tool permissioning is the general rule that each worker’s tools match its duties.
- A warehouse write is a table mutation.

## Source

Read-only query guardrails as used for text-to-SQL agents (cost limit, row limit, read-only connection). The plane name is local.
