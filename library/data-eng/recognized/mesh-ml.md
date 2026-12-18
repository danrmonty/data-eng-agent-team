# mesh ml

Recognized terms. They do not create a seat, a human gate, or a write. An in-force scope note wins where the same idea is also defined there.

## Feature Store

id: feature-store
status: recognized
source_terms:
  - "Feature Store"

A feature store manages features for train runs and for serve runs, with point-in-time history. A model is not trained on data from after its decision time.

Unstaffed until a model-serving consumer exists.

Source: Feature-store products (Feast, Tecton, and warehouse-native stores).

## Online Feature Store

id: online-feature-store
status: recognized
source_terms:
  - "Online Feature Store"

An online feature store serves the latest feature values at low latency for inference.

Out of scope with the feature store.

Source: Feature-store architecture.

## Offline Feature Store

id: offline-feature-store
status: recognized
source_terms:
  - "Offline Feature Store"

An offline feature store keeps historical feature values for train runs and for backfills.

Out of scope with the feature store.

Source: Feature-store architecture.

## Point-in-Time Correctness

id: point-in-time-correctness
status: recognized
source_terms:
  - "Point-in-Time Correctness"

Point-in-time correctness means a training row sees only feature values that were knowable at that decision time, not values computed later.

The same discipline as a served snapshot: do not use the future to rewrite the past.

Source: Feature-store literature.

## Feature Serving Latency

id: feature-serving-latency
status: recognized
source_terms:
  - "Feature Serving Latency"

Feature serving latency is the time to return feature values for one inference request.

Not a data-product SLO until that product exists.

Source: Feature-store SLOs.

## Feature Freshness

id: feature-freshness
status: recognized
source_terms:
  - "Feature Freshness"

Feature freshness is how old a served feature value is relative to the events that must have updated it.

Distinct from a metric freshness stamp.

Source: Feature-store monitoring.

## Feature Lineage

id: feature-lineage
status: recognized
source_terms:
  - "Feature Lineage"

Feature lineage traces a feature to the transformations and source columns that produced it.

Lineage for metrics is the in-force lineage term.

Source: Feature stores.

## Feature Versioning

id: feature-versioning
status: recognized
source_terms:
  - "Feature Versioning"

Feature versioning keeps old feature definitions so a trained model can be reproduced.

Out of scope with the feature store.

Source: Feature stores.

## Feature Engineering

id: feature-engineering
status: recognized
source_terms:
  - "Feature Engineering"

Feature engineering builds model inputs from raw events: aggregations, ratios, embeddings, and windows.

Not this org’s charge.

Source: Machine-learning practice.

## Feature Monitoring (Drift, Quality)

id: feature-monitoring-drift-quality
status: recognized
source_terms:
  - "Feature Monitoring (Drift, Quality)"

Feature monitoring watches feature distributions and null rates so a model is not fed a silent shift.

Out of scope until a model consumer exists.

Source: ML observability.

## Embeddings as Features

id: embeddings-as-features
status: recognized
source_terms:
  - "Embeddings as Features"

An embedding is a learned numeric vector used as a feature. It is not a business metric.

Source: Representation learning.

## Pre-computed Aggregates

id: pre-computed-aggregates
status: recognized
source_terms:
  - "Pre-computed Aggregates"

A pre-computed aggregate stores a summary so a model or a dashboard does not recompute it per request.

If it is a governed metric, it has a metric id. Otherwise it is not published as one.

Source: Feature and BI practice.

## Sliding Window Features

id: sliding-window-features
status: recognized
source_terms:
  - "Sliding Window Features"

A sliding-window feature aggregates events over a lookback that moves with time.

Out of scope with the feature store. A metric rolling window is a different, governed object.

Source: Stream features.

## User/Item Features

id: user-item-features
status: recognized
source_terms:
  - "User/Item Features"

User and item features are attributes of those entities used by a recommender or a ranker.

Out of scope.

Source: Recommendation systems.

## Real-time Features vs Batch Features

id: real-time-features-vs-batch-features
status: recognized
source_terms:
  - "Real-time Features vs Batch Features"

Real-time features update as events arrive. Batch features update on a schedule. A model that mixes them needs a stated freshness for each.

The same split as serving refresh versus served snapshots, applied to features, which this org does not staff.

Source: Feature stores.

## Feature Pipelines

id: feature-pipelines
status: recognized
source_terms:
  - "Feature Pipelines"

A feature pipeline computes and stores features. It is a training-and-serving path, not a metric path.

Out of scope.

Source: Feature stores.

## Backfilling Features

id: backfilling-features
status: recognized
source_terms:
  - "Backfilling Features"

Backfilling features recomputes historical values, ideally point-in-time correct, so a new feature can train on the past.

A backfill of silver or gold in this org is a proposal, then a human gate if it touches a published surface.

Source: Feature stores.

## Training-Serving Skew Prevention

id: training-serving-skew-prevention
status: recognized
source_terms:
  - "Training-Serving Skew Prevention"

Training-serving skew is a difference between features at training time and features at inference time. Prevention uses the same definition in both places.

Out of scope. The analogous rule for metrics is one definition in the metric store.

Source: ML production practice.

## Training Data Pipelines

id: training-data-pipelines
status: recognized
source_terms:
  - "Training Data Pipelines"

A training-data pipeline builds the examples a model trains on, including labels and point-in-time features.

Out of scope.

Source: MLOps.

## Data Versioning (DVC, lakeFS)

id: data-versioning-dvc-lakefs
status: recognized
source_terms:
  - "Data Versioning (DVC, lakeFS)"

Data versioning snapshots datasets so an experiment can name the exact inputs. DVC and lakeFS are two tools.

Table snapshots and versioned logic already cover published data. These tools are not required.

Source: DVC and lakeFS.

## Experiment Tracking

id: experiment-tracking
status: recognized
source_terms:
  - "Experiment Tracking"

Experiment tracking records parameters, code, data, and metrics for each training run.

Out of scope.

Source: MLflow and similar tools.

## Hyperparameter Tuning

id: hyperparameter-tuning
status: recognized
source_terms:
  - "Hyperparameter Tuning"

Hyperparameter tuning searches model settings that are not learned from the loss, such as tree depth or learning rate.

Out of scope.

Source: ML practice.

## Model Registry

id: model-registry
status: recognized
source_terms:
  - "Model Registry"

A model registry stores versioned trained models and their stage, such as staging or production.

Not the schema registry. Unstaffed.

Source: MLflow model registry and peers.

## Model Versioning

id: model-versioning
status: recognized
source_terms:
  - "Model Versioning"

Model versioning identifies which trained artifact is which, including the data and code that produced it.

Out of scope.

Source: MLOps.

## Model Lineage

id: model-lineage
status: recognized
source_terms:
  - "Model Lineage"

Model lineage links a model to its training data, code, and features.

Out of scope. Data lineage is the in-force term.

Source: MLOps.

## CI/CD for ML

id: ci-cd-for-ml
status: recognized
source_terms:
  - "CI/CD for ML"

CI/CD for ML tests and promotes models the way application CI promotes builds, often with extra checks for data and metrics.

Out of scope. Data release checks are the Release worker’s job.

Source: MLOps.

## Automated Retraining

id: automated-retraining
status: recognized
source_terms:
  - "Automated Retraining"

Automated retraining starts a new training run when data drifts or a schedule fires.

Out of scope.

Source: MLOps.

## Continuous Training

id: continuous-training
status: recognized
source_terms:
  - "Continuous Training"

Continuous training rebuilds models as new labels arrive, under gates so a worse model is not promoted.

Out of scope.

Source: MLOps.

## Model Monitoring (Data Drift, Concept Drift, Performance Drift)

id: model-monitoring-data-drift-concept-drift-performance-drift
status: recognized
source_terms:
  - "Model Monitoring (Data Drift, Concept Drift, Performance Drift)"

Model monitoring watches input distributions (data drift), the relationship between inputs and labels (concept drift), and outcome quality (performance drift).

Out of scope. Distribution monitors on data products are a different, in-force duty.

Source: ML observability.

## Shadow Deployment

id: shadow-deployment
status: recognized
source_terms:
  - "Shadow Deployment"

A shadow deployment runs a new model on live traffic. It does not serve its predictions to users.

Out of scope.

Source: ML release practice.

## Canary Releases

id: canary-releases
status: recognized
source_terms:
  - "Canary Releases"

A canary release sends a small share of traffic to a new version and watches for harm before a full rollout.

Gradual enforcement of a data check is the data analogue the Release worker already has. Model canaries are out of scope.

Source: Release engineering.

## A/B Testing for Models

id: a-b-testing-for-models
status: recognized
source_terms:
  - "A/B Testing for Models"

An A/B test assigns subjects to model variants and compares outcomes. It needs a pre-declared metric.

Out of scope. The metric it can use still has to be governed.

Source: Experimentation practice.

## Feature Store + Model Serving Integration

id: feature-store-model-serving-integration
status: recognized
source_terms:
  - "Feature Store + Model Serving Integration"

This integration fetches online features and runs the model as one path. Serving does not recompute features in a way that differs from the train run.

Out of scope.

Source: Feature-store and serving platforms.

## Online Inference

id: online-inference
status: recognized
source_terms:
  - "Online Inference"

Online inference returns a prediction inside a user request.

Unstaffed until a consumer exists.

Source: Model serving.

## Batch Inference

id: batch-inference
status: recognized
source_terms:
  - "Batch Inference"

Batch inference scores many rows on a schedule and writes the predictions to a table.

Unstaffed.

Source: Model serving.

## Real-time Scoring

id: real-time-scoring
status: recognized
source_terms:
  - "Real-time Scoring"

Real-time scoring is online inference under a latency objective.

Unstaffed.

Source: Model serving.

## Canary / Shadow validation before promotion

id: canary-shadow-validation-before-promotion
status: recognized
source_terms:
  - "Canary / Shadow validation before promotion"

Canary or shadow validation checks a candidate model on live or recent data before it is promoted.

Not gold promotion. Gold promotion is a data-product gate.

Source: ML release practice.

## Vector Databases (for Embeddings)

id: vector-databases-for-embeddings
status: recognized
source_terms:
  - "Vector Databases (for Embeddings)"

A vector database indexes embeddings for nearest-neighbor search.

Not the metric store.

Source: Vector-search systems.

## Approximate Nearest Neighbor Search

id: approximate-nearest-neighbor-search
status: recognized
source_terms:
  - "Approximate Nearest Neighbor Search"

Approximate nearest-neighbor search finds close vectors quickly. The search can miss the true nearest vector. That chance is small.

Source: ANN algorithms such as HNSW.

## RAG Pipelines (Retrieval-Augmented Generation)

id: rag-pipelines-retrieval-augmented-generation
status: recognized
source_terms:
  - "RAG Pipelines (Retrieval-Augmented Generation)"

Retrieval-augmented generation fetches documents and puts them in the model context so the answer is grounded in those documents.

Catalog retrieval for the natural-language agent is in scope. A general RAG stack for other corpora is not.

Source: Lewis et al., retrieval-augmented generation.

## Chunking Strategies

id: chunking-strategies
status: recognized
source_terms:
  - "Chunking Strategies"

Chunking splits documents into pieces that can be embedded and retrieved. The split changes what the model can see.

Not used for metric answers. Those use the metric store, not document chunks.

Source: RAG practice.

## Embedding Models

id: embedding-models
status: recognized
source_terms:
  - "Embedding Models"

An embedding model maps text or other inputs to vectors.

Source: Representation learning.

## Hybrid Search (Keyword + Vector)

id: hybrid-search-keyword-vector
status: recognized
source_terms:
  - "Hybrid Search (Keyword + Vector)"

Hybrid search combines lexical match with vector similarity.

Source: Search systems.

## Reranking

id: reranking
status: recognized
source_terms:
  - "Reranking"

Reranking applies a second, usually heavier, model to reorder a short list of search hits.

Source: Search systems.

## Grounding

id: grounding
status: recognized
source_terms:
  - "Grounding"

Grounding ties a generated statement to a retrieved source. An ungrounded number is a hallucination.

A metric answer is grounded by the answer shape and the metric store, not by a prose citation alone.

Source: RAG and tool-using agents.

## Hallucination Reduction via Retrieval

id: hallucination-reduction-via-retrieval
status: recognized
source_terms:
  - "Hallucination Reduction via Retrieval"

Retrieval reduces hallucination when the model must stick to fetched text. It does not help if the fetched text is the wrong metric.

The natural-language agent refuses an undefined metric. The agent does not retrieve a path to a new one.

Source: RAG evaluations.

## Synthetic Data Generation

id: synthetic-data-generation
status: recognized
source_terms:
  - "Synthetic Data Generation"

Synthetic data is generated rather than collected. It is used for tests, privacy, or scarce labels. It is not a measurement of the business.

Fixtures can use synthetic rows. A published metric must not.

Source: Synthetic-data practice.

## Data Augmentation

id: data-augmentation
status: recognized
source_terms:
  - "Data Augmentation"

Data augmentation creates training variants of real examples, common in vision and text models.

Out of scope.

Source: ML training.

## Labeling Pipelines

id: labeling-pipelines
status: recognized
source_terms:
  - "Labeling Pipelines"

A labeling pipeline assigns ground-truth labels to examples, by people or by programs.

Out of scope.

Source: Supervised learning.

## Active Learning

id: active-learning
status: recognized
source_terms:
  - "Active Learning"

Active learning asks humans to label the examples the model is most unsure about.

Out of scope.

Source: ML practice.

## Weak Supervision

id: weak-supervision
status: recognized
source_terms:
  - "Weak Supervision"

Weak supervision creates noisy labels from rules or heuristics and then models the noise.

Out of scope.

Source: Snorkel and related work.

## Programmatic Labeling

id: programmatic-labeling
status: recognized
source_terms:
  - "Programmatic Labeling"

Programmatic labeling writes labeling functions instead of hand-labeling each row.

Out of scope. A contract test is not a training label.

Source: Weak supervision.

## Supervised quality classifiers

id: supervised-quality-classifiers
status: recognized
source_terms:
  - "Supervised quality classifiers"

A supervised quality classifier learns to flag bad rows from labeled examples.

Not an unattended repair. A positive still goes to quarantine or review, not to imputation.

Source: ML for data quality.

## Unsupervised anomaly detection

id: unsupervised-anomaly-detection
status: recognized
source_terms:
  - "Unsupervised anomaly detection"

Unsupervised anomaly detection flags unusual rows without labels, from distance, density, or reconstruction error.

A signal for the Reliability Engineer. Not a published restatement.

Source: Anomaly-detection literature.

## Autoencoder-based reconstruction error

id: autoencoder-based-reconstruction-error
status: recognized
source_terms:
  - "Autoencoder-based reconstruction error"

An autoencoder reconstruction error is high when a row does not match the patterns the model compressed. That error is used as an anomaly score.

A recognized detector, not a repair.

Source: Deep anomaly detection.

## Embedding-based similarity for entity resolution / duplicate detection

id: embedding-based-similarity-for-entity-resolution-duplicate-detection
status: recognized
source_terms:
  - "Embedding-based similarity for entity resolution / duplicate detection"

Embedding similarity proposes duplicate entities that are not exact key matches.

A candidate for a human or a contract. Not an unattended merge.

Source: Entity resolution.

## Drift detection (data drift, schema drift, concept drift)

id: drift-detection-data-drift-schema-drift-concept-drift
status: recognized
source_terms:
  - "Drift detection (data drift, schema drift, concept drift)"

Drift detection compares current data, schema, or input-output relationships to a reference. Schema drift is a structural change. Data drift is a distributional change. Concept drift is a change in the meaning of the relationship.

Schema drift on a published contract is a schema break, handled by quarantine and a human gate, not by a quiet alter. The support name Schema drift opens `library/data-eng/in-force/schema-evolution.md`.

Source: ML and data observability.

## LLM-assisted rule generation or natural language quality checks

id: llm-assisted-rule-generation-or-natural-language-quality-checks
status: recognized
source_terms:
  - "LLM-assisted rule generation or natural language quality checks"

An LLM can draft a quality rule from prose or judge a row in language. The draft is not an enforced contract until a person accepts it as one.

A draft only. The decision record names the tests that will run.

Source: Current data-quality experiments.

## Dynamic Data Masking

id: dynamic-data-masking
status: recognized
source_terms:
  - "Dynamic Data Masking"

Dynamic data masking returns a transformed value (redacted, hashed, or partial) based on who asks. The stored value stays the same.

The platform enforces it. An agent does not unmask with a prompt.

Source: Warehouse security features.
