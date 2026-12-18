---
id: backpressure
label: backpressure
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Backpressure"
distinguishes: []
---

# backpressure

## Definition

Backpressure is a signal from a slow consumer to a fast producer to slow down, so queues do not grow without bound. Streaming systems implement it with credits, pauses, or blocked writes.

## Scope in this org

A near-real-time path must be able to exert backpressure. The Platform Engineer checks consumer lag. No separate seat owns the mechanism. Widening allowed lateness is not a substitute for backpressure.

## Not this term

Consumer lag is a symptom. Backpressure is a response to it. A stream checkpoint is how the job resumes.

## Source

Streaming systems: backpressure as flow control between operators (Reactive Streams, Flink, Kafka consumers).
