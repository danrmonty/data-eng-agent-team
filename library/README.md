# Vocabulary library

This folder holds three vocabularies. Data-eng terms live in `data-eng/`, with lookup in `registry.md`. Support terms from `terms/term-list-on-call-support.md` live in `support/`, with lookup in `support/registry.md`. Notes both teams use live in `in-force/`. `data-agent-build.current.md` assigns product duties. `data-administration-build.current.md` assigns the on-call queue.

An agent does the procedure in `skills/resolve-label.md` before it plans, writes a record, or calls a tool.

## Two statuses

**In force.** A term that a build document uses as a duty, a gate, a write, or a banned synonym. Data-eng files are `library/data-eng/in-force/<id>.md`. Support files are `library/support/in-force/<id>.md`. A note both teams use is `library/in-force/<id>.md`. The scope note is the local meaning. Inside these organizations, the scope note overrides the industry paragraph.

**Recognized.** A term from a term list that an agent can need to understand. A recognized term does not by itself create a seat, a gate, or a write. Data-eng entries live in `library/data-eng/recognized/<facet>.md`. Support entries live in `library/support/recognized/<facet>.md`. A recognized note both teams use would live in `library/recognized/<facet>.md`. None does today. Engine names, tool names, and modeling alternatives live in the data-eng recognized files on purpose.

## Precedence

1. An in-force scope note wins on meaning. It wins over a sentence in `data-agent-build.current.md`. It wins over a sentence in `data-administration-build.current.md`. It wins over a sentence in `skills/`.
2. The industry definition applies where the scope note is silent.
3. `data-agent-build.current.md` assigns who can act on a data product. `data-administration-build.current.md` assigns who can act on the support queue: published runbooks, templated requests, and questions answered from the product knowledge. A skill does not assign a seat. A recognized term does not assign a seat.
4. If a scope note and either build document disagree, the agent stops. The agent records the conflict on the blackboard. The data product owner edits the scope note, or edits `data-agent-build.current.md` when that file is the one that disagrees. The administration owner edits `data-administration-build.current.md` when that file is the one that disagrees. The agent does not pick a third meaning.
5. If a skill and a scope note disagree, the agent stops. The agent records the conflict on the blackboard. The data product owner edits one of the two files. The agent does not pick a third meaning.
6. Do the retired-label rewrite in `skills/resolve-label.md` before the label enters a record, a prompt, or a tool call.
7. If `library/registry.md` and `library/support/registry.md` send one label to the same file, that file is the meaning. If they send it to two different files, the agent stops and records both paths. `library/support/conflicts.md` is the rewrite list for names that already have one act.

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

- Each bullet in `terms/term-list-data-engineering.md` and `terms/term-list-ai-agent-team.md` is owned by exactly one data-eng or shared entry.
- Each bullet in `terms/term-list-on-call-support.md` is owned by exactly one support entry, and by no data-eng or shared entry.
- A label that both registries send to different files is listed in `library/support/conflicts.md`.
- Each recognized `id` is unique.
- Each in-force file has the required front matter keys and the four sections.
- `registry.md` resolves each preferred label, alias, source term, and retired label.
