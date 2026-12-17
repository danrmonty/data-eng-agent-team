---
id: column-level-security
label: column-level security
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Column-level Security"
distinguishes: []
---

# column-level security

## Definition

Column-level security restricts which columns a principal can read, so sensitive attributes never reach a query result. Enforcement belongs in the database or the platform policy, not in the prompt.

## Scope in this org

The platform enforces column-level security. Query-plane agents do not bypass it. Playback checks it on the cut the proposal left out.

## Not this term

Row-level security filters rows. Dynamic data masking is a related recognized control. It shows a transformed value. It does not hide the column.

## Source

Database access control: column-level privileges and column masks.
