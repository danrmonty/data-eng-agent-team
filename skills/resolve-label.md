# Resolve a label

Before a plan, a blackboard record, a prompt, or a tool call, load this skill. Every seat loads it.

Do these steps in order.

1. Look up the label, the alias, the source term, or the retired label in `library/registry.md`.
2. If the status is `retired`, open `library/retired-labels.md`. Write the preferred label. Record the replacement on the decision record.
3. If the status is `in-force` or `recognized`, open that file. For a recognized term, read the entry under its heading.
4. If the task input uses a retired label, replace it with the preferred label. Record the replacement on the decision record.
5. Load every in-force term that the task will write down.
6. If one word can name more than one preferred label, stop. Those words include `gold`, `close`, `model`, `write`, `checkpoint`, `DAG`, and `the five`. Use one preferred label from `library/retired-labels.md`.

A recognized term does not add a seat, a human gate, or a write.

A fixture fails if a versioned prompt contains a retired label.
