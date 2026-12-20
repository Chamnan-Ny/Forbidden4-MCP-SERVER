# Hive Mind — Day 25, Metadata Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4676C64D7BAB9F56`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-25/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-25/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (base and timed modes): Registry hives from multiple systems have been renamed and separated from host labels. Identify each true root, regroup the systems, and isolate the planted hive. The prompt is scenario flavour. Only one fact is ever asked: the true root key name of a hive. The "renamed / separated from host labels / planted hive" language is the hint that a hive's *file name* has been tampered with and cannot be trusted — the answer must come from inside the hive, not from its name. Delivery. Base (Single Solve): metadata-day-25-evidence.zip containing a single member, hive-001.hiv (8192 bytes). Day 25's metadata archives are plain, unencrypted ZIPs — the member's general-purpose flag bit 0 is clear and there is no AES extra field, so it opens with no password (the lane's tools still try infected by default, but it is a no-op here). Time Trial: one evidence.zip holding the

## Concept

Prompt (base and timed modes): Registry hives from multiple systems have been renamed and separated from host labels. Identify each true root, regroup the systems, and isolate the planted hive. The prompt is scenario flavour. Only one fact is ever asked: the true root key name of a hive. The "renamed / separated from host labels / planted hive" language is the hint that a hive's *file name* has been tampered with and cannot be trusted — the answer must come from inside the hive, not from its name. Delivery. Base (Single Solve): metadata-day-25-evidence.zip containing a single member, hive-001.hiv (8192 bytes). Day 25's metadata archives are plain, unencrypted ZIPs — the member's general-purpose flag bit 0 is clear and there is no AES extra field, so it opens with no password (the lane's tools still try infected by default, but it is a no-op here). Time Trial: one evidence.zip holding the

## Objective

Reproduce the documented solution for Hive Mind — Day 25, Metadata Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- a. Open the archive and identify the file
- b. The decoy: the base block's embedded file name
- c. The true root: the root key node (`nk` cell)
- 7. Reproduce offline

## Tools

python, strings, file

## Phases

### analysis: a. Open the archive and identify the file

The 4-byte magic regf is a Windows registry hive primary file. A hive is a 4096-byte base block (header) followed by hive bins of cells. Two cells matter here.

```bash
# the archive is a plain (unencrypted) ZIP on Day 25 — no password needed
python3 - <<'PY'
import zipfile
z = zipfile.ZipFile("metadata-day-25-evidence.zip")
open("hive-001.hiv","wb").write(z.read("hive-001.hiv"))
PY
xxd hive-001.hiv | head -1
# 00000000: 7265 6766 0200 0000 0200 0000 ...   "regf"....
```

### analysis: b. The decoy: the base block's embedded file name

The base block stores the hive's original on-disk path at offset 0x30 as a UTF-16LE string: This is the "host label" the prompt warns about — a renamed / truncated name. It is not the answer. (Note it even looks like a mangled version of the real root key name; that is the "planted"/deception element.)

```bash
python3 -c "d=open('hive-001.hiv','rb').read(); print(d[0x30:0x70].decode('utf-16-le').rstrip(chr(0)))"
# ress-artifact-assembly-line.hiv     (variant-specific)
```

### analysis: c. The true root: the root key node (`nk` cell)

The base block at offset 36 (0x24) holds the root cell's offset, relative to the start of the hive bins at 0x1000. Follow it to the nk (named key) cell and read its key name: HuntressArtifactAssemblyLine is the answer for the base variant. The submitted value is the root key name exactly as stored, nothing trimmed or reformatted (the format says "exact artifact-derived value only"). The same parse yields the neighbouring facts the solver prints for context: the two value names under the root (Ma

```bash
python3 -  name stored as ASCII/latin-1, else UTF-16LE
print(raw.decode("latin-1" if flags & 0x20 else "utf-16-le"))
PY
# HuntressArtifactAssemblyLine    (variant-specific)
```

### analysis: 7. Reproduce offline

All commands below work from the saved attempt with no Game Master request. Use the repo's virtualenv (the readers and pyzipper are installed there; Day 25's archives are plain ZIPs, so stdlib zipfile suffices and no password is needed). Never run tools/run.py or any tool in place on a saved attempt — copy it to /tmp first. Expected: step 1 prints the decoy name and HuntressArtifactAssemblyLine; step 2 prints equals_key True with unsure 0 missing 0 for all three (1, 30 and 270 questions). The re

```bash
cd ~/huntress-ctf
PY=~/huntress-ctf/.venv/bin/python
BASE=challenges/day-25/metadata-forensics-day-25-hive-mind

# 1. Extract the hive (no password: the archive is not encrypted) and read the two names by hand
$PY -I - /dev/null \
    | $PY -I -c "import json,sys; r=json.load(sys.stdin); \
print('questions',r['questions'],'answered',r['answered'],'equals_key',r['equals_key'],\
'unsure',len(r['unsure']),'missing',len(r['missing']))"
done
```

**Expected:** shows the NO SYNONYM / NEAREST READER … regf.

## Lessons Learned

- The decoy almost volunteers itself. The base-block file name is the first readable
- A never-seen property name is not a blocker here. registry.hive_root_name had no
- Check first next time: for any new DFIR container, (1) confirm the magic, (2) find the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-25/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-25/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
