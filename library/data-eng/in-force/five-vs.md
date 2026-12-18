---
id: five-vs
label: five Vs
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Volume (how big is the data)
  - Velocity (how frequently it is refreshed)
  - Variety (number and type of sources)
  - Veracity (how much the data can be trusted)
  - Value (business value delivered)
distinguishes:
  - question-set
---

# Five Vs

## Definition

The five Vs are a planning frame for data. The frame started as three Vs in big-data discussions in the 2000s. Later use added veracity and value. The five names are volume, velocity, variety, veracity, and value. Each V is a constraint on a design. A V is not a seat.

## Scope in this org

Each assumption on the ledger is tied to one V, to a persona, or to a shared conformed dimension.

- Volume and velocity set the growth playback. Playback runs 10x and 100x of the baseline on volume, source count, and concurrent consumers. The date the load arrives is not an input. Cardinality is not one of those loads.
- Variety sets the source and schema playback.
- Veracity sets the fault catalog. This is trust in the data, not the question-set item that asks which broken quality dimension makes a published number a lie.
- Value decides which consumers sit in the full playback range, and which breaks are existential.

Do not say “the five”. Name this list or the question set.

## Not this term

- The question set is event or state, grain, time, consumption, and the veracity question about a lie.

## Source

The volume, velocity, and variety frame is widely credited to the Gartner and Laney big-data characterization. Veracity and value are later extensions in industry primers. This file binds those five names to playback roles in this organization.
