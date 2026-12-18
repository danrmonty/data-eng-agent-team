---
id: schema-evolution
label: schema evolution
status: in-force
aliases:
  - Schema drift
  - Schema change request
retired_aliases: []
source_terms:
  - "Schema Evolution"
distinguishes: []
---

# schema evolution

## Definition

Schema evolution is a controlled change to a schema: adding a field, narrowing a type, or removing one, under compatibility rules. A registry usually classifies the change as backward, forward, or full compatible.

Schema drift is an unplanned change in fields or types relative to the contract. In this org that change is handled as schema evolution.

## Scope in this org

The Architect proposes a schema evolution. The owner approves it on a human gate. The packet names the execution. The Architect does not deploy it.

The support term list names Schema drift and Schema change request. Those bullets are recorded in `library/support/recognized/reliability.md` and `library/support/recognized/tickets.md`. They do not define a second change. Lookup opens this file. On the support queue each one is a handoff packet of class schema change. The support queue does not apply the registry. An empty data space is not this change. The file is `library/data-eng/in-force/data-space.md`.

While a halt is in force, the execution is a registry apply. The Release worker updates the schema registry. The halt stays in force. The worker does not register a catalog entry. The Metric Steward does not send the version announcement. Published metrics keep the last good version and a stale or halted freshness stamp. No agent rewrites the grain in place.

Outside a halt, a schema change that consumers will see is a gold promotion. That execution registers a catalog entry. The schema apply for that published version is a step of the release. The Metric Steward sends the version announcement after that execution. The file is `library/data-eng/in-force/gold-promotion.md`.

## Not this term

Schema-on-read versus schema-on-write is when the schema is enforced. Evolution is the change itself. An empty data space is not this change. The file is `library/data-eng/in-force/data-space.md`.

## Source

Schema-registry compatibility practice (Avro, Protobuf, and table-format schema evolution).
