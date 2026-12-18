# Route the act

Before a seat names an act, load this skill. The acts are send-back, rejection, non-prod authorization, unit repair, unit hold, and a packet to the owner.

Use the one row that matches the situation. Obey the Writer cell. Then load the scope note.

Do not give the act a second name. This skill does not define the act.

If this skill and the scope note disagree, stop. Record the conflict on the blackboard. Do not invent a third sense.

| Situation | Act | Writer | Scope note |
| --- | --- | --- | --- |
| The first mismatch of one built unit. A repair does not change a promise. | unit repair | The Analytics Engineer records the mismatch. The Supervisor records the unit repair. | `library/data-eng/in-force/unit-repair.md` |
| The next mismatch of that same unit. A repair does not change a promise. | unit hold | The Supervisor records the unit hold. | `library/data-eng/in-force/unit-hold.md` |
| Two transform workers are assigned the same table. | void the assignment | The Analytics Engineer voids the assignment. The Supervisor does not record a rejection. | `library/data-eng/in-force/unit-repair.md` |
| The first repairable playback break, or the first repairable buildability break. A repair does not change a promise. | send-back | The Supervisor records the send-back. | `library/data-eng/in-force/send-back.md` |
| The next repairable break of that kind. | rejection | The Supervisor records the rejection. | `library/data-eng/in-force/rejection.md` |
| The first open item in the question set, or the first assumption that is only a preference. | send-back | The Supervisor records the send-back. | `library/data-eng/in-force/send-back.md` |
| The next open item in the question set, or the next assumption that is only a preference. | rejection | The Supervisor records the rejection. | `library/data-eng/in-force/rejection.md` |
| The first alternative that does not change grain, time handling, integration structure, or the consumption surface. | send-back | The Supervisor records the send-back. | `library/data-eng/in-force/send-back.md` |
| The next alternative that does not change grain, time handling, integration structure, or the consumption surface. | rejection | The Supervisor records the rejection. | `library/data-eng/in-force/rejection.md` |
| A playback record is missing after the timeout. | send-back | The Supervisor records the send-back. | `library/data-eng/in-force/send-back.md` |
| A repair changes a promise, or the team accepts a cliff. | one packet to the owner | The Supervisor does not reject the packet. The Supervisor does not authorize non-prod. | `library/data-eng/in-force/promise-change.md` |
| Every condition in the scope note holds. | non-prod authorization | The Supervisor records the non-prod authorization. | `library/data-eng/in-force/non-prod-authorization.md` |

If two transform workers are assigned the same table, use that row. Do not record a unit repair for it.

A weaker contract test is the unit-repair row. It is not a send-back.

A sibling unit that matches the decision record stays with the Release worker. A unit hold does not pull that sibling back.

A send-back leaves the debate open. A unit repair keeps the debate closed. A unit hold keeps the debate closed.

Send-back, unit repair, unit hold, and rejection authorize nothing new.

If a non-prod condition fails, do not record a non-prod authorization. Use the row for that failure.

A fixture fails if a prompt names a different act for the same situation.
