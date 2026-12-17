---
id: question-set
label: question set
status: in-force
aliases: []
retired_aliases:
  - the five questions
source_terms: []
distinguishes:
  - five-vs
  - grain
  - physical-layout
---

# Question set

## Definition

The five design questions that must each have two answers before a physical layout is drawn. They are not the five Vs.

## Scope in this org

The question set is:

1. Event or state. What happened, or what is true as of a time?
2. Grain. What is one row?
3. Time. Event time or processing time, and what late data is allowed to change.
4. Consumption. Which persona, at which cadence, including a cut the proposal left out.
5. Veracity. Which quality dimension, if broken, makes the published number a lie?

An open item is a send-back. Veracity in this list is a question about a lie in a published number. Veracity in the five Vs is how far the data can be trusted at all. Name which one you mean.

The model critic answers this set again. The critic does not receive the physical layout.

## Not this term

- The five Vs are volume, velocity, variety, veracity, and value.
- Physical layout is partitioning, clustering, and file arrangement. It waits.

## Source

Local term. Grain and event-versus-state follow Kimball’s dimensional design questions. The split from the five Vs is local. One word must not name both lists.
