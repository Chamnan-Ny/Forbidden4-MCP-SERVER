# Where Do We Begin? (Day 10, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84A5460E6DA052A5`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-10/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-10/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

All times are Eastern (UTC-4) on 2026-10-10, on this Mac's clock unless marked "server". The opener saw Day 10 in the challenge list at 09:00:00 ("the listing was sent +0.01 s and seen +0.58 s from the release", challenges/_logs/opener.log). The Game Master's name for all three is Where Do We Begin?, with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is solved_by.at in each result.json (13:01:03.693Z, 13:01:06.309Z, 13:01:08.400Z). The points column is the event's stated value per mode; confirm it in CourseStack. No first-solve time is on disk: challenges/_retro/ has no Day 10 folder, docs/retro/ holds only day-08/retro.md and day-09/retro.md, and nothing else in the repo names this challenge outside its own folder, the Day 10 opener files and challenges/_contract/routes.json.

## Concept

All times are Eastern (UTC-4) on 2026-10-10, on this Mac's clock unless marked "server". The opener saw Day 10 in the challenge list at 09:00:00 ("the listing was sent +0.01 s and seen +0.58 s from the release", challenges/_logs/opener.log). The Game Master's name for all three is Where Do We Begin?, with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is solved_by.at in each result.json (13:01:03.693Z, 13:01:06.309Z, 13:01:08.400Z). The points column is the event's stated value per mode; confirm it in CourseStack. No first-solve time is on disk: challenges/_retro/ has no Day 10 folder, docs/retro/ holds only day-08/retro.md and day-09/retro.md, and nothing else in the repo names this challenge outside its own folder, the Day 10 opener files and challenges/_contract/routes.json.

## Objective

Reproduce the documented solution for Where Do We Begin? (Day 10, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 4. How the solver does it

## Tools

python, objdump, strings, file

## Phases

### exploitation: 3. The solve path by hand

Work on a copy, never on the saved attempt: Step 1: check that the file really is a PE. The .exe name proves nothing. A PE starts with the DOS header MZ; the little-endian u32 at offset 0x3C, e_lfanew, is the file offset of the signature PE\0\0. Step 2: find the optional header. The COFF file header is 20 bytes and follows the 4-byte signature, so the optional header starts at e_lfanew + 24 (0x98 here). Its first two bytes are its magic: 0x10b for PE32 (32-bit), 0x20b for PE32+ (64-bit). Step 3:

```bash
cd ~/huntress-ctf
T=$(mktemp -d /tmp/d10-meta.XXXXXX); mkdir "$T/x"
cp challenges/day-10/metadata-forensics-day-10-where-do-we-begin/artifact/metadata-day-10-evidence.zip "$T"/
shasum -a 256 "$T/metadata-day-10-evidence.zip"      # must match the attempt's sha256
TZ=UTC unzip -l "$T/metadata-day-10-evidence.zip"    # one member: telemetry-agent-001.exe
unzip -q "$T/metadata-day-10-evidence.zip" -d "$T/x" && cd "$T/x"
```

### exploitation: 3. The solve path by hand (command 2)

Work on a copy, never on the saved attempt: Step 1: check that the file really is a PE. The .exe name proves nothing. A PE starts with the DOS header MZ; the little-endian u32 at offset 0x3C, e_lfanew, is the file offset of the signature PE\0\0. Step 2: find the optional header. The COFF file header is 20 bytes and follows the 4-byte signature, so the optional header starts at e_lfanew + 24 (0x98 here). Its first two bytes are its magic: 0x10b for PE32 (32-bit), 0x20b for PE32+ (64-bit). Step 3:

```bash
xxd -l 2 telemetry-agent-001.exe            # 4d5a            "MZ"
xxd -s 0x3c -l 4 telemetry-agent-001.exe    # 8000 0000       e_lfanew = 0x80
xxd -s 0x80 -l 6 telemetry-agent-001.exe    # 5045 0000 4c01  "PE\0\0", then COFF Machine 0x014c (i386)
```

### exploitation: 3. The solve path by hand (command 3)

Work on a copy, never on the saved attempt: Step 1: check that the file really is a PE. The .exe name proves nothing. A PE starts with the DOS header MZ; the little-endian u32 at offset 0x3C, e_lfanew, is the file offset of the signature PE\0\0. Step 2: find the optional header. The COFF file header is 20 bytes and follows the 4-byte signature, so the optional header starts at e_lfanew + 24 (0x98 here). Its first two bytes are its magic: 0x10b for PE32 (32-bit), 0x20b for PE32+ (64-bit). Step 3:

```bash
xxd -s 0x98 -l 2 telemetry-agent-001.exe    # 0b01  -> 0x010b, PE32
```

### exploitation: 4. How the solver does it

The lane solver is solvers/metadata-forensics/properties_strict.py, a strict property registry. tools/verify.py on the base and tools/run.py on the clocks call its solve_set(questions, files, ctx). For each question, resolve() reads the property from the answer id (dNN--NNN-, here pe.address_of_entry_point_rva_hex), target_file() picks the delivered file the question names, and the answer is plain only when the property is registered and the judge has accepted its format. The shipped solver answ

Documented artifact:
UNKNOWN PROPERTY pe.address_of_entry_point_rva_hex for d09-pe-001-pe-address-of-entry-point-rva-hex: ...
  ...
  pe.entry_point = 0x65bd0
  ...
NO SYNONYM for d09-pe-001-pe-address-of-entry-point-rva-hex: no reader has its words

**Expected:** returns nothing as well; calling synonym() and guess() on the name in a scratch harness gives no reader has its words and (None, None, None).

### analysis: 8. Reproduce offline

All of this makes no Game Master request. tools/preflight.py --replay wants the copy under a day-NN// path; elsewhere it asks for --solver PATH. The replay comes out plain only because the ledger and the seeds now hold the accepted name. The JSON's solver_stderr shows the UNKNOWN PROPERTY page and NOTE ... answered by day_patch.py. By hand, for every executable at once (the script from section 3 saved as "$T/peentry.py"):

```bash
cd ~/huntress-ctf
T=$(mktemp -d /tmp/d10-meta-replay.XXXXXX); mkdir -p "$T/day-10"
cp -R challenges/day-10/metadata-forensics-day-10-where-do-we-begin "$T/day-10/"
A="$T/day-10/metadata-forensics-day-10-where-do-we-begin"

# The current solver with the Day 10 patch: each prints JSON with "equals_key": true, no missing, no unsure
.venv/bin/python tools/preflight.py --replay "$A"              # 1 answer, about 0.05 s
.venv/bin/python tools/preflight.py --replay "$A/time_trial"   # 1 answer
.venv/bin/python tools/preflight.py --replay "$A/mastery"      # 2 answers, 0.08 to 0.09 s

# The armed solver of the release morning (empty patch template): the answer is missing (exit 1)
.venv/bin/python tools/preflight.py --replay "$A" \
  --solver /solvers/metadata-forensics/properties_strict.py
```

**Expected:** shows the UNKNOWN PROPERTY page and NOTE .

### analysis: 8. Reproduce offline (command 2)

All of this makes no Game Master request. tools/preflight.py --replay wants the copy under a day-NN// path; elsewhere it asks for --solver PATH. The replay comes out plain only because the ledger and the seeds now hold the accepted name. The JSON's solver_stderr shows the UNKNOWN PROPERTY page and NOTE ... answered by day_patch.py. By hand, for every executable at once (the script from section 3 saved as "$T/peentry.py"):

```bash
mkdir "$T/m" && cd "$T/m"
cp "$A/mastery/artifact/metadata-forensics-day-10-where-do-we-begin-mastery.zip" .
unzip -q metadata-forensics-day-10-where-do-we-begin-mastery.zip
unzip -q metadata-day-10-evidence-01.zip && unzip -q metadata-day-10-evidence-02.zip
for f in telemetry-agent-*.exe; do echo -n "$f "; python3 -I "$T/peentry.py" "$f"; done
```

**Expected:** shows the UNKNOWN PROPERTY page and NOTE .

## Lessons Learned

- 33 s waiting out a rate-limit pause. The 429 alert at 09:00:29 names a list request and the journal's
- About 22 s to write the fix. The stop was at 09:00:01.56 and day_patch.py carries 09:00:23; the resume
- The wrong spelling first. The patch offered 0x_minimal before 0x_u32_8digits, although Day 9 had
- A reader existed, under another name and in the wrong form. pe.entry_point (with the aliases
- Do not trust a tool's padding. objdump -p pads to the pointer width of the format (16 digits for
- The prompt promised more than was delivered. "Map the start addresses" and "catch the report that is
- What to check first next time. On a stop with UNKNOWN PROPERTY, search the triage page under the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-10/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-10/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
