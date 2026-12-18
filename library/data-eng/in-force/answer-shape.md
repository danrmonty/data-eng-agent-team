---
id: answer-shape
label: answer shape
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes: []
---

# answer shape

## Definition

A structured output is a response that must match a declared schema. For a metric answer, the schema is the fields a consumer needs in order to know which number they were given.

## Scope in this org

Every natural-language reply includes the line “Results current as of [timestamp].” The timestamp is the query run time. A metric answer also states value, metric id, grain, window, freshness, and a lineage pointer. The pointer is the lineage record the transform worker wrote when the table landed. It is for the question asker. It shows how that number was derived, and it lets the full response be triaged later. The owner does not approve the pointer. The agent does not invent one. Citing that record is `skills/cite-record.md`. Binding the metric before these fields is `skills/bind-metric.md`. A missing field, or a missing “Results current as of” line, is a refusal, not a partial answer. An insight block is outside this shape.

If more than one KPI fits, the agent prompts the asker to choose one. The prompt names the candidate metric ids. The agent does not emit a number, and it does not page the owner.

When the asker has one metric and the requested window’s stamp is fresh, the agent states that metric’s six fields. The agent also states the “Results current as of” line.

When the requested window’s stamp is stale, or the window is outside its SLO, the agent does not emit that window’s value. The agent tells the asker which window is stale. The agent offers the latest window of the same grain whose stamp says fresh. The agent states that window’s number in the same six fields. The fields include its lineage pointer. That number is the answer for the offered window. It is not a second number for the stale window. If no window of that grain has a fresh stamp, the agent names the stale window and does not invent a number. The reply includes “Results current as of” the query run time.

If the asker then asks to see the stale window anyway, the agent emits that window’s value in the six fields. The reply includes a note that the result has a delay as of the freshness stamp’s watermark. That watermark is not the query-run timestamp. The reply also includes “Results current as of” the query run time.

The agent sends the stale notice to the asker. The agent does not page the owner once per request. Requests for the same stale window are one blackboard record, the delay catalog. The record stores the count of requests handled, including a request shown after the asker asked to see the stale window. The Supervisor notifies the owner when the record opens. The natural-language agent does not notify the owner. A later request for that same window increments the count. The Supervisor does not send another notice.

## Not this term

Structured output is the general agent technique. This shape is the local schema.

## Source

Structured outputs in tool-using agents. The field list is local.
