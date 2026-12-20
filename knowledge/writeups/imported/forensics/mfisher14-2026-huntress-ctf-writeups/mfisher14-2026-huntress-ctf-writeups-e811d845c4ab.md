# Built Different (Day 9, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DDD8E543ADFD6D8C`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-09/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-09/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

All times are Eastern (UTC-4) on 2026-10-09, on this Mac's clock unless marked "server". The opener saw Day 9 in the challenge list at 09:00:00.85 (challenges/_logs/opener.log: "the listing was sent +0.25 s and seen 0.85 s from the release"). The Game Master's name for all three is Built Different, with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is the Game Master's own stamp, solved_by.at in each result.json: 13:01:03.435Z, 13:01:05.909Z and 13:01:08.179Z. The row that closed each attempt in its verdicts.jsonl was written on this Mac when the response had come back, at 09:01:03.82, 09:01:06.28 and 09:01:08.80 (0.37 to 0.62 s later); the timeline in section 5 uses those local times. The points column is the event's stated value per mode, not something a saved response carries; confirm it in CourseStack. No first-solve time is on disk. chal

## Concept

All times are Eastern (UTC-4) on 2026-10-09, on this Mac's clock unless marked "server". The opener saw Day 9 in the challenge list at 09:00:00.85 (challenges/_logs/opener.log: "the listing was sent +0.25 s and seen 0.85 s from the release"). The Game Master's name for all three is Built Different, with a magnifying-glass emoji in front. All three results are CORRECT as returned. "Ours solved" is the Game Master's own stamp, solved_by.at in each result.json: 13:01:03.435Z, 13:01:05.909Z and 13:01:08.179Z. The row that closed each attempt in its verdicts.jsonl was written on this Mac when the response had come back, at 09:01:03.82, 09:01:06.28 and 09:01:08.80 (0.37 to 0.62 s later); the timeline in section 5 uses those local times. The points column is the event's stated value per mode, not something a saved response carries; confirm it in CourseStack. No first-solve time is on disk. chal

## Objective

Reproduce the documented solution for Built Different (Day 9, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 4. How the solver does it

## Tools

python, file, git

## Phases

### exploitation: 3. The solve path by hand

Work on a copy, never on the saved attempt: Step 1, the filename. The question names no member. The answer id is evidence-note-filename; without filename that is the stem evidence-note, and exactly one member has that stem. The answer is evidence-note.txt, the same value as on Days 1 and 8. Step 2, the note's identity. Our base note reads Case 3BA9337684A7 evidence note. (variant-specific), so the prefix is 43617365203342413933333736383441 and the file starts with 436173, not efbbbf: the BOM ans

```bash
cd ~/huntress-ctf
T=$(mktemp -d /tmp/d09-meta.XXXXXX); mkdir "$T/x"
cp challenges/day-09/metadata-forensics-day-09-built-different/artifact/metadata-day-09-evidence.zip "$T"/
shasum -a 256 "$T/metadata-day-09-evidence.zip"      # must match the attempt's sha256
TZ=UTC unzip -l "$T/metadata-day-09-evidence.zip"
unzip -q "$T/metadata-day-09-evidence.zip" -d "$T/x" && cd "$T/x"
```

### exploitation: 3. The solve path by hand (command 2)

Work on a copy, never on the saved attempt: Step 1, the filename. The question names no member. The answer id is evidence-note-filename; without filename that is the stem evidence-note, and exactly one member has that stem. The answer is evidence-note.txt, the same value as on Days 1 and 8. Step 2, the note's identity. Our base note reads Case 3BA9337684A7 evidence note. (variant-specific), so the prefix is 43617365203342413933333736383441 and the file starts with 436173, not efbbbf: the BOM ans

```bash
wc -c < evidence-note.txt                     # 33
md5 -q evidence-note.txt                      # md5sum on Linux
shasum -a 1 evidence-note.txt
shasum -a 256 evidence-note.txt
head -c 16 evidence-note.txt | xxd -p         # first 16 bytes, lowercase hex
head -c 3 evidence-note.txt | xxd -p          # efbbbf would mean a UTF-8 BOM
```

### exploitation: 3. The solve path by hand (command 3)

Work on a copy, never on the saved attempt: Step 1, the filename. The question names no member. The answer id is evidence-note-filename; without filename that is the stem evidence-note, and exactly one member has that stem. The answer is evidence-note.txt, the same value as on Days 1 and 8. Step 2, the note's identity. Our base note reads Case 3BA9337684A7 evidence note. (variant-specific), so the prefix is 43617365203342413933333736383441 and the file starts with 436173, not efbbbf: the BOM ans

```bash
file camera-001.jpg                # ... baseline, precision 8, 257x146, components 3
xxd -s 16 -l 8 panel-001.png       # 0000 010d 0000 0099 -> 269 x 153
head -c 8 document-001.pdf         # %PDF-1.4
```

### exploitation: 4. How the solver does it

The lane solver is solvers/metadata-forensics/properties_strict.py, a strict property registry over file_properties.py. tools/verify.py on the base and tools/run.py on the clocks call its solve_set(questions, files, ctx), where files holds the delivery and every archive member. For each question, resolve() reads the property from the answer id (the item pattern dNN--NNN-, or a Day 1 suffix such as -md5), target_file() picks the file, and the answer is plain only when the property is registered a

Documented artifact:
UNKNOWN PROPERTY pe.coff_machine_u16_hex for d09-pe-001-pe-coff-machine-u16-hex: Determine pe.coff_machine_u16_hex for telemetry-agent-001.exe.
  ...
  pe.e_lfanew = 0x80
  pe.machine = IMAGE_FILE_MACHINE_I386
  ...
NO SYNONYM for d09-pe-001-pe-coff-machine-u16-hex: no reader has its words

### analysis: 8. Reproduce offline

tools/preflight.py --replay reads a saved attempt, runs the lane solver on the saved delivery and compares the answers with key.json, with no request. It wants a folder laid out as day-NN//, so copy the whole challenge folder into such a path first (tested; the copy was unchanged afterwards): On our copies it printed 13 of 13 equals_key True missing [] unsure [] seconds 0.05, the same for the Time Trial (0.048 s), and 65 of 65 equals_key True missing [] unsure [] seconds 0.199 for the Mastery; t

```bash
cd ~/huntress-ctf
T=$(mktemp -d /tmp/d09-meta.XXXXXX); mkdir -p "$T/day-09" "$T/x"
cp -R challenges/day-09/metadata-forensics-day-09-built-different "$T/day-09"/
W="$T/day-09/metadata-forensics-day-09-built-different"
for m in "" /time_trial /mastery; do
  .venv/bin/python tools/preflight.py --replay "$W$m" |
    .venv/bin/python -I -c 'import json,sys; r=json.load(sys.stdin); print(r["answered"], "of", r["questions"], "equals_key", r["equals_key"], "missing", r["missing"], "unsure", r["unsure"], "seconds", r["seconds"])'
done
```

### analysis: 8. Reproduce offline (command 2)

tools/preflight.py --replay reads a saved attempt, runs the lane solver on the saved delivery and compares the answers with key.json, with no request. It wants a folder laid out as day-NN//, so copy the whole challenge folder into such a path first (tested; the copy was unchanged afterwards): On our copies it printed 13 of 13 equals_key True missing [] unsure [] seconds 0.05, the same for the Time Trial (0.048 s), and 65 of 65 equals_key True missing [] unsure [] seconds 0.199 for the Mastery; t

```bash
HUNTRESS_CHALLENGES="$T" .venv/bin/python tools/preflight.py --replay "$W" |
  .venv/bin/python -I -c 'import json,sys; r=json.load(sys.stdin); print(r["answered"], "of", r["questions"], "unsure", r["unsure"]); print(r["diffs"])'
```

### analysis: 8. Reproduce offline (command 3)

tools/preflight.py --replay reads a saved attempt, runs the lane solver on the saved delivery and compares the answers with key.json, with no request. It wants a folder laid out as day-NN//, so copy the whole challenge folder into such a path first (tested; the copy was unchanged afterwards): On our copies it printed 13 of 13 equals_key True missing [] unsure [] seconds 0.05, the same for the Time Trial (0.048 s), and 65 of 65 equals_key True missing [] unsure [] seconds 0.199 for the Mastery; t

```bash
A=/solvers/metadata-forensics/properties_strict.py
.venv/bin/python tools/preflight.py --replay "$W" --solver "$A" |
  .venv/bin/python -I -c 'import json,sys; r=json.load(sys.stdin); print(r["answered"], "of", r["questions"], "missing", r["missing"])'
.venv/bin/python "$A" --coverage "$W/attempt.json"
```

## Lessons Learned

- About 25 s to write the fix. The stop was at 09:00:02.74 and day_patch.py carries 09:00:27 (a
- 26 s waiting out a rate-limit pause. The alert at 09:00:36 reads Game Master rate limit (429) on list,
- A reader existed, under another name and in another form. pe.machine reads the same two bytes. The
- The unregistered property costs time on every clock. Each set prints the UNKNOWN PROPERTY page for a
- A decoy would leave the set short. The prompt announces decoys with executable extensions. With the
- Day 8's two gaps stayed closed. The filename question and the central-directory names were answered by

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-09/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-09/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
