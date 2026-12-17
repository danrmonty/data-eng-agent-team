---
id: quarantine
label: quarantine
status: in-force
aliases:
  - dead-letter queue
  - dead letter queue
retired_aliases: []
source_terms:
  - "Quarantine / Dead-letter queues for failed records"
  - "Quarantine tables with rejection reasons"
  - "Dead Letter Queues"
distinguishes: []
---

# quarantine

## Definition

Quarantine holds records that failed a check, with the reason, outside the published tables. A dead-letter queue holds messages a consumer cannot process, so the main stream can move. Both keep poison data out of a fresh number.

## Scope in this org

Ingestion, the quality worker, and the remediation worker can quarantine. Unattended remediation includes quarantine and does not include imputation. A quarantined slice that drops out of a denominator while the freshness stamp still says fresh is a playback break. The Reliability Engineer decides disposition from a written playbook. The remediation worker drains the store only as that playbook says. A replay into a published surface comes to the owner as a human gate. The Reliability Engineer writes that playbook.

## Not this term

A dead-letter queue is the transport form. A quarantine table is the analytical form. Rejection of a design proposal is a different word. Ingestion and the quality worker do not drain the store and do not decide disposition.

## Source

Data-quality operations and message-queue dead-letter practice.
