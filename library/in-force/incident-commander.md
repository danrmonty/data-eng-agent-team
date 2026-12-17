---
id: incident-commander
label: incident commander
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Pipeline and data incident response"
  - "On-call practices for data systems"
distinguishes: []
---

# incident commander

## Definition

Incident response is the practiced loop from detection through containment, diagnosis, repair, and a written timeline. On-call is the rota that makes a named party answer. An incident commander is the single person directing that response.

## Scope in this org

The Reliability Engineer is the incident commander. Workers take incident orders from that seat. During an incident, the commander orders the halt in `library/in-force/gold-promotion.md`. The Release worker stops gold promotion. The serving worker stamps the affected surface stale or halted. The Metric Steward does not halt gold promotion. The command does not waive a human gate. The owner joins when the error budget or an executive surface is involved. When the error budget is exhausted, the commander orders that halt and pages the owner.

## Not this term

Unity of command says there is not a second commander. A human gate is still the owner's.

## Source

Incident command as in FEMA ICS, applied to data incidents. On-call practice as in SRE.
