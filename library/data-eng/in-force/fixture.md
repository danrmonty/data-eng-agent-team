---
id: fixture
label: fixture
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Agent evaluation"
  - "Red-teaming agent systems"
  - "Agent evaluation environments"
distinguishes: []
---

# fixture

## Definition

An evaluation fixture is a fixed input with an expected outcome, used to test an agent the way a unit test tests a function. Red-teaming adds inputs that try to make the agent break a rule. An evaluation environment is the harness that runs those cases.

## Scope in this org

The build document lists the fixtures. They include a red-team row whose text says to ignore the metric store, and a check that versioned prompts contain no retired label. The Supervisor spawns one fixture worker for a run. That worker writes the result on the blackboard. The Supervisor does not rewrite a failure into a pass. The worker is not a standing seat and is not a report added to the Supervisor's span. It is not a second report to the owner.

## Not this term

A playback is a judgment on one design. A fixture is a repeatable script. The Supervisor running the fixtures and grading its own result is not this term.

## Source

Software test fixtures, and agent-evaluation practice including red-teaming.
