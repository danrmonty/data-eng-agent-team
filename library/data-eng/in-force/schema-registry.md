---
id: schema-registry
label: schema registry
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Schema Registry"
  - "Schema registries with compatibility checks"
distinguishes: []
---

# schema registry

## Definition

A schema registry stores versioned schemas and checks whether a new version is compatible with readers and writers already in production. Confluent’s registry is the usual reference. Table formats embed a related idea in their own schema logs.

## Scope in this org

The Architect proposes registry changes and does not apply them. The owner approves a schema evolution. The packet names the execution. While a halt is in force, that execution is a registry apply. The Release worker updates the schema registry. The halt stays in force. The worker does not register a catalog entry. The contract reviewer does not apply the registry. A gold promotion is the execution that also registers the catalog entry. The file is `library/data-eng/in-force/gold-promotion.md`.

## Not this term

A data contract can point at a registry subject. The registry is not the contract’s owner.

## Source

Confluent Schema Registry and the same pattern in other registries: versioned schemas and compatibility checks.
