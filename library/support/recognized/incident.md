# incident

Recognized incident words for the support queue. Command of a data incident stays the product term `incident commander`.

## Incident

id: oc-incident
status: recognized
source_terms:
  - "Incident"

An incident is an unplanned interruption or a loss of quality that a consumer can feel.

On this queue the word is a queue class. It becomes an incident attachment or a handoff packet. It does not start a second command. The file is `library/support/in-force/queue-class.md`.

Source: ITIL incident management.

## Severity levels (SEV1, SEV2, SEV3, SEV4)

id: oc-severity-levels
status: recognized
redirect: escalation-path
source_terms:
  - "Severity levels (SEV1, SEV2, SEV3, SEV4)"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/support/in-force/escalation-path.md`. The rank orders this queue. It does not order a halt.

Source: the support term list. The definition is the escalation-path note.

## Incident commander

id: oc-incident-commander
status: recognized
redirect: incident-commander
source_terms:
  - "Incident commander"

This bullet keeps the term list covered. It does not define the term. The only definition is `library/data-eng/in-force/incident-commander.md`. The Reliability Engineer holds that seat. This queue attaches the ticket and answers the asker from the incident record. A support severity rank does not order the halt.

Source: the support term list. The definition is the data-product incident-commander note.

## Incident timeline

id: oc-incident-timeline
status: recognized
source_terms:
  - "Incident timeline"

An incident timeline is the ordered list of what happened, with times.

T2 may copy times from incident memory and from the ticket. T2 does not rewrite product incident memory. The product commander writes that memory.

Source: Incident-response practice.

## Status updates / communication plan

id: oc-status-updates-communication-plan
status: recognized
source_terms:
  - "Status updates / communication plan"

A status update tells interested people what is known and what is next. A communication plan names who sends which update.

The tier that owns the ticket updates the asker. That update is ticket status. The version announcement opens `library/data-eng/in-force/gold-promotion.md`. During a product incident the broadcast stays the data-product Supervisor's status.

Source: Incident-communication practice.

## Major incident

id: oc-major-incident
status: recognized
source_terms:
  - "Major incident"

A major incident is an incident whose impact is wide enough that the normal queue is not the whole response.

A major data incident is still the Reliability Engineer's command. This queue attaches tickets and answers askers from the incident record. It does not open a war-room command of its own.

Source: ITIL major-incident practice.

## Incident bridge / war room

id: oc-incident-bridge-war-room
status: recognized
source_terms:
  - "Incident bridge / war room"

A bridge or war room is the live channel where responders coordinate.

The channel is a parameter. Who commands is not. The Reliability Engineer commands a data incident. Support seats do not issue orders on that channel.

Source: Incident-bridge practice.

## Mitigation vs resolution

id: oc-mitigation-vs-resolution
status: recognized
source_terms:
  - "Mitigation vs resolution"

Mitigation stops the bleeding. Resolution removes the cause.

On a data incident, mitigation includes the product halt and the stale stamp. Those writes stay with the Release worker and the serving worker. This queue does not perform them. A support fulfillment is not resolution of a pipeline failure.

Source: Incident-response practice.

## Root-cause analysis (RCA)

id: oc-root-cause-analysis
status: recognized
source_terms:
  - "Root-cause analysis (RCA)"

Root-cause analysis finds why the incident happened, not only how it was stopped.

The Reliability Engineer does that analysis for a data failure and writes incident memory. T2 may attach the ticket and cite lineage. T2 does not publish a second cause that contradicts incident memory.

Source: Incident-response practice. The product entry is `library/data-eng/recognized/quality.md`.

## Blameless postmortem / after-action review

id: oc-blameless-postmortem
status: recognized
source_terms:
  - "Blameless postmortem / after-action review"

A blameless postmortem reviews what the system allowed, without assigning personal fault. An after-action review is the same meeting under another name.

The product commander writes incident memory for a data incident. A support postmortem covers only a miss inside this queue, such as a bad classification. It does not replace product incident memory.

Source: SRE blameless-postmortem practice.

## Action items / follow-ups

id: oc-action-items-follow-ups
status: recognized
source_terms:
  - "Action items / follow-ups"

An action item is work named after an incident. A follow-up is that work tracked to a finish.

A follow-up that changes a product promise, a schema, or a metric is a handoff packet. A follow-up that adds a support step is an unbuilt runbook. Neither item executes itself. The file is `library/support/in-force/unbuilt-runbook.md`.

Source: Post-incident action tracking.

## Blameless culture

id: oc-blameless-culture
status: recognized
source_terms:
  - "Blameless culture"

A blameless culture looks for the missing check, not a person to punish.

A missed runbook check is still a failed check. Blame-free wording does not waive the check, the halt, or a human gate.

Source: SRE culture notes.

## Problem management (vs incident management)

id: oc-problem-management
status: recognized
source_terms:
  - "Problem management (vs incident management)"

Problem management studies a repeating cause. Incident management restores the service.

A repeated support ticket can be noted as a problem. Opening that note does not open a second incident command and does not authorize a product repair. A product defect still leaves as a handoff packet.

Source: ITIL problem management.
