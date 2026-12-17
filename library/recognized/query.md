# query

Recognized terms. They do not create a seat, a human gate, or a write. An in-force scope note wins where the same idea is also defined there.

## SQL (ANSI, Dialect Differences)

id: sql-ansi-dialect-differences
status: recognized
source_terms:
  - "SQL (ANSI, Dialect Differences)"

SQL is the standard relational query language. ANSI SQL is the shared core. Dialects add functions and syntax that do not travel between engines.

Metric SQL must match the Steward’s definition. Dialect is not an excuse to change a measure.

Source: ISO/IEC 9075 and vendor dialect documentation.

## Query Optimization

id: query-optimization
status: recognized
source_terms:
  - "Query Optimization"

Query optimization turns a SQL statement into an execution plan that the engine expects to be cheap, using statistics and rewrite rules.

A platform concern. A plan change that changes grain is not optimization.

Source: Database textbooks. Selinger et al. on cost-based optimization.

## Cost-based Optimizer

id: cost-based-optimizer
status: recognized
source_terms:
  - "Cost-based Optimizer"

A cost-based optimizer estimates the cost of alternative plans from statistics and picks the cheapest estimate.

Source: System R and later warehouse optimizers.

## Rule-based Optimizer

id: rule-based-optimizer
status: recognized
source_terms:
  - "Rule-based Optimizer"

A rule-based optimizer rewrites a query with fixed transformations, such as predicate pushdown. The optimizer does not estimate cost.

Source: Classical relational rewrite rules.

## Statistics

id: statistics
status: recognized
source_terms:
  - "Statistics"

Optimizer statistics summarize a table: row counts, null counts, and value distributions. Stale statistics produce bad plans.

The Platform Engineer maintains them. That maintenance is not incident command.

Source: Warehouse ANALYZE and similar commands.

## Histograms

id: histograms
status: recognized
source_terms:
  - "Histograms"

A histogram approximates how values are spread, so the optimizer can estimate filter selectivity better than a single min and max.

Source: Database statistics.

## Cardinality Estimation

id: cardinality-estimation
status: recognized
source_terms:
  - "Cardinality Estimation"

Cardinality estimation guesses how many rows a plan step will produce. It dominates join choices and is often wrong on skewed data.

A join key that is already high-cardinality and breaks the estimate at 10x volume is a playback cliff. The playback does not multiply cardinality.

Source: Cost-based optimizer literature.

## Join Strategies (Nested Loop, Hash, Merge, Broadcast, Sort-merge, Shuffle)

id: join-strategies-nested-loop-hash-merge-broadcast-sort-merge-shuffle
status: recognized
source_terms:
  - "Join Strategies (Nested Loop, Hash, Merge, Broadcast, Sort-merge, Shuffle)"

Engines join tables by nested loops, hashes, or merges. On a cluster, a broadcast join copies a small table to every worker, and a shuffle join repartitions both sides.

A physical choice. It does not change grain.

Source: Warehouse and Spark execution documentation.

## Broadcast Join vs Shuffle Join

id: broadcast-join-vs-shuffle-join
status: recognized
source_terms:
  - "Broadcast Join vs Shuffle Join"

A broadcast join sends a small side to every node. A shuffle join repartitions both sides on the join key. The wrong choice either exhausts memory or moves too much data.

Source: Spark and warehouse physical plans.

## Vectorized Execution

id: vectorized-execution
status: recognized
source_terms:
  - "Vectorized Execution"

Vectorized execution processes batches of column values in tight loops, instead of one row at a time.

Source: MonetDB and later columnar engines.

## Code Generation

id: code-generation
status: recognized
source_terms:
  - "Code Generation"

Code generation compiles a query plan into specialized machine code or bytecode for that query. The engine does not interpret operators.

Source: Spark whole-stage codegen. Similar warehouse features.

## JIT Compilation

id: jit-compilation
status: recognized
source_terms:
  - "JIT Compilation"

Just-in-time compilation compiles hot query code at runtime. It is one implementation of code generation.

Source: JVM and database JIT literature.

## Adaptive Query Execution

id: adaptive-query-execution
status: recognized
source_terms:
  - "Adaptive Query Execution"

Adaptive execution changes a plan mid-query when runtime statistics disagree with the estimate. One example is a switch of join strategy.

Source: Spark Adaptive Query Execution and similar warehouse features.

## Spill to Disk

id: spill-to-disk
status: recognized
source_terms:
  - "Spill to Disk"

A spill writes intermediate data to disk when memory is exhausted. The query finishes more slowly. The query does not fail.

A query that succeeds only with a spill at 10x volume is a cost cliff. It is not a new model.

Source: Query-engine memory management.

## Memory Management

id: memory-management
status: recognized
source_terms:
  - "Memory Management"

Query memory management assigns operator memory and decides when to spill. A leak or a greedy join takes the cluster down for everyone.

Source: Query-engine internals.

## Shuffle

id: shuffle
status: recognized
source_terms:
  - "Shuffle"

A shuffle repartitions rows across the network so rows with the same key land on the same worker. It is often the expensive step of a distributed query.

Shuffle-key cardinality is a named playback cliff.

Source: MapReduce and Spark.

## Predicate Pushdown

id: predicate-pushdown
status: recognized
source_terms:
  - "Predicate Pushdown"

Predicate pushdown applies a filter as close to the data as possible, ideally inside the file scan.

Source: Relational optimization.

## Projection Pushdown

id: projection-pushdown
status: recognized
source_terms:
  - "Projection Pushdown"

Projection pushdown reads only the columns the query uses.

Source: Columnar scan optimization.

## Partition Pruning

id: partition-pruning
status: recognized
source_terms:
  - "Partition Pruning"

Partition pruning skips partitions whose keys cannot match the query.

Source: Partitioned-table execution.

## Dynamic Partition Pruning

id: dynamic-partition-pruning
status: recognized
source_terms:
  - "Dynamic Partition Pruning"

Dynamic partition pruning uses values discovered at runtime, often from the other side of a join, to skip partitions that static analysis cannot eliminate.

Source: Spark and warehouse optimizers.

## Z-order Pruning

id: z-order-pruning
status: recognized
source_terms:
  - "Z-order Pruning"

Z-order pruning skips files whose Z-order ranges cannot contain the predicate.

Physical layout.

Source: Databricks Z-order.

## Caching Layers (Result Cache, Metadata Cache)

id: caching-layers-result-cache-metadata-cache
status: recognized
source_terms:
  - "Caching Layers (Result Cache, Metadata Cache)"

A result cache stores query answers. A metadata cache stores schemas and statistics. Both must be invalidated when the underlying data or the definition changes.

A cache is not a second metric definition. A stale cache that serves a moved number while marked fresh is a break.

Source: Database caches.

## Materialized View Maintenance

id: materialized-view-maintenance
status: recognized
source_terms:
  - "Materialized View Maintenance"

Materialized-view maintenance refreshes a stored query result when base data changes, either fully or incrementally.

Source: Database view maintenance.

## Incremental Refresh

id: incremental-refresh
status: recognized
source_terms:
  - "Incremental Refresh"

Incremental refresh updates an aggregate or a view from changes since the last refresh. The engine does not recompute the whole result.

Must not restate a served snapshot.

Source: Database and dbt incremental refresh.

## Query Federation

id: query-federation
status: recognized
source_terms:
  - "Query Federation"

Query federation runs one query across tables that live in different engines or catalogs.

A recognized access path. It does not create a second silver.

Source: Federated SQL engines.

## Federated Queries

id: federated-queries
status: recognized
source_terms:
  - "Federated Queries"

A federated query is a single statement whose tables are not all in the engine that parses it.

Source: Query federation practice.

## Pushdown of Filters/Aggregates

id: pushdown-of-filters-aggregates
status: recognized
source_terms:
  - "Pushdown of Filters/Aggregates"

Filter and aggregate pushdown asks a remote source to filter or aggregate. Then the source ships the rows back.

Source: Federated-query optimization.

## Cross-engine Joins

id: cross-engine-joins
status: recognized
source_terms:
  - "Cross-engine Joins"

A cross-engine join combines rows from two execution engines. It is often expensive and easy to mis-estimate.

A playback cliff if it is required for a published grain.

Source: Federated engines.

## Co-location

id: co-location
status: recognized
source_terms:
  - "Co-location"

Co-location stores rows that join together on the same node, so the join does not shuffle.

Physical layout.

Source: Distributed databases.

## On-read / Query-time checks

id: on-read-query-time-checks
status: recognized
source_terms:
  - "On-read / Query-time checks"

An on-read check evaluates a rule when a query runs, rather than when data is written. It can hide a defect until someone asks.

Not sufficient for a published number. Write-time reject or quarantine is the fail-closed path.

Source: Warehouse constraint practice.

## Cost minimization

id: cost-minimization
status: recognized
source_terms:
  - "Cost minimization"

Cost minimization chooses plans, layouts, and refresh schedules that reduce warehouse spend for the same result. The source list names it twice. It is one idea.

A lower bill that changes a number is not a saving. See FinOps.

Source: FinOps and query optimization.
