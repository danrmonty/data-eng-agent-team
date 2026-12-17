# architecture

Recognized terms. They do not create a seat, a human gate, or a write. An in-force scope note wins where the same idea is also defined there.

## Data Warehouse

id: data-warehouse
status: recognized
source_terms:
  - "Data Warehouse"

A subject-oriented, integrated historical store shaped for analytical query, kept apart from the operational systems that create the data.

Engine choice is a parameter on the self-serve platform, not a seat.

Source: Bill Inmon. Kimball and Ross, The Data Warehouse Toolkit.

## Data Lake

id: data-lake
status: recognized
source_terms:
  - "Data Lake"

A store of data in its native formats, often on object storage, so many later uses can read the same files. Without contracts it becomes a swamp.

Bronze can land in the lake. Published numbers do not.

Source: James Dixon’s data-lake metaphor, as used across lakehouse writing.

## Lakehouse

id: lakehouse
status: recognized
source_terms:
  - "Lakehouse"

A lakehouse puts warehouse-style transactions, schema, and SQL on files in object storage, usually through an open table format.

The platform can be a lakehouse. This org does not build a second one.

Source: Databricks lakehouse writing. Armbrust et al. on lakehouse systems.

## Data Mesh

id: data-mesh
status: recognized
source_terms:
  - "Data Mesh"

A data mesh is an organizational approach: domain ownership, data as a product, a self-serve platform, and federated computational governance.

The four principles are defined as their own in-force terms. This name is the umbrella, not a fifth seat.

Source: Zhamak Dehghani.

## Data Fabric

id: data-fabric
status: recognized
source_terms:
  - "Data Fabric"

A data fabric connects distributed data through active metadata. Consumers can find and access the data. They do not need one copy of all the data in one place.

Recognized alternative. It does not replace domain ownership here.

Source: Gartner’s data-fabric usage, and vendor platforms that implement metadata-driven access.

## Lambda Architecture

id: lambda-architecture
status: recognized
source_terms:
  - "Lambda Architecture"

Lambda keeps a batch layer that recomputes complete views and a speed layer that serves recent data, then merges them at query time.

This org does not run a second full transform. See one silver.

Source: Nathan Marz.

## Kappa Architecture

id: kappa-architecture
status: recognized
source_terms:
  - "Kappa Architecture"

Kappa treats the log as the only source of truth. Batch work is a replay of that log. There is no separate batch codebase.

One silver is the local choice: one transform path and many servings, including batch files where a source has no log.

Source: Jay Kreps, “Questioning the Lambda Architecture.”

## Columnar Storage (Parquet, ORC, Delta, Iceberg, Hudi)

id: columnar-storage-parquet-orc-delta-iceberg-hudi
status: recognized
source_terms:
  - "Columnar Storage (Parquet, ORC, Delta, Iceberg, Hudi)"

Columnar files store each column together so analytical scans read only the columns they need. Parquet and ORC are file formats. Delta, Iceberg, and Hudi add a table log, transactions, and schema evolution on top of such files.

Table-format choice belongs to the platform.

Source: Apache Parquet, ORC, Delta Lake, Apache Iceberg, Apache Hudi.

## Row-oriented Storage

id: row-oriented-storage
status: recognized
source_terms:
  - "Row-oriented Storage"

Row-oriented storage keeps all fields of one record together. It favors single-record reads and writes, and it is a poor default for wide analytical scans.

Source: Standard database storage teaching (row stores versus column stores).

## Object Storage (S3, GCS, ADLS)

id: object-storage-s3-gcs-adls
status: recognized
source_terms:
  - "Object Storage (S3, GCS, ADLS)"

Object storage keeps immutable blobs addressed by key, on a service such as Amazon S3, Google Cloud Storage, or Azure Data Lake Storage. Compute is separate.

The platform provides it.

Source: AWS S3, GCS, and ADLS documentation.

## File Formats (Avro, Protobuf, JSON, CSV)

id: file-formats-avro-protobuf-json-csv
status: recognized
source_terms:
  - "File Formats (Avro, Protobuf, JSON, CSV)"

Avro and Protocol Buffers are binary, schema-bearing row formats common on streams. JSON and CSV are text. They are interchange formats, not table layouts.

Source: Apache Avro, Protocol Buffers, and ordinary text formats.

## Open Table Formats Interoperability

id: open-table-formats-interoperability
status: recognized
source_terms:
  - "Open Table Formats Interoperability"

Interoperability among open table formats means more than one engine can read the same table without a proprietary copy. Iceberg’s REST catalog and similar efforts are the current battleground.

Source: Apache Iceberg and Delta/Hudi interoperability work.

## Change Data Feed (CDF)

id: change-data-feed-cdf
status: recognized
source_terms:
  - "Change Data Feed (CDF)"

A change data feed exposes the row-level inserts, updates, and deletes between table versions. A downstream job can increment. The job does not diff whole snapshots.

A downstream incremental model can consume it. It is not a second silver.

Source: Delta Lake change data feed. Iceberg has related incremental reads.

## Partitioning

id: partitioning
status: recognized
source_terms:
  - "Partitioning"

Partitioning divides a table into directories or files by a key, so queries can skip whole groups. Too many partitions create a small-file problem.

Physical layout. It waits until the question set has two answers.

Source: Warehouse and lakehouse physical design.

## Clustering

id: clustering
status: recognized
source_terms:
  - "Clustering"

Clustering co-locates rows that share filter values, inside a partition or instead of a rigid partition, so scans skip more data.

A clustering choice can be a playback condition. It is not a new grain.

Source: Warehouse clustering and Databricks liquid clustering’s predecessor, Z-order.

## Z-order / Liquid Clustering

id: z-order-liquid-clustering
status: recognized
source_terms:
  - "Z-order / Liquid Clustering"

Z-order interleaves multiple columns into one sort key so multi-column filters skip files. Liquid clustering, in Databricks, maintains a similar clustering without a fixed partition column.

Physical layout only.

Source: Databricks Z-order and liquid clustering documentation.

## Compaction

id: compaction
status: recognized
source_terms:
  - "Compaction"

Compaction rewrites many small files into fewer larger files so scans stay cheap. It does not change row meaning.

Scheduled platform maintenance. It is not incident command.

Source: Lakehouse and log-structured file maintenance.

## Vacuuming

id: vacuuming
status: recognized
source_terms:
  - "Vacuuming"

Vacuum removes files that are no longer referenced by the table log, after the time-travel retention window. Vacuuming too soon destroys reproducibility.

Platform maintenance. It must not shorten retention under a served snapshot that still has to be reproducible.

Source: Delta Lake VACUUM and the same idea in other table formats.

## Bucketing

id: bucketing
status: recognized
source_terms:
  - "Bucketing"

Bucketing hashes rows into a fixed number of files so joins on that key can avoid a shuffle. The bucket count is part of the physical layout.

Physical layout.

Source: Hive-style bucketing, still seen in Spark.

## Data Skipping

id: data-skipping
status: recognized
source_terms:
  - "Data Skipping"

Data skipping uses file-level statistics (minimum and maximum values, and sometimes bloom filters) so the engine does not open files that cannot match a predicate.

Source: Parquet statistics and Databricks data skipping.

## Bloom Filters

id: bloom-filters
status: recognized
source_terms:
  - "Bloom Filters"

A bloom filter is a compact probabilistic test that a value is absent from a file. False positives happen. False negatives do not. Engines use them to skip files.

Source: Standard probabilistic data structure, used in Parquet and table formats.

## Time Travel / Snapshot Isolation

id: time-travel-snapshot-isolation
status: recognized
source_terms:
  - "Time Travel / Snapshot Isolation"

Time travel reads a table as of an older snapshot. Snapshot isolation lets readers see a consistent version while writers create a new one.

This is how a served snapshot stays readable. It is not permission to overwrite that snapshot.

Source: Delta, Iceberg, and Hudi snapshot logs. Database snapshot isolation.

## Schema Validation (JSON Schema, Avro, Protobuf, Iceberg/Delta schema enforcement)

id: schema-validation-json-schema-avro-protobuf-iceberg-delta-schema-enforcement
status: recognized
source_terms:
  - "Schema Validation (JSON Schema, Avro, Protobuf, Iceberg/Delta schema enforcement)"

Schema validation checks a payload or a write against a declared schema. JSON Schema, Avro, and Protobuf do this for messages. Iceberg and Delta enforce it on table writes.

Silver and gold are schema-on-write. See schema-on-read and schema-on-write.

Source: Those format specifications.
