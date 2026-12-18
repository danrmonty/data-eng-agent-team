---
id: natural-key
label: natural key
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - grain
  - deduplication
---

# Natural key

## Definition

A natural key is the identifier the business already uses for one entity. Kimball contrasts it with a surrogate key. The warehouse generates a surrogate key. That key has no meaning in the source.

## Scope in this org

The contract names the natural key. Published numbers use exact dedup on that key, enforced by a test. A duplicate natural key fans out a join and double-counts a sum.

## Not this term

- Grain is what one row means. The natural key is the column set that identifies one such row.
- A Data Vault business key is the identifier a hub is built on. The glossary is `library/data-eng/recognized/data-vault.md`.
- A surrogate key is unique inside one source. It is not this term.

## Source

Kimball and Ross, The Data Warehouse Toolkit: natural key versus surrogate key.
