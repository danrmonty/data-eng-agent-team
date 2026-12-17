---
id: timeout-and-retry
label: timeout and retry
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Timeout and retry policies
distinguishes:
  - send-back
  - loop-cap
---

# Timeout and retry

## Definition

Timeout and retry set two limits on an agent step. One limit is how long the step can run. The other limit is how many times the step can be attempted. After a limit, the workflow takes an explicit failure path. Without that path, a retry loops, or silence looks like success.

## Scope in this org

The Supervisor applies timeout and retry to every step it routes, including each playback seat and buildability. When the timeout expires with no playback record, the result is a send-back, not a non-prod authorization. Retry does not manufacture a survive record.

Numeric timeout values are parameters the owner sets, like SLO numbers. They are not seats.

## Not this term

- A loop cap stops a goal-directed agent that repeats the same plan. It is not the playback clock.
- A pipeline retry reruns a failed task in the pipeline DAG. That is the Platform Engineer’s retry, a different mechanism.

## Source

Timeout, retry, and dead-letter practice in workflow engines, applied here to agent steps. The “silence is a send-back” rule is the local fail-safe default.
