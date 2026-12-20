---
id: sqlite-wal-recovery-recover-erased-rows-from-uncheckpointed-frames
name: SQLite WAL recovery — recover erased rows from uncheckpointed frames
description: Recover deleted or overwritten SQLite rows from a write-ahead log when the database was copied before checkpointing.
category: forensics
triggers: [notes.sqlite-wal present, main db missing table row, itunes backup or cold copy, wal shm files present, sqlite wal, write-ahead log recovery, uncheckpointed frames, sqlite, wal, recovery]
tools: [sqlite3, xxd, python3, strings]
artifacts: [.sqlite, .db]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: forensics-sqlite-wal-recovery-solver
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SQLite WAL recovery — recover erased rows from uncheckpointed frames

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-sqlite-wal-recovery-solver.json` (`TECH-D5C42BDE76BB03F4`)
**Source validation:** `imported`

## When to use

- notes.sqlite-wal present
- main DB missing table/row
- iTunes backup or cold copy
- WAL/SHM files present

**Not for:**
- WAL already checkpointed and truncated

## Steps

### 1. Confirm the WAL is present

Inspect the DB and sidecar files; check page size and WAL header.

```bash
file notes.sqlite notes.sqlite-wal && xxd -l 32 notes.sqlite-wal
```

```bash
# WAL header is 32 bytes; each frame is 24-byte frame header + page_size data.
# In the source case: page_size=4096, frame_size=4120, 13 frames.
```

**Expected:** SQLite WAL header and 4096-byte page size

### 2. Show what the main DB lost

Dump the main database to confirm the table/row is absent.

```bash
sqlite3 notes.sqlite '.dump'
```

**Expected:** only schema/meta remains

### 3. Parse WAL frames

Walk frames (24-byte header + page_size) and extract page images; scan for the deleted row.

```bash
python3 parse_wal.py notes.sqlite-wal
```

**Expected:** frame pages with printable deleted row

### 4. Reconstruct and validate

Rebuild a temporary DB from the recovered page or extract the row text and verify schema/rowid.

```bash
sqlite3 recovered.db '.dump' | grep -i '<TABLE>'
```

**Expected:** deleted row recovered with expected rowid

## Placeholders to review

`TABLE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
