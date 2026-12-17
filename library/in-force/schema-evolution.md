---
id: schema-evolution
label: schema evolution
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Schema Evolution"
distinguishes: []
---

# schema evolution

## Definition

Schema evolution is a controlled change to a schema: adding a field, narrowing a type, or removing one, under compatibility rules. A registry usually classifies the change as backward, forward, or full compatible.

## Scope in this org

The Architect proposes a schema evolution. The owner approves it on a human gate. The packet names the execution. The Architect does not deploy it.

While a halt is in force, the execution is a registry apply. The Release worker updates the schema registry. The halt stays in force. The worker does not register a catalog entry. The Metric Steward does not send the version announcement. Published metrics keep the last good version and a stale or halted freshness stamp. No agent rewrites the grain in place.

Outside a halt, a schema change that consumers will see is a gold promotion. That execution registers a catalog entry. The schema apply for that published version is a step of the release. The Metric Steward sends the version announcement after that execution. The file is `library/in-force/gold-promotion.md`.

## Not this term

Schema-on-read versus schema-on-write is when the schema is enforced. Evolution is the change itself.

## Source

Schema-registry compatibility practice (Avro, Protobuf, and table-format schema evolution).
