# quality

Recognized terms. They do not create a seat, a human gate, or a write. An in-force scope note wins where the same idea is also defined there.

## Root-cause analysis for data failures

id: root-cause-analysis-for-data-failures
status: recognized
source_terms:
  - "Root-cause analysis for data failures"

Root-cause analysis for a data failure walks lineage, code changes, and volume shifts to the upstream break. The team does not restart the job and hope.

The Reliability Engineer does this. The write-up goes to incident memory.

Source: Data reliability engineering.

## Trust scoring and data quality as reliability signals

id: trust-scoring-and-data-quality-as-reliability-signals
status: recognized
source_terms:
  - "Trust scoring and data quality as reliability signals"

A trust score rolls quality checks into a number that consumers can read. It is a signal, not a substitute for a failed contract.

A freshness stamp and a quarantine are the signals this org publishes. A composite score does not mark bad data fresh.

Source: Data-observability products.

## Observability platforms purpose-built for data (lineage + metadata + metrics)

id: observability-platforms-purpose-built-for-data-lineage-metadata-metrics
status: recognized
source_terms:
  - "Observability platforms purpose-built for data (lineage + metadata + metrics)"

A data observability platform combines lineage, metadata, and monitors in one product.

The platform can provide one. The duties stay with the Reliability Engineer.

Source: Monte Carlo, Bigeye, and peers.

## Data Governance

id: data-governance
status: recognized
source_terms:
  - "Data Governance"

Data governance is the decision system for who can do what with data: ownership, policy, and compliance. It is not a tool.

Federated computational governance is the form this org uses. Agents do not open a second regime.

Source: DAMA-DMBOK.

## Conformity (schema, data type, pattern matching)

id: conformity-schema-data-type-pattern-matching
status: recognized
source_terms:
  - "Conformity (schema, data type, pattern matching)"

Conformity is whether values match the schema, the type, and the allowed pattern.

A recognized dimension beside the six the quality worker runs. A schema break is handled as schema evolution, not as a quiet cast.

Source: DAMA quality dimensions.

## Integrity (referential, entity, domain integrity)

id: integrity-referential-entity-domain-integrity
status: recognized
source_terms:
  - "Integrity (referential, entity, domain integrity)"

Integrity is whether keys refer to real parents, entities are unique, and values stay inside the domain.

Null foreign keys that an inner join drops are a playback fault. An unknown member is the fail-closed stand-in.

Source: Relational integrity and DAMA.

## Precision / Granularity

id: precision-granularity
status: recognized
source_terms:
  - "Precision / Granularity"

Precision is how exact a value is. Granularity is how fine the detail is. In quality writing they are often paired, and they are not the Kimball grain of a fact table.

Do not use this term for what one row means. That term is grain.

Source: DAMA quality dimensions.

## Reasonableness / Plausibility

id: reasonableness-plausibility
status: recognized
source_terms:
  - "Reasonableness / Plausibility"

Reasonableness asks whether a value is plausible given history or a business bound, even when it is the right type.

A distribution monitor can flag it. The flag does not rewrite the value.

Source: DAMA quality dimensions.

## Relevance

id: relevance
status: recognized
source_terms:
  - "Relevance"

Relevance asks whether the data serves the decision it is offered for. A correct but unused table is not relevant.

Value, on the five Vs, is the playback form of this question.

Source: Wang and Strong’s quality categories.

## Null / Not-null checks

id: null-not-null-checks
status: recognized
source_terms:
  - "Null / Not-null checks"

A null check counts or forbids missing values in a column.

A contract clause when the decision record names it.

Source: SQL constraints and dbt tests.

## Uniqueness / Duplicate checks

id: uniqueness-duplicate-checks
status: recognized
source_terms:
  - "Uniqueness / Duplicate checks"

A uniqueness check asserts one row per key.

The contract test for duplicate natural keys. The rule is `library/data-eng/in-force/natural-key.md`. A weaker substitute fails review.

Source: dbt unique tests and primary keys.

## Referential integrity checks

id: referential-integrity-checks
status: recognized
source_terms:
  - "Referential integrity checks"

A referential-integrity check asserts that every foreign key has a parent row.

An unknown member is preferred to an inner join that drops null keys and still looks fresh.

Source: Relational databases.

## Domain / Enum value checks

id: domain-enum-value-checks
status: recognized
source_terms:
  - "Domain / Enum value checks"

A domain check limits a column to an allowed set of values.

Source: Check constraints and dbt accepted-values tests.

## Range / Boundary checks

id: range-boundary-checks
status: recognized
source_terms:
  - "Range / Boundary checks"

A range check keeps a number inside a minimum and a maximum.

Source: Data-quality tests.

## Format / Regex / Pattern checks

id: format-regex-pattern-checks
status: recognized
source_terms:
  - "Format / Regex / Pattern checks"

A pattern check matches a string against a regular expression or a format.

Source: Data-quality tests.

## Length / Size checks

id: length-size-checks
status: recognized
source_terms:
  - "Length / Size checks"

A length check bounds how long a string or how large a payload can be.

Source: Data-quality tests.

## Cross-field consistency rules

id: cross-field-consistency-rules
status: recognized
source_terms:
  - "Cross-field consistency rules"

A cross-field rule constrains two columns in the same row, such as an end time after a start time.

Source: Data-quality tests.

## Cross-table / Cross-source consistency

id: cross-table-cross-source-consistency
status: recognized
source_terms:
  - "Cross-table / Cross-source consistency"

A cross-table rule asserts that totals or keys agree across tables or sources.

A broken cross-table total is a consistency failure, not a license to average the two numbers.

Source: Reconciliation practice.

## Statistical distribution checks (mean, median, stddev, quantiles)

id: statistical-distribution-checks-mean-median-stddev-quantiles
status: recognized
source_terms:
  - "Statistical distribution checks (mean, median, stddev, quantiles)"

A distribution check compares summary statistics to a reference or a threshold.

The distribution monitor uses these. They do not impute replacements.

Source: Data profiling.

## Outlier / Anomaly detection

id: outlier-anomaly-detection
status: recognized
source_terms:
  - "Outlier / Anomaly detection"

Outlier detection flags values far from the rest of the distribution.

A signal. Not a silent delete.

Source: Statistics and data quality.

## Volume / Row-count anomaly detection

id: volume-row-count-anomaly-detection
status: recognized
source_terms:
  - "Volume / Row-count anomaly detection"

A volume anomaly flags a row count outside the expected band.

See distribution monitor.

Source: Data observability.

## Schema drift detection

id: schema-drift-detection
status: recognized
source_terms:
  - "Schema drift detection"

Schema drift detection notices added, removed, or retyped fields. The support name Schema drift opens `library/data-eng/in-force/schema-evolution.md`.

A break quarantines. The Reliability Engineer orders the halt. The Release worker stops gold promotion. The break does not auto-alter a published contract.

Source: Data observability.

## Freshness / Latency checks

id: freshness-latency-checks
status: recognized
source_terms:
  - "Freshness / Latency checks"

A freshness check compares arrival time or a watermark to an SLO.

The freshness stamp is what consumers read. The check is what sets it.

Source: Data observability.

## Completeness percentage thresholds

id: completeness-percentage-thresholds
status: recognized
source_terms:
  - "Completeness percentage thresholds"

A completeness threshold fails a load when the share of non-null or matched values falls below a line.

A gate or a quarantine. Not an imputed fill to get back over the line.

Source: Data-quality tests.

## Business rule validations

id: business-rule-validations
status: recognized
source_terms:
  - "Business rule validations"

A business-rule validation encodes a domain rule, such as which event types count toward a metric.

If the rule is the metric definition, changing it is a human gate.

Source: Analytics-engineering tests.

## Historical trend comparisons

id: historical-trend-comparisons
status: recognized
source_terms:
  - "Historical trend comparisons"

A trend comparison checks a metric or a volume against its own history.

A detector. Period-over-period reporting is a separate, governed presentation.

Source: Data observability.

## Reconciliation checks (source-to-target, batch-to-batch)

id: reconciliation-checks-source-to-target-batch-to-batch
status: recognized
source_terms:
  - "Reconciliation checks (source-to-target, batch-to-batch)"

A reconciliation check compares counts or sums from a source to a target, or from one batch to the next.

A failed reconciliation quarantines or pages. It does not silently adjust the published sum.

Source: Financial and warehouse controls.

## Declarative / Rule-based (Expectation suites, dbt tests, SQL assertions, constraints)

id: declarative-rule-based-expectation-suites-dbt-tests-sql-assertions-constraints
status: recognized
source_terms:
  - "Declarative / Rule-based (Expectation suites, dbt tests, SQL assertions, constraints)"

Declarative checks state the rule and let a runner enforce it. Expectation suites, dbt tests, SQL assertions, and database constraints are four runners.

The runner is a parameter. The clause on the decision record is the rule.

Source: Great Expectations, dbt, and SQL.

## Statistical & Profiling (data profiling, distribution comparison, Z-score / IQR, control charts)

id: statistical-profiling-data-profiling-distribution-comparison-z-score-iqr-control-charts
status: recognized
source_terms:
  - "Statistical & Profiling (data profiling, distribution comparison, Z-score / IQR, control charts)"

Profiling summarizes a dataset. Z-scores, the interquartile range, and control charts flag points that leave a statistical band.

Detectors for the distribution monitor.

Source: Statistical process control and data profiling.

## Constraint enforcement at write time (primary keys, foreign keys, check constraints)

id: constraint-enforcement-at-write-time-primary-keys-foreign-keys-check-constraints
status: recognized
source_terms:
  - "Constraint enforcement at write time (primary keys, foreign keys, check constraints)"

Write-time constraints reject a row that violates a key or a check, in the engine, as the write happens.

Preferred to discovering the violation in a dashboard.

Source: Relational databases and table formats that enforce constraints.

## Great Expectations

id: great-expectations
status: recognized
source_terms:
  - "Great Expectations"

Great Expectations is a library. It declares data expectations and validates datasets against them.

A parameter, not a seat.

Source: Great Expectations project.

## dbt tests + dbt expectations

id: dbt-tests-dbt-expectations
status: recognized
source_terms:
  - "dbt tests + dbt expectations"

The dbt tests are assertions in a dbt project. The dbt-expectations package adds a larger library of tests in that style.

A parameter. The test worker’s clauses are the requirement.

Source: dbt and the dbt-expectations package.

## Soda / Soda Core

id: soda-soda-core
status: recognized
source_terms:
  - "Soda / Soda Core"

Soda Core runs data-quality checks declared in SodaCL, usually in a pipeline.

A parameter.

Source: Soda project.

## Monte Carlo, Bigeye, Anomalo, Datafold

id: monte-carlo-bigeye-anomalo-datafold
status: recognized
source_terms:
  - "Monte Carlo, Bigeye, Anomalo, Datafold"

Monte Carlo, Bigeye, Anomalo, and Datafold are commercial data-observability or data-diff products. They monitor or compare tables. They do not own the metric definition.

A platform choice. Duties stay with the Reliability Engineer.

Source: Those vendors.

## Deequ (Spark-based)

id: deequ-spark-based
status: recognized
source_terms:
  - "Deequ (Spark-based)"

Deequ is a Spark library. It declares and computes data-quality constraints at scale.

A parameter.

Source: AWS Deequ.

## Apache Griffin

id: apache-griffin
status: recognized
source_terms:
  - "Apache Griffin"

Apache Griffin is a data-quality platform that measures accuracy and other dimensions against a reference.

A parameter.

Source: Apache Griffin.

## Custom SQL / Python validation frameworks

id: custom-sql-python-validation-frameworks
status: recognized
source_terms:
  - "Custom SQL / Python validation frameworks"

A custom validation framework is in-house code that runs checks. It is legitimate when the checks are the contract clauses and are versioned.

The clause matters more than the runner.

Source: Internal engineering.

## OpenLineage + quality metadata

id: openlineage-quality-metadata
status: recognized
source_terms:
  - "OpenLineage + quality metadata"

OpenLineage is an open specification for lineage events. Quality metadata on those events ties a check result to the dataset version it judged.

The lineage term is in force. The transform worker emits this record on the blackboard when its table lands.

Source: OpenLineage.

## Data quality libraries in Spark, Pandas, Polars, DuckDB

id: data-quality-libraries-in-spark-pandas-polars-duckdb
status: recognized
source_terms:
  - "Data quality libraries in Spark, Pandas, Polars, DuckDB"

These are in-process libraries. They assert quality on dataframes or Spark tables.

Parameters.

Source: Those projects.

## Alerting on threshold violations (PagerDuty, Slack, email)

id: alerting-on-threshold-violations-pagerduty-slack-email
status: recognized
source_terms:
  - "Alerting on threshold violations (PagerDuty, Slack, email)"

Alerting notifies a human when a monitor crosses a line. PagerDuty, Slack, and email are channels.

A page is not a repair. The on-call path is the Reliability Engineer’s.

Source: Incident tooling.

## Quality scorecards and dashboards

id: quality-scorecards-and-dashboards
status: recognized
source_terms:
  - "Quality scorecards and dashboards"

A quality scorecard shows check results over time for the people who own the data.

A view. It does not change a metric.

Source: Data-governance practice.

## Automated root-cause analysis (column, upstream table, pipeline)

id: automated-root-cause-analysis-column-upstream-table-pipeline
status: recognized
source_terms:
  - "Automated root-cause analysis (column, upstream table, pipeline)"

Automated root-cause analysis ranks likely upstream columns, tables, or jobs when a check fails.

An aid to the Reliability Engineer. The incident memory is still written by the commander.

Source: Data-observability products.

## Audit logging of all quality check results

id: audit-logging-of-all-quality-check-results
status: recognized
source_terms:
  - "Audit logging of all quality check results"

An audit log of check results records what was tested, against which version, and whether it passed.

Required for contract tests. It is not the agent action audit log, which is a separate record.

Source: Compliance practice.

## Versioned expectation suites and rule history

id: versioned-expectation-suites-and-rule-history
status: recognized
source_terms:
  - "Versioned expectation suites and rule history"

Versioning expectation suites keeps the old rule so a change in failures can be tied to a change in the rule.

Part of reproducibility.

Source: Great Expectations and similar tools.

## Feedback loops from consumers back to producers

id: feedback-loops-from-consumers-back-to-producers
status: recognized
source_terms:
  - "Feedback loops from consumers back to producers"

A consumer feedback loop reports a bad number to the team that produces it, and the producer changes the contract or the pipeline.

A consumer commitment can name that path. An agent does not silently edit the producer.

Source: Data-product practice.

## Scheduled profiling and monitoring jobs

id: scheduled-profiling-and-monitoring-jobs
status: recognized
source_terms:
  - "Scheduled profiling and monitoring jobs"

Scheduled profiling jobs compute statistics and monitors on a clock.

Platform or Reliability scheduling. Not a second transform.

Source: Data observability.

## Human-in-the-loop review queues

id: human-in-the-loop-review-queues
status: recognized
source_terms:
  - "Human-in-the-loop review queues"

A review queue holds rejected or quarantined records for a person to disposition.

In this org the Reliability Engineer decides disposition from a written playbook. The remediation worker drains the store only as that playbook says. A replay into a published surface comes to the owner. The queue does not authorize imputation.

Source: Data-quality operations.

## Imputation strategies (mean, median, mode, model-based, forward/back fill)

id: imputation-strategies-mean-median-mode-model-based-forward-back-fill
status: recognized
source_terms:
  - "Imputation strategies (mean, median, mode, model-based, forward/back fill)"

Imputation fills a missing value with a statistic, a model, or a nearby value. The filled value was not observed.

Not an unattended action. A published number does not gain imputed rows quietly.

Source: Statistical missing-data practice.

## Standardization / Normalization rules

id: standardization-normalization-rules
status: recognized
source_terms:
  - "Standardization / Normalization rules"

Standardization rewrites values into a canonical form, such as a country code or a unit. It changes the stored representation on purpose.

Not an unattended remediation. If a published column’s meaning changes, that is a promise change.

Source: Data cleaning.

## Record linkage / Entity resolution

id: record-linkage-entity-resolution
status: recognized
source_terms:
  - "Record linkage / Entity resolution"

Record linkage finds records that refer to the same entity across sources. It is the operational name for entity resolution.

Not an unattended merge of published keys.

Source: Fellegi-Sunter and later linkage methods.

## Data repair pipelines

id: data-repair-pipelines
status: recognized
source_terms:
  - "Data repair pipelines"

A data repair pipeline rewrites bad values according to rules. It is a transform with side effects on history.

A silver or gold rewrite waits on a human gate.

Source: Data-cleaning research.

## Source system feedback loops

id: source-system-feedback-loops
status: recognized
source_terms:
  - "Source system feedback loops"

A source-system feedback loop sends defects back to the operational system that produced them, so the next record is born clean.

Allowed as a proposal. It is not a warehouse write.

Source: Data-quality operations.

## Automated rule suggestion from historical failures

id: automated-rule-suggestion-from-historical-failures
status: recognized
source_terms:
  - "Automated rule suggestion from historical failures"

Rule suggestion proposes a new check from past incidents. A person accepts it before it becomes a contract clause.

A draft. The decision record names the tests that run.

Source: Data-quality tooling.

## Quality-driven data contracts enforcement

id: quality-driven-data-contracts-enforcement
status: recognized
source_terms:
  - "Quality-driven data contracts enforcement"

Quality-driven enforcement fails a publish when the contract’s checks fail. The failure is not only a document, and the publish does not ship.

This is fail-closed enforcement of the data contract.

Source: Data-contract practice.

## Access Control Policies

id: access-control-policies
status: recognized
source_terms:
  - "Access Control Policies"

An access-control policy states which principals can read or write which data.

The platform enforces it. Agents do not widen it.

Source: NIST access-control guidance.

## Fine-grained Authorization

id: fine-grained-authorization
status: recognized
source_terms:
  - "Fine-grained Authorization"

Fine-grained authorization decides at the level of a row, a column, or a cell, not only a whole table.

Row-level and column-level security are the in-force forms.

Source: Warehouse security.

## Data Classification

id: data-classification
status: recognized
source_terms:
  - "Data Classification"

Data classification labels data by sensitivity, such as public, internal, or restricted, so handling rules can attach to the label.

A platform and governance input. This org does not invent a second scheme.

Source: Security practice.

## PII Detection & Masking

id: pii-detection-masking
status: recognized
source_terms:
  - "PII Detection & Masking"

PII detection finds personal data. Masking hides or transforms it for principals who must not see it.

Platform-enforced. An agent does not copy raw PII into a prompt or a blackboard record.

Source: Privacy engineering.

## Differential Privacy

id: differential-privacy
status: recognized
source_terms:
  - "Differential Privacy"

Differential privacy adds calibrated noise so a published statistic does not reveal whether one person was in the data.

Not in force. A metric that used it can say so in its definition.

Source: Dwork’s differential privacy.

## Synthetic Data for Privacy

id: synthetic-data-for-privacy
status: recognized
source_terms:
  - "Synthetic Data for Privacy"

Synthetic data for privacy replaces real rows with generated rows so analysts can work without the original personal data.

Not a published business metric.

Source: Privacy engineering.

## Audit Logging

id: audit-logging
status: recognized
source_terms:
  - "Audit Logging"

Audit logging records who did what, to which data, and when, so an action can be reconstructed.

Agent actions have their own audit log in the fixtures. Quality-check logs are the other log. Neither replaces the other.

Source: Security practice.

## Data Observability

id: data-observability
status: recognized
source_terms:
  - "Data Observability"

Data observability is the ability to tell, from freshness, volume, schema, and distribution, whether data is fit to use.

The Reliability Engineer’s monitors.

Source: The data-observability category.

## Pipeline Observability

id: pipeline-observability
status: recognized
source_terms:
  - "Pipeline Observability"

Pipeline observability shows task state, retries, and runtime, as distinct from the quality of the rows.

The Platform Engineer watches the pipeline DAG. A green task does not make a bad number fresh.

Source: Orchestrators and data observability.

## Schema Drift Detection

id: schema-drift-detection-observability
status: recognized
redirect: schema-drift-detection
source_terms:
  - "Schema Drift Detection"

The same idea as schema drift detection, named again on the source list under observability. One practice: notice an unplanned schema change. The support name Schema drift opens `library/data-eng/in-force/schema-evolution.md`.

Handled as a schema break.

Source: Data observability.

## Anomaly Detection on Metrics

id: anomaly-detection-on-metrics
status: recognized
source_terms:
  - "Anomaly Detection on Metrics"

Anomaly detection on metrics flags a governed number that moved in a way history did not prepare you for.

An insight or a page. It does not change the number.

Source: Metric monitoring.

## Query Cost Estimation

id: query-cost-estimation
status: recognized
source_terms:
  - "Query Cost Estimation"

Query cost estimation predicts the warehouse spend or the bytes a query will scan before it runs.

A guardrail input for the query plane. It is not FinOps itself.

Source: Warehouse consoles.

## Vector Embeddings

id: vector-embeddings
status: recognized
source_terms:
  - "Vector Embeddings"

A vector embedding is a list of numbers that places an object in a space where proximity means similarity.

Not a metric.

Source: Representation learning.

## Multimodal Data (Text + Image + Tabular)

id: multimodal-data-text-image-tabular
status: recognized
source_terms:
  - "Multimodal Data (Text + Image + Tabular)"

Multimodal data combines text, images, and tables in one product. Each mode has its own quality rules.

Out of scope for this charge.

Source: Multimodal ML.

## Graph Neural Networks on Data Graphs

id: graph-neural-networks-on-data-graphs
status: recognized
source_terms:
  - "Graph Neural Networks on Data Graphs"

A graph neural network learns from the structure of a graph, not only from row features.

Out of scope.

Source: GNN literature.

## Causal Graphs

id: causal-graphs
status: recognized
source_terms:
  - "Causal Graphs"

A causal graph draws assumed cause-and-effect edges. It is a hypothesis, not a lineage graph.

Insight material. Lineage remains the derivation graph.

Source: Pearl’s causal graphs.

## Causal Discovery

id: causal-discovery
status: recognized
source_terms:
  - "Causal Discovery"

Causal discovery tries to infer a causal graph from data. The result is sensitive to assumptions and is not a measurement.

Not a governed metric.

Source: Causal-discovery research.

## Synthetic Data Pipelines

id: synthetic-data-pipelines
status: recognized
source_terms:
  - "Synthetic Data Pipelines"

A synthetic-data pipeline generates tables for test or privacy use.

Fixtures can use synthetic inputs. Published metrics must not.

Source: Synthetic-data practice.

## Differential Privacy Mechanisms

id: differential-privacy-mechanisms
status: recognized
source_terms:
  - "Differential Privacy Mechanisms"

A differential-privacy mechanism is the specific noise or sampling procedure that meets a stated privacy budget.

Not in force.

Source: Dwork and Roth.

## Federated Learning Data Considerations

id: federated-learning-data-considerations
status: recognized
source_terms:
  - "Federated Learning Data Considerations"

Federated learning trains a model on data that stays in place. The data questions are what leaves the site and how the updates are aggregated.

Out of scope. Not the same word as federated computational governance.

Source: Federated-learning literature.

## Zero-copy Data Sharing

id: zero-copy-data-sharing
status: recognized
source_terms:
  - "Zero-copy Data Sharing"

Zero-copy sharing lets another account read the same storage without a second physical copy, as in Snowflake shares or similar features.

A platform feature. It does not duplicate silver.

Source: Cloud-warehouse sharing.

## Reverse ETL to Operational Systems

id: reverse-etl-to-operational-systems
status: recognized
source_terms:
  - "Reverse ETL to Operational Systems"

The same path as reverse ETL, named again as an architectural pattern: analytical results written back to operational systems.

Out of scope until that consumer exists.

Source: Reverse-ETL products.

## Event-driven Data Architectures

id: event-driven-data-architectures
status: recognized
source_terms:
  - "Event-driven Data Architectures"

An event-driven data architecture reacts to events rather than to a schedule.

Used where velocity requires a stream. Not a second transform.

Source: Event-driven architecture.

## Change Data Capture Everywhere

id: change-data-capture-everywhere
status: recognized
source_terms:
  - "Change Data Capture Everywhere"

“CDC everywhere” is the slogan. It means every source is captured by log. It is not a requirement that every source has a log.

Where a source cannot emit a log, record the exception. Do not invent a second full copy.

Source: CDC marketing and practice.

## Serverless Query Engines

id: serverless-query-engines
status: recognized
source_terms:
  - "Serverless Query Engines"

A serverless query engine runs SQL without a cluster the user sizes, and bills by bytes scanned.

A platform parameter.

Source: Cloud warehouses and serverless query services.

## Lakehouse Query Acceleration

id: lakehouse-query-acceleration
status: recognized
source_terms:
  - "Lakehouse Query Acceleration"

Lakehouse query acceleration caches, indexes, or rewrites lake files so interactive queries are faster.

Physical acceleration. It does not change a definition.

Source: Warehouse and lakehouse engines.

## Data value chain consolidation (AI reducing specialized roles)

id: data-value-chain-consolidation-ai-reducing-specialized-roles
status: recognized
source_terms:
  - "Data value chain consolidation (AI reducing specialized roles)"

Value-chain consolidation is the claim that one role, aided by AI, can cover work that used to be split across many specialists.

This org still keeps the five standing seats. If those seats collapse, the failure is a second number and a quiet rewrite.

Source: Current industry commentary on AI and data teams.

## AI Data Engineer

id: ai-data-engineer
status: recognized
source_terms:
  - "AI Data Engineer"

An AI data engineer is a title for a person who uses agents to build and operate data products. The title does not name which decisions remain human.

The human decisions are trust ownership and the human gates. The title is not a seat beside the data product owner.

Source: Job-market usage.
