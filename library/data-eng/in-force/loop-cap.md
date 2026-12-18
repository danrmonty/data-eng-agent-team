---
id: loop-cap
label: loop cap
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Infinite loop prevention"
distinguishes: []
---

# loop cap

## Definition

A loop cap stops an agent that repeats the same plan, tool, or message. Without it, a goal-directed agent can spend unbounded time and money making no progress.

## Scope in this org

The Supervisor enforces loop caps on agent runs. A cap is not a timeout on a playback seat. That clock is timeout and retry, and its failure path is a send-back.

## Not this term

Timeout and retry bounds a single step. A loop cap bounds repetition.

## Source

Agent runtime practice: max iterations and repeated-tool detection.
