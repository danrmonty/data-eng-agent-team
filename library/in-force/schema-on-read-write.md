---
id: schema-on-read-write
label: schema-on-read and schema-on-write
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Schema-on-Read vs Schema-on-Write"
distinguishes: []
---

# schema-on-read and schema-on-write

## Definition

Schema-on-write validates data against a schema when it is stored. Schema-on-read applies a schema when it is queried, and can store bytes that do not yet match. Lakehouse practice often lands raw files schema-on-read and enforces a schema at the curated layer.

## Scope in this org

Bronze can be schema-on-read. Silver and the gold layer are schema-on-write under a data contract. Agents do not move a published surface back to schema-on-read to accept a broken file.

## Not this term

Schema validation is the check. Schema evolution is a change to the schema that the check uses.

## Source

Data-lake and warehouse practice: schema-on-read versus schema-on-write.
