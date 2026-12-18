---
id: service-level
label: SLO
status: in-force
aliases:
  - service level objective
  - error budget
  - SLI
  - data SLO
  - SLO / SLI
  - Data SLO (freshness, volume, completeness)
  - Burn-rate alerting
retired_aliases:
  - SLA
source_terms:
  - Data SLOs / SLAs / error budgets
  - Freshness SLAs
  - SLA/SLO Definitions for Data Products
  - Data quality SLAs / SLOs tied to data products
  - SLA Monitoring
distinguishes:
  - consumer-commitment
  - freshness-stamp
  - promise-change
---

# SLO

## Definition

SLO means service level objective. An SLO is the numeric target that the team uses to meet an agreement. An example is freshness within a stated interval. SLI means service level indicator. An SLI is the measurement. The SLO is the target on that measurement. An error budget is the allowed shortfall against the SLO over a window.

SLA means service level agreement. An SLA is the agreement with a consumer. In this organization that agreement is a consumer commitment. Do not use SLA as a synonym of SLO.

## Scope in this org

The data product owner sets freshness, volume, and availability SLOs. The owner also sets the error-budget policy. A change to an SLO or an error budget is a promise change. That rule still holds when the change is proposed so that a model can pass playback.

The support term list names SLO / SLI and Data SLO (freshness, volume, completeness). Those bullets are recorded in `library/support/recognized/reliability.md`. They do not define a second target. Lookup opens this file. Completeness on that support bullet is the quality dimension in `library/data-eng/in-force/quality-dimensions.md`. It is not a fourth SLO. A ticket that reports a breach is a handoff packet. The support queue does not edit the SLO.

The source list uses “Freshness SLA”. Read that phrase as a freshness SLO. Read it as an external agreement only when a consumer commitment adopts that number.

The owner holds the error-budget policy. When the error budget is exhausted, the Reliability Engineer orders the halt in `library/data-eng/in-force/gold-promotion.md` and pages the owner. Widening the budget, or changing the SLO, comes to the owner. The support term list uses this same name. That bullet is not a second budget. It is recorded in `library/support/recognized/reliability.md`. Lookup of either spelling opens this file. The support queue does not spend, widen, or restate this budget. A support toil cap is not this number. An acknowledgment target is not an SLO. The file is `library/support/in-force/acknowledgment-target.md`.

A burn alert fires before a breach. The support term list names Burn-rate alerting. That bullet is recorded in `library/support/recognized/reliability.md`. It does not define a second alert. Lookup opens this file. The Reliability Engineer uses this alert. The support queue does not add a second burn alert and does not clear one. A near-real-time SLO and a daily SLO are separate. Do not halt a healthy grain to make the two speeds match.

## Not this term

- A consumer commitment is the named, versioned promise to another department.
- A freshness stamp is the mark on one surface. It is not the objective itself.
- SLA, as a synonym of SLO, is a retired label. The support source term Acknowledgment SLA is an acknowledgment target. The file is `library/support/in-force/acknowledgment-target.md`. It is not this SLO.
- An exhausted error budget orders the halt in `library/data-eng/in-force/gold-promotion.md`. Google SRE freezes change when a budget is spent. This org’s freeze is that halt.

## Source

Google SRE: service level indicators, objectives, agreements, and error budgets. The book is *Site Reliability Engineering* by Beyer, Jones, Petoff, and Murphy. That book uses a spent budget to freeze change. This org’s freeze is the halt of a new gold promotion.
