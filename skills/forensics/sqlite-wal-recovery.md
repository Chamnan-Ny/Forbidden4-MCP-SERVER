---
name: sqlite-wal-recovery
description: Recover deleted rows and flag strings from SQLite databases and WAL sidecars.
category: forensics
triggers: [sqlite, wal, database, db, deleted row, recover]
tools: [file, sqlite3, strings, grep, cp]
artifacts: [.sqlite, .sqlite3, .db, -wal, .wal]
requires: [attachment]
auto: true
trusted: true
priority: 79
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-capybara-forensics-cd3e2c]
references: [skill:forensics-category-overview, skill:challenge-capybara-forensics-cd3e2c]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# SQLite WAL recovery

Use when the challenge provides a SQLite database, a `-wal` sidecar, or
mentions deleted rows.

Scan the WAL **before** opening the database with `sqlite3`: opening a WAL
database can checkpoint and truncate the sidecar, destroying the deleted rows.

## Steps

### 1. Identify the database files

```bash
for f in {attachments}; do
  echo "== $f"
  file "$f"
  ls -l "$f"
done
```

### 2. Scan the database and WAL bytes first

```bash
for f in {attachments}; do
  echo "== strings $f"
  strings -a -n 4 "$f" 2>/dev/null | grep -aE 'flag|ctf|secret|token|password|\{' | head -80 || true
done
```

### 3. Recover tables from a copy

```bash
mkdir -p "{workspace}/sqlite-copy"
for f in {attachments}; do
  cp "$f" "{workspace}/sqlite-copy/" 2>/dev/null || true
done
for f in {attachments}; do
  case "$f" in
    *-wal|*.wal) continue ;;
  esac
  base=$(basename "$f")
  echo "== schema $base"
  sqlite3 "{workspace}/sqlite-copy/$base" ".tables" 2>/dev/null || true
  sqlite3 "{workspace}/sqlite-copy/$base" ".recover" 2>/dev/null | grep -aE 'flag|ctf|secret|token|\{' | head -60 || true
done
```

## Expected

A deleted row, table value, or WAL frame contains the flag.

## Failure modes

- WAL not applied: copy the database and `-wal` together, then open it read-only.
- Encrypted database: look for a key in the challenge files or process memory.
- No `sqlite3`: `strings` and `grep -a` still recover plaintext rows.
