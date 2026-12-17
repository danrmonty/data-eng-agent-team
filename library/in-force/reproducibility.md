---
id: reproducibility
label: reproducibility
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Reproducibility via immutable data + versioned logic"
distinguishes: []
---

# reproducibility

## Definition

A result is reproducible when the same immutable inputs and the same versioned logic produce the same output. That is the audit story for a number: you can rebuild it.

## Scope in this org

The Release worker’s reproducibility check is immutable data plus versioned logic. Prompts are versioned the same way.

## Not this term

Time travel reads an old snapshot. Reproducibility rebuilds a result from inputs and code.

## Source

Beauchemin’s functional data engineering, and scientific usage of reproducibility as same inputs, same result.
