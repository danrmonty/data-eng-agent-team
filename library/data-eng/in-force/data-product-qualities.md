---
id: data-product-qualities
label: data product qualities
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Discoverable"
  - "Addressable"
  - "Trustworthy"
  - "Self-describing"
  - "Interoperable"
  - "Secure"
  - "Versioned, announced changes"
distinguishes: []
---

# data product qualities

## Definition

Dehghani lists the useful qualities of a data product. A consumer can find it and address it. A consumer can trust it and understand it from its own metadata. A consumer can combine it with other products. A consumer can use it under a security policy.

The product has an owner. Changes are versioned and announced.

## Scope in this org

Every published surface in this domain is held to that list. Named ownership is the data product owner. Versioned announced changes are required for a published version. After the owner approves the release, the Release worker registers the catalog entry. The Metric Steward then sends the version announcement. Lookup of that announcement opens `library/data-eng/in-force/gold-promotion.md`. A schema evolution approved while a halt is in force is a registry apply. That apply does not register a catalog entry and does not send the announcement. The announcement waits for a later gold promotion. The file is `library/data-eng/in-force/schema-evolution.md`.

## Not this term

A consumer commitment is the promise to a named department. Discoverable does not by itself name the registrar.

## Source

Zhamak Dehghani, data mesh: characteristics of a data product.
