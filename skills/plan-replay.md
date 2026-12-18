# Plan a replay

Before the remediation worker proposes a backfill, or before a seat replays history, load this skill.

A backfill proposal is not a backfill. The definition is `library/data-eng/in-force/remediation-worker.md`. This skill does not add a seat, a human gate, or a write. A support backfill request does not load this skill. That request is a handoff packet. The support queue does not run the replay.

Use the one row that matches the situation. Obey the Writer cell. Then load the scope note.

If this skill and the scope note disagree, stop. Record the conflict on the blackboard. Do not invent a third sense.

| Situation | What happens | Writer | Scope note |
| --- | --- | --- | --- |
| Replay from a stream checkpoint or an offset. The target is not a published surface. | unattended replay | The remediation worker follows the playbook. | `library/data-eng/in-force/stream-checkpoint.md` |
| The target is a published surface. | one packet to the owner | The remediation worker writes the proposal. It does not run the replay. | `library/data-eng/in-force/human-gate.md` |
| The target is a served snapshot. | one packet to the owner | The remediation worker writes the proposal. It does not run the replay. | `library/data-eng/in-force/served-snapshot.md` |
| The write rewrites silver or gold. | one packet to the owner | The remediation worker writes the proposal. It does not run the replay. | `library/data-eng/in-force/human-gate.md` |
| The target is a partition that is not a served snapshot. The write is overwrite-by-partition. | backfill proposal | The remediation worker writes the proposal. It does not run the backfill. | `library/data-eng/in-force/overwrite-by-partition.md` |

When the target is not a published surface, a stream-checkpoint replay stays on the unattended row.

The owner decides a packet. The Reliability Engineer does not waive that gate.

A proposal names every field in this list. If a field is missing, do not run the proposal.

Name the start and the end of the window. An unbounded window is not a proposal.

| Field | Rule | Scope note |
| --- | --- | --- |
| Natural key | The contract names the natural key. | `library/data-eng/in-force/natural-key.md` |
| Window | A served snapshot in the window does not move. | `library/data-eng/in-force/served-snapshot.md` |
| Target | The target is one table. | `library/data-eng/in-force/unit-of-work.md` |
| Idempotency | A second run leaves the same rows. | `library/data-eng/in-force/idempotency.md` |
| Write mode | Overwrite-by-partition stays off a served snapshot. | `library/data-eng/in-force/overwrite-by-partition.md` |
| Readers | Name the readers from the lineage record. Do not invent a reader. | `library/data-eng/in-force/lineage.md` |
| Quality gate | Name the gate that fails the task. | `library/data-eng/in-force/quality-gate.md` |
| Logic version | Name one version for the whole window. | `library/data-eng/in-force/reproducibility.md` |

If the lineage record is missing, the proposal is not complete. The Reliability Engineer does not write that record.

The remediation worker does not impute. Do not require an exactly-once label.

A fixture fails if a replay enters a published surface without the owner's gate. A fixture fails if a seat runs a proposal that omits a field.
