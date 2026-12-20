# Little Endian on the Prairie: Day 19, Metadata Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47EC41929878A3E6`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-19/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Day 19 of the Metadata Forensics lane (released 2026-10-19, 09:00 Eastern). The lane is cumulative: each day adds one new file and one new property to a set of file-inspection questions, and the timed modes ask the whole set again on fresh evidence. Day 19's new file is collector-001.elf, the first ELF the lane was ever given (drift.md: "extensions never delivered to this lane before: elf"). Its new property is one field of the ELF header. Our times are the Game Master's solved_by.at in each result.json, the clock that docs/team-solves.md and docs/retro/day-19/review.md also use. No first-blood list was saved for Day 19 (docs/retro/ has day-20/first-bloods.md and day-21/first-bloods.md only), and neither docs/retro/day-19/retro.md nor challenges/_retro/ records another team's time, so the last column stays empty. The Game Master's clock and ours differ: the base's solved_by.at (09:00:03.

## Concept

Day 19 of the Metadata Forensics lane (released 2026-10-19, 09:00 Eastern). The lane is cumulative: each day adds one new file and one new property to a set of file-inspection questions, and the timed modes ask the whole set again on fresh evidence. Day 19's new file is collector-001.elf, the first ELF the lane was ever given (drift.md: "extensions never delivered to this lane before: elf"). Its new property is one field of the ELF header. Our times are the Game Master's solved_by.at in each result.json, the clock that docs/team-solves.md and docs/retro/day-19/review.md also use. No first-blood list was saved for Day 19 (docs/retro/ has day-20/first-bloods.md and day-21/first-bloods.md only), and neither docs/retro/day-19/retro.md nor challenges/_retro/ records another team's time, so the last column stays empty. The Game Master's clock and ours differ: the base's solved_by.at (09:00:03.

## Objective

Reproduce the documented solution for Little Endian on the Prairie: Day 19, Metadata Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.1 The new field: `elf.e_machine_u16_hex
- 3.1 The new field: `elf.e_machine_u16_hex` (command 2)
- 3.3 The synthesis question (timed modes only)
- 8. Reproduce offline

## Tools

python, strings, file, exiftool

## Phases

### analysis: 3.1 The new field: `elf.e_machine_u16_hex`

The whole base is one 16-bit field. List the zip and dump the first 32 bytes of the member: Read it against the ELF header layout (System V gABI): offset 0x00: the magic 7f 45 4c 46 (\x7fELF). 0x04 EI_CLASS = 02: ELFCLASS64. The class changes later offsets but not this field. 0x05 EI_DATA = 01: ELFDATA2LSB, little-endian. This is the challenge title, and it decides how the next fields are read. 0x10 e_type, a u16: 02 00, so 2 (ET_EXEC). 0x12 e_machine, a u16: 3e 00. Read little-endian that is 0x

```bash
unzip -p metadata-day-19-evidence.zip collector-001.elf | xxd | head -2
00000000: 7f45 4c46 0201 0100 0000 0000 0000 0000  .ELF............
00000010: 0200 3e00 0100 0000 8010 4000 0000 0000  ..>.......@.....
```

### analysis: 3.1 The new field: `elf.e_machine_u16_hex` (command 2)

The whole base is one 16-bit field. List the zip and dump the first 32 bytes of the member: Read it against the ELF header layout (System V gABI): offset 0x00: the magic 7f 45 4c 46 (\x7fELF). 0x04 EI_CLASS = 02: ELFCLASS64. The class changes later offsets but not this field. 0x05 EI_DATA = 01: ELFDATA2LSB, little-endian. This is the challenge title, and it decides how the next fields are read. 0x10 e_type, a u16: 02 00, so 2 (ET_EXEC). 0x12 e_machine, a u16: 3e 00. Read little-endian that is 0x

```bash
unzip -p metadata-day-19-evidence.zip collector-001.elf | dd bs=1 skip=18 count=2 2>/dev/null | xxd -p
3e00
```

### analysis: 3.3 The synthesis question (timed modes only)

The Time Trial wording: "Inspect evidence-note.txt. Compute the full-file SHA-256 digest of each named file, then submit a compact JSON array of their filenames in ascending digest order. Files: ["evidence-note.txt","document-001.pdf","shortcut-001.lnk", "collector-001.elf"]". Hash each file and sort by the hex digest: The answer is ["evidence-note.txt","collector-001.elf","shortcut-001.lnk","document-001.pdf"]. It is variant-specific, and the order differs from the order the question lists the

Documented artifact:
$ for f in evidence-note.txt document-001.pdf shortcut-001.lnk collector-001.elf; do
    printf '%s  %s\n' "$(unzip -p evidence.zip "$f" | sha256sum | cut -c1-16)" "$f"
  done | sort
13676c650c34be80  evidence-note.txt
53a668cd58076829  collector-001.elf
58deba59976a946d  shortcut-001.lnk
e0bab1526001e7db  document-001.pdf

### analysis: 8. Reproduce offline

Make no Game Master request. Work on a copy, because tools/run.py rewrites files inside an attempt folder it is pointed at. Every command below was run, and the copy stayed byte-identical to the original afterwards (diff -rq). Steps 3 to 5 use the solver as it is in the working tree; step 5 gives the same four options when run from the armed export of that morning (, as the working directory). The solver's triage for the base is in $SRC/solver.stderr.txt, the one probe in $SRC/verdicts.jsonl, th

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
SRC=challenges/day-19/metadata-forensics-day-19-little-endian-on-the-prairie
W=/tmp/d19-meta
rm -rf "$W" && mkdir -p "$W" && cp -R "$SRC" "$W/base"

# 1. The base answer from the bytes: EI_DATA decides the byte order of e_machine at 0x12
$PY -I -c '
import sys, zipfile, struct
d = zipfile.ZipFile(sys.argv[1]).read("collector-001.elf")
assert d[:4] == b"\x7fELF"
order = ""
m = struct.unpack_from(order + "H", d, 0x12)[0]
print("EI_CLASS", d[4], "EI_DATA", d[5], "e_machine", m, "answer 0x%04x" % m)
' "$W/base/artifact/metadata-day-19-evidence.zip"
# -> EI_CLASS 2 EI_DATA 1 e_machine 62 answer 0x003e

# 2. The Time Trial's digest order
for f in evidence-note.txt document-001.pdf shortcut-001.lnk collector-001.elf; do
  printf '%s  %s\n' "$(unzip -p "$W/base/time_trial/artifact/evidence.zip" "$f" | sha256sum | cut -c1-16)" "$f"
done | sort

# 3. Replay all three saved attempts with the lane solver (offline, read-only)
for m in "" /time_trial /mastery; do
  $PY tools/preflight.py --replay "$W/base$m" --solver solvers/metadata-forensics/properties_strict.py 2>/dev/null \
   | $PY -c 'import json,sys; d=json.load(sys.stdin); print(d["questions"], d["answered"], d["missing"], d["unsure"], d["equals_key"], d["seconds"])'
done
# -> 1 1 [] [] True ...   24 24 [] [] True ...   120 120 [] [] True ...

# 4. The runner's own offline path, on the copy, writing nothing
$PY tools/run.py metadata-forensics-day-19-little-endian-on-the-prairie/time_trial \
  solvers/metadata-forensics/properties_strict.py --offline "$W/base/time_trial" --no-save --quiet
# -> ... answered=24 format_problems=0 ... RUN result=offline remaining=- unsure=0 missing=0

# 5. What the solver sent before the judge knew the name: hide the seed entry
#    (HUNTRESS_LEDGER_MASK works only with HUNTRESS_TESTING=1) and the ledger (an empty challenges root)
mkdir -p "$W/no-ledger"
cat > "$W/pick.py" /dev/null
# -> d19-elf-001-elf-e-machine-u16-hex UNSURE ??{"k":"metadata.format/elf.e_machine_u16_hex","o":[
#      ["0x_u16_4digits~elf.e_machine","0x003e"],["0x_hex_lower~elf.e_machine","0x3e"],
#      ["hex_lower~elf.e_machine","3e"
```

## Lessons Learned

- Nothing went wrong. No answer was wrong, the opener closed the lane alone and no live fix was written. The only cost
- The field was not predicted. docs/retro/day-19/predictions-metadata.md has no ELF entry; it staged media
- Read the byte order before reading a field. The title points straight at it. Big-endian reading of these bytes
- The field name is the contract, not the sentence. The timed modes reworded the question and rotated the
- Check first next time: the drift.md "never delivered before" line, then the NEAREST READER line in

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-19/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
