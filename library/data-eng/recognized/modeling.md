# modeling

Recognized terms. They do not create a seat, a human gate, or a write. An in-force scope note wins where the same idea is also defined there.

Data Vault 2.0 is a separate reference: `library/data-eng/recognized/data-vault.md`.

## Slowly Changing Dimensions (SCD Type 0/1/2/3/4/6)

id: slowly-changing-dimensions-scd-type-0-1-2-3-4-6
status: recognized
source_terms:
  - "Slowly Changing Dimensions (SCD Type 0/1/2/3/4/6)"

A slowly changing dimension records how an attribute changes. Type 0 keeps the original. Type 1 overwrites. Type 2 adds a new row with effective dates.

Type 3 keeps a previous value in a column. Type 4 puts history in a separate table. Type 6 combines 1, 2, and 3.

A local Type 2 copy of a shared conformed dimension is not the default. Dimension snapshots are the in-force alternative when history is required.

Source: Kimball and Ross, The Data Warehouse Toolkit.

## Entity-centric modeling

id: entity-centric-modeling
status: recognized
source_terms:
  - "Entity-centric modeling"

Entity-centric modeling puts one business entity at the center and attaches events and attributes to it, rather than starting from a process fact.

Allowed inside silver. It does not replace a declared grain at publish time.

Source: Master-data and entity-resolution practice.

## Kimball Dimensional Modeling

id: kimball-dimensional-modeling
status: recognized
source_terms:
  - "Kimball Dimensional Modeling"

Kimball dimensional modeling designs facts at a declared grain, surrounded by conformed dimensions, for query and for a shared business vocabulary.

This is the publish method for the gold layer.

Source: Kimball and Ross, The Data Warehouse Toolkit.

## Snowflake Schema

id: snowflake-schema
status: recognized
source_terms:
  - "Snowflake Schema"

A snowflake schema normalizes dimension hierarchies into additional tables. It saves some duplication and adds joins.

Not the default publish shape. The star schema is.

Source: Kimball and Ross, contrasted with the star schema.

## Aggregate Tables

id: aggregate-tables
status: recognized
source_terms:
  - "Aggregate Tables"

An aggregate table stores a precomputed summary at a coarser grain so repeated queries do not rescan the base fact.

Aggregates live in the gold layer. They are a serving, not a second grain of the base fact, and they carry their own metric id when the grain differs.

Source: Kimball aggregate navigation.

## Materialized Views

id: materialized-views
status: recognized
source_terms:
  - "Materialized Views"

A materialized view stores the result of a query. The engine refreshes that result on a schedule or by increment. The engine keeps the view aligned with the base tables.

A recognized physical acceleration. It does not define the metric.

Source: Database materialized views.

## Failure as a first-class citizen

id: failure-as-a-first-class-citizen
status: recognized
source_terms:
  - "Failure as a first-class citizen"

Failure as a first-class citizen means the design names the result of a failed check, a late event, or a failed dependency. The design does not assume the happy path.

The named failure behavior here is fail-closed: stale, withheld, or unchanged, never quietly fresh.

Source: Distributed-systems design practice, repeated in the source list.

## Architect for scalability

id: architect-for-scalability
status: recognized
source_terms:
  - "Architect for scalability"

Architecting for scalability means the design states how it behaves as volume, source count, and concurrent consumers grow, before that demand arrives. Cardinality is not one of those loads.

Platform playback at 10x and 100x is this rule, made into a record.

Source: Ordinary capacity design.
