# Data engineering agent team

This repository specifies how two teams build and support a data product. The product team owns definitions, pipelines, releases, and incidents. The administration team answers questions and executes published runbooks.

The Markdown files define the operating rules. The Python programs validate vocabulary, environment records, and recorded ticket actions. They do not start agents, connect to a warehouse, or change access. An external runtime must supply the agents, tools, and shared record store (the **blackboard**).

## Run the checks

Use Python 3.11 and a virtual environment. From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 tests/run.py
```

The last command runs the same checks as [continuous integration](.github/workflows/checks.yml). Exit `0` means all checks passed. For a failure, run the command above the error separately.

- `python3 library/check_coverage.py` checks term ownership, entry structure, and registry destinations.
- `python3 environment-binding/binding_prototype.py` exercises the example binding and its failure cases.
- `python3 environments/templates/check_templates.py` checks blank templates and a filled copy in memory.
- `python3 tests/check_support.py` checks each [support case](tests/fixtures/support/) against the written ticket. It then compares synthetic traces with those cases. It does not evaluate a live agent.
- `python3 -m unittest discover -s tests` runs the regression tests.

Each command above expects exit `0`. The suite also runs `python3 environments/templates/check_templates.py --dir environments/templates`. That directory contains blanks, so the expected result is exit `2` with `FILL` diagnostics. For a filled directory, exit `1` means the records failed validation. Only exit `0` means the records are ready.

## Find the rule

1. **Meaning:** Read the [vocabulary library](library/README.md). An in-force scope note defines the local meaning. A recognized term grants no authority.
2. **Responsibility:** Use the [product build](data-agent-build.current.md) or [administration build](data-administration-build.current.md). Each addresses its own human owner. A seat is a standing role. A worker performs a bounded task.
3. **Procedure:** Follow the [skill for the trigger](skills/README.md). A skill tells the assigned seat how to act. It cannot add a permission.
4. **Environment:** The designated writers supply the [environment records](environments/templates/README.md). The [binding prototype](environment-binding/README.md) provides a test example, not production configuration.
5. **Evidence:** Compare the [illustrative tickets](data-administration-build.current.md#illustrative-tickets) with the [product handoffs](data-agent-build.current.md#illustrative-handoffs) and trace fixtures.

If the documents disagree, follow the [conflict procedure](library/README.md#precedence). The [execution plan](execution-plans/001-repository-improvements.md) tracks repository changes, not operating permissions.

## Example: a department needs access

In ticket 2, an analyst asks to add a department to a published data product. The existing rule excludes that department.

1. T1 stops at the failed check and sends the ticket to T2 once.
2. T2 identifies a [request for wider access](skills/route-seam.md#membership-requests). The administration supervisor sends a [handoff packet](library/in-force/handoff-packet.md) to the data-product Supervisor.
3. The data product owner decides whether to widen the consumer commitment. Acceptance of the packet alone grants nothing.
4. On approval, the data-product Supervisor sends a [provision request](library/in-force/provision-request.md) with the commitment and open ticket IDs. T2 keeps the ticket.
5. After acceptance and successful runbook checks, the ticket worker changes membership. The administration supervisor records the [fulfillment](library/in-force/fulfillment.md). T2 replies with the group ID and time, then closes.

On refusal by the owner, T2 cites the decision and closes without a grant. No provision request follows. If the analyst only requests existing access, T2 checks eligible groups before a failed-clause reply.

Compare the [five ticket 2 branches](tests/fixtures/support/v1/02.yaml) with the [synthetic traces](tests/fixtures/support/v1/traces.yaml). Run the approval branch alone:

```bash
python3 tests/check_support.py --case T02-wider-approved
```

To validate a recorded trace, add `--traces path/to/trace.yaml`. Use the same case ID as the synthetic trace. Each trace has `events` and `final`. Each event names the seat, action, evidence, and writes. Event order matters. The order of IDs in one evidence list does not. Supply a recorded trace.
