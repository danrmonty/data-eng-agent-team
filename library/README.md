# Vocabulary library

This folder is the official vocabulary for the domain data-product agent organization. `data-agent-build.current.md` is the operating model that uses this vocabulary. `data-agent-organization.previous.md` is the prior statement. It is not the vocabulary.

An agent does the procedure in `skills/resolve-label.md` before it plans, writes a record, or calls a tool.

## Two statuses

**In force.** A term that the build document uses as a duty, a gate, a write, or a banned synonym. The file is `library/in-force/<id>.md`. The scope note is the local meaning. Inside this organization, the scope note overrides the industry paragraph.

**Recognized.** A term from `term-list-data-engineering.md` or `term-list-ai-agent-team.md` that an agent can need to understand. A recognized term does not by itself create a seat, a gate, or a write. The file is `library/recognized/<facet>.md`. Engine names, modeling alternatives, and ML terms live here on purpose.

## Precedence

1. An in-force scope note wins on meaning. It wins over a sentence in `data-agent-build.current.md`. It wins over a sentence in `skills/`.
2. The industry definition applies where the scope note is silent.
3. `data-agent-build.current.md` assigns who can act. A skill does not assign a seat. A recognized term does not assign a seat.
4. If a scope note and the build document disagree, the agent stops. The agent records the conflict on the blackboard. The data product owner edits one of the two files. The agent does not pick a third meaning.
5. If a skill and a scope note disagree, the agent stops. The agent records the conflict on the blackboard. The data product owner edits one of the two files. The agent does not pick a third meaning.
6. Do the retired-label rewrite in `skills/resolve-label.md` before the label enters a record, a prompt, or a tool call.

## How an agent loads a term

The procedure is `skills/resolve-label.md`. Do that procedure before a plan, a blackboard record, a prompt, or a tool call.

## File shape

An in-force file uses YAML front matter and four sections.

The front matter keys are `id`, `label`, `status`, `aliases`, `retired_aliases`, `source_terms`, and `distinguishes`.

The four sections are Definition, Scope in this org, Not this term, and Source.

Definition is the industry consensus, in paraphrase. Scope is the rule in this organization. Source names the work that the definition follows. Source is not a quotation.

A recognized entry uses a heading, an `id`, `status`, and `source_terms`. It then gives a short definition. If the organization narrows the term, the entry adds a local note. The entry ends with a Source line.

## What this library does not do

The library does not staff a feature store. It does not choose Kafka or a warehouse. It does not add a seat because a word appears on a source list. Those lists are inventories.

Coverage is recorded so that every source bullet has one home. Coverage is not a claim that every bullet is a duty. `check_coverage.py` exits 0 only when each of these checks passes:

- Each bullet in the two term lists is owned by exactly one entry.
- Each recognized `id` is unique.
- Each in-force file has the required front matter keys and the four sections.
- `registry.md` resolves each preferred label, alias, source term, and retired label.
