# Selective Memory: Day 14, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CD46EE286A857BB`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-14/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-14/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim (the same in all three modes): Objective-C never forgets: every class, every selector, every string is registered and waiting. Read the persistence descriptor and learn what this binary remembers. One file is delivered, evidence.zip (32,246,719 bytes on the base; its SHA-256 cd745ce7…6f10c and its zip comment huntress:day14-single are specific to our variant). It is an AES-encrypted zip with the password infected; 7-Zip and pyzipper read it, and Python's own zipfile can list it but not read it. The lane is cumulative: the zip holds one sample per day so far, fifteen members in all. Fourteen are Day 13's members with the same names and sizes (drift.md: "1 members new, 0 gone, 14 kept (0 of them changed size)"):

## Concept

The prompt, verbatim (the same in all three modes): Objective-C never forgets: every class, every selector, every string is registered and waiting. Read the persistence descriptor and learn what this binary remembers. One file is delivered, evidence.zip (32,246,719 bytes on the base; its SHA-256 cd745ce7…6f10c and its zip comment huntress:day14-single are specific to our variant). It is an AES-encrypted zip with the password infected; 7-Zip and pyzipper read it, and Python's own zipfile can list it but not read it. The lane is cumulative: the zip holds one sample per day so far, fifteen members in all. Fourteen are Day 13's members with the same names and sizes (drift.md: "1 members new, 0 gone, 14 kept (0 of them changed size)"):

## Objective

Reproduce the documented solution for Selective Memory: Day 14, Binary lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, objdump, file

## Phases

### exploitation: 3. The solve path by hand

What follows was done after the day, on copies under /tmp; on the morning nobody read the sample by hand. The commands are the ones run for this write-up. The copy of the attempt folder is made as in section 8 ($W and $ID are set there). Step 1: take the new member out of the zip. Step 2: the hash. artifact_sha256_1 is the SHA-256 of the member itself, not of the zip: Step 3: format, architecture, machine. macOS has no readelf, but its objdump (LLVM) reads ELF, and file says the rest: The ELF he

```bash
mkdir -p /tmp/d14-binary/unz
7zz e -pinfected -o/tmp/d14-binary/unz "$W/day-14/$ID/artifact/evidence.zip" d14--variant-000.elf
```

**Expected:** shows both its language and the container: A section named .

### exploitation: 3. The solve path by hand (command 2)

What follows was done after the day, on copies under /tmp; on the morning nobody read the sample by hand. The commands are the ones run for this write-up. The copy of the attempt folder is made as in section 8 ($W and $ID are set there). Step 1: take the new member out of the zip. Step 2: the hash. artifact_sha256_1 is the SHA-256 of the member itself, not of the zip: Step 3: format, architecture, machine. macOS has no readelf, but its objdump (LLVM) reads ELF, and file says the rest: The ELF he

```bash
shasum -a 256 /tmp/d14-binary/unz/d14--variant-000.elf
# d93c0e4d52fc9111b9133ca56b8da3122c9b4186f967102c3bb5b0fe9fd3b617   (variant-specific)
```

**Expected:** shows both its language and the container: A section named .

### exploitation: 3. The solve path by hand (command 3)

What follows was done after the day, on copies under /tmp; on the morning nobody read the sample by hand. The commands are the ones run for this write-up. The copy of the attempt folder is made as in section 8 ($W and $ID are set there). Step 1: take the new member out of the zip. Step 2: the hash. artifact_sha256_1 is the SHA-256 of the member itself, not of the zip: Step 3: format, architecture, machine. macOS has no readelf, but its objdump (LLVM) reads ELF, and file says the rest: The ELF he

```bash
file /tmp/d14-binary/unz/d14--variant-000.elf
# ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked,
#   interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, not stripped
objdump -f /tmp/d14-binary/unz/d14--variant-000.elf
# file format elf64-x86-64 / architecture: x86_64 / start address: 0x0000000000400a50
```

**Expected:** shows both its language and the container: A section named .

### analysis: 8. Reproduce offline

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given. tools/preflight.py --replay needs the copy under a day-NN// path, or a solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal key.json, and the seconds (unpacking plus solving), which vary by a few hundredths from run to run. The Mastery can als

```bash
REPO=~/huntress-ctf
ID=binary-reverse-engineering-day-14-objective-c-persistence-descriptor
W=/tmp/d14-binary
mkdir -p "$W/day-14"
rsync -a --exclude members "$REPO/challenges/day-14/$ID/" "$W/day-14/$ID/"
cd "$REPO"
export PYTHONDONTWRITEBYTECODE=1        # no __pycache__ written into the repo
for d in "" /time_trial /mastery; do
  .venv/bin/python tools/preflight.py --replay "$W/day-14/$ID$d" --solver solvers/binary/evidence.py 2>/dev/null |
    .venv/bin/python -c 'import json,sys; j=json.load(sys.stdin); print(j["questions"], j["answered"], j["unsure"], j["equals_key"], j["seconds"])'
done
# 140 140 [] True 0.631
# 140 140 [] True 0.609
# 420 420 [] True 1.782
```

### analysis: 8. Reproduce offline (command 2)

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given. tools/preflight.py --replay needs the copy under a day-NN// path, or a solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal key.json, and the seconds (unpacking plus solving), which vary by a few hundredths from run to run. The Mastery can als

```bash
.venv/bin/python tools/run.py "$ID/mastery" solvers/binary/evidence.py --offline "$W/day-14/$ID/mastery" --no-save --quiet
```

### analysis: 8. Reproduce offline (command 3)

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given. tools/preflight.py --replay needs the copy under a day-NN// path, or a solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal key.json, and the seconds (unpacking plus solving), which vary by a few hundredths from run to run. The Mastery can als

```bash
mkdir -p "$W/unz"
7zz e -pinfected -o"$W/unz" "$W/day-14/$ID/artifact/evidence.zip" d14--variant-000.elf
.venv/bin/python solvers/binary/generic.py "$W/unz/d14--variant-000.elf"
# (excerpt: the path, files, sample and config json lines are left out)
#   header: kind=elf container=elf bits=64 endianness=little cpu=x86-64 machine_id=0x3e elf_type=exec
#   config: HCFG at 0xfa0 version=1 key=0xa1 crc32=0x79f491da crc_ok=True members=campaign,domain,ipv4,url,...
#   cross-check: campaign day 14 matches prefix d14; key 0xa1 matches 0x11+0x10*(14-5)+0=0xa1 (the relation since d07)
#   facts: none found
.venv/bin/python solvers/binary/field_catalog.py "$W/unz/d14--variant-000.elf" \
  has_hcfg_section hcfg_offset hcfg_section_name language runtime
# (first line: the path and "elf")
#   has_hcfg_section = 'true'
#   hcfg_offset = unsure binary.hcfg_offset/raw+d14 [('file_offset', '4000')]
#   hcfg_section_name = unsure binary.hcfg_section_name/elf [('section_name', '.hcfg')]
#   language = None
#   runtime = None
```

## Lessons Learned

- The tenth question rotates. Since Day 9 it has been one of two: Days 9, 11, 12 and 13 asked hcfg_offset, Days 10 and 14 asked
- Objective-C is not fingerprinted. facts.py has no Objective-C marks, and field_catalog.py answers
- The sample carries a dynamic-trace template no question asked. field_catalog.py already offers its
- The Mastery download dominates. 7.22 s of the 30 s window went to downloading three 32 MB zips (in the base zip the 67 MB Swift sample of d08 is 24,968,791 of the 32,246,719 bytes); the solve took 0.81 s. The Mastery gate projected the solve
- A correction to notes.md. The challenge's notes.md says "d14_analysis_hcfg_offset was answered plain
- What to check first next time: drift.md (new ids and any changed format), then the new member's section

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-14/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-14/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
