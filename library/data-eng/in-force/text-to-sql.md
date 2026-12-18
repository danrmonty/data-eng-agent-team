---
id: text-to-sql
label: text-to-SQL
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Text-to-SQL"
  - "Natural Language to SQL (Text-to-SQL)"
  - "Query Generation (Natural Language to SQL)"
  - "Query Generation"
distinguishes: []
---

# text-to-SQL

## Definition

Text-to-SQL maps a natural-language question to a database query. Research systems treat schema linking, intent, and ambiguity as separate steps. A query that cannot be tied to a governed metric is a failure, not a creative answer.

## Scope in this org

The natural-language worker uses metric-aware, ontology-guided text-to-SQL. Schema linking that fails at a stated scale is a Platform playback cliff, not a reason to invent SQL.

## Not this term

Semantic parsing is the linguistic form of the same mapping. Intent classification chooses what kind of question it is before SQL is written.

## Source

Text-to-SQL research and production agents (schema linking, intent, execution against a real database).
