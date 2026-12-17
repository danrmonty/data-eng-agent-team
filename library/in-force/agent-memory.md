---
id: agent-memory
label: agent memory
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Agent memory (short-term vs long-term)"
  - "Short-term memory (conversation buffer)"
  - "Long-term memory"
distinguishes:
  - "blackboard"
  - "incident-memory"
---

# agent memory

## Definition

Short-term memory is the context of the current task, often a conversation buffer. Long-term memory is state that survives the task: a database, a vector store, or a blackboard. The pair is the usual split in agent designs.

## Scope in this org

Short-term memory is the in-flight task. Long-term memory for the team is the blackboard. A private vector diary is not the system of record. Incident memory is one class of long-term record, and it is shared.

## Not this term

Retrieval over a catalog is a read of long-term documentation. It is not a write to memory.

## Source

Agent architectures: short-term versus long-term memory. The assignment of long-term memory to the blackboard is local.
