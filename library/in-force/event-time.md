---
id: event-time
label: event time
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Event Time vs Processing Time"
distinguishes:
  - "watermark"
  - "allowed-lateness"
---

# event time

## Definition

Event time is when the event happened in the world. Processing time is when the system observed it. The dataflow model treats them as different clocks. Late data is data whose event time is earlier than the system’s current notion of completeness.

## Scope in this org

The question set’s time item must say which clock, and what late data can change. Calendar servings use event time. A serving refresh carries an event-time watermark. Workers do not switch the clock to make a build pass.

## Not this term

A watermark is the system’s estimate of event-time completeness. Allowed lateness is how long after that estimate an event can still update a result.

## Source

Akidau et al., “The Dataflow Model,” VLDB 2015.
