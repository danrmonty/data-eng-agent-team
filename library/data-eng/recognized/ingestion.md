# ingestion

Recognized terms. They do not create a seat, a human gate, or a write. An in-force scope note wins where the same idea is also defined there.

## ETL

id: etl
status: recognized
source_terms:
  - "ETL"

Extract, transform, load: transform data before it lands in the analytical store. The transform is outside the warehouse.

Not required. ELT is allowed. Either way there is one silver, not two transforms.

Source: Classical data-warehouse integration.

## ELT

id: elt
status: recognized
source_terms:
  - "ELT"

Extract, load, transform: land raw data first and transform it in the analytical store. Bronze-then-silver is the medallion form.

Compatible with immutable bronze and contracted silver.

Source: Modern warehouse practice.

## Reverse ETL

id: reverse-etl
status: recognized
source_terms:
  - "Reverse ETL"

Reverse ETL copies analytical results back into operational tools such as a CRM. It is an activation path, not a warehouse model.

Out of scope until a consumer of that path exists. A second copy of the transform is still forbidden.

Source: The reverse-ETL product category.

## CDC (Change Data Capture)

id: cdc-change-data-capture
status: recognized
source_terms:
  - "CDC (Change Data Capture)"

Change data capture reads inserts, updates, and deletes from a source, usually from the database log, and emits them as a stream.

The ingestion worker uses CDC when the source needs near-real-time change, once per source.

Source: Database log-based CDC.

## Debezium

id: debezium
status: recognized
source_terms:
  - "Debezium"

Debezium is an open-source CDC system that tails database transaction logs and writes change events, often to Kafka.

A possible engine parameter, not a seat.

Source: Debezium project.

## Kafka Connect

id: kafka-connect
status: recognized
source_terms:
  - "Kafka Connect"

Kafka Connect runs connectors that move data between Kafka and other systems, with offset management and parallelism built in.

A possible engine parameter, not a seat.

Source: Apache Kafka Connect.

## Exactly-once Semantics

id: exactly-once-semantics
status: recognized
source_terms:
  - "Exactly-once Semantics"

Exactly-once semantics claims each event affects the result once, even under retries. In practice this is usually effectively-once: at-least-once delivery plus an idempotent, transactional, or deduplicated sink.

This org requires idempotency. It does not require a vendor exactly-once switch.

Source: Stream-processing literature, including Kafka and Flink exactly-once discussions.

## At-least-once

id: at-least-once
status: recognized
source_terms:
  - "At-least-once"

At-least-once delivery means a record is delivered one or more times. Duplicates are possible. Loss is not, if the consumer acknowledges only after a durable write.

Legal only because sinks are idempotent.

Source: Messaging systems.

## Pipeline homogeneity

id: pipeline-homogeneity
status: recognized
source_terms:
  - "Pipeline homogeneity"

Pipeline homogeneity means the same task shape, tooling, and failure behavior everywhere, so operators are not surprised by a one-off path.

The functional rules are the homogeneous shape: one table, pure tasks, idempotent writes.

Source: DataOps practice.

## Orchestration (Airflow, Dagster, Prefect, Temporal)

id: orchestration-airflow-dagster-prefect-temporal
status: recognized
source_terms:
  - "Orchestration (Airflow, Dagster, Prefect, Temporal)"

An orchestrator schedules tasks, tracks dependencies, and retries failures. Airflow, Dagster, Prefect, and Temporal are four implementations with different models of state.

The Platform Engineer owns the pipeline DAG. The product is a parameter.

Source: Those projects.

## Task Dependencies

id: task-dependencies
status: recognized
source_terms:
  - "Task Dependencies"

A task dependency says one task must succeed before another starts. The orchestrator, not the SQL, must own that edge.

Expressed in the pipeline DAG.

Source: Workflow engines.

## Retries

id: retries
status: recognized
source_terms:
  - "Retries"

A retry runs a failed task again. It is safe only when the task is idempotent.

Platform task retries are not the Supervisor’s agent timeout. See timeout and retry for agent steps.

Source: Workflow engines.

## DataOps

id: dataops
status: recognized
source_terms:
  - "DataOps"

DataOps applies continuous integration, testing, and monitoring to data pipelines so changes ship in small, checked steps.

Gradual enforcement and pre-deployment checks are the pieces this org staffs.

Source: The DataOps manifesto and related practice.

## Avro/Protobuf Contracts

id: avro-protobuf-contracts
status: recognized
source_terms:
  - "Avro/Protobuf Contracts"

An Avro or Protobuf contract is a schema file that producers and consumers share. They usually share it through a registry. A field change is then a versioned event.

One way to implement a data contract. The contract is the in-force term.

Source: Apache Avro and Protocol Buffers.

## Data Quality Checks (Great Expectations, dbt tests, Soda)

id: data-quality-checks-great-expectations-dbt-tests-soda
status: recognized
source_terms:
  - "Data Quality Checks (Great Expectations, dbt tests, Soda)"

Data quality checks assert something about a dataset. Great Expectations, dbt tests, and Soda are three ways to write those assertions.

The tool is a parameter. The contract clause is the requirement.

Source: Those projects.

## Batch validation jobs (post-load quality gates)

id: batch-validation-jobs-post-load-quality-gates
status: recognized
source_terms:
  - "Batch validation jobs (post-load quality gates)"

A batch validation job runs after a load and blocks or warns before consumers see the data.

A quality gate on the pipeline DAG. It does not replace inline reject-or-quarantine.

Source: Warehouse quality practice.

## Metadata Propagation

id: metadata-propagation
status: recognized
source_terms:
  - "Metadata Propagation"

Metadata propagation copies ownership, descriptions, and classifications to downstream tables so they are not retyped by hand.

Useful and not a substitute for a contract.

Source: Catalog and lineage tools.

## Persistent immutable staging area

id: persistent-immutable-staging-area
status: recognized
source_terms:
  - "Persistent immutable staging area"

A persistent immutable staging area keeps the landed raw data. Any later layer can be rebuilt. The rebuild does not go back to the source.

That area is the bronze layer.

Source: Beauchemin’s functional data engineering.
