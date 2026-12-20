# 01 · Archive intake — worked solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-259C5F385E867AE3`
> Repository: pasmud/ctf-writeups-2025
> Original path: writeups/01-archive-intake.md
> Source: https://github.com/pasmud/ctf-writeups-2025/blob/51aa278b36f11ed90c72c1b959932c0f25e618f1/writeups/01-archive-intake.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

From the repository root after generating evidence, read the reference record, then compare the candidates' byte counts, leading bytes, and SHA-256 digests: Output (the candidate table displays only the first 12 hex digits; the comparison uses the full digests):

## Concept

From the repository root after generating evidence, read the reference record, then compare the candidates' byte counts, leading bytes, and SHA-256 digests: Output (the candidate table displays only the first 12 hex digits; the comparison uses the full digests):

## Objective

Reproduce the documented solution for 01 · Archive intake — worked solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Compare the full candidate bytes

## Tools

python, file

## Phases

### analysis: Compare the full candidate bytes

From the repository root after generating evidence, read the reference record, then compare the candidates' byte counts, leading bytes, and SHA-256 digests: Output (the candidate table displays only the first 12 hex digits; the comparison uses the full digests):

```bash
python3 - <<'PY'
from hashlib import sha256
import json
from pathlib import Path

root = Path("evidence/archive-intake")
record = json.loads((root / "intake.json").read_text(encoding="ascii"))
matches = []
for path in sorted(root.glob("bin-*")):
    data = path.read_bytes()
    digest = sha256(data).hexdigest()
    match = len(data) == record["expected_bytes"] and digest == record["sha256"]
    print(path.name, len(data), repr(data[:3]), digest[:12], match)
    if match:
        matches.append((path, data, digest))

if len(matches) != 1:
    raise SystemExit(f"Expected one matching candidate, found {len(matches)}")
path, data, digest = matches[0]
print(f"SHA-256 for {path.name}: {digest}")

# The exercise uses a simple three-line PGM header with no comments.
magic, dimensions, maximum, raster = data.split(b"\n", 3)
width, height = map(int, dimensions.split())
maximum = int(maximum)
print(magic.decode("ascii"), f"{width}x{height}", f"max={maximum}",
      f"raster={len(raster)} bytes (expected {width * height} at one byte per sample)")
PY
```

**Expected:** bin-014.dat 23 b'Sca' d8500a6a3657 False
bin-027.txt 23 b'P5\n' 7277064ede23 True
bin-031.pgm 23 b'P5\n' fb19bbe5e1d1 False
SHA-256 for bin-027.txt: 7277064ede230053f982c9e0ebf4056d1452cbf179ba0b77fbd161647e59ffc0
P5 4x3 max=255 raster=12 bytes (expected 12 at one byte per sample)

## Source

- Repository: `pasmud/ctf-writeups-2025`
- Path: `writeups/01-archive-intake.md`
- Commit: `51aa278b36f11ed90c72c1b959932c0f25e618f1`
- URL: https://github.com/pasmud/ctf-writeups-2025/blob/51aa278b36f11ed90c72c1b959932c0f25e618f1/writeups/01-archive-intake.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
