# Zero-Downtime Database Migrations: The Expand-Contract Pattern

How to evolve production database schemas with zero downtime and backward compatibility across `(N-1)` and `(N)` application instances.

---

## 1. The Four Phases of Expand-Contract

Never ship a breaking rename, split, or constraint tightening in one DDL deployment:

```text
[Phase 1: Expand] ──> [Phase 2: Dual Write] ──> [Phase 3: Backfill] ──> [Phase 4: Contract]
```

1. **Phase 1: Expand (additive only)**: Add nullable columns or new tables without altering existing columns (`N-1` code keeps running).
2. **Phase 2: Dual Write**: Deploy application writers updating BOTH old and new structures atomically in the same transaction while reads still target the old field.
3. **Phase 3: Idempotent Keyset Backfill**: Migrate historical rows in resumable chunks using monotonic PK cursors (`WHERE id > $cursor ORDER BY id LIMIT 1000`) with bounded pacing (`50ms`–`100ms` delay) and stored progress checkpoints. Never execute an unbounded table-wide `UPDATE`.
4. **Phase 4: Cutover & Contract**: Flip reads (after verifying parity count/checksum between old and new columns), observe cleanly, then drop triggers/legacy columns in a separate migration after old app containers drain.

---

## 2. Lock-Safe DDL Rules (PostgreSQL, MySQL, SQLite)

### PostgreSQL
1. **Strict Lock & Statement Timeouts**: Wrap migrations with bounded timeouts so blocked DDL aborts cleanly instead of queuing production traffic behind `AccessExclusiveLock`:
   ```sql
   SET lock_timeout = '2s';
   SET statement_timeout = '30s';
   ```
2. **Concurrent Index Builds**: Always create or drop indexes outside transaction blocks with `CREATE INDEX CONCURRENTLY` / `DROP INDEX CONCURRENTLY`. Verify `pg_index.indisvalid = true` afterward; drop any invalid partial index before retrying.
3. **Two-Step Constraints (`NOT VALID` -> `VALIDATE`)**: Add `CHECK` or `FOREIGN KEY` constraints with `NOT VALID` (instant metadata lock), then run `ALTER TABLE ... VALIDATE CONSTRAINT ...` (takes a `ShareUpdateExclusiveLock`, allowing concurrent reads and writes!):
   ```sql
   ALTER TABLE invoices ADD CONSTRAINT fk_tenant FOREIGN KEY (tenant_id) REFERENCES tenants(id) NOT VALID;
   ALTER TABLE invoices VALIDATE CONSTRAINT fk_tenant;
   ```
4. **Volatile Defaults**: Constant defaults on PG 11+ require metadata only; volatile expressions (`uuid_generate_v4()` / triggers) rewrite rows unless added `NULL` first + backfilled.

### MySQL / InnoDB & SQLite
- **MySQL**: Prefer online DDL (`ALGORITHM=INPLACE, LOCK=NONE`) or external shadow-table cutover (`gh-ost` / `pt-online-schema-change`) for huge column type rewrites.
- **SQLite (WAL Mode)**: Keep `PRAGMA journal_mode=WAL; PRAGMA busy_timeout=5000;` enabled; perform table rebuilds inside `BEGIN IMMEDIATE` transactions with foreign-key verification (`PRAGMA foreign_key_check`) before commit.
