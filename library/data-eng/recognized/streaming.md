# streaming

Recognized terms. They do not create a seat, a human gate, or a write. An in-force scope note wins where the same idea is also defined there.

## Apache Kafka

id: apache-kafka
status: recognized
source_terms:
  - "Apache Kafka"

Kafka is a distributed commit log. Producers append records. Consumers read them by offset. Retention, not deletion on read, is the default.

A possible engine parameter, not a seat.

Source: Apache Kafka documentation. Jay Kreps, Neha Narkhede, and Jun Rao.

## Topics

id: topics
status: recognized
source_terms:
  - "Topics"

A topic is a named stream in Kafka, split into partitions for parallelism.

Source: Apache Kafka.

## Partitions

id: partitions
status: recognized
source_terms:
  - "Partitions"

A Kafka partition is an ordered, append-only shard of a topic. Order is guaranteed inside one partition, not across them.

Not a table partition. Say Kafka partition or table partition.

Source: Apache Kafka.

## Consumer Groups

id: consumer-groups
status: recognized
source_terms:
  - "Consumer Groups"

A consumer group divides a topic’s partitions across cooperating consumers so each partition is read by one member at a time.

Source: Apache Kafka.

## Offsets

id: offsets
status: recognized
source_terms:
  - "Offsets"

An offset is a consumer’s position in a partition. Committing an offset says the consumer handled the records before it.

Remediation can replay from an offset. The sink must be idempotent.

Source: Apache Kafka.

## Log Compaction

id: log-compaction
status: recognized
source_terms:
  - "Log Compaction"

Log compaction keeps the latest record for each key and drops older ones, so a topic can hold a changelog of current state.

A source technique. It is not silver.

Source: Apache Kafka log compaction.

## Kafka Streams

id: kafka-streams
status: recognized
source_terms:
  - "Kafka Streams"

Kafka Streams is a library for stateful stream processing inside an application, using Kafka for data and for state changelog.

A possible engine parameter.

Source: Apache Kafka Streams.

## ksqlDB

id: ksqldb
status: recognized
source_terms:
  - "ksqlDB"

ksqlDB runs continuous SQL queries over Kafka topics.

A possible engine parameter. SQL here is not the warehouse metric definition.

Source: ksqlDB documentation.

## Flink

id: flink
status: recognized
source_terms:
  - "Flink"

Apache Flink is a stream processor with event-time windows, watermarks, and checkpoints for fault-tolerant state.

A possible engine parameter. Stream checkpoint in this org follows Flink’s sense when Flink is the engine.

Source: Apache Flink documentation.

## Spark Structured Streaming

id: spark-structured-streaming
status: recognized
source_terms:
  - "Spark Structured Streaming"

Structured Streaming is Spark’s engine for continuous or micro-batch queries over streams, with a checkpoint for recovery.

A possible engine parameter.

Source: Apache Spark Structured Streaming.

## Beam

id: beam
status: recognized
source_terms:
  - "Beam"

Apache Beam is an API for batch and stream pipelines. It describes the dataflow model and runs on several engines, including Flink and Spark.

A possible API choice, not a seat.

Source: Apache Beam. Akidau et al.

## Exactly-once Processing

id: exactly-once-processing
status: recognized
source_terms:
  - "Exactly-once Processing"

Exactly-once processing means retries do not double-apply operator state or sink writes. Engines implement it with checkpoints plus transactional or idempotent sinks.

The requirement in force is idempotency, not a particular engine flag.

Source: Flink and Kafka exactly-once discussions.

## Windowing (Tumbling, Sliding, Session, Global)

id: windowing-tumbling-sliding-session-global
status: recognized
source_terms:
  - "Windowing (Tumbling, Sliding, Session, Global)"

A window groups events for aggregation. Tumbling windows tile time. Sliding windows overlap. Session windows close after a gap. A global window holds everything until a trigger fires.

The question set’s time item names the window when a near-real-time metric needs one. Calendar grains are served snapshots, not stream windows.

Source: Akidau et al., the dataflow model.

## Triggers

id: triggers
status: recognized
source_terms:
  - "Triggers"

A trigger decides when a window emits a result: at the watermark, on element count, or on processing time. Early firings are refinements, not new metrics.

A refinement must not be published as a second metric id.

Source: Akidau et al., the dataflow model.

## State Management

id: state-management
status: recognized
source_terms:
  - "State Management"

Stream state is the memory an operator keeps between events, such as a running aggregate, keyed and checkpointed.

Keyed state that explodes at 10x is a Platform playback cliff.

Source: Flink and the dataflow model.

## Stream-Table Duality

id: stream-table-duality
status: recognized
source_terms:
  - "Stream-Table Duality"

Stream-table duality says a stream is a changelog of a table, and a table is the current fold of a stream. Kafka and Flink use this as the basic model.

A serving refresh is the stream side. A served snapshot is a table that no longer accepts the changelog.

Source: Confluent and Flink documentation on stream-table duality.

## Event Sourcing

id: event-sourcing
status: recognized
source_terms:
  - "Event Sourcing"

Event sourcing stores the sequence of events as the system of record. Current state is the fold of those events.

Compatible with immutable event silver. It is not required of every source.

Source: Martin Fowler’s event-sourcing pattern.

## CQRS

id: cqrs
status: recognized
source_terms:
  - "CQRS"

Command Query Responsibility Segregation uses a different model for writes than for reads. The read model can be a star or a serving surface.

One silver with many servings is a read-side split, not a second write model of the same facts.

Source: Greg Young. Fowler’s CQRS note.

## Outbox Pattern

id: outbox-pattern
status: recognized
source_terms:
  - "Outbox Pattern"

The outbox pattern writes a business change and an outbound event in the same database transaction, then a relay publishes the event. It avoids a dual write.

A source-system pattern. This org does not dual-write a fix into two published tables.

Source: Transactional outbox, as used with CDC.

## CDC Streams

id: cdc-streams
status: recognized
source_terms:
  - "CDC Streams"

A CDC stream is the continuous feed of change events from a capture system.

One ingest of that stream. Not a second copy of the transform.

Source: CDC practice.

## Real-time Feature Serving

id: real-time-feature-serving
status: recognized
source_terms:
  - "Real-time Feature Serving"

Real-time feature serving returns freshly computed model features at request time, usually from an online store.

Out of scope until a model-serving consumer exists.

Source: Feature-store architecture.

## Streaming / Continuous validation (Flink, Kafka Streams, Spark Structured Streaming)

id: streaming-continuous-validation-flink-kafka-streams-spark-structured-streaming
status: recognized
source_terms:
  - "Streaming / Continuous validation (Flink, Kafka Streams, Spark Structured Streaming)"

Continuous validation runs quality checks inside the stream processor so a bad event can be quarantined before it lands in a published view.

The quality worker’s continuous checks. The engine is a parameter.

Source: Flink, Kafka Streams, and Structured Streaming.
