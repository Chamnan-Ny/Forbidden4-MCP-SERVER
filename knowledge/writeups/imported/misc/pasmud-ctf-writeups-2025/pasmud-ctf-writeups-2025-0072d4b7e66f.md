# 02 · Tray timeline — worked solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F966A3CCD6E7884`
> Repository: pasmud/ctf-writeups-2025
> Original path: writeups/02-tray-timeline.md
> Source: https://github.com/pasmud/ctf-writeups-2025/blob/51aa278b36f11ed90c72c1b959932c0f25e618f1/writeups/02-tray-timeline.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

From the repository root after generating evidence:

## Concept

From the repository root after generating evidence:

## Objective

Reproduce the documented solution for 02 · Tray timeline — worked solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Normalize the source times before comparing

## Tools

python, strings

## Phases

### exploitation: Normalize the source times before comparing

From the repository root after generating evidence:

```bash
python3 - <<'PY'
import csv
from datetime import UTC, datetime
from pathlib import Path

with Path("evidence/tray-timeline/events.csv").open(encoding="ascii", newline="") as source:
    tray = [row for row in csv.DictReader(source) if row["tray"] == "07"]

def utc(row, field):
    return datetime.fromisoformat(row[field]).astimezone(UTC)

opened = next(row for row in tray if row["event"] == "seal_open")
closed = next(row for row in tray if row["event"] == "seal_close")
start = utc(opened, "recorded_at")
end = utc(closed, "recorded_at")
for row in sorted(tray, key=lambda row: utc(row, "recorded_at")):
    at = utc(row, "recorded_at")
    print(at.isoformat(), row["event_id"], row["event"])
    if start < at < end:
        note = bytes.fromhex(row["note_hex"]).decode("ascii")
        print(f"  inside interval; note={note!r}")

ingest_order = sorted(tray, key=lambda row: utc(row, "ingested_at"))
print("Ingest order:", *(row["event_id"] for row in ingest_order))
PY
```

**Expected:** 2025-12-09T23:58:00+00:00 E101 seal_open
2025-12-10T00:01:00+00:00 E102 label_scan
  inside interval; note='blue folder'
2025-12-10T00:03:00+00:00 E104 seal_close
2025-12-10T00:03:00+00:00 E105 camera_sync
Ingest order: E104 E105 E101 E102

## Source

- Repository: `pasmud/ctf-writeups-2025`
- Path: `writeups/02-tray-timeline.md`
- Commit: `51aa278b36f11ed90c72c1b959932c0f25e618f1`
- URL: https://github.com/pasmud/ctf-writeups-2025/blob/51aa278b36f11ed90c72c1b959932c0f25e618f1/writeups/02-tray-timeline.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
