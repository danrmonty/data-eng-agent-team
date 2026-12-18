# Data Vault

Recognized terms. They do not create a seat, a human gate, or a write. An in-force scope note wins where the same idea is also defined there.

This file is the Data Vault glossary. The publish model in this org stays the gold layer, and that layer is a star. A raw vault is one recognized integration model. This org's integration layer remains silver.

## Data Vault 2.0 (Hubs, Links, Satellites)

id: data-vault-2-0-hubs-links-satellites
status: recognized
source_terms:
  - "Data Vault 2.0 (Hubs, Links, Satellites)"

Data Vault models a hub per business key, a link per relationship, and satellites for descriptive history. It is an integration model. It is not a presentation star.

The three table kinds match three parts of enterprise data. A hub holds identity. A link holds a relationship. A satellite holds description and history. Hubs, links, and satellites are insert-only. A later load adds a row. It does not update the old row, except where a law requires a removal.

Hard rules are technical. They cover data type and a required column. They can run before the raw vault. Soft rules are business rules. They run in the business vault. The raw vault stays free of soft rules, so a reader can show what a source delivered on a load date.

A hash key is computed from the business key. Any loader that sees the same business key computes the same hash key. Loaders can run in parallel.

The terms below are the table types, the layers, the marts, and the column names. Each entry says what the word means inside Data Vault.

Source: Daniel Linstedt, Data Vault 2.0. Table-type names and column names follow the [Data Vault Alliance naming page](https://datavaultalliance.com/engineering/data-vault-2-0-suggested-object-naming-conventions/). Layer, mart, and helper definitions follow Michael Olschimke, [Data Vault Glossary](https://www.scalefree.com/blog/data-vault/data-vault-glossary-hub-link-satellite-business-vault-and-more/), Scalefree. The build steps follow Marc Winkelmann, [Quick Guide of a Data Vault 2.0 Implementation](https://www.scalefree.com/blog/data-vault/quick-guide-of-a-data-vault-2-0-implementation/), Scalefree. The parallel load and the three-part standard follow the [Data Vault Alliance introduction](https://datavaultalliance.com/engineering/data-vault-2-0-an-introduction/). The layer rules also follow the Alliance article [Building a Snowflake Data Vault](https://datavaultalliance.com/engineering/building-a-real-time-data-vault-in-snowflake/). That article is one engine’s example. This file does not choose an engine.

### How to build a Data Vault

Data Vault 2.0 is a model, an architecture, and a delivery method. The Alliance introduction names those three parts. Build one consumer output at a time. Do not model the whole enterprise in one pass. The Scalefree guide calls this a tracer bullet. Start from a report, a dashboard, or a mart. Then identify only the sources that output needs.

1. Extract each source into a stage. Store the payload as the source sent it. A transient stage holds the latest delivery. A persistent staging area holds every delivery.
2. Apply a hard rule in the stage when a column type or a required value demands it. Do not calculate a business measure there.
3. Model only the hubs, links, and satellites that the output needs. A new source joins an existing hub when the business key matches. Add a new hub when it does not. The introduction says that addition is not a rework of the model.
4. Load the stage into the raw vault. Load every record the source sent. The raw vault takes hard rules only. The hash key is computed from the business key, so hubs, links, and satellites for that batch can load in parallel.
5. Apply business rules in the business vault. Calculations and aggregates land there. The business vault is a sparse addition. It is not a second copy of the raw vault. Skip this layer when the raw vault is already fit for the mart.
6. Build the information mart for that output. In this org that mart is the gold layer. The usual shape is a star. The usual form is a view. Store the mart as a table when a query needs a physical copy.
7. The consumer tool reads the mart.

The guide names dbt, Coalesce, WhereScape, Power BI, and Tableau as examples. This file does not adopt those tools.

In this org the delivery star is the gold layer. That rule is `library/data-eng/in-force/gold-layer.md`.

Keep each business rule with a date. A later report can use an earlier rule. An earlier report can use a later rule. The Alliance introduction states that versioning. A satellite insert records the change. The old row stays.

### Business key

A business key is the identifier the business uses for one business object. Examples are a customer number, a product code, and an account number. Every hub is built on a business key. A key that is stable across source systems is the one that integrates those systems.

A surrogate key is unique inside one source. It has no meaning outside that source. A business key has meaning across the organization. The preferred order is a global business key, then an organizational business key, then a source surrogate when no better key exists.

In this org, published numbers dedup on the natural key named in the contract. That rule is `library/data-eng/in-force/natural-key.md`. A business key in this glossary is the identifier a hub is built on. This entry does not rename the natural key.

### Hub

A hub stores the distinct business keys for one kind of business object. It records the load date of the first sighting and the record source. The hub does not describe the object. The hub does not store a relationship. A business key, once loaded, stays in the hub.

### Link

A link stores a distinct relationship between business keys. It records when the relationship was first seen and which source reported it. The link does not describe the relationship. Description sits in a satellite on the link. A link can connect more than two hubs. A purchase can link a customer, a product, and a store.

### Satellite

A satellite stores the attributes that describe a hub or a link over time. A change in the source inserts a new row. The satellite does not update an old row. A satellite has one parent. The parent is a hub or a link. A common split is by source system. Another split is by rate of change. Another split is by security classification.

### Hub satellite

A hub satellite is a satellite whose parent is a hub. The Alliance naming page marks it with its own prefix. The table kind is still a satellite.

### Link satellite

A link satellite is a satellite whose parent is a link. The Alliance naming page marks it with its own prefix. The table kind is still a satellite.

### Hierarchical link

A hierarchical link records a parent and a child inside one hub. The Alliance naming page lists it as its own table type.

### Same-as link

A same-as link joins two business keys that are the same real-world object. The keys can come from two sources. The Alliance naming page lists it as its own table type.

### Non-historized link

A non-historized link stores a transaction or a relationship that the load does not version. The row arrives once. This form is the usual home for an event that does not change after it lands. The Alliance naming page lists the prefixes NHL and XLINK.

### Effectivity satellite

An effectivity satellite records when a hub row or a link relationship is active. The row stores a begin time and an end time. A source delete adds a new effectivity row. The hub keeps the business key. A driving key, defined below, says which hub owns that window on a link.

### Status satellite

A status satellite records a status value over time. The Alliance naming page lists it apart from the effectivity satellite. Effectivity stores the active window. Status stores the status code.

### Multi-active satellite

A multi-active satellite holds more than one current row for one parent at one load time. Each row needs a dependent-child key so the rows stay distinct. One example is several phone numbers for one customer.

### Exploration link

The Alliance naming page lists an exploration link as its own table type. It holds a relationship under study. It is not yet the raw-vault link for that relationship.

### Reference table

A reference table stores a code and its description. The code list is known and small. It is not a hub of business keys discovered from feeds. The Alliance naming page does not assign this table a prefix. History, when the code description changes, is a satellite on the reference. Linstedt’s method uses reference tables for code lists.

### Business-driven structure

A business-driven structure is not a new table shape. It is a business-vault copy of a hub, a link, or a satellite. The Alliance naming page marks that copy with a business prefix.

### Stage

A stage table holds one source delivery before the vault load. A transient stage keeps only the latest delivery.

### Persistent staging area

A persistent staging area keeps every source delivery, with the load date. A later vault load can be rebuilt from it. In a lake layout, the usual partition is source, table, and load date. This org’s bronze layer is the immutable landing layer. The scope note is `library/data-eng/in-force/bronze-layer.md`.

### Raw vault

The raw vault stores hubs, links, and satellites with no soft business rule applied. It is the auditable copy of what each source delivered. Clean data can go from the raw vault to an information mart and skip the business vault.

### Business vault

The business vault applies business rules on top of the raw vault. It uses the same hub, link, and satellite shapes. Typical work is a cleanse, a duplicate resolution, a currency conversion, a quality tag, and a calculated attribute. An organization can keep more than one business vault. Each one can apply its own definitions. The raw vault stays shared.

### Information mart

An information mart is the delivery layer for a person or a tool. It is not a hub-link-satellite model. The usual shapes are a star, a snowflake, or a wide table. Many small marts are preferred. One mart serves one report or one use. A mart is often a view.

In this org an information mart is the gold layer. The gold layer is a star. That rule is `library/data-eng/in-force/gold-layer.md` and `library/data-eng/in-force/star-schema.md`. This entry does not add a second publish model.

### Error mart

An error mart holds rows that a hard rule rejected during a load. In a healthy system the mart is empty.

### Raw mart

A raw mart presents raw-vault data in a dimensional shape. It applies no business rule. It is used while a consumer is still naming the need.

### Quality mart

A quality mart shows only the bad or suspect rows. A steward uses it to see defects and to fix them at the source.

### Source mart

A source mart rebuilds the shape of a source system from the vault. The rebuild keeps history. It can also support a required removal, such as a privacy deletion, from the delivery shape.

### Interface mart

An interface mart is a shape for another system to read. It is the machine-to-machine delivery, including a feed of cleansed data back to a source.

### AI feature mart

An AI feature mart is an interface mart for a model. It is wide and flat. Fields carry descriptions a model can read. The Scalefree glossary names this mart. This org does not staff a feature store. That limit is in the build document.

### Point-in-time table

A point-in-time table is a helper for history across satellites. It stores, for each snapshot time, the load date of the satellite row that was current. A query joins the helper. The query does not recompute that match on every run. The table is derived from the raw vault. It can be rebuilt. It is not a core raw-vault table. The Alliance naming page lists the prefixes PIT, PT, and P.

### Bridge table

A bridge table is a helper across a chain of links. It stores a pre-joined path from one hub to another through the links between them. A point-in-time table solves satellite time. A bridge table solves the join path. The Alliance naming page lists the prefixes BR, BRDG, BRIDGE, and BRG.

A Kimball bridge is a different table. It resolves a many-to-many relationship inside a star. This entry is the Data Vault query helper.

### Ghost record

A ghost record is a placeholder row in a hub or a satellite. The load uses it when a source row points at a parent that has not arrived. The placeholder keeps the load complete. It is not business data. A reserved default key marks it. The same idea is also called a zero-key record.

### Data aging

Data aging marks vault rows that no current process still reads. The rows are flagged or moved to an archive. They are not deleted. The historical record stays complete.

### Hash key

A hash key is a fixed-length value from a hash of one or more business-key columns. It is the primary key of a hub and of a link. A satellite stores it as the reference to its parent. The business-key columns stay on the hub or the link beside the hash key. The Scalefree glossary names MD5 and SHA-256 as the usual algorithms. This org does not pick the algorithm here.

### Hash diff

A hash diff is a hash of the descriptive columns on one satellite row. A loader compares it with the prior hash diff. A difference means the description changed. The Alliance naming page lists the prefixes HD, HDIFF, and HDF.

### Load-date timestamp

The load-date timestamp is the time the row was loaded into the platform. It is not the time the event happened in the source. It is a timestamp, because a platform can receive more than one delivery in a day. Together with the record source, it answers when the row arrived and where it came from.

Event time in this org is the other clock. That rule is `library/data-eng/in-force/event-time.md`.

### End-date timestamp

The end-date timestamp marks when a satellite row stopped being the current description. An insert-only load does not rewrite the prior row to fill that timestamp. The end is the load date of the next row, or a value computed when the row is read. The Alliance naming page still lists the column.

### Record source

The record source names the source system, and often the delivery, that produced the row. It is stored on hubs, links, and satellites. Its reader is the engineer who traces a defect. It is not a business reporting attribute.

### Applied date timestamp

The applied date timestamp is the business time attached to the row. It is not the load date. The Alliance naming page lists it as a system column.

### Sequence

A sequence orders rows that share one load. The Alliance naming page lists it as a system column.

### Subsequence

A subsequence orders rows inside one multi-active parent. The Alliance naming page lists it apart from sequence.

### Dependent child

A dependent child is an extra key that is not itself a hub business key. It distinguishes child rows under one parent. A line number on an order is a dependent child. A multi-active satellite uses one so that several current rows can share a parent.

### Driving key

A driving key is the hub that owns the effectivity of a link. On an employee-to-department link, the employee is the driving key when one employee has one current department. The effectivity satellite uses that key to say which relationship is current.

### Status indicator

A status indicator is the status value stored on a status satellite. The Alliance naming page lists the column prefix STAT_IND.

### Deleted date timestamp

The deleted date timestamp is the load time at which a source delete was recorded. It is a column. The effectivity satellite is the table that can also record the end of an active window.

### Snapshot date timestamp

The snapshot date timestamp is the point in time that one point-in-time row represents. The Alliance naming page lists it as a system column on that helper.

### Updated date timestamp

The updated date timestamp records an update time in the business vault, in master data, and in information marts. It is not a raw-vault insert-only column. The Alliance naming page limits it to those layers.
