---
id: stream-checkpoint
label: stream checkpoint
status: in-force
aliases:
  - savepoint
retired_aliases:
  - checkpoint
source_terms:
  - "Checkpointing"
  - "Savepoints"
distinguishes: []
---

# stream checkpoint

## Definition

A stream checkpoint is a durable snapshot of operator state and input offsets. A streaming job can resume. It does not process the input again from the start. A savepoint is an operator-triggered checkpoint you keep to restart, upgrade, or branch the job. Flink’s documentation uses the two names that way.

## Scope in this org

In this organization, write stream checkpoint or savepoint for the stream job. The Platform Engineer checks them during a near-real-time lag. Remediation can replay from a stream checkpoint or an offset.

An agent-state checkpoint snapshots a language-model agent memory. That term is recognized and different. Do not mix the two. Unqualified “checkpoint” is retired.

## Not this term

An offset is the consumer’s position in a log. A checkpoint includes offsets and operator state.

## Source

Apache Flink documentation: checkpoints and savepoints. Spark Structured Streaming uses checkpoints in the same family.
