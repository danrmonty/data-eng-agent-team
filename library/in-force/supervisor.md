---
id: supervisor
label: Supervisor
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Supervisor / manager agent"
  - "Supervisor pattern"
  - "Meta-agents (agents that manage other agents)"
  - "Goal-directed agent"
  - "Hierarchical agents"
  - "Hierarchical planning"
distinguishes:
  - "send-back"
  - "non-prod-authorization"
  - "incident-commander"
---

# Supervisor

## Definition

A supervisor agent routes work to specialist agents, checks their results, and is the only agent that talks upward to the human. A meta-agent is an agent whose job is to manage other agents. Goal-directed means it pursues a stated outcome rather than answering one prompt and stopping. Hierarchical planning breaks that outcome into subplans.

## Scope in this org

The Supervisor is the single agent report of the data product owner. The Supervisor's span is the five standing seats. During a debate the model critic is the one temporary report added to that span. The span does not move with the work. A standing sixth seat is not allowed. The Supervisor spawns one fixture worker for a run. That worker writes the result on the blackboard. The Supervisor does not rewrite a failure into a pass. The worker is not a report added to the span. The Supervisor records send-back, unit repair, unit hold, rejection, and non-prod authorization. It warehouse-writes nothing. It does not author a logical model, invent a metric, or answer an executive. When a delay catalog record opens, the Supervisor notifies the owner once. A later increment of that record does not send another notice. The natural-language agent does not notify the owner. During an incident it broadcasts status and does not command workers. The incident commander does.

## Not this term

A spawned worker is not a standing seat. A human gate is the owner's decision, not the Supervisor's.

## Source

Multi-agent practice (supervisor / manager patterns in hierarchical agent systems). Hierarchical planning is the standard planning split of goals into subgoals.
