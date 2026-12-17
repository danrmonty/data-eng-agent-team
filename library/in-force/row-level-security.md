---
id: row-level-security
label: row-level security
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Row-level Security"
distinguishes: []
---

# row-level security

## Definition

Row-level security restricts which rows a principal can read, typically by a predicate on the row such as tenant or region. The database enforces it. The application does not filter rows in a prompt to copy that control.

## Scope in this org

The platform enforces row-level security. Steward playback includes it on a cut the proposal left out. A local dimension that drops the attributes used for that predicate fails playback.

## Not this term

Column-level security hides fields. It is the other axis.

## Source

Database access control: row-level security as implemented by major warehouses.
