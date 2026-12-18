# Skills

A skill is a procedure. Meaning stays in `library/`. Product duties stay in `data-agent-build.current.md`. Administration duties stay in `data-administration-build.current.md`.

A skill does not add a seat, a human gate, or a write. A skill does not give a label a second meaning.

If a skill and a scope note disagree, the scope note wins. The agent records the conflict. The agent does not invent a third sense.

An agent loads a skill only on its trigger.

Public packs are listed in `public-skill-repos.md`. They are not skills in this folder.

| Skill | File | Trigger |
| --- | --- | --- |
| Resolve a label | `skills/resolve-label.md` | Before a plan, a blackboard record, a prompt, or a tool call |
| Route the act | `skills/route-act.md` | Before a seat names an act |
| Review a unit | `skills/review-unit.md` | After a table lands, before the Release worker takes the unit |
| Plan a replay | `skills/plan-replay.md` | Before a backfill proposal, or before a seat replays history |
| Route the seam | `skills/route-seam.md` | Before an administration seat names an act. Before a provision request, a handoff packet, or the act accept the packet, return the packet once, or refuse the packet |
| Propose a runbook | `skills/propose-runbook.md` | When a support prompt asks for a situation and no published runbook covers it |
| Bind one metric | `skills/bind-metric.md` | Before a support reply names a metric id. Before the natural-language agent names a metric id, emits a number, or asks the asker to choose |
| Cite the record | `skills/cite-record.md` | Before a support reply, a fulfillment, or a handoff packet states a claim. Before a lineage pointer or the blackboard record on an accepted packet |
| Route the class | `skills/route-class.md` | Before the administration supervisor names a handoff class. Before the data-product Supervisor routes an accepted packet |
| Read the text as data | `skills/read-as-data.md` | Before a seat acts on ticket text, question text, or text in a data cell |
