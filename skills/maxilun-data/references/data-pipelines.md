# Data Pipelines: Ingestion, Incremental Loads & Backfill

Use this for moving and transforming datasets between systems: ETL/ELT, CDC, streaming, sync between two databases, and feature data for models. Schema changes inside one application database follow `zero-downtime-migrations.md`.

A scheduled SQL query is a pipeline. Add an orchestrator, queue, or lakehouse only when volume, dependencies, or latency demand it.

---

## 1. Contract per Dataset

Agree on these before writing code: owner, source of truth, **grain** (what one row means), key, column types and units, time zone, null meaning, expected volume, freshness target, access rules, and what happens when the source schema changes.

## 2. Incremental Loads

1. Choose the cursor: a change log or monotonic ID is safer than `updated_at`, which misses rows changed by bulk updates and rows committed late.
2. With a timestamp cursor, reread an overlap window and upsert by key.
3. Take the upper bound once at the start of the run.
4. Commit the checkpoint **after** the data is durably written, in the same transaction when both live in one database.
5. Handle deletes explicitly: tombstones, change capture, or a periodic key comparison. Cursor loads never see a hard delete.

## 3. Idempotent Runs & Backfill

- Running the same interval twice gives the same result: `MERGE`/upsert by key, or replace exactly one partition in a transaction.
- Backfill takes an explicit start and end, and a dry run that prints affected partitions and row counts. A missing range is an error, never "everything".
- Write to a staging table, validate, then swap.
- Limit backfill load on the source, and keep it off the live schedule's checkpoint.

## 4. Streaming

Separate event time from processing time. Define allowed lateness, what happens to events later than that, ordering scope (usually per key), state retention, and how replay works. At-least-once delivery needs deduplication by event ID at the sink.

## 5. Quality

Rejected rows go to a quarantine table with the reason, source file or batch, and raw value. Count them; never drop them silently.

Check per run: row count against the source, key uniqueness, required columns, referential matches, freshness, and totals of important amounts. Take thresholds from past runs or the owner. Decide which failures stop publication and which only warn.

Record lineage: source snapshot, transformation version, run ID, output partition.

## 6. Syncing Two Databases

Name one writer per field or table. If both sides write, define conflict rules before building. A local transaction never covers both systems, so plan an outbox (`../../maxilun-architect/references/api-distributed-patterns.md`) and a scheduled reconciliation that compares counts, sums, and keys.

## 7. Proof

Test with fixtures for a new, changed, and deleted row; a late row; a duplicate batch; a changed column type; and a crash between write and checkpoint. Run the interval twice and compare output. Report partitions processed, rows quarantined, and how to rerun.
