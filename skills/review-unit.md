# Review a unit

After a table lands, load this skill before the Release worker takes the unit.

The Analytics Engineer does this review. The Supervisor does not review the SQL.

Make sure that each of these items is true. Load the scope note for that item.

1. Make sure that the artifact matches the accepted ledger. The ledger items are the grain, the time policy, the surface, and the contract. Load `library/data-eng/in-force/decision-record.md`.
2. Make sure that the tests that passed are the contract tests on the decision record. Load `library/data-eng/in-force/test-worker.md`.
3. Make sure that parallel units did not share a table. Load `library/data-eng/in-force/unit-of-work.md`.
4. Make sure that parallel units did not split a grain. Load `library/data-eng/in-force/grain.md`.
5. Make sure that a unit did not invent its own join path to a conformed dimension. Load `library/data-eng/in-force/conformed-dimension.md`.
6. Make sure that the unit is idempotent. Load `library/data-eng/in-force/idempotency.md`.
7. Make sure that one unit of work is one table. Load `library/data-eng/in-force/unit-of-work.md`.
8. Make sure that overwrite-by-partition did not touch a served snapshot. Load `library/data-eng/in-force/served-snapshot.md`.
9. Make sure that the metric SQL matches the definition of the Metric Steward. Load `library/data-eng/in-force/metric.md`.
10. Make sure that the lineage record for that table is on the blackboard. Load `library/data-eng/in-force/lineage.md`.

If all ten items are true, hand the unit to the Release worker.

If an item is not true, load `skills/route-act.md`. Use the row for that mismatch. Do not name the act in this file.

A missing lineage record is a unit that does not match.

A quiet SQL edit does not change a promise.
