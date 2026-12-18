# Data Engineering Terms for SI

**Master Term List**  
*(Full rebuilt hierarchical version with elevated sections)*

### Data Architecture & Storage

**Core Paradigms**
- Data Warehouse
- Data Lake
- Lakehouse
- Data Mesh
- Data Fabric
- Medallion Architecture (Bronze/Silver/Gold)
- Lambda Architecture
- Kappa Architecture

**Storage Formats & Engines**
- Columnar Storage (Parquet, ORC, Delta, Iceberg, Hudi)
- Row-oriented Storage
- Object Storage (S3, GCS, ADLS)
- File Formats (Avro, Protobuf, JSON, CSV)
- Open Table Formats Interoperability
- Change Data Feed (CDF)

**Physical Optimization Techniques**
- Partitioning
- Clustering
- Z-order / Liquid Clustering
- Compaction
- Vacuuming
- Bucketing
- Data Skipping
- Bloom Filters

### Data Characteristics for Decision-Making (The 5 Vs)
- Volume (how big is the data)
- Velocity (how frequently it is refreshed)
- Variety (number and type of sources)
- Veracity (how much the data can be trusted)
- Value (business value delivered)

**Schema & Time Management**
- Schema Evolution
- Schema-on-Read vs Schema-on-Write
- Time Travel / Snapshot Isolation
- Late-arriving Data
- Schema Validation (JSON Schema, Avro, Protobuf, Iceberg/Delta schema enforcement)

**Modeling Patterns**
- Slowly Changing Dimensions (SCD Type 0/1/2/3/4/6)
- Data Vault 2.0 (Hubs, Links, Satellites)
  Glossary: `library/data-eng/recognized/data-vault.md`.
- Entity-centric modeling
- Kimball Dimensional Modeling
- Star Schema
- Snowflake Schema
- Conformed Dimensions
- Fact Tables (Transactional, Periodic Snapshot, Accumulating Snapshot)
- Aggregate Tables
- Materialized Views
- Incremental Models
- Write-once, read-many immutable patterns at the partition level

**Architectural Principles**
- Failure as a first-class citizen
- Architect for scalability

### Ingestion, Pipelines & Orchestration

**Ingestion Patterns**
- ETL
- ELT
- Reverse ETL
- CDC (Change Data Capture)
- Debezium
- Kafka Connect
- Streaming Ingestion
- Batch Ingestion

**Reliability & Semantics**
- Idempotency
- Idempotent pipelines
- Exactly-once Semantics
- At-least-once
- Deduplication
- Dead Letter Queues
- Backpressure
- Quarantine / Dead-letter queues for failed records
- Failure as a first-class citizen
- Pipeline homogeneity

**Orchestration & Workflow**
- Orchestration (Airflow, Dagster, Prefect, Temporal)
- DAGs
- Task Dependencies
- Retries
- SLA Monitoring
- Quality gates in orchestration (fail DAG on threshold breach)
- DataOps

**Contracts & Quality Gates**
- Data Contracts
- Schema Registry
- Avro/Protobuf Contracts
- Data Quality Checks (Great Expectations, dbt tests, Soda)
- Freshness SLAs
- Volume Anomalies
- Completeness
- Uniqueness
- Validity
- Consistency
- Accuracy
- Inline / Write-time validation (reject, quarantine, or transform on ingest)
- Batch validation jobs (post-load quality gates)
- Pre-deployment CI checks on data pipelines
- Gradual enforcement (warn → fail)

**Lineage & Metadata**
- Lineage Tracking (Column-level, Table-level)
- Impact Analysis
- Metadata Propagation
- Lineage-aware impact analysis when quality fails

### Functional Data Engineering
- Functional data engineering
- Pure tasks / pure functions (no side effects)
- Idempotent tasks
- Immutable partitions
- Persistent immutable staging area
- Unit of work (one task → one table or one partition)
- Reproducibility via immutable data + versioned logic
- Dimension snapshots (as alternative to classic Type-2 SCDs)
- Overwrite-by-partition semantics

### Streaming & Real-time

**Messaging & Platforms**
- Apache Kafka
- Topics
- Partitions
- Consumer Groups
- Offsets
- Log Compaction
- Kafka Streams
- ksqlDB
- Flink
- Spark Structured Streaming
- Beam

**Stream Processing Concepts**
- Exactly-once Processing
- Windowing (Tumbling, Sliding, Session, Global)
- Triggers
- Allowed Lateness
- Watermarks
- Event Time vs Processing Time
- Late Data Handling
- State Management
- Checkpointing
- Savepoints
- Stream-Table Duality

**Architectural Patterns**
- Event Sourcing
- CQRS
- Outbox Pattern
- CDC Streams
- Real-time Feature Serving
- Streaming / Continuous validation (Flink, Kafka Streams, Spark Structured Streaming)
- Change Data Feed (CDF)

### Query Engines & Optimization

**Optimizer Fundamentals**
- SQL (ANSI, Dialect Differences)
- Query Optimization
- Cost-based Optimizer
- Rule-based Optimizer
- Statistics
- Histograms
- Cardinality Estimation

**Join & Execution Strategies**
- Join Strategies (Nested Loop, Hash, Merge, Broadcast, Sort-merge, Shuffle)
- Broadcast Join vs Shuffle Join
- Vectorized Execution
- Code Generation
- JIT Compilation
- Adaptive Query Execution
- Spill to Disk
- Memory Management
- Shuffle

**Pushdown & Pruning**
- Predicate Pushdown
- Projection Pushdown
- Partition Pruning
- Dynamic Partition Pruning
- Z-order Pruning
- Data Skipping

**Caching & Acceleration**
- Caching Layers (Result Cache, Metadata Cache)
- Materialized View Maintenance
- Incremental Refresh
- Query Federation
- Federated Queries
- Pushdown of Filters/Aggregates
- Cross-engine Joins
- Co-location
- On-read / Query-time checks

**Cost Considerations**
- Cost minimization

### Semantic Layer, Metrics & Analytics

**Semantic Layer Foundations**
- Semantic Layer
- Metric Store
- Headless BI
- Metric Definitions (Measures, Dimensions, Filters)
- Metric Governance
- Business Glossary
- Single Source of Truth for Metrics

### Analytics Engineering
- Analytics engineering
- Progressive complexity
- Modular SQL modeling
- dbt-style transformation workflows
- Version-controlled analytics code
- Testing as a first-class practice (schema, data, and business logic tests)
- Refactors and incremental model design
- Documentation and lineage as code

**Analytics Personas**
- Engineer (creates reusable data assets: pipelines, models, metrics)
- Analyst (performs quantitative investigation and recommendations)
- Decision Maker (translates quantitative outputs into business action)
- Context switching across personas
- Reducing handoff friction between personas

**Metric Types & Analysis**
- KPI Hierarchies
- Derived Metrics
- Compound Metrics
- Rolling Windows
- Period-over-Period
- Cohort Analysis
- Funnel Analysis
- Retention
- Churn
- LTV
- Attribution Models

**Consumption & Interaction**
- Self-service BI
- Ad-hoc Analysis
- Exploratory Data Analysis (EDA)
- Business Intelligence
- Dashboarding
- Parameterized Reports
- Drill-down / Drill-through
- Cross-filtering
- Row-level Security
- Column-level Security

### Data Mesh Principles & Practices
- Domain-oriented decentralized ownership
- Data as a product
- Self-serve data platform
- Federated computational governance

**Data Product Qualities**
- Discoverable
- Addressable
- Trustworthy
- Self-describing
- Interoperable
- Secure
- Named ownership and consumer commitments
- Versioned, announced changes

### Feature Engineering & Feature Stores

**Feature Store Architecture**
- Feature Store
- Online Feature Store
- Offline Feature Store
- Point-in-Time Correctness
- Feature Serving Latency
- Feature Freshness
- Feature Lineage
- Feature Versioning

**Feature Development & Monitoring**
- Feature Engineering
- Feature Monitoring (Drift, Quality)
- Embeddings as Features
- Pre-computed Aggregates
- Sliding Window Features
- User/Item Features
- Real-time Features vs Batch Features
- Feature Pipelines
- Backfilling Features
- Training-Serving Skew Prevention

### Machine Learning Systems & MLOps

**Training & Experimentation**
- Training Data Pipelines
- Data Versioning (DVC, lakeFS)
- Experiment Tracking
- Hyperparameter Tuning

**Model Lifecycle**
- Model Registry
- Model Versioning
- Model Lineage
- CI/CD for ML
- Automated Retraining
- Continuous Training

**Deployment & Monitoring**
- Model Monitoring (Data Drift, Concept Drift, Performance Drift)
- Shadow Deployment
- Canary Releases
- A/B Testing for Models
- Feature Store + Model Serving Integration
- Online Inference
- Batch Inference
- Real-time Scoring
- Canary / Shadow validation before promotion

**Retrieval & Labeling**
- Vector Databases (for Embeddings)
- Approximate Nearest Neighbor Search
- RAG Pipelines (Retrieval-Augmented Generation)
- Chunking Strategies
- Embedding Models
- Hybrid Search (Keyword + Vector)
- Reranking
- Grounding
- Hallucination Reduction via Retrieval
- Synthetic Data Generation
- Data Augmentation
- Labeling Pipelines
- Active Learning
- Weak Supervision
- Programmatic Labeling

**ML-based Quality Detection**
- Supervised quality classifiers
- Unsupervised anomaly detection
- Autoencoder-based reconstruction error
- Embedding-based similarity for entity resolution / duplicate detection
- Drift detection (data drift, schema drift, concept drift)
- LLM-assisted rule generation or natural language quality checks

- Dynamic Data Masking

### Data Modeling for AI / Ontologies / Knowledge

**Ontology & Graph Modeling**
- Ontology
- Taxonomy
- Knowledge Graph
- Graph Schema
- RDF
- SPARQL
- Property Graphs (Cypher, Gremlin)
- Ontology Alignment
- Semantic Web Standards
- Domain Ontologies
- Upper Ontologies

**Specialized Ontologies**
- Feature Ontology
- Metric Ontology
- Data Product Ontology

**Modeling Layers**
- Conceptual Models
- Logical Models
- Physical Models
- Canonical Data Models

**Metadata & Discovery**
- Data Products
- Data Contracts as Code
- Metadata Graphs
- Active Metadata
- Data Catalog (Alation, Collibra, DataHub, Amundsen)
- Business Glossary Integration
- Lineage as Graph
- Impact Analysis Graph
- Search over Metadata
- Semantic Search over Data Assets
- Entity Resolution
- Entity Linking

**Query Understanding**
- Query Generation (Natural Language to SQL)
- Text-to-SQL
- Semantic Parsing
- Intent Classification for Queries
- Ambiguity Resolution in NL Queries
- Context-aware Query Rewriting

### AI Data Concepts & Prompting Enablers

**Query & Intent Systems**
- Natural Language to SQL (Text-to-SQL)
- Query Generation
- Semantic Parsing
- Intent Understanding
- Context Window Management for Schema
- Schema Linking
- Column Description Enrichment
- Few-shot Examples for Query Generation
- Chain-of-Thought for Data Reasoning

**Agent & Tool Patterns**
- Tool Calling for Database Access
- Agent Workflows for Data Analysis
- Multi-agent Data Pipelines
- Data Agent Memory
- RAG over Data Catalogs and Documentation
- Ontology-guided Query Generation
- Metric-aware Query Generation

**Safety & Explanation**
- Guardrails for Query Safety (Read-only, Cost Limits, Row Limits)
- Result Interpretation and Explanation
- Visualization Generation from Queries
- Automated Insight Generation
- Anomaly Explanation
- Causal Inference Support
- What-if Analysis
- Counterfactual Generation

### Data Reliability Engineering (DRE)
- Data Reliability Engineering (DRE)
- Data SLOs / SLAs / error budgets
- Freshness, volume, and distribution monitoring
- Pipeline and data incident response
- On-call practices for data systems
- Root-cause analysis for data failures
- Trust scoring and data quality as reliability signals
- Automated remediation and quarantine patterns
- Observability platforms purpose-built for data (lineage + metadata + metrics)

### Governance, Quality, Security & Observability

**Governance & Ownership**
- Data Governance
- Data Stewardship
- Data Ownership
- Data Product Contracts
- SLA/SLO Definitions for Data Products
- Data quality SLAs / SLOs tied to data products
- Federated computational governance

**Core Quality Dimensions**
- Completeness (null rates, missing values, coverage ratios)
- Accuracy (value correctness against source of truth or rules)
- Consistency (cross-column, cross-table, cross-system agreement)
- Uniqueness (duplicate detection, primary key violations)
- Validity (format, range, domain, referential integrity)
- Timeliness / Freshness (latency, staleness, SLA compliance)
- Conformity (schema, data type, pattern matching)
- Integrity (referential, entity, domain integrity)
- Precision / Granularity
- Reasonableness / Plausibility
- Relevance

**Validation & Check Types**
- Null / Not-null checks
- Uniqueness / Duplicate checks
- Referential integrity checks
- Domain / Enum value checks
- Range / Boundary checks
- Format / Regex / Pattern checks
- Length / Size checks
- Cross-field consistency rules
- Cross-table / Cross-source consistency
- Statistical distribution checks (mean, median, stddev, quantiles)
- Outlier / Anomaly detection
- Volume / Row-count anomaly detection
- Schema drift detection
- Freshness / Latency checks
- Completeness percentage thresholds
- Business rule validations
- Historical trend comparisons
- Reconciliation checks (source-to-target, batch-to-batch)

**Implementation Approaches**
- Declarative / Rule-based (Expectation suites, dbt tests, SQL assertions, constraints)
- Statistical & Profiling (data profiling, distribution comparison, Z-score / IQR, control charts)
- Constraint enforcement at write time (primary keys, foreign keys, check constraints)
- Data contracts with embedded quality rules

**Tools & Frameworks**
- Great Expectations
- dbt tests + dbt expectations
- Soda / Soda Core
- Monte Carlo, Bigeye, Anomalo, Datafold
- Deequ (Spark-based)
- Apache Griffin
- Custom SQL / Python validation frameworks
- OpenLineage + quality metadata
- Schema registries with compatibility checks
- Data quality libraries in Spark, Pandas, Polars, DuckDB

**Operational Execution Methods**
- Alerting on threshold violations (PagerDuty, Slack, email)
- Quality scorecards and dashboards
- Automated root-cause analysis (column, upstream table, pipeline)
- Quarantine tables with rejection reasons
- Audit logging of all quality check results
- Versioned expectation suites and rule history
- Feedback loops from consumers back to producers
- Scheduled profiling and monitoring jobs
- Human-in-the-loop review queues

**Remediation & Improvement**
- Imputation strategies (mean, median, mode, model-based, forward/back fill)
- Standardization / Normalization rules
- Deduplication (exact, fuzzy, probabilistic)
- Record linkage / Entity resolution
- Data repair pipelines
- Source system feedback loops
- Automated rule suggestion from historical failures
- Quality-driven data contracts enforcement
- Auto-remediation pipelines (imputation, standardization, rejection)

**Security & Privacy**
- Access Control Policies
- Fine-grained Authorization
- Data Classification
- PII Detection & Masking
- Differential Privacy
- Synthetic Data for Privacy
- Audit Logging

**Observability & Reliability**
- Data Observability
- Pipeline Observability
- Freshness Monitoring
- Volume Monitoring
- Schema Drift Detection
- Anomaly Detection on Metrics
- Reliability Engineering for Data Systems

**Cost & Resource Management**
- Cost Attribution
- FinOps for Data Platforms
- Query Cost Estimation
- Resource Quotas
- Cost minimization

### Advanced & Emerging Concepts

**Embeddings & Multimodal**
- Vector Embeddings
- Multimodal Data (Text + Image + Tabular)

**Graph & Causal Methods**
- Graph Neural Networks on Data Graphs
- Causal Graphs
- Causal Discovery

**Privacy & Sharing**
- Synthetic Data Pipelines
- Differential Privacy Mechanisms
- Federated Learning Data Considerations
- Zero-copy Data Sharing

**Architectural Evolution**
- Data Mesh Domains
- Domain-oriented Ownership
- Data as a Product
- Reverse ETL to Operational Systems
- Event-driven Data Architectures
- Change Data Capture Everywhere
- Compute-Storage Separation
- Serverless Query Engines
- Lakehouse Query Acceleration

**Role & Organizational Evolution**
- Data value chain consolidation (AI reducing specialized roles)
- AI Data Engineer
- Shift from pipeline mechanics to systems design and trust ownership
- Tactical vs strategic work disruption by AI