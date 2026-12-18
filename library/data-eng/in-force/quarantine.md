---
id: quarantine
label: quarantine
status: in-force
aliases:
  - dead-letter queue
  - dead letter queue
  - Quarantine / dead-letter handling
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

The support term list names Quarantine / dead-letter handling. That bullet is recorded in `library/support/recognized/reliability.md`. It does not define a second store. Lookup opens this file. A support ticket that asks for the quarantine reason closes when T2 cites that reason. A ticket that asks to drain the store, replay a row, or change disposition is a handoff packet. The support queue does not drain the store and does not decide disposition.

Ingestion, the quality worker, and the remediation worker can quarantine. Unattended remediation includes quarantine and does not include imputation. A quarantined slice that drops out of a denominator while the freshness stamp still says fresh is a playback break. The Reliability Engineer decides disposition from a written playbook. That playbook is `library/data-eng/in-force/remediation-worker.md`. The remediation worker drains the store only as that playbook says. A replay into a published surface comes to the owner as a human gate. The Reliability Engineer writes that playbook.

## Not this term

A dead-letter queue is the transport form. A quarantine table is the analytical form. Rejection of a design proposal is a different word. Ingestion and the quality worker do not drain the store and do not decide disposition. A support ticket about quarantine does not drain the store. Citing the reason closes the ticket. A request to drain or to change disposition is a handoff packet.

## Source

Data-quality operations and message-queue dead-letter practice.
