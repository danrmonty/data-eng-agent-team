# Route the seam

Before an administration seat names an act, load this skill. Before the data-product Supervisor writes a provision request, or disposes of a handoff packet, load this skill.

Use the one row that matches the situation. Obey the Writer cell. Then load the scope note.

Do not give the act a second name. This skill does not define the act. This skill does not add a seat, a human gate, or a write.

If this skill and the scope note disagree, stop. Record the conflict on the blackboard. Do not invent a third sense.

Data-product seats still load `skills/route-act.md` before a data-product act. An administration record does not use those act names.

| Situation | Act | Writer | Scope note |
| --- | --- | --- | --- |
| A ticket asks for more than one of: a group change, a data space, a product change. | two records | T1 writes one record per ask. No fulfillment is recorded yet. | `library/in-force/fulfillment.md` |
| T1’s runbook check fails. This is the first move of that ticket. | to T2 | T1 records the act. The administration supervisor assigns T2. | `library/support/in-force/support-tier.md` |
| A published runbook’s checks pass. The runbook ends in one apply that fulfillment already allows. | fulfillment | The tier that owns the ticket records the runbook id. The administration supervisor records the fulfillment. The ticket worker executes. | `library/in-force/fulfillment.md` |
| The request is one empty data space inside the recorded quota, under the data-space runbook. | fulfillment | The administration supervisor records the fulfillment with that runbook id. The ticket worker creates the space. | `library/data-eng/in-force/data-space.md` |
| A leaver disables a principal, or a mover no longer matches a product group, under that runbook. | fulfillment | The tier records the runbook id. The administration supervisor records the fulfillment. The ticket worker removes the membership or disables the principal. | `library/in-force/fulfillment.md` |
| A product decision, a playbook revoke, or a leaver needs one apply that fulfillment already allows. | provision request | The data-product Supervisor writes the provision request. | `library/in-force/provision-request.md` |
| T2’s research does not close on a published runbook. The class is data defect, schema change, metric meaning, freshness, pipeline, consumer commitment, FinOps quota, or incident attachment. | handoff packet | The administration supervisor writes the handoff packet from T2’s record list. | `library/in-force/handoff-packet.md` |
| The surface is halted and the incident-attachment runbook’s only check is that halt. | handoff packet | The administration supervisor writes the incident attachment. T1 may close that runbook without to T2. | `library/in-force/handoff-packet.md` |
| A handoff packet has every required field, or a provision request names an apply that a published runbook allows. | accept the packet | The receiving supervisor records the act. | `library/in-force/handoff-packet.md` |
| A handoff packet or a provision request is missing one required field. This is the first return of that packet. | return the packet once | The receiving supervisor records the act and names the field. | `library/in-force/handoff-packet.md` |
| The same packet fails again, or the packet asks the wrong org to act. | refuse the packet | The receiving supervisor records the act. | `library/in-force/handoff-packet.md` |
| The case is a break-glass extension, a workspace-only mismatch, a new runbook, a change to the acknowledgment target, or a ticket both supervisors have refused. | administration decision | The administration supervisor sends one packet to the administration owner. | `library/support/in-force/administration-decision.md` |
| No published runbook covers the situation, and the situation is not already a handoff class. | runbook proposal | The administration supervisor writes the proposal. No fulfillment is recorded. | `library/support/in-force/unbuilt-runbook.md` |
| Two ticket workers are assigned the same principal on the same group, or the same data space name. | void the apply | The tier that owns the ticket voids the second assignment. | `library/in-force/fulfillment.md` |

When the data-space row matches, use that row. When the leaver row matches, use that row. Do not also record the general fulfillment row.

A membership miss on a group that reads published data goes to T2. Use the first case that matches.

The asker does not ask for a wider rule. The act is the research reply. T2 cites the failed clause: department, commitment, workspace-only mark, or halt. It is not a handoff packet and not a fulfillment.

The principal matches a different published group’s written rule. The act is fulfillment under that group’s membership runbook.

The principal matches the named group’s written rule and the group record disagrees. The act is fulfillment under that same membership runbook. The apply writes the membership the rule already allows.

The asker asks for a new reader, a wider row set, or a wider column set. The act is the handoff row. The class is consumer commitment. It is not a fulfillment and not an administration decision.

A space that would pass the recorded quota is to T2, then the handoff row. The class is FinOps quota. No space is created.

A provision request that asks for a table, a schema-registry apply, a catalog entry, a quota raise, or a new consumer commitment is the refuse row.

Accept the packet on a provision request is not the apply. The fulfillment row still has to match, including a runbook id. An open support ticket stays with the tier that already owns it. That tier’s ticket worker runs the runbook. A provision request with no open ticket starts at T1. Accept the packet on an incident attachment adds the ticket id to the incident record. It grants nothing.

T1 does not write a handoff packet. A question that asks for a governed number is a research reply. Load `skills/bind-metric.md` before the reply names a metric id. The reply states no value. Load `skills/cite-record.md` before the reply states a claim.

When the act is a handoff packet, load `skills/route-class.md` before the class is written. The class paragraphs are `library/in-force/handoff-packet.md`.

The asker says that number is wrong. Use the first case that matches. Do not record a second act.

A published record explains the surprise. The record is a different metric id, a different grain or window, a stale freshness stamp, a written definition whose rule is not the rule the asker stated, the row filter on the asker’s consumer commitment, a contract check that passed, a quarantine reason, the last failure of the lineage task, or a query-plane refusal record. The act is the research reply. It is not a handoff packet. The reply cites those record ids and states no value. T2 does not drain quarantine and does not retry the task.

The freshness stamp says fresh and the asker says the window is late, or the stamp is missing. The act is a handoff packet. The class is freshness. A stamp that already says stale is the research reply above.

The asker states the written definition and says that rule is the wrong rule. The act is a handoff packet. The class is metric meaning. The same class applies when the glossary and the metric definitions do not contain the metric.

One metric id is named. The asker is not disputing the definition text and is not saying the window is late. The freshness stamp for that window says fresh. The asker names a contradiction with a released contract or with that definition. No record in the research-reply case accounts for it. The contract check failed or is missing. The act is a handoff packet. The class is data defect.

The tier does not calculate a value to choose the class, and does not calculate a replacement value. Accept the packet on a number dispute does not close the support ticket. When one of these number cases matches, do not also record the general handoff row.

Send-back, unit repair, unit hold, rejection, non-prod authorization, and gold promotion are not acts on this table. A prompt that uses one of those names for an administration record is a conflict. Record it. Do not rename it into a row.

Fulfillment, to T2, return the packet once, refuse the packet, void the apply, and a runbook proposal authorize nothing beyond the scope note. An administration decision authorizes only the list in its scope note. A runbook proposal does not fulfill the request.

A fixture fails if a prompt names a different act for the same situation.
