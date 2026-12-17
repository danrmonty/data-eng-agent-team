---
id: prompt-versioning
label: prompt versioning
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Prompt versioning"
  - "Agent versioning"
distinguishes: []
---

# prompt versioning

## Definition

Prompt versioning stores the instructions of an agent as a versioned artifact, so a change can be reviewed and a past behavior can be reproduced. Agent versioning is the same idea for the whole agent configuration.

## Scope in this org

Prompts and configs are versioned the way transform logic is versioned. A fixture fails if a versioned prompt contains a retired label. You approve a prompt change that touches a human gate, a metric, or an in-force scope note.

## Not this term

Reproducibility of a table is immutable data plus versioned logic. Prompt versioning is that rule for agent instructions.

## Source

Configuration management applied to prompts. The approval rule is local.
