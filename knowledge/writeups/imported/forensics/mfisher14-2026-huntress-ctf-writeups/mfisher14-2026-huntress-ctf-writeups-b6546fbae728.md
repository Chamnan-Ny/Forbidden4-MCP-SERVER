# What's My Name Again? (Day 11, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6FE372C9B10A7D22`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-11/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-11/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

All times are Eastern (UTC-4) on 2026-10-11, on this Mac's clock unless marked "server". The opener saw Day 11 in the challenge list at 09:00:00 ("the listing was sent +0.01 s and seen +0.56 s from the release", challenges/_logs/opener.log). The Game Master's name for all three is What’s My Name Again?, with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is solved_by.at in each result.json (13:00:01.404Z, 13:00:04.598Z, 13:00:06.369Z). The points column is the event's stated value per mode; confirm it in CourseStack. No first-solve time is on disk. When this was written there was no Day 11 retrospective: challenges/_retro/ has no Day 11 folder and docs/retro/ holds day-08/retro.md, day-09/retro.md and day-10/retro.md only. Layer 1 (the no-model opener) closed the lane alone, seven seconds after the release. No solver file or patch was added an

## Concept

All times are Eastern (UTC-4) on 2026-10-11, on this Mac's clock unless marked "server". The opener saw Day 11 in the challenge list at 09:00:00 ("the listing was sent +0.01 s and seen +0.56 s from the release", challenges/_logs/opener.log). The Game Master's name for all three is What’s My Name Again?, with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is solved_by.at in each result.json (13:00:01.404Z, 13:00:04.598Z, 13:00:06.369Z). The points column is the event's stated value per mode; confirm it in CourseStack. No first-solve time is on disk. When this was written there was no Day 11 retrospective: challenges/_retro/ has no Day 11 folder and docs/retro/ holds day-08/retro.md, day-09/retro.md and day-10/retro.md only. Layer 1 (the no-model opener) closed the lane alone, seven seconds after the release. No solver file or patch was added an

## Objective

Reproduce the documented solution for What's My Name Again? (Day 11, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- The short way
- The long way, from the bytes
- The long way, from the bytes (command 2)

## Tools

python, strings, file, exiftool

## Phases

### exploitation: 3. The solve path by hand

The answer is the OriginalFilename string of the executable's version resource. A Windows build can embed a version block (company, product, version numbers, the name the file had when it was built). Renaming the file on disk does not change it, which is the point of the prompt: the delivered name telemetry-agent-001.exe is the randomized one, and the version resource still says what the build called itself. Work on a copy, never on the saved attempt:

```bash
cd ~/huntress-ctf
T=$(mktemp -d /tmp/d11-meta.XXXXXX); mkdir "$T/x"
cp challenges/day-11/metadata-forensics-day-11-whats-my-name-again/artifact/metadata-day-11-evidence.zip "$T"/
shasum -a 256 "$T/metadata-day-11-evidence.zip"      # must match the attempt's sha256
TZ=UTC unzip -l "$T/metadata-day-11-evidence.zip"    # one member: telemetry-agent-001.exe
unzip -q "$T/metadata-day-11-evidence.zip" -d "$T/x" && cd "$T/x"
```

### analysis: The short way

Three tools on this Mac print the string directly, and all three agree: pe-base-386.exe is variant-specific. exiftool spells its tag OriginalFileName with a capital N; the key stored in the file is OriginalFilename. That is the tool's label only, the value is the same. macOS strings cannot help here: the version strings are UTF-16LE and Apple's strings has no option for that (strings -el answers "unknown flag").

```bash
exiftool -s -OriginalFileName telemetry-agent-001.exe     # OriginalFileName                : pe-base-386.exe
7zz l telemetry-agent-001.exe | grep OriginalFilename     # OriginalFilename: pe-base-386.exe
rabin2 -V telemetry-agent-001.exe | grep OriginalFilename #   OriginalFilename: pe-base-386.exe
```

### analysis: The long way, from the bytes

This is what the tools do, and it is worth knowing because it shows what "the version resource" is and where a second, conflicting string could hide. Step 1: confirm a PE and find the optional header. MZ at offset 0; the u32 at 0x3C (e_lfanew) is the offset of PE\0\0; the optional header starts 24 bytes after that, and its first u16 is 0x10b for PE32 or 0x20b for PE32+. Step 2: find the resource table. The optional header ends with sixteen data directories of 8 bytes each (RVA, size). They start

```bash
xxd -l 2 telemetry-agent-001.exe            # 4d5a            "MZ"
xxd -s 0x3c -l 4 telemetry-agent-001.exe    # 8000 0000       e_lfanew = 0x80
xxd -s 0x80 -l 6 telemetry-agent-001.exe    # 5045 0000 4c01  "PE\0\0", then Machine 0x014c (i386)
xxd -s 0x98 -l 2 telemetry-agent-001.exe    # 0b01            0x010b, PE32
```

**Expected:** shows what "the version resource" is and where a second, conflicting string could hide.

### analysis: The long way, from the bytes (command 2)

This is what the tools do, and it is worth knowing because it shows what "the version resource" is and where a second, conflicting string could hide. Step 1: confirm a PE and find the optional header. MZ at offset 0; the u32 at 0x3C (e_lfanew) is the offset of PE\0\0; the optional header starts 24 bytes after that, and its first u16 is 0x10b for PE32 or 0x20b for PE32+. Step 2: find the resource table. The optional header ends with sixteen data directories of 8 bytes each (RVA, size). They start

```bash
xxd -s 0x108 -l 8 telemetry-agent-001.exe   # 00b0 1700 8002 0000  -> RVA 0x17b000, size 0x280
```

**Expected:** shows what "the version resource" is and where a second, conflicting string could hide.

### analysis: The long way, from the bytes (command 3)

This is what the tools do, and it is worth knowing because it shows what "the version resource" is and where a second, conflicting string could hide. Step 1: confirm a PE and find the optional header. MZ at offset 0; the u32 at 0x3C (e_lfanew) is the offset of PE\0\0; the optional header starts 24 bytes after that, and its first u16 is 0x10b for PE32 or 0x20b for PE32+. Step 2: find the resource table. The optional header ends with sixteen data directories of 8 bytes each (RVA, size). They start

```bash
xxd -s 0x86 -l 2 telemetry-agent-001.exe    # 0700   7 sections
xxd -s 0x94 -l 2 telemetry-agent-001.exe    # e000   optional header is 0xe0 bytes: section table at 0x98 + 0xe0 = 0x178
```

**Expected:** shows what "the version resource" is and where a second, conflicting string could hide.

### analysis: 8. Reproduce offline

All of this makes no Game Master request. tools/preflight.py --replay wants the copy under a day-NN// path; elsewhere it asks for --solver PATH. The first three commands use the working tree's solver, whose seed (conventions.json) now holds the key, so they answer plain with or without the ledger. The last command shows the answer as the solver first gave it, ??{"k":"metadata.format/pe.version_original_filename","o":[["raw","pe-base-386.exe"]]}: one fact, one form, not yet judged. It comes out u

```bash
cd ~/huntress-ctf
T=$(mktemp -d /tmp/d11-meta-replay.XXXXXX); mkdir -p "$T/day-11"
cp -R challenges/day-11/metadata-forensics-day-11-whats-my-name-again "$T/day-11/"
A="$T/day-11/metadata-forensics-day-11-whats-my-name-again"

# The current solver: each prints JSON with "equals_key": true, no missing, no unsure (exit 0)
.venv/bin/python tools/preflight.py --replay "$A"              # 1 answer, about 0.005 s
.venv/bin/python tools/preflight.py --replay "$A/time_trial"   # 1 answer
.venv/bin/python tools/preflight.py --replay "$A/mastery"      # 2 answers, about 0.011 s

# Is the question covered at all? Prints "covered (pe.version_original_filename)" per id
.venv/bin/python solvers/metadata-forensics/properties_strict.py --coverage "$A/mastery/attempt.json"

# The release morning before the probe: the armed solver with no ledger beside it answers unsure (exit 1)
.venv/bin/python tools/preflight.py --replay "$A" \
  --solver /solvers/metadata-forensics/properties_strict.py
```

**Expected:** shows the answer as the solver first gave it, ??{"k":"metadata.

### analysis: 8. Reproduce offline (command 2)

All of this makes no Game Master request. tools/preflight.py --replay wants the copy under a day-NN// path; elsewhere it asks for --solver PATH. The first three commands use the working tree's solver, whose seed (conventions.json) now holds the key, so they answer plain with or without the ledger. The last command shows the answer as the solver first gave it, ??{"k":"metadata.format/pe.version_original_filename","o":[["raw","pe-base-386.exe"]]}: one fact, one form, not yet judged. It comes out u

```bash
mkdir "$T/m" && cd "$T/m"
cp "$A/mastery/artifact/metadata-forensics-day-11-whats-my-name-again-mastery.zip" .
unzip -q metadata-forensics-day-11-whats-my-name-again-mastery.zip
unzip -q metadata-day-11-evidence-01.zip && unzip -q metadata-day-11-evidence-02.zip
for f in telemetry-agent-*.exe; do echo -n "$f  "; python3 -I "$T/pever.py" "$f" | grep '^OriginalFilename'; done
exiftool -s -MachineType -PEType -OriginalFileName telemetry-agent-*.exe
```

**Expected:** shows the answer as the solver first gave it, ??{"k":"metadata.

## Lessons Learned

- A registered reader is the whole difference. On Days 9 and 10 the asked PE property was answered by a
- The first clock still pays two extra requests. The Time Trial start walked the three-request ladder
- Read the prompt's promise against the delivery, after the solve. "Expose the impersonator" suggests a
- What an impersonator would do to a clock. No such file was delivered, so this is about the solver, not
- The facts page hides family properties. properties_strict.py does not print version strings, so
- What to check first next time. For any PE question, run exiftool -s -G1 on a copy: it prints

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-11/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-11/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
