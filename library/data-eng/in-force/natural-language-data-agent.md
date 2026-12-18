---
id: natural-language-data-agent
label: natural-language data agent
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Data agents"
  - "Metric-aware Query Generation"
  - "Ontology-guided Query Generation"
  - "RAG over Data Catalogs and Documentation"
distinguishes:
  - "text-to-sql"
  - "answer-shape"
  - "query-plane"
---

# natural-language data agent

## Definition

A data agent answers questions with tool calls over data. The agent does not invent a figure. Metric-aware generation uses governed metrics. Ontology-guided generation uses a declared vocabulary. Retrieval over a catalog grounds the agent in documented tables and definitions.

## Scope in this org

Many of these agents run, one per question, on the query plane, under the Metric Steward. They read released contracts only. They do not read a draft contract, including when the asker is in a preview audience. The agent reads the lineage pointer the transform worker wrote. The agent does not invent a calculation or a lineage pointer. The cite procedure is `skills/cite-record.md`.

If more than one KPI fits, the agent prompts the asker to choose one and does not emit a number. The procedure is `skills/bind-metric.md`. That prompt is not a human gate. When the agent withholds a number, it writes the refusal record in `library/data-eng/in-force/query-plane.md`. The record names one reason and carries no value.

When the asker has one metric, the agent uses the answer shape in `answer-shape.md`. A fresh stamp produces the six fields. A stale stamp produces the stale-window notice. If the asker then asks to see that stale window anyway, the agent shows it with the delay note in that file. The agent writes the delay catalog. The Supervisor notifies the owner once when that record opens. The agent does not notify the owner. A later request for that window increments the count.

## Not this term

Text-to-SQL is the query technique. The answer shape is the required output. An insight worker is a different worker.

## Source

Current data-agent practice: tool-using text-to-SQL with retrieval over documentation and a metric layer.
