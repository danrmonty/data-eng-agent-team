---
id: pure-task
label: pure task
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Pure tasks / pure functions (no side effects)"
distinguishes: []
---

# pure task

## Definition

A pure function’s outputs depend only on its inputs. A pure task in a pipeline writes its declared output. It does not silently update another table. It does not send a message. It does not read a clock to change the result.

## Scope in this org

Transform tasks are pure in that sense. The transform worker writes the lineage record on the blackboard when its table lands. That record is an explicit side effect, and it is not a warehouse write. A freshness stamp and a quarantine stay side effects of other workers. They are not hidden inside the transform.

## Not this term

Idempotency is about reruns. Purity is about not having extra effects.

## Source

Functional programming, applied by Beauchemin to data tasks.
