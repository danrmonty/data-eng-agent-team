# Resolve a label

Every seat and the Intake Coordinator use this procedure for operating terms before a plan, record, prompt or tool call.

1. Look up the whole label, alias, or source term in both the [product registry](../library/registry.md) and the [support registry](../library/support/registry.md).
   Trim outer whitespace and ignore capitalization (Unicode case folding). Keep punctuation and internal spaces. Do not match part of a phrase.
2. Compare **all** matches, even when one spelling matches exactly. They must agree on status, file, and exact heading after `#`.
   If they differ, stop and record the conflicting statuses and destinations under the [conflict procedure](../library/README.md#precedence). If no entry matches, ask for the intended term.
3. For `retired`, use the [rewrite table](../library/retired-labels.md). If several choices apply, stop until the act identifies one preferred label.
   For `the five questions`, use the `question set` branch of `the five`, as specified by the [question set](../library/data-eng/in-force/question-set.md) note.
   Record the replacement on the decision record and resolve the preferred label. Source capitalization never cancels a ban: `Episodic memory` becomes `incident memory`.
4. For `in-force`, open the file and apply its scope note. An alias leads to the same note; it does not add a definition.
   Follow required rewrites there, including `Handoff` → `shift handoff` and `Acknowledgment SLA` → `acknowledgment target`. Record the replacement and continue.
5. For `recognized`, read the entry under the exact heading. It does not add a seat, a human gate, or a write.
   The registries already follow explicit redirects. A source entry with `redirect` preserves coverage, not a second meaning.
6. Load every in-force term the task will write. Check conditional rewrites in the [rewrite table](../library/retired-labels.md) before use.

A fixture fails if a versioned prompt contains a retired label.
