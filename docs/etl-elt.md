
# ETL vs ELT

## 1. ETL

ETL stands for Extract, Transform, Load.

1. Extract data from sources.
2. Transform and clean the data.
3. Load processed data into the destination.

![ETL](../images/etl.png)

Example:

Weather API -> Python Cleaning -> MySQL

## 2. ELT

ELT stands for Extract, Load, Transform.

1. Extract raw data.
2. Load raw data into the destination.
3. Transform data inside the destination.

![ETL](../images/elt.png)

Example:

Sales API -> Data Warehouse -> SQL Transformations

## 3. Key Differences

| ETL | ELT |
|---|---|
| Transform before loading | Transform after loading |
| Processing happens externally | Processing happens in destination |
| Useful for controlled processing | Useful for large-scale analytics |
| Clean data is loaded | Raw data can be retained |

## 4. Batch Processing

Batch processing executes a group of records
at scheduled intervals.

Example:
Processing all daily sales records at midnight.

## 5. Full Load

Replaces the existing destination dataset
with the complete incoming dataset.

## 6. Incremental Load

Processes only new or changed records.

Requires a unique key or reliable change-tracking
mechanism.

## 7. Idempotency

Repeated execution should produce the same
logical destination state without duplicates.

## 8. Retries

Temporary failures are retried using
exponential backoff.

## 9. Backfills

Historical data is reprocessed when required.

## 10. Schema Validation

Checks whether incoming records follow
the expected structure.

## 11. Data Quality

Checks missing values, duplicates,
invalid types and inconsistent records.
