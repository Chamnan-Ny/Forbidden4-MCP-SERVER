# What's in the Box? (Day 8, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC815DC446908AEB`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-08/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-08/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

All times are Eastern (UTC-4) on 2026-10-08, on this Mac's clock unless marked "server". The opener saw Day 8 in the challenge list at 09:00:00 (challenges/_logs/opener.log: "the listing was sent +0.02 s and seen +0.52 s from the release"). The Game Master's name for all three is What's in the Box? (a curly apostrophe, with a magnifying-glass emoji in front). All three results are CORRECT as returned. "Ours solved" is the at time of the row that closed each attempt in its verdicts.jsonl. The server's own solved_by.at in each result.json is 13:01:07.724Z, 13:06:14.581Z and 13:06:17.567Z, 0.45 to 0.53 s before the local verdict row (the reply's way back plus any difference between the two clocks; the files do not separate the two). The lane's stream in challenges/day-08/_open/status.jsonl agrees: BASE_CORRECT at 09:01:08, TT_CORRECT at 09:06:15, DONE at 09:06:18. The points column is the e

## Concept

All times are Eastern (UTC-4) on 2026-10-08, on this Mac's clock unless marked "server". The opener saw Day 8 in the challenge list at 09:00:00 (challenges/_logs/opener.log: "the listing was sent +0.02 s and seen +0.52 s from the release"). The Game Master's name for all three is What's in the Box? (a curly apostrophe, with a magnifying-glass emoji in front). All three results are CORRECT as returned. "Ours solved" is the at time of the row that closed each attempt in its verdicts.jsonl. The server's own solved_by.at in each result.json is 13:01:07.724Z, 13:06:14.581Z and 13:06:17.567Z, 0.45 to 0.53 s before the local verdict row (the reply's way back plus any difference between the two clocks; the files do not separate the two). The lane's stream in challenges/day-08/_open/status.jsonl agrees: BASE_CORRECT at 09:01:08, TT_CORRECT at 09:06:15, DONE at 09:06:18. The points column is the e

## Objective

Reproduce the documented solution for What's in the Box? (Day 8, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, file

## Phases

### exploitation: 3. The solve path by hand

Work on a copy, never on the saved attempt: Step 1, the filename. The question names no member; it asks for "the first evidence note". Of the five members, exactly one has the stem the answer id is built on (evidence-note-filename minus -filename is evidence-note): evidence-note.txt. It is also the first member in the zip's listing and the only text file at the top level. The syntax asks for the base name with its extension, so the answer is evidence-note.txt (the same value the judge accepted o

```bash
cd ~/huntress-ctf
H=$(mktemp -d)
cp challenges/day-08/metadata-forensics-day-08-whats-in-the-box/artifact/metadata-day-08-evidence.zip "$H"/
cd "$H"
shasum -a 256 metadata-day-08-evidence.zip      # must match the attempt's sha256
unzip -l metadata-day-08-evidence.zip
mkdir x && unzip -q metadata-day-08-evidence.zip -d x && cd x
```

### exploitation: 3. The solve path by hand (command 2)

Work on a copy, never on the saved attempt: Step 1, the filename. The question names no member; it asks for "the first evidence note". Of the five members, exactly one has the stem the answer id is built on (evidence-note-filename minus -filename is evidence-note): evidence-note.txt. It is also the first member in the zip's listing and the only text file at the top level. The syntax asks for the base name with its extension, so the answer is evidence-note.txt (the same value the judge accepted o

```bash
wc -c < evidence-note.txt                     # size in bytes: 33 in every variant we saw
md5 -q evidence-note.txt                      # md5sum on Linux
shasum -a 1 evidence-note.txt
shasum -a 256 evidence-note.txt
head -c 16 evidence-note.txt | xxd -p         # first 16 bytes, lowercase hex
head -c 3 evidence-note.txt | xxd -p          # efbbbf would mean a UTF-8 BOM
```

### exploitation: 3. The solve path by hand (command 3)

Work on a copy, never on the saved attempt: Step 1, the filename. The question names no member; it asks for "the first evidence note". Of the five members, exactly one has the stem the answer id is built on (evidence-note-filename minus -filename is evidence-note): evidence-note.txt. It is also the first member in the zip's listing and the only text file at the top level. The syntax asks for the base name with its extension, so the answer is evidence-note.txt (the same value the judge accepted o

```python
import sys, struct
d = open(sys.argv[1], "rb").read()
p = 2                                   # skip SOI (FF D8)
while p H", d[p + 2:p + 4])[0]
    if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
        h, w = struct.unpack(">HH", d[p + 5:p + 9]); print(f"<REDACTED_FLAG> {w}x{h}"); break
    p += 2 + seglen
```

### analysis: 8. Reproduce offline

tools/preflight.py --replay reads a saved attempt, runs the lane solver on the saved delivery and compares the answers with key.json, with no request. It wants a folder laid out as day-NN//, so copy the whole challenge folder into such a path first (tested; the copy was unchanged afterwards): Each prints a JSON report; on our copies all three had "equals_key": true, "missing": [], "unsure": [] and "errors": []. Its solver_stderr holds the NO TARGET FILE, UNKNOWN PROPERTY and answered by day_patc

```bash
cd ~/huntress-ctf
R=$(mktemp -d)/day-08
mkdir -p "$R"
cp -R challenges/day-08/metadata-forensics-day-08-whats-in-the-box "$R"/
W="$R/metadata-forensics-day-08-whats-in-the-box"
.venv/bin/python tools/preflight.py --replay "$W"             # base, 12 answers
.venv/bin/python tools/preflight.py --replay "$W/time_trial"  # Time Trial, 12 answers
.venv/bin/python tools/preflight.py --replay "$W/mastery"     # Mastery, 60 answers
```

### analysis: 8. Reproduce offline (command 2)

tools/preflight.py --replay reads a saved attempt, runs the lane solver on the saved delivery and compares the answers with key.json, with no request. It wants a folder laid out as day-NN//, so copy the whole challenge folder into such a path first (tested; the copy was unchanged afterwards): Each prints a JSON report; on our copies all three had "equals_key": true, "missing": [], "unsure": [] and "errors": []. Its solver_stderr holds the NO TARGET FILE, UNKNOWN PROPERTY and answered by day_patc

```bash
.venv/bin/python -I solvers/metadata-forensics/properties_strict.py "$H/x/evidence-drop-001.zip"
```

## Lessons Learned

- The opener stopped at 10 of 12. The filename gap was predicted in the Day 1 write-up ("the first thing
- A new property with a near-miss reader. zip.entry_names was already registered and reads the same
- The agent's fix took about one minute. STOP at 09:00:01.65, the patched verify banked both ids at
- About five minutes were lost to the start contract, not to the lane (base CORRECT 09:01:08, first
- Check first next time:

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-08/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-08/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
