# Where It All Began — Day 28, Metadata Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA94C54E21800DFD`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-28/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (all three modes): "Disk images hold every previous artifact family in context. Recover partition layouts, locate evidence by offset, and prove which image was rebuilt from an incomplete source." What is delivered. The base attempt hands you metadata-day-28-evidence.zip (an ordinary, non-encrypted ZIP; SHA-256 1b305bf…). It contains exactly one member, disk-001.img, 131 072 bytes. That file is a raw GPT disk image: a protective-MBR boot sector, a GPT header, a partition-entry array, and the partitions themselves, all 512-byte sectors. The base question. One question only: The Time Trial and Mastery questions. Metadata Forensics is a cumulative lane: the timed modes re-ask the whole history, not just the day's new item. The Time Trial variant has 33 questions (answer_ids in time_trial/attempt.json): the 7-item Day-1 identity set (roster filename, note size, digests, magic prefix, U

## Concept

Prompt (all three modes): "Disk images hold every previous artifact family in context. Recover partition layouts, locate evidence by offset, and prove which image was rebuilt from an incomplete source." What is delivered. The base attempt hands you metadata-day-28-evidence.zip (an ordinary, non-encrypted ZIP; SHA-256 1b305bf…). It contains exactly one member, disk-001.img, 131 072 bytes. That file is a raw GPT disk image: a protective-MBR boot sector, a GPT header, a partition-entry array, and the partitions themselves, all 512-byte sectors. The base question. One question only: The Time Trial and Mastery questions. Metadata Forensics is a cumulative lane: the timed modes re-ask the whole history, not just the day's new item. The Time Trial variant has 33 questions (answer_ids in time_trial/attempt.json): the 7-item Day-1 identity set (roster filename, note size, digests, magic prefix, U

## Objective

Reproduce the documented solution for Where It All Began — Day 28, Metadata Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Solving it by hand
- Step 1 — confirm it is a GPT disk, not a plain MBR
- Step 2 — read the GPT header (LBA 1)
- Step 3 — walk the partition-entry array and collect the starting LBAs

## Tools

python, strings, file

## Phases

### analysis: 2. Solving it by hand

Everything you need is in the bytes of disk-001.img. Pull the member out of the delivery first:

```bash
cd /tmp && mkdir img && cd img
unzip -o /path/to/metadata-day-28-evidence.zip        # -> disk-001.img (131072 bytes)
```

### analysis: Step 1 — confirm it is a GPT disk, not a plain MBR

Look at the last two bytes of the first 512-byte sector (the MBR signature) and the first partition entry's type byte at offset 446: The first entry's type is 0xee and the other three are empty. 0xEE is the *protective MBR* used by GPT disks — it is a placeholder that spans the disk so that MBR-only tools see one big partition and leave the real layout alone. So the real partition table is GPT, and the MBR's own LBA (1) is not the answer; it points at the GPT header.

```bash
python3 - <<'PY'
import struct
d = open('disk-001.img','rb').read()
print('MBR sig', d[510:512].hex())                    # 55aa
for i in range(4):
    e = d[446+i*16:446+(i+1)*16]
    print('MBR entry', i, 'type', hex(e[4]),
          'lba', struct.unpack('<I', e[8:12])[0])
PY
```

### analysis: Step 2 — read the GPT header (LBA 1)

The GPT header lives in the sector right after the MBR. For 512-byte sectors that is offset 512 (the reader also tries 4096 for 4K-sector images). The fields that matter are at fixed offsets inside the 92-byte header: For our base image: EFI PART, PartitionEntryLBA = 2, NumberOfPartitionEntries = 128, SizeOfPartitionEntry = 128.

```bash
python3 - <<'PY'
import struct
d = open('disk-001.img','rb').read()
h = d[512:512+92]
assert h[:8] == b'EFI PART'
pe_lba, n_ent, ent_sz = struct.unpack('<QII', h[72:88])
print('PartitionEntryLBA', pe_lba, 'entries', n_ent, 'entry size', ent_sz)
PY
```

### analysis: Step 3 — walk the partition-entry array and collect the starting LBAs

Each entry is 128 bytes. An entry is *used* when its 16-byte partition-type GUID is non-zero. The starting LBA is a little-endian u64 at offset 32, the ending LBA at 40, and the UTF-16LE partition name occupies offsets 56..128: For the base image this prints one entry — start 34 … name 'HUNTRESS EVIDENCE' — so the answer is the compact JSON array [34]. The partition spans LBA 34..222, which is exactly the first usable LBA of a 512-byte GPT disk (34 = MBR + GPT header + 32 sectors of a 128×128-by

```bash
python3 - <<'PY'
import struct, json
d = open('disk-001.img','rb').read()
h = d[512:512+92]
pe_lba, n_ent, ent_sz = struct.unpack('<QII', h[72:88])
base = pe_lba*512
starts = []
for k in range(n_ent):
    e = d[base+k*ent_sz : base+(k+1)*ent_sz]
    if e[:16] == b'\0'*16:            # unused slot
        continue
    start = struct.unpack('<Q', e[32:40])[0]
    name  = e[56:128].decode('utf-16-le').rstrip('\0')
    print('entry', k, 'start', start,
          'end', struct.unpack('<Q', e[40:48])[0], 'name', repr(name))
    starts.append(start)
print(json.dumps(starts, separators=(',',':')))
PY
```

### analysis: The synthesis question, by hand

Compute each listed file's full-file SHA-256 and sort the *filenames* by their digest: This reproduces the Time Trial answer ["evidence-note-949ec8.txt","disk-001.img","video-001.mp4","database-001.sqlite","panel-001.png","installer-001.msi"].

```bash
python3 - <<'PY'
import zipfile, hashlib
z = zipfile.ZipFile('/path/to/time_trial/evidence.zip')
files = ["evidence-note-949ec8.txt","panel-001.png","installer-001.msi",
         "video-001.mp4","database-001.sqlite","disk-001.img"]
pairs = [(n, hashlib.sha256(z.read(n)).hexdigest()) for n in files]
print([n for n,_ in sorted(pairs, key=lambda p: p[1])])
PY
```

### analysis: 7. Reproduce offline

Work on a copy — never run a tool in place on a saved attempt, because tools/run.py/preflight rewrite files inside the attempt folder. Use .venv/bin/python. To see the raw partition read by hand, extract the image and run the three snippets from §2:

```bash
cd ~/huntress-ctf

# 1. Copy the saved attempt (base + time_trial/ + mastery/) under a day-NN path.
mkdir -p /tmp/d28/day-28
cp -R challenges/day-28/metadata-forensics-day-28-where-it-all-began /tmp/d28/day-28/

# 2. Replay each mode against the shipped solver (the live fix day_patch.py loads automatically).
for m in "" /time_trial /mastery; do
  .venv/bin/python -I tools/preflight.py \
    --replay "/tmp/d28/day-28/metadata-forensics-day-28-where-it-all-began$m" \
    --solver solvers/metadata-forensics/properties_strict.py
done
# base: questions 1  answered 1  equals_key true
# time_trial: questions 33  answered 33  equals_key true
# mastery: questions 396  answered 396  equals_key true
```

### analysis: 7. Reproduce offline (command 2)

Work on a copy — never run a tool in place on a saved attempt, because tools/run.py/preflight rewrite files inside the attempt folder. Use .venv/bin/python. To see the raw partition read by hand, extract the image and run the three snippets from §2:

```bash
cd /tmp && mkdir -p img && cd img
unzip -o ~/huntress-ctf/challenges/day-28/metadata-forensics-day-28-where-it-all-began/artifact/metadata-day-28-evidence.zip
# -> disk-001.img ; parse MBR 0x55AA + 0xEE, then GPT 'EFI PART' at offset 512,
#    walk entries at PartitionEntryLBA*512, collect u64 StartingLBA -> [34]
```

## Lessons Learned

- The look-ahead bet on the wrong family. The Day-28 Metadata prediction
- The shipped solver half-recognised the file. It printed MBR facts (mbr.protective = true) but
- Protective MBR is the thing to check first. A 0xEE type on the first (and only) MBR entry means
- The label was the only unknown, and it was cheap. One probe accepted json_numbers_table_order;
- Still to fold (notes.md): move the GPT/MBR reader into a shipped pack under a disk namespace,

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-28/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
