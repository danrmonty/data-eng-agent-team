# tickets

Recognized ticket classes. Each one is a handoff packet or a service request. None of them adds a seat. The classifier is `library/support/in-force/queue-class.md`.

## Data incident

id: oc-data-incident
status: recognized
source_terms:
  - "Data incident"

A data incident is an incident whose harmed thing is data: freshness, volume, a schema, or a wrong number.

The queue class is incident. Command stays with the Reliability Engineer. This queue attaches the ticket or writes a handoff packet.

Source: Data-reliability incident practice.

## Freshness breach

id: oc-freshness-breach
status: recognized
source_terms:
  - "Freshness breach"

A freshness breach means data is older than its SLO allows.

The handoff class is freshness. The serving worker stamps. This queue does not stamp and does not widen the SLO.

Source: Freshness monitoring. The product file is `library/data-eng/in-force/service-level.md`.

## Volume anomaly

id: oc-volume-anomaly
status: recognized
source_terms:
  - "Volume anomaly"

A volume anomaly is a count of rows or events outside the expected band.

The handoff class is pipeline or data defect, after T2 cites the monitor record. A volume anomaly does not rewrite a served snapshot. The product file is `library/data-eng/in-force/distribution-monitor.md`.

Source: Volume monitoring.

## Downstream impact / lineage

id: oc-downstream-impact-lineage
status: recognized
redirect: lineage
source_terms:
  - "Downstream impact / lineage"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/lineage.md`. T2 may cite the record and does not write it.

Source: the support term list. The definition is the lineage note.

## Consumer notification

id: oc-consumer-notification
status: recognized
redirect: gold-promotion
source_terms:
  - "Consumer notification"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/gold-promotion.md`. A note to the asker is ticket status. A request to notify a department of a new promise is a handoff packet of class consumer commitment. This queue does not send the version announcement.

Source: the support term list. The definition is the gold-promotion note.

## Data quality ticket

id: oc-data-quality-ticket
status: recognized
source_terms:
  - "Data quality ticket"

A data quality ticket says the data is incomplete, wrong, duplicated, invalid, inconsistent, or late.

The handoff class is data defect. The six quality dimensions stay the product quality worker's checks. This queue does not change those checks.

Source: Data-quality operations. The product file is `library/data-eng/in-force/quality-dimensions.md`.

## Access request

id: oc-access-request
status: recognized
source_terms:
  - "Access request"

An access request asks for a principal to read or use data.

When the membership runbook's checks pass, the class is a service request and the act is fulfillment. When the rule does not match, the class becomes a handoff packet of class consumer commitment after T2 cites the commitment. The files are `library/data-eng/in-force/access-group.md` and `library/in-force/fulfillment.md`.

Source: Access-request practice.

## Query performance ticket

id: oc-query-performance-ticket
status: recognized
source_terms:
  - "Query performance ticket"

A query performance ticket says a query is slow or costly.

T2 may cite the catalog entry and the FinOps quota record. The handoff class is pipeline or FinOps quota. This queue does not rewrite SQL and does not raise the quota.

Source: Warehouse-operations practice. Quota rules are `library/data-eng/in-force/finops.md`.

## Backfill request

id: oc-backfill-request
status: recognized
redirect: remediation-worker
source_terms:
  - "Backfill request"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/remediation-worker.md`. On this queue the class is pipeline. This queue does not load `skills/plan-replay.md` and does not run the replay.

Source: the support term list. The definition is the remediation-worker note.

## Schema change request

id: oc-schema-change-request
status: recognized
redirect: schema-evolution
source_terms:
  - "Schema change request"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/schema-evolution.md`. An empty namespace is a data space and can be a service request. The file is `library/data-eng/in-force/data-space.md`. A table, a contract, or a change a consumer will see is a handoff packet of class schema change. This queue does not apply the registry.

Source: the support term list. The definition is the schema-evolution note.
