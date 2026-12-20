# Managed Expectations (Day 12, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AEB6CD1585A75099`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-12/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-12/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

All times are Eastern (UTC-4) on 2026-10-12, on this Mac's clock unless marked "server". The opener saw Day 12 in the challenge list at 09:00:00 ("the listing was sent +0.26 s and seen +0.72 s from the release", 15 ids after 24 list calls, challenges/_logs/opener.log). The Game Master's name for all three is Managed Expectations, with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is solved_by.at in each result.json (13:01:08.271Z, 13:01:10.627Z, 13:01:12.299Z). The points column is the event's stated value per mode; confirm it in CourseStack. No first-solve time is on disk. When this was written no Day 12 retrospective existed: nothing under challenges/_retro/ or docs/retro/ was written after the release (the day12-build and day12-lookahead folders and docs/retro/day-12/*.md are from before it). In one paragraph: the day asked a property in a

## Concept

All times are Eastern (UTC-4) on 2026-10-12, on this Mac's clock unless marked "server". The opener saw Day 12 in the challenge list at 09:00:00 ("the listing was sent +0.26 s and seen +0.72 s from the release", 15 ids after 24 list calls, challenges/_logs/opener.log). The Game Master's name for all three is Managed Expectations, with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is solved_by.at in each result.json (13:01:08.271Z, 13:01:10.627Z, 13:01:12.299Z). The points column is the event's stated value per mode; confirm it in CourseStack. No first-solve time is on disk. When this was written no Day 12 retrospective existed: nothing under challenges/_retro/ or docs/retro/ was written after the release (the day12-build and day12-lookahead folders and docs/retro/day-12/*.md are from before it). In one paragraph: the day asked a property in a

## Objective

Reproduce the documented solution for Managed Expectations (Day 12, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- The short way
- The short way (command 2)
- The long way, from the bytes

## Tools

python, strings, file, exiftool, radare2, git

## Phases

### exploitation: 3. The solve path by hand

What is asked. A .NET assembly is a Windows PE file with a second layer inside: the CLI metadata, a set of tables that describe the module, its types, methods and references. The first table, Module, has one row, and one column of that row is the *Mvid*, the module version id: a GUID the compiler stores when it writes the module. That is background from the file format's specification (ECMA-335), not something these files explain; what the files do show is where the 16 bytes are and that the jud

```bash
cd ~/huntress-ctf
T=$(mktemp -d /tmp/d12-meta.XXXXXX); mkdir "$T/x"
cp challenges/day-12/metadata-forensics-day-12-managed-expectations/artifact/metadata-day-12-evidence.zip "$T"/
shasum -a 256 "$T/metadata-day-12-evidence.zip"      # must match the attempt's sha256
TZ=UTC unzip -l "$T/metadata-day-12-evidence.zip"    # one member: managed-001.dll, 5120 bytes
unzip -q "$T/metadata-day-12-evidence.zip" -d "$T/x" && cd "$T/x"
file managed-001.dll                                 # ... Mono/.Net assembly, for MS Windows
```

**Expected:** show is where the 16 bytes are and that the judge wants them as GUID text.

### analysis: The short way

The GUID is stored as 16 raw bytes, once, and nowhere as text. So no text search finds it (strings -a managed-001.dll | grep -ci 21e410f3 prints 0; the 16 bytes occur once in the file and the GUID's text occurs neither as ASCII nor as UTF-16), and the three tools that printed Day 11's answer (exiftool, 7zz l, rabin2 -V) do not print this one: exiftool -s -G1 (13.36) shows the PE header and the version resource and no GUID, rabin2 -V (radare2 6.2.4) prints the version resource only, rabin2 -I say

```bash
# dnfile 0.18.0 in the repo's virtualenv
~/huntress-ctf/.venv/bin/python -I -c \
  'import sys, dnfile; print(dnfile.dnPE(sys.argv[1]).net.mdtables.Module.rows[0].Mvid)' managed-001.dll
# 21e410f3-c977-465c-80eb-6890ddd3085c
```

**Expected:** shows the PE header and the version resource and no GUID, rabin2 -V (radare2 6.

### analysis: The short way (command 2)

The GUID is stored as 16 raw bytes, once, and nowhere as text. So no text search finds it (strings -a managed-001.dll | grep -ci 21e410f3 prints 0; the 16 bytes occur once in the file and the GUID's text occurs neither as ASCII nor as UTF-16), and the three tools that printed Day 11's answer (exiftool, 7zz l, rabin2 -V) do not print this one: exiftool -s -G1 (13.36) shows the PE header and the version resource and no GUID, rabin2 -V (radare2 6.2.4) prints the version resource only, rabin2 -I say

```bash
# save as "$T/mvid.ps1", run: pwsh -NoProfile -File "$T/mvid.ps1" managed-001.dll   (PowerShell 7.5.2)
param([string]$Path)
$fs = [System.IO.File]::OpenRead((Resolve-Path $Path))
$pe = [System.Reflection.PortableExecutable.PEReader]::new($fs)
$md = [System.Reflection.Metadata.PEReaderExtensions]::GetMetadataReader($pe)
$md.GetGuid($md.GetModuleDefinition().Mvid).ToString()
$pe.Dispose(); $fs.Dispose()
```

**Expected:** shows the PE header and the version resource and no GUID, rabin2 -V (radare2 6.

### analysis: The long way, from the bytes

Six hops: PE header, CLR header, metadata root, tables stream, Module row, GUID heap. Step 1: confirm a PE and find the optional header. MZ at offset 0; the u32 at 0x3C (e_lfanew) is the offset of PE\0\0; the optional header starts 24 bytes after that, and its first u16 is 0x10b for PE32 or 0x20b for PE32+. Step 2: data directory 14, the CLR header. The optional header ends with sixteen data directories of 8 bytes each (RVA, size), starting 96 bytes into a PE32 optional header (112 for PE32+). D

```bash
xxd -l 2 managed-001.dll            # 4d5a            "MZ"
xxd -s 0x3c -l 4 managed-001.dll    # 8000 0000       e_lfanew = 0x80
xxd -s 0x80 -l 24 managed-001.dll
# 5045 0000 4c01 0300 7f91 4592 0000 0000 0000 0000 e000 2200
# "PE\0\0", Machine 0x014c, 3 sections, TimeDateStamp 0x9245917f, ..., SizeOfOptionalHeader 0xe0, flags 0x0022
xxd -s 0x98 -l 2 managed-001.dll    # 0b01            0x010b, PE32
```

**Expected:** bytes:  f3 10 e4 21 | 77 c9 | 5c 46 | 80 eb | 68 90 dd d3 08 5c
text:   21e410f3    - c977  - 465c  - 80eb  - 6890ddd3085c

### analysis: The long way, from the bytes (command 2)

Six hops: PE header, CLR header, metadata root, tables stream, Module row, GUID heap. Step 1: confirm a PE and find the optional header. MZ at offset 0; the u32 at 0x3C (e_lfanew) is the offset of PE\0\0; the optional header starts 24 bytes after that, and its first u16 is 0x10b for PE32 or 0x20b for PE32+. Step 2: data directory 14, the CLR header. The optional header ends with sixteen data directories of 8 bytes each (RVA, size), starting 96 bytes into a PE32 optional header (112 for PE32+). D

```bash
xxd -s 0x168 -l 8 managed-001.dll   # 0820 0000 4800 0000   RVA 0x2008, size 0x48
```

**Expected:** bytes:  f3 10 e4 21 | 77 c9 | 5c 46 | 80 eb | 68 90 dd d3 08 5c
text:   21e410f3    - c977  - 465c  - 80eb  - 6890ddd3085c

### analysis: The long way, from the bytes (command 3)

Six hops: PE header, CLR header, metadata root, tables stream, Module row, GUID heap. Step 1: confirm a PE and find the optional header. MZ at offset 0; the u32 at 0x3C (e_lfanew) is the offset of PE\0\0; the optional header starts 24 bytes after that, and its first u16 is 0x10b for PE32 or 0x20b for PE32+. Step 2: data directory 14, the CLR header. The optional header ends with sixteen data directories of 8 bytes each (RVA, size), starting 96 bytes into a PE32 optional header (112 for PE32+). D

```bash
xxd -s 0x178 -l 24 managed-001.dll
# 2e74 6578 7400 0000  8407 0000  0020 0000  0008 0000  0002 0000
# ".text"              vsize      VA 0x2000  raw size   raw pointer 0x200
```

**Expected:** bytes:  f3 10 e4 21 | 77 c9 | 5c 46 | 80 eb | 68 90 dd d3 08 5c
text:   21e410f3    - c977  - 465c  - 80eb  - 6890ddd3085c

### exploitation: 4. How the solver does it

The lane solver is solvers/metadata-forensics/properties_strict.py (5,205 lines), a strict registry of properties: a name such as pe.coff_machine_u16_hex maps to a reader and a format class. tools/verify.py on the base and tools/run.py on the clocks call its solve_set(questions, files, ctx). What the shipped solver did. Layer 1 ran the copy in the armed export (the commit tagged ). For the one question, _answer_question(): 1. resolve() read the property from the answer id's item pattern (dNN--NN

```python
NEW = {
    "dotnet.mvid_guid": (_mvid, "text"),
}
```

**Expected:** returned nothing either.

### exploitation: 4. How the solver does it (command 2)

The lane solver is solvers/metadata-forensics/properties_strict.py (5,205 lines), a strict registry of properties: a name such as pe.coff_machine_u16_hex maps to a reader and a format class. tools/verify.py on the base and tools/run.py on the clocks call its solve_set(questions, files, ctx). What the shipped solver did. Layer 1 ran the copy in the armed export (the commit tagged ). For the one question, _answer_question(): 1. resolve() read the property from the answer id's item pattern (dNN--NN

Documented artifact:
??{"k":"metadata.format/dotnet_mvid_guid","o":[["raw","21e410f3-c977-465c-80eb-6890ddd3085c"]]}

**Expected:** returned nothing either.

### analysis: 8. Reproduce offline

All of this makes no Game Master request. tools/preflight.py --replay wants the copy under a day-NN// path; elsewhere it asks for --solver PATH. The first three commands read the real ledger, where raw is accepted for the key, so they answer plain. The fifth shows the answer as the patch first gave it, one fact in one form, not yet judged: "got": "??{\"k\":\"metadata.format/dotnet_mvid_guid\",\"o\":[[\"raw\",\"21e410f3-...\"]]}". The last prints "answered": 0, "got": null and, under solver_stder

```bash
cd ~/huntress-ctf
T=$(mktemp -d /tmp/d12-meta-replay.XXXXXX); mkdir -p "$T/day-12" "$T/no-ledger"
cp -R challenges/day-12/metadata-forensics-day-12-managed-expectations "$T/day-12/"
A="$T/day-12/metadata-forensics-day-12-managed-expectations"

# The current solver with day_patch.py: each prints JSON with "equals_key": true, no missing, no unsure (exit 0)
.venv/bin/python tools/preflight.py --replay "$A"              # 1 answer, about 0.012 s
.venv/bin/python tools/preflight.py --replay "$A/time_trial"   # 1 answer
.venv/bin/python tools/preflight.py --replay "$A/mastery"      # 2 answers, about 0.013 s

# Is the question covered? Prints "covered (dotnet_mvid_guid)" per id
.venv/bin/python solvers/metadata-forensics/properties_strict.py --coverage "$A/mastery/attempt.json"

# The patch before its probe: with an empty ledger the answer is unsure (exit 1)
HUNTRESS_CHALLENGES="$T/no-ledger" .venv/bin/python tools/preflight.py --replay "$A"

# Layer 1 at 09:00:01: the armed solver, whose day_patch.py is the empty template, answers nothing (exit 1)
.venv/bin/python tools/preflight.py --replay "$A" \
  --solver /solvers/metadata-forensics/properties_strict.py
```

**Expected:** shows the answer as the patch first gave it, one fact in one form, not yet judged: "got": "??{\"k\":\"metadata.

### analysis: 8. Reproduce offline (command 2)

All of this makes no Game Master request. tools/preflight.py --replay wants the copy under a day-NN// path; elsewhere it asks for --solver PATH. The first three commands read the real ledger, where raw is accepted for the key, so they answer plain. The fifth shows the answer as the patch first gave it, one fact in one form, not yet judged: "got": "??{\"k\":\"metadata.format/dotnet_mvid_guid\",\"o\":[[\"raw\",\"21e410f3-...\"]]}". The last prints "answered": 0, "got": null and, under solver_stder

```bash
mkdir "$T/m" && cd "$T/m"
cp "$A/mastery/artifact/metadata-forensics-day-12-managed-expectations-mastery.zip" .
unzip -q metadata-forensics-day-12-managed-expectations-mastery.zip
unzip -q metadata-day-12-evidence-01.zip && unzip -q metadata-day-12-evidence-02.zip
for f in managed-*.dll; do echo -n "$f  "; python3 -I "$T/mvid.py" "$f" | tail -1; done
```

**Expected:** shows the answer as the patch first gave it, one fact in one form, not yet judged: "got": "??{\"k\":\"metadata.

## Lessons Learned

- Where the 67 seconds went (09:00:01.97 to 09:01:09.13). About 26 s until the patch file was written
- A new namespace is a certain stop for Layer 1. A new property inside a known namespace can be caught by
- The usual tools are silent here. exiftool, rabin2 -V and 7zz l printed Day 11's answer (the
- GUID byte order. The first three groups are stored little-endian. A reader that prints the 16 bytes in
- One option only. The patch registered the class text, which offers a single form. Had the judge
- What a native PE would do to a clock. Not seen, so this is about the solver, not the judge. For a PE
- Read the prompt against the delivery, after the solve. The prompt promises several assemblies that
- A skipped step. The lane's notes say the background preflight.py --regress step of the agent's brief

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-12/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-12/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
