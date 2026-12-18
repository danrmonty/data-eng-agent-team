# agents

Recognized terms. They do not create a seat, a human gate, or a write. An in-force scope note wins where the same idea is also defined there.

## Agent

id: agent
status: recognized
source_terms:
  - "Agent"

An agent perceives, decides, and acts through tools to pursue a goal, and observes the result before the next step. A chatbot that only replies once is not yet an agent.

Source: Russell and Norvig, Artificial Intelligence: A Modern Approach. Current tool-using agent practice.

## Autonomous agent

id: autonomous-agent
status: recognized
source_terms:
  - "Autonomous agent"

An autonomous agent chooses actions without a person confirming each one. Autonomy is always bounded by the tools and the gates it was given.

Autonomy here stops at a human gate, a send-back, and the tool list.

Source: Agent research.

## Tool-using agent

id: tool-using-agent
status: recognized
source_terms:
  - "Tool-using agent"

A tool-using agent calls functions, databases, or APIs. The agent does not answer only from its parameters.

Tools are permissioned. See tool permissioning.

Source: Tool-calling agent practice.

## ReAct (Reason + Act)

id: react-reason-act
status: recognized
source_terms:
  - "ReAct (Reason + Act)"

ReAct interleaves a written reasoning step with a tool action and the observation that comes back.

A legal inner loop. It does not waive a gate.

Source: Yao et al., “ReAct: Synergizing Reasoning and Acting in Language Models,” 2022.

## Planning agent

id: planning-agent
status: recognized
source_terms:
  - "Planning agent"

A planning agent builds a sequence of steps before or during the work, and revises the plan when a step fails.

The Supervisor plans. A worker does not replan a promise.

Source: Agent planning practice.

## Reflection / Self-critique

id: reflection-self-critique
status: recognized
source_terms:
  - "Reflection / Self-critique"

Reflection asks an agent to critique its own draft and revise. It catches some errors and misses shared blind spots.

The model critic is a separate agent, not the author’s self-critique. Self-critique does not replace playback.

Source: Reflexion-style agent loops.

## Agent loop (perceive → reason → act → observe)

id: agent-loop-perceive-reason-act-observe
status: recognized
source_terms:
  - "Agent loop (perceive → reason → act → observe)"

The agent loop is perceive, reason, act, and observe, then repeat until the goal or a cap is reached.

The loop cap and the timeout bound it.

Source: Standard agent cycle.

## Task decomposition

id: task-decomposition
status: recognized
source_terms:
  - "Task decomposition"

Task decomposition splits a goal into subtasks that can be delegated.

The Supervisor decomposes. A unit of work is the smallest data subtask: one table.

Source: Planning.

## Agent persona / role

id: agent-persona-role
status: recognized
source_terms:
  - "Agent persona / role"

A persona is the standing instruction that tells an agent what role it plays and what it refuses.

The standing seats and spawned workers are the roles. A persona does not add a seat.

Source: Role prompting.

## System prompt / instruction following

id: system-prompt-instruction-following
status: recognized
source_terms:
  - "System prompt / instruction following"

A system prompt is the instruction block the agent treats as higher priority than a user message. Instruction following is whether it obeys that block.

Versioned. A user cell or a retired label does not outrank it.

Source: LLM application practice.

## Function calling / tool calling

id: function-calling-tool-calling
status: recognized
source_terms:
  - "Function calling / tool calling"

Function calling has the model emit a structured call that a runtime executes, then returns the result.

The call is still subject to tool permissioning.

Source: Vendor tool-calling APIs.

## Structured output

id: structured-output
status: recognized
source_terms:
  - "Structured output"

Structured output forces the model’s reply into a schema, so a downstream step can rely on fields rather than prose.

The answer shape is the schema for a metric answer.

Source: LLM structured-output modes.

## Agent state

id: agent-state
status: recognized
source_terms:
  - "Agent state"

Agent state is the data the loop carries between steps: plan, tool results, and counters.

Not the warehouse. Not the blackboard, unless the agent explicitly records.

Source: Agent runtimes.

## Multi-agent system (MAS)

id: multi-agent-system-mas
status: recognized
source_terms:
  - "Multi-agent system (MAS)"

A multi-agent system is a set of agents that interact to do work none of them holds alone.

This org is one. The interaction rules are the star, the blackboard, and the gates.

Source: Multi-agent systems research.

## Agent team / crew

id: agent-team-crew
status: recognized
source_terms:
  - "Agent team / crew"

An agent team assigns roles and a shared task. “Crew” is the same idea in some frameworks.

The team is the Supervisor and the five standing seats, plus spawned workers.

Source: Crew-style frameworks.

## Peer-to-peer agents

id: peer-to-peer-agents
status: recognized
source_terms:
  - "Peer-to-peer agents"

Peer-to-peer agents message each other without a manager.

Not the repair path. Peers do not double-write a fix.

Source: Multi-agent systems.

## Agent collaboration patterns

id: agent-collaboration-patterns
status: recognized
source_terms:
  - "Agent collaboration patterns"

Collaboration patterns are the recurring shapes in the literature: supervisor, debate, handoff, swarm, and map-reduce.

This org uses supervisor, debate, and agent handoff. It does not use a swarm to publish. The bare word Handoff is shift handoff. The file is `library/support/in-force/shift-handoff.md`.

Source: Multi-agent practice.

## Competitive vs cooperative agents

id: competitive-vs-cooperative-agents
status: recognized
source_terms:
  - "Competitive vs cooperative agents"

Cooperative agents share a goal. Competitive agents optimize against each other. A critic can be cooperative and still disagree.

The model critic cooperates and offers one alternative. It does not bid to publish its own number.

Source: Multi-agent systems.

## Agent society / agent organization

id: agent-society-agent-organization
status: recognized
source_terms:
  - "Agent society / agent organization"

An agent society gives agents persistent roles, norms, and membership, closer to an organization than to a single chat.

This document is that organization.

Source: Multi-agent organization research.

## Role-based multi-agent design

id: role-based-multi-agent-design
status: recognized
source_terms:
  - "Role-based multi-agent design"

Role-based design gives each agent a job description and a tool list, and refuses work outside them.

The standing seats and the worker files are the roles.

Source: Multi-agent practice.

## Agent handoff / delegation

id: agent-handoff-delegation
status: recognized
source_terms:
  - "Agent handoff / delegation"

Agent handoff passes a task and its context to another agent. Delegation is the manager’s act. The manager assigns that task.

The Supervisor delegates. The receiving worker does not widen the task. The bare word Handoff is not this term. It is shift handoff. The file is `library/support/in-force/shift-handoff.md`. This entry keeps the name Agent handoff / delegation.

Source: Supervisor-worker practice.

## Agent-to-agent communication

id: agent-to-agent-communication
status: recognized
source_terms:
  - "Agent-to-agent communication"

Agent-to-agent communication is any message between agents. The topology says which messages are legal.

Star plus blackboard. Not a side channel that writes tables.

Source: Multi-agent systems.

## Message passing

id: message-passing
status: recognized
source_terms:
  - "Message passing"

Message passing sends a discrete message from one agent to another or to a bus.

A blackboard record is the durable form. A chat message is not a decision.

Source: Actor and multi-agent systems.

## Conversation protocol

id: conversation-protocol
status: recognized
source_terms:
  - "Conversation protocol"

A conversation protocol fixes the turns: who speaks, what schema the message has, and when the conversation ends.

Debate turns are the question set, the critic, playback, one revision, and buildability.

Source: Multi-agent protocols.

## Turn-taking

id: turn-taking
status: recognized
source_terms:
  - "Turn-taking"

Turn-taking is the order of speakers. Without it, two agents answer the same question and publish two numbers.

Playback seats write in parallel to the record. They do not take turns editing one table.

Source: Dialogue systems.

## Consensus mechanisms

id: consensus-mechanisms
status: recognized
source_terms:
  - "Consensus mechanisms"

A consensus mechanism combines votes or proposals into one decision, as in distributed systems or in agent voting.

Not used. The Supervisor records one act, or the owner decides a human gate. Agents do not vote a metric into existence.

Source: Distributed consensus and multi-agent voting.

## Negotiation protocols

id: negotiation-protocols
status: recognized
source_terms:
  - "Negotiation protocols"

A negotiation protocol lets agents trade offers until they accept or time out.

Not used for grain, metrics, or publish. Contradictory conditions are a promise change, not a bargain.

Source: Multi-agent negotiation.

## Voting / majority decision

id: voting-majority-decision
status: recognized
source_terms:
  - "Voting / majority decision"

A majority vote picks the option that most agents prefer. The vote can publish a number that no expert signs.

Not used. A break is not outvoted.

Source: Social choice.

## Inter-agent feedback

id: inter-agent-feedback
status: recognized
source_terms:
  - "Inter-agent feedback"

Inter-agent feedback is a comment from one agent on another’s output, short of a formal alternative.

Playback records are the formal feedback. A note that the team will watch it is a break.

Source: Multi-agent practice.

## Agent orchestration

id: agent-orchestration
status: recognized
source_terms:
  - "Agent orchestration"

Agent orchestration decides which agent runs next and with what context.

The Supervisor orchestrates agents. The Platform Engineer orchestrates pipeline DAGs. Those are different graphs.

Source: Agent frameworks.

## Workflow orchestration

id: workflow-orchestration
status: recognized
source_terms:
  - "Workflow orchestration"

Workflow orchestration runs a graph of steps to completion, with retries and timeouts. It applies to pipelines and to agent graphs.

Name which graph: pipeline DAG or agent run.

Source: Workflow engines and agent runtimes.

## Graph-based orchestration (LangGraph-style)

id: graph-based-orchestration-langgraph-style
status: recognized
source_terms:
  - "Graph-based orchestration (LangGraph-style)"

Graph-based orchestration represents an agent as nodes and conditional edges. LangGraph is one implementation.

A legal way to host this contract. It does not rename the seats.

Source: LangGraph.

## State machine for agents

id: state-machine-for-agents
status: recognized
source_terms:
  - "State machine for agents"

A state machine gives an agent explicit states and allowed transitions, so it cannot skip from draft to published.

The legal transitions are send-back, rejection, non-prod authorization, and human gate.

Source: State-machine modeling.

## Directed acyclic graph (DAG) of agents

id: directed-acyclic-graph-dag-of-agents
status: recognized
source_terms:
  - "Directed acyclic graph (DAG) of agents"

An agent DAG is a one-way graph of agent steps. It is not a pipeline DAG. The remediation worker does not fail an agent DAG.

Say agent DAG. Pipeline DAG is the warehouse graph. A cycle-free graph does not by itself authorize a publish.

Source: Agent frameworks.

## Sequential agent chains

id: sequential-agent-chains
status: recognized
source_terms:
  - "Sequential agent chains"

A sequential chain runs agents one after another, each consuming the previous output.

Legal for a single task. It does not replace playback, which is parallel records.

Source: Prompt-chain practice.

## Parallel agent execution

id: parallel-agent-execution
status: recognized
source_terms:
  - "Parallel agent execution"

Parallel execution runs independent agents at the same time.

Playback seats run in parallel. Transform workers run in parallel only on different tables.

Source: Agent runtimes.

## Conditional branching

id: conditional-branching
status: recognized
source_terms:
  - "Conditional branching"

Conditional branching chooses the next step from a test on the current state.

The branch after buildability is non-prod authorization, send-back, or human gate.

Source: Workflow graphs.

## Agent routing / dynamic routing

id: agent-routing-dynamic-routing
status: recognized
source_terms:
  - "Agent routing / dynamic routing"

Routing sends a request to the agent suited to it. Dynamic routing decides that at runtime rather than from a fixed table.

The Supervisor routes. A worker does not reroute a promise change away from the owner.

Source: Agent routers.

## Swarm pattern

id: swarm-pattern
status: recognized
source_terms:
  - "Swarm pattern"

A swarm lets many agents act at once on a shared problem with little central control. The failure mode is duplicated work and conflicting writes.

Rejected for repairs. A peer swarm double-writes a fix, invents a second number, or mixes grains. The star and the blackboard exist to prevent that.

Source: Swarm-style agent frameworks.

## Map-reduce style agent workflows

id: map-reduce-style-agent-workflows
status: recognized
source_terms:
  - "Map-reduce style agent workflows"

Map-reduce for agents splits a task across workers and folds the results. The fold is a single writer.

Parallel transform workers are the map. The Analytics Engineer’s review is the fold. Two workers do not map the same table.

Source: MapReduce, applied to agents.

## Event-driven agent systems

id: event-driven-agent-systems
status: recognized
source_terms:
  - "Event-driven agent systems"

An event-driven agent wakes on an event, such as a failed check or a landed file. The agent does not poll a chat.

Compatible with monitors and ingestion. An event does not skip a gate.

Source: Event-driven architecture.

## Vector memory / semantic memory

id: vector-memory-semantic-memory
status: recognized
source_terms:
  - "Vector memory / semantic memory"

Vector memory retrieves past text through embedding similarity. Semantic memory, in the cognitive sense, is general knowledge rather than a specific episode.

Retrieval can use vectors. The metric store and the blackboard remain the records. Similarity is not authority.

Source: Agent memory designs. Tulving’s semantic memory.

## External memory stores

id: external-memory-stores
status: recognized
source_terms:
  - "External memory stores"

An external memory store keeps state outside the model’s context window: a database, a file, or a vector index.

The blackboard is the external store that counts. A side index does not override it.

Source: Agent memory practice.

## Memory retrieval

id: memory-retrieval
status: recognized
source_terms:
  - "Memory retrieval"

Memory retrieval fetches stored items relevant to the current step.

The natural-language agent retrieves released contracts, the glossary, and the catalog. Not drafts.

Source: Agent memory practice.

## Memory summarization / compression

id: memory-summarization-compression
status: recognized
source_terms:
  - "Memory summarization / compression"

Summarization compresses a long context into a shorter note. Compression drops detail, including caveats.

A summary does not replace a decision record or an answer shape.

Source: Context-management practice.

## Persistent agent state

id: persistent-agent-state
status: recognized
source_terms:
  - "Persistent agent state"

Persistent agent state survives the process restarting.

Versioned prompts and the blackboard are the persistence that matters. A private checkpoint is not a publish.

Source: Agent runtimes.

## Checkpointing agent state

id: checkpointing-agent-state
status: recognized
source_terms:
  - "Checkpointing agent state"

Checkpointing agent state saves the loop’s memory so a run can resume. It is not a Flink checkpoint.

Say agent-state checkpoint. Stream checkpoint is the data-plane term and is in force.

Source: Agent runtimes.

## Context window management

id: context-window-management
status: recognized
source_terms:
  - "Context window management"

Context-window management decides what fits in the prompt. Dropping a constraint makes the agent ignore it.

Schema-window management is the data-specific case. A dropped contract clause is a defect.

Source: LLM application practice.

## Tool / function registry

id: tool-function-registry
status: recognized
source_terms:
  - "Tool / function registry"

A tool registry lists the functions an agent can call, with their schemas.

The registry is filtered by tool permissioning per worker.

Source: Agent frameworks.

## Tool selection

id: tool-selection
status: recognized
source_terms:
  - "Tool selection"

Tool selection is how an agent chooses which registered tool to call.

Selection cannot grant a tool the worker was not given.

Source: Tool-using agents.

## Tool chaining

id: tool-chaining
status: recognized
source_terms:
  - "Tool chaining"

Tool chaining uses the output of one tool as the input of the next.

A chain still cannot warehouse-write from the query plane.

Source: Agent practice.

## Code execution sandbox

id: code-execution-sandbox
status: recognized
source_terms:
  - "Code execution sandbox"

A code execution sandbox runs model-written code with limited files, network, and time.

Not a path around a read-only database tool.

Source: Agent sandboxes.

## Browser / web tools

id: browser-web-tools
status: recognized
source_terms:
  - "Browser / web tools"

Browser tools let an agent open web pages and click. They are a broad and easy-to-abuse capability.

Not granted in this org’s data path.

Source: Computer-use agents.

## File system access

id: file-system-access
status: recognized
source_terms:
  - "File system access"

File-system access lets an agent read or write files on a machine.

Limited to the artifacts the worker is allowed to write. Not a general disk.

Source: Agent tools.

## Database tools

id: database-tools
status: recognized
source_terms:
  - "Database tools"

Database tools run queries or statements. Read and write are different tools.

Query-plane tools are read-only. Other writes are listed on the worker.

Source: Text-to-SQL agents.

## API tools

id: api-tools
status: recognized
source_terms:
  - "API tools"

API tools call HTTP or RPC services.

Each call is permissioned. An API is not a back door into gold promotion.

Source: Agent tools.

## Computer use / GUI agents

id: computer-use-gui-agents
status: recognized
source_terms:
  - "Computer use / GUI agents"

A computer-use agent operates a graphical interface with clicks and keystrokes.

Not a seat and not a tool in this data path.

Source: Computer-use research.

## Multimodal tools (vision, audio)

id: multimodal-tools-vision-audio
status: recognized
source_terms:
  - "Multimodal tools (vision, audio)"

Multimodal tools accept images or audio as well as text.

Not required for this charge.

Source: Multimodal models.

## Rate limiting tools

id: rate-limiting-tools
status: recognized
source_terms:
  - "Rate limiting tools"

Rate limiting caps how often a tool can be called.

A guardrail. The loop cap is the other bound.

Source: API practice.

## Tool error handling

id: tool-error-handling
status: recognized
source_terms:
  - "Tool error handling"

Tool error handling decides what the agent does when a call fails: retry, skip, or stop.

A failed check stops. It does not retry into a warehouse write the tool was not allowed to make.

Source: Agent runtimes.

## Environment simulation

id: environment-simulation
status: recognized
source_terms:
  - "Environment simulation"

An environment simulation gives an agent a fake system to act in, for evaluation.

Fixtures can simulate. A simulation result is not a published number.

Source: Agent benchmarks.

## Task planning

id: task-planning
status: recognized
source_terms:
  - "Task planning"

Task planning produces the steps for one goal.

The Supervisor’s job, bounded by the gates.

Source: Planning.

## Plan-and-execute

id: plan-and-execute
status: recognized
source_terms:
  - "Plan-and-execute"

Plan-and-execute writes a plan, then runs it. The method does not interleave every thought with a tool call.

Legal. Execution still hits the same permissions.

Source: Agent planning patterns.

## Replanning

id: replanning
status: recognized
source_terms:
  - "Replanning"

Replanning writes a new plan after a step fails or new information arrives.

A replan does not convert a break into a survive record.

Source: Planning.

## Chain-of-thought (CoT)

id: chain-of-thought-cot
status: recognized
source_terms:
  - "Chain-of-thought (CoT)"

Chain-of-thought prompting asks the model to show intermediate reasoning. The reasoning is not evidence.

The governed number comes from SQL, not from the prose.

Source: Wei et al., 2022.

## Tree of thoughts

id: tree-of-thoughts
status: recognized
source_terms:
  - "Tree of thoughts"

Tree of thoughts explores several reasoning branches and keeps the promising ones.

The model critic already supplies one alternative. A private tree does not add published models.

Source: Yao et al., Tree of Thoughts.

## Graph of thoughts

id: graph-of-thoughts
status: recognized
source_terms:
  - "Graph of thoughts"

Graph of thoughts generalizes a tree of thoughts to a graph of intermediate ideas.

Same limit: thoughts are not a third logical model on the record.

Source: Besta et al.

## Reasoning traces

id: reasoning-traces
status: recognized
source_terms:
  - "Reasoning traces"

A reasoning trace is the stored chain of intermediate steps. It is useful for audit and easy to mistake for a source.

The audit log can keep it. The answer shape does not include it as the number.

Source: Agent logging.

## Self-consistency

id: self-consistency
status: recognized
source_terms:
  - "Self-consistency"

Self-consistency samples several reasoning paths and takes a majority answer.

Not used to choose a metric. Majority of drafts is not a definition.

Source: Wang et al., self-consistency.

## Verification steps

id: verification-steps
status: recognized
source_terms:
  - "Verification steps"

A verification step checks an intermediate result against a rule. The agent then continues.

Contract tests and playback are the verification that counts.

Source: Agent and software practice.

## Constraint satisfaction

id: constraint-satisfaction
status: recognized
source_terms:
  - "Constraint satisfaction"

Constraint satisfaction finds a solution that meets every constraint, or reports that none exists.

If the constraints include two promises that contradict, there is no solution for the Supervisor to authorize.

Source: AI search.

## Goal decomposition

id: goal-decomposition
status: recognized
source_terms:
  - "Goal decomposition"

Goal decomposition breaks a goal into smaller goals. It is the content of hierarchical planning.

See the Supervisor. A subgoal does not drop a promise.

Source: Planning.

## Task success metrics

id: task-success-metrics
status: recognized
source_terms:
  - "Task success metrics"

A task success metric says whether an agent completed the task it was given. It is an evaluation measure, not a business KPI.

Do not publish it as a business metric.

Source: Agent evaluation.

## Trajectory evaluation

id: trajectory-evaluation
status: recognized
source_terms:
  - "Trajectory evaluation"

Trajectory evaluation scores the whole sequence of actions, not only the final answer.

Fixtures can do this. A pretty final number with a forbidden tool call still fails.

Source: Agent evaluation.

## Multi-agent evaluation

id: multi-agent-evaluation
status: recognized
source_terms:
  - "Multi-agent evaluation"

Multi-agent evaluation tests the team, including handoffs and conflicting writes, not only one agent.

The org fixtures are this kind of test.

Source: Multi-agent benchmarks.

## Hallucination detection

id: hallucination-detection
status: recognized
source_terms:
  - "Hallucination detection"

Hallucination detection flags a statement that is not supported by the retrieved source or the tool result.

An answer that does not match the metric store is a failed fixture, not a softer number.

Source: LLM evaluation.

## Tool misuse detection

id: tool-misuse-detection
status: recognized
source_terms:
  - "Tool misuse detection"

Tool-misuse detection flags a call the agent must not have made: a write from a reader, a secret read, or a loop.

A fixture watches the audit log for it.

Source: Agent security.

## Cost and latency monitoring

id: cost-and-latency-monitoring
status: recognized
source_terms:
  - "Cost and latency monitoring"

Cost and latency monitoring tracks model spend and response time per task.

A fixture input. Query-plane workers also have a per-question cost limit.

Source: Agent operations.

## Output validation

id: output-validation
status: recognized
source_terms:
  - "Output validation"

Output validation checks the agent’s reply against a schema or a policy before anyone sees it.

The answer shape is that check for metric answers.

Source: Agent guardrails.

## Audit logs of agent actions

id: audit-logs-of-agent-actions
status: recognized
source_terms:
  - "Audit logs of agent actions"

An audit log of agent actions records tool calls, inputs, and outputs so a run can be reconstructed.

Required. Distinct from the quality-check audit log.

Source: Agent operations.

## Failure modes (delegation failure, communication breakdown, goal drift)

id: failure-modes-delegation-failure-communication-breakdown-goal-drift
status: recognized
source_terms:
  - "Failure modes (delegation failure, communication breakdown, goal drift)"

Delegation failure means the work never reached the right agent. Communication breakdown means a message was lost or misunderstood. Goal drift means the agent optimized a different goal than the one it was given.

A second published number is goal drift. A missing playback record is a communication failure and a send-back, not a success.

Source: Multi-agent failure analysis.

## LangGraph

id: langgraph
status: recognized
source_terms:
  - "LangGraph"

LangGraph is a library for agent workflows as stateful graphs.

A legal host for this contract. Not a source of seat names.

Source: LangGraph.

## AutoGen

id: autogen
status: recognized
source_terms:
  - "AutoGen"

AutoGen is a framework. Multi-agent applications converse in it.

A legal host. Conversation is not a vote.

Source: AutoGen.

## CrewAI

id: crewai
status: recognized
source_terms:
  - "CrewAI"

CrewAI is a framework that staffs role-based agent crews.

A legal host. Its default roles do not replace these seats.

Source: CrewAI.

## Semantic Kernel

id: semantic-kernel
status: recognized
source_terms:
  - "Semantic Kernel"

Semantic Kernel is an SDK. It composes model calls, plugins, and planners.

A legal host.

Source: Microsoft Semantic Kernel.

## OpenAI Assistants / Swarm

id: openai-assistants-swarm
status: recognized
source_terms:
  - "OpenAI Assistants / Swarm"

The Assistants API hosts a tool-using assistant with threads. Swarm was an OpenAI reference design for lightweight handoffs. The product names move. The pattern is a hosted assistant or a handoff swarm.

A hosted assistant can implement a worker. The swarm pattern stays rejected for publish.

Source: OpenAI documentation of that period.

## Custom agent loops

id: custom-agent-loops
status: recognized
source_terms:
  - "Custom agent loops"

A custom agent loop is code you write for perceive, reason, act, and observe, without a framework.

Legal, if it hosts the same seats, gates, and vocabulary.

Source: Application engineering.

## Agent as a service

id: agent-as-a-service
status: recognized
source_terms:
  - "Agent as a service"

Agent-as-a-service exposes an agent behind an API for other systems to call.

A natural-language worker can be called that way. The caller does not gain the worker’s missing tools.

Source: SaaS agents.

## Micro-agent architecture

id: micro-agent-architecture
status: recognized
source_terms:
  - "Micro-agent architecture"

A micro-agent architecture uses many small agents instead of one generalist.

Spawned workers are the micro-agents. They stay under a seat.

Source: Agent design.

## Agent middleware

id: agent-middleware
status: recognized
source_terms:
  - "Agent middleware"

Agent middleware sits between the model and the tools and can enforce permissions, logging, and retries.

The right place to enforce tool permissioning.

Source: Agent platforms.

## Observability for agents (tracing, logging)

id: observability-for-agents-tracing-logging
status: recognized
source_terms:
  - "Observability for agents (tracing, logging)"

Agent observability traces each model call and tool call, with latency and tokens.

The audit log and the cost fixture read it.

Source: Agent operations.

## Configuration-driven agents

id: configuration-driven-agents
status: recognized
source_terms:
  - "Configuration-driven agents"

A configuration-driven agent takes its role, tools, and prompts from config rather than from hard-coded branches.

Configs are versioned with prompts.

Source: Agent frameworks.

## Agent swarms

id: agent-swarms
status: recognized
source_terms:
  - "Agent swarms"

An agent swarm is a large set of lightly coordinated agents. The name overlaps the swarm pattern.

Not used to publish or repair. See the swarm pattern.

Source: Swarm frameworks.

## Self-organizing agent teams

id: self-organizing-agent-teams
status: recognized
source_terms:
  - "Self-organizing agent teams"

A self-organizing team lets agents pick their own roles and partners.

Not used. Roles are assigned.

Source: Multi-agent research.

## Agent marketplaces

id: agent-marketplaces
status: recognized
source_terms:
  - "Agent marketplaces"

An agent marketplace lists agents for hire, often with prices.

Not used.

Source: Emerging agent platforms.

## Economic incentives between agents

id: economic-incentives-between-agents
status: recognized
source_terms:
  - "Economic incentives between agents"

Economic incentives give agents budgets or payments so they compete or trade.

Not used. Cost limits are guardrails, not a market.

Source: Multi-agent research.

## Multi-agent reinforcement learning (MARL)

id: multi-agent-reinforcement-learning-marl
status: recognized
source_terms:
  - "Multi-agent reinforcement learning (MARL)"

Multi-agent reinforcement learning trains several agents by reward. It is a research method, not an operating model.

Not used.

Source: MARL literature.

## Embodied agents

id: embodied-agents
status: recognized
source_terms:
  - "Embodied agents"

An embodied agent acts in a physical or simulated body.

Not this charge.

Source: Robotics.

## Long-horizon agents

id: long-horizon-agents
status: recognized
source_terms:
  - "Long-horizon agents"

A long-horizon agent pursues a goal that takes many steps and a long time, where drift and loops dominate.

The Supervisor is bounded by loop caps, timeouts, and gates so a long run cannot quietly publish.

Source: Agent research.

## Agent memory architectures (MemGPT-style)

id: agent-memory-architectures-memgpt-style
status: recognized
source_terms:
  - "Agent memory architectures (MemGPT-style)"

MemGPT-style memory pages information between a small context and a larger store, imitating an operating system.

A possible implementation of short-term versus long-term memory. The blackboard stays the system of record.

Source: Packer et al., MemGPT.

## Computer-use agents

id: computer-use-agents
status: recognized
source_terms:
  - "Computer-use agents"

A computer-use agent drives a desktop. It is the same class as a GUI agent.

Not a tool in this data path.

Source: Computer-use research.

## Browser agents

id: browser-agents
status: recognized
source_terms:
  - "Browser agents"

A browser agent drives a web browser.

Not a tool in this data path.

Source: Web-agent research.

## Research agents

id: research-agents
status: recognized
source_terms:
  - "Research agents"

A research agent searches sources and drafts a briefing.

Not a seat. A briefing is not a metric.

Source: Agent products.

## Coding agents

id: coding-agents
status: recognized
source_terms:
  - "Coding agents"

A coding agent writes and edits code.

Transform SQL is written under the Analytics Engineer’s review. A coding agent does not gain the promotion tool.

Source: Software-engineering agents.

## Agent-to-agent protocols (emerging standards)

id: agent-to-agent-protocols-emerging-standards
status: recognized
source_terms:
  - "Agent-to-agent protocols (emerging standards)"

Agent-to-agent protocols are draft standards for how agents discover each other and exchange tasks across vendors.

They can carry an agent handoff. They do not replace the blackboard or the gates. The bare word Handoff is shift handoff. The file is `library/support/in-force/shift-handoff.md`.

Source: Emerging A2A-style specifications.

## Orchestration of heterogeneous models (different LLMs per agent)

id: orchestration-of-heterogeneous-models-different-llms-per-agent
status: recognized
source_terms:
  - "Orchestration of heterogeneous models (different LLMs per agent)"

Heterogeneous orchestration runs different models for different agents, matched to the task and the budget.

Allowed. The seat, the tools, and the vocabulary stay the same whichever model runs them.

Source: Multi-model agent practice.
