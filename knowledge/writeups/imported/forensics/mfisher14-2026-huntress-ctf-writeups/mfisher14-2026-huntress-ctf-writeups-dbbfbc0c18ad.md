# Page Me Maybe — Day 23, Metadata Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D8A26C5FB3C90748`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-23/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-23/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt (identical on all three modes): Application databases have been copied, truncated, embedded, and mislabeled. Validate page geometry, connect databases to parent applications, and find the impossible claim. Metadata Forensics is a cumulative lane: each day adds one new component (one file + one property) and re-asks a selection of every earlier day's components, all against one delivered evidence.zip. The new Day-23 component is SQLite page geometry. Base (Single Solve). One question, one delivery (metadata-day-23-evidence.zip, which here contains only database-001.sqlite): Time Trial. 28 questions against a cumulative evidence.zip (20 members). One per earlier component plus the new one plus a synthesis question. Grouped by answer format: Identity of the roster and the note files (roster.csv, evidence-note.txt, evidence-note-copy.txt — three files, seven questions): exact file

## Concept

The prompt (identical on all three modes): Application databases have been copied, truncated, embedded, and mislabeled. Validate page geometry, connect databases to parent applications, and find the impossible claim. Metadata Forensics is a cumulative lane: each day adds one new component (one file + one property) and re-asks a selection of every earlier day's components, all against one delivered evidence.zip. The new Day-23 component is SQLite page geometry. Base (Single Solve). One question, one delivery (metadata-day-23-evidence.zip, which here contains only database-001.sqlite): Time Trial. 28 questions against a cumulative evidence.zip (20 members). One per earlier component plus the new one plus a synthesis question. Grouped by answer format: Identity of the roster and the note files (roster.csv, evidence-note.txt, evidence-note-copy.txt — three files, seven questions): exact file

## Objective

Reproduce the documented solution for Page Me Maybe — Day 23, Metadata Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The new component — SQLite page size
- The earlier components (how each class of answer is derived)
- 8. Reproduce offline (from the saved attempt, on a copy)

## Tools

python, strings, file

## Phases

### analysis: The new component — SQLite page size

The SQLite page size lives in the 100-byte database header: a big-endian u16 at offset 16, where the literal value 1 means 65536 and any other value is itself a power of two from 512. On the base the field is 0x1000 → 4096 (variant-specific), file 12288 bytes = 3 pages. On the Time Trial member it is 0x0400 → 1024, 5120 bytes = 5 pages. The prompt's "validate page geometry" is the hint: the file length is an exact multiple of the page size and the in-header page count agrees, so the geometry is

```text
$ .venv/bin/python -I -c '
import pyzipper
z=pyzipper.AESZipFile("artifact/metadata-day-23-evidence.zip"); z.setpassword(b"infected")
d=z.read("database-001.sqlite")
print(d[:16])                                  # b"SQLite format 3\x00"
v=int.from_bytes(d[16:18],"big")
print("page_size =", 65536 if v==1 else v)     # base: 4096
print("file size =", len(d), "=> pages:", len(d)//(65536 if v==1 else v))'
```

### analysis: The earlier components (how each class of answer is derived)

Identity — read the member bytes straight out of the zip and hash them. BOM: the first three bytes are EF BB BF → true. First-16-bytes hex is just member[:16].hex(). Image/PDF geometry — JPEG: the first SOF marker's 16-bit height/width; PNG: the IHDR width/height; PDF: the %PDF-1.x header line. zip.central_directory_member_names — parse the inner evidence-drop-001.zip's central directory. See §6: Day 23 grades these in ascending sorted order, not central-directory order. PE/ELF header ints — the

```text
$ .venv/bin/python -I -c '
import pyzipper,hashlib,json
z=pyzipper.AESZipFile("time_trial/artifact/evidence.zip"); z.setpassword(b"infected")
files=["evidence-note.txt","panel-001.png","installer-001.msi","video-001.mp4","database-001.sqlite"]
print(json.dumps([f for _,f in sorted((hashlib.sha256(z.read(f)).hexdigest(),f) for f in files)],
                 separators=(",",":")))'
# -> ["video-001.mp4","panel-001.png","evidence-note.txt","database-001.sqlite","installer-001.msi"]
```

### analysis: 8. Reproduce offline (from the saved attempt, on a copy)

Never run a tool in place on a saved attempt (tools/run.py/preflight can rewrite attempt files). Copy first. Each replay answers every id and matches key.json exactly — Time Trial 28/28, Mastery 196/196, with no diffs (equals_key: true; ~0.06 s and ~0.38 s for the solve). This is the *post-day* state: the zip-sort fix is now in the shipped properties_strict.py reader, so the replay no longer shows the zip id differing, and the macho order (sorted) and the mislabeled-container audio codecs (flac/

```bash
cd ~/huntress-ctf

# 1. Read the new component by hand from the base delivery
.venv/bin/python -I -c '
import pyzipper
z=pyzipper.AESZipFile("challenges/day-23/metadata-forensics-day-23-page-me-maybe/artifact/metadata-day-23-evidence.zip")
z.setpassword(b"infected"); d=z.read("database-001.sqlite")
v=int.from_bytes(d[16:18],"big"); print("page_size =", 65536 if v==1 else v)'   # 4096

# 2. Replay the final Time Trial and Mastery offline (copy, so nothing is rewritten)
cp -R challenges/day-23/metadata-forensics-day-23-page-me-maybe/time_trial /tmp/d23tt
cp -R challenges/day-23/metadata-forensics-day-23-page-me-maybe/mastery    /tmp/d23mas
.venv/bin/python tools/preflight.py --replay /tmp/d23tt \
    --solver solvers/metadata-forensics/properties_strict.py
.venv/bin/python tools/preflight.py --replay /tmp/d23mas \
    --solver solvers/metadata-forensics/properties_strict.py
```

**Expected:** shows the zip id differing, and the macho order (sorted) and the mislabeled-container audio codecs (flac/mp3/aac) replay *plain* from the ledger because their names were learned by probing during the live solve (see time_trial/verdicts.

## Lessons Learned

- The zip order was wrong in all 24 batches and we never once sorted it. On that variant the inner
- We chased the "deception" bait instead. Hours went into sweeping renderings of the MSI GUID
- We invented an "all-or-nothing grading" theory that was false. Because batches that excluded MSI
- A no-deadline regular attempt is a trap if you keep re-submitting the same wrong batch. The

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-23/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-23/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
