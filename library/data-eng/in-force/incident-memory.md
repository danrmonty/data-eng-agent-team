---
id: incident-memory
label: incident memory
status: in-force
aliases: []
retired_aliases:
  - episodic memory
source_terms:
  - Episodic memory
distinguishes:
  - blackboard
  - agent-memory
---

# Incident memory

## Definition

Episodic memory, in cognitive science and in agent architectures, is a record of specific past episodes, as distinct from semantic memory of general facts. Agent frameworks often keep that record private to one agent.

## Scope in this org

Incident memory is the shared timeline of a data incident. The incident commander writes it on the blackboard. Incident memory also holds the test or contract clause that the incident became. It is team memory. It is not a private diary.

The retired label “episodic memory” can appear in the source list. In this organization, write incident memory. Do not treat incident memory as hidden agent state.

After the incident, the Analytics Engineer assigns a test worker to write the regression test and reviews it against the clause named in that memory.

## Not this term

- Short-term memory is the in-flight task.
- The blackboard is the whole shared store. Incident memory is one class of record on it.
- A fixture is a scripted check, not the narrative of an outage.

## Source

Episodic versus semantic memory (Tulving). Agent architectures reuse the pair. The decision to store incident episodes on the shared blackboard is local.
