# Resolve a label

Before a plan, a blackboard record, a prompt, or a tool call, load this skill. Every seat loads it.

Do these steps in order.

1. Look up the label, the alias, the source term, or the retired label in `library/registry.md` and in `library/support/registry.md`.
2. If both registries hit the same file, open that file. That file is the only meaning. Error budget, SLO, SLI, SLO / SLI, and data SLO open `library/data-eng/in-force/service-level.md`. Incident commander opens `library/data-eng/in-force/incident-commander.md`. Runbook opens `library/support/in-force/runbook.md`. Playbook, Auto-remediation, Backfill, and Backfill request open `library/data-eng/in-force/remediation-worker.md`. Quarantine / dead-letter handling opens `library/data-eng/in-force/quarantine.md`. Schema drift and Schema change request open `library/data-eng/in-force/schema-evolution.md`. Version announcement, Consumer notification, and Status page open `library/data-eng/in-force/gold-promotion.md`. Severity levels open `library/support/in-force/escalation-path.md`. Tier 0 opens `library/data-eng/in-force/query-plane.md`. Tier 3 opens `library/in-force/handoff-packet.md`. Single point of contact opens `library/in-force/star-topology.md`. Knowledge base opens `library/support/in-force/support-tier.md`. Burn-rate alerting opens `library/data-eng/in-force/service-level.md`. Downstream impact / lineage opens `library/data-eng/in-force/lineage.md`. Change management opens `library/support/in-force/administration-decision.md`.
3. If both registries hit and the file paths differ, stop. Record the two paths on the blackboard. That pair is not decided. Do not invent a third meaning.
4. If the status is `retired`, open `library/retired-labels.md`. Write the preferred label. Record the replacement on the decision record.
5. If the status is `in-force` or `recognized`, open that file. For a recognized term, read the entry under its heading.
6. If the task input uses a retired label, replace it with the preferred label. Record the replacement on the decision record.
7. Load every in-force term that the task will write down.
8. If one word can name more than one preferred label, stop. Those words include `gold`, `close`, `model`, `write`, `checkpoint`, `DAG`, and `the five`. Use one preferred label from `library/retired-labels.md`.
9. The source term Handoff means shift handoff. Write shift handoff. Record the replacement. Continue. The file is `library/support/in-force/shift-handoff.md`. The labels handoff packet and Agent handoff / delegation keep those names.
10. The source term Acknowledgment SLA means acknowledgment target. Write acknowledgment target. Record the replacement. Continue. The file is `library/support/in-force/acknowledgment-target.md`. The retired label SLA, standing alone, opens `library/retired-labels.md`. It is a consumer commitment or an SLO.

A recognized term does not add a seat, a human gate, or a write.

A fixture fails if a versioned prompt contains a retired label.
