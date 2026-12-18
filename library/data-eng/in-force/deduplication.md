---
id: deduplication
label: deduplication
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Deduplication"
  - "Deduplication (exact, fuzzy, probabilistic)"
distinguishes:
  - natural-key
---

# deduplication

## Definition

Deduplication removes repeated records. Exact dedup matches a key. Fuzzy and probabilistic dedup match records that are not byte-identical, which is entity resolution by another name.

## Scope in this org

Published numbers use exact dedup on the natural key named in the contract, enforced by a test. That rule is `library/data-eng/in-force/natural-key.md`. Fuzzy dedup is not an unattended repair. A second worker does not dedup a table another worker owns.

## Not this term

Idempotency is the property a deduplicated write is trying to protect. Entity resolution is the recognized name for the fuzzy case. A Data Vault business key is the identifier a hub is built on. The published-number key in this sentence is the natural key.

## Source

Data cleaning: exact versus fuzzy deduplication.
