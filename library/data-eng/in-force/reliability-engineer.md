---
id: reliability-engineer
label: Reliability Engineer
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Data Reliability Engineering (DRE)"
  - "Reliability Engineering for Data Systems"
distinguishes:
  - "incident-commander"
  - "service-level"
---

# Reliability Engineer

## Definition

Data reliability engineering applies SRE practice to data: objectives, error budgets, monitoring of freshness, volume, and distribution, and an incident loop. It treats a wrong or stale number as a reliability failure.

## Scope in this org

This seat monitors, quarantines, holds incident command, and writes incident memory. It reads lineage when quality fails. It does not write the lineage record. This seat orders the halt in `library/data-eng/in-force/gold-promotion.md` when the error budget is exhausted and when it is incident commander. It pages the owner when the budget is exhausted. It spawns remediation only from written playbooks. The file is `library/data-eng/in-force/remediation-worker.md`. It decides quarantine disposition from a written playbook. The remediation worker drains the store only as that playbook says. A replay into a published surface comes to the owner. This seat does not drain the store. This seat does not hold the promotion tool and does not stamp. It does not order a halt of a healthy grain to match a lagging one.

## Not this term

The Platform Engineer maintains tables. The incident commander, during an incident, is this seat. The promotion tool, the freshness stamp, and draining the quarantine store are not this seat’s acts.

## Source

Data reliability engineering as an application of Google SRE practice to pipelines and data products.
