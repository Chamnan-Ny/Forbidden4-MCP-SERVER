# You Must Be This Hash to Ride (Day 1, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C961B86223D463B`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-01/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-01/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Times are Eastern (UTC-4). Day 1 was 2026-10-01. First solve on the scoreboard: not recorded. The solver used on Day 1: not recorded. Nothing in this repository was written on Day 1. The retrospective (challenges/_retro/understand-day4.json) puts the repository's creation at 08:41 on Day 4 (2026-10-04) and the re-download of the Day 1 to 3 artifacts at 09:10 to 09:17 that morning, and git history begins at 10:29 the same day. The project's memory note (lane-structure-days-1-3.md, kept outside the repository) says Days 1 to 3 were solved in Homebase, the event's VM, before this repository existed, and that the solver code used there was never imported. So the folder challenges/day-01/metadata-forensics-day-01-hash-to-ride/ is a Day 4 copy, made to test the rebuilt solver, and the evidence comes in three kinds. The rest of this writeup says which one each claim rests on. Judge evidence. Th

## Concept

Times are Eastern (UTC-4). Day 1 was 2026-10-01. First solve on the scoreboard: not recorded. The solver used on Day 1: not recorded. Nothing in this repository was written on Day 1. The retrospective (challenges/_retro/understand-day4.json) puts the repository's creation at 08:41 on Day 4 (2026-10-04) and the re-download of the Day 1 to 3 artifacts at 09:10 to 09:17 that morning, and git history begins at 10:29 the same day. The project's memory note (lane-structure-days-1-3.md, kept outside the repository) says Days 1 to 3 were solved in Homebase, the event's VM, before this repository existed, and that the solver code used there was never imported. So the folder challenges/day-01/metadata-forensics-day-01-hash-to-ride/ is a Day 4 copy, made to test the rebuilt solver, and the evidence comes in three kinds. The rest of this writeup says which one each claim rests on. Judge evidence. Th

## Objective

Reproduce the documented solution for You Must Be This Hash to Ride (Day 1, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, strings, file, git

## Phases

### exploitation: 3. The solve path by hand

Work on a copy, never in the saved attempt: Step 1. Check the delivery. Its SHA-256 must equal the one in attempt.json. This is the hash of the zip, and it is not an answer. Step 2. Read the zip's directory. No password is needed. Output of unzip -v for our base variant (the rule and total lines left out): The name column is the answer to the filename question: evidence-note.txt (variant-specific). It has no directory part, so the base name is the whole name. The zip is the only place this name

```bash
REPO=~/huntress-ctf
ID=metadata-forensics-day-01-hash-to-ride
W=/tmp/mdf-day01
rm -rf $W && mkdir -p $W && cp -R $REPO/challenges/day-01/$ID $W/attempt
Z=$W/attempt/artifact/metadata-day-01-evidence.zip
```

**Expected:** Length   Method    Size  Cmpr    Date    Time   CRC-32   Name
     240  Defl:N      206  14% 12-31-2025 19:00 af710f76  evidence-note.txt
...
md5     6b5074cd2b741ee5d0f0f9cae5eba7d5
sha1    11f594f647b3c81bce2527c0d9f6c72a60f492d9
sha256  a6d2d239a6ba996a16ea585c9dd5874b9a0fcdb1e16e3f10457d5ea79e944dc6

### exploitation: 3. The solve path by hand (command 2)

Work on a copy, never in the saved attempt: Step 1. Check the delivery. Its SHA-256 must equal the one in attempt.json. This is the hash of the zip, and it is not an answer. Step 2. Read the zip's directory. No password is needed. Output of unzip -v for our base variant (the rule and total lines left out): The name column is the answer to the filename question: evidence-note.txt (variant-specific). It has no directory part, so the base name is the whole name. The zip is the only place this name

```bash
shasum -a 256 $Z
grep -o '"sha256": "[0-9a-f]*"' $W/attempt/attempt.json
```

**Expected:** Length   Method    Size  Cmpr    Date    Time   CRC-32   Name
     240  Defl:N      206  14% 12-31-2025 19:00 af710f76  evidence-note.txt
...
md5     6b5074cd2b741ee5d0f0f9cae5eba7d5
sha1    11f594f647b3c81bce2527c0d9f6c72a60f492d9
sha256  a6d2d239a6ba996a16ea585c9dd5874b9a0fcdb1e16e3f10457d5ea79e944dc6

### exploitation: 3. The solve path by hand (command 3)

Work on a copy, never in the saved attempt: Step 1. Check the delivery. Its SHA-256 must equal the one in attempt.json. This is the hash of the zip, and it is not an answer. Step 2. Read the zip's directory. No password is needed. Output of unzip -v for our base variant (the rule and total lines left out): The name column is the answer to the filename question: evidence-note.txt (variant-specific). It has no directory part, so the base name is the whole name. The zip is the only place this name

```bash
unzip -Z1 $Z      # member names only
unzip -v $Z       # length, method, compressed size, CRC-32
```

**Expected:** Length   Method    Size  Cmpr    Date    Time   CRC-32   Name
     240  Defl:N      206  14% 12-31-2025 19:00 af710f76  evidence-note.txt
...
md5     6b5074cd2b741ee5d0f0f9cae5eba7d5
sha1    11f594f647b3c81bce2527c0d9f6c72a60f492d9
sha256  a6d2d239a6ba996a16ea585c9dd5874b9a0fcdb1e16e3f10457d5ea79e944dc6

### analysis: 8. Reproduce offline

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. The offline path loads the attempt from disk and never opens a Game Master session, so no request is made and the token is not read. Each run should print its answers, answered=5 (answered=10 for Mastery), format_problems=0 and offline replay: no Game Master call was made, and the loop should print three identical lines. load_offline also checks each delivery against the SHA-256 i

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
ID=metadata-forensics-day-01-hash-to-ride
SOLVER=$REPO/solvers/metadata-forensics/file_properties.py
W=/tmp/mdf-day01-replay
export PYTHONDONTWRITEBYTECODE=1      # leave the repository's __pycache__ alone

rm -rf $W && cp -R $REPO/challenges/day-01/$ID $W

$PY $REPO/tools/run.py $ID            $SOLVER --offline $W
$PY $REPO/tools/run.py $ID/time_trial $SOLVER --offline $W/time_trial
$PY $REPO/tools/run.py $ID/mastery    $SOLVER --offline $W/mastery

for sub in . time_trial mastery; do
  cmp $REPO/challenges/day-01/$ID/$sub/answers.json $W/$sub/answers.json \
    && echo "$sub: identical to the saved answers"
done
```

**Expected:** shows the solver still answers as it did at commit , not that the judge accepted the values.

### analysis: 8. Reproduce offline (command 2)

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. The offline path loads the attempt from disk and never opens a Game Master session, so no request is made and the token is not read. Each run should print its answers, answered=5 (answered=10 for Mastery), format_problems=0 and offline replay: no Game Master call was made, and the loop should print three identical lines. load_offline also checks each delivery against the SHA-256 i

```bash
$PY - "$REPO/challenges/day-01/$ID" "$W" <<'EOF'
import json, sys
saved, replay = sys.argv[1], sys.argv[2]
for sub in (".", "time_trial", "mastery"):
    gold = json.load(open(f"{saved}/{sub}/golden.json"))
    got = json.load(open(f"{replay}/{sub}/answers.json"))
    same = got == gold["answers"]
    print(sub, "equals" if same else "DIFFERS from", "golden.json", f"(grade {gold['grade']}, {gold['source']})")
EOF
```

**Expected:** shows the solver still answers as it did at commit , not that the judge accepted the values.

### analysis: 8. Reproduce offline (command 3)

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. The offline path loads the attempt from disk and never opens a Game Master session, so no request is made and the token is not read. Each run should print its answers, answered=5 (answered=10 for Mastery), format_problems=0 and offline replay: no Game Master call was made, and the loop should print three identical lines. load_offline also checks each delivery against the SHA-256 i

```bash
$PY $SOLVER $W/time_trial/artifact/metadata-day-01-evidence.zip filename size_bytes md5 sha1 sha256
# ## roster.csv
# filename = roster.csv
# size_bytes = 129
# md5 = d1d7be11e75a431dfefca861b5e107e3
# sha1 = 0bd2a514b4fcd79d627e3346a9cb44c05dd2b14c
# sha256 = ca8713b5e6bbfe97aa7afe911dcf448f14fafb3507d89525dbb4a9f818eef887
```

**Expected:** shows the solver still answers as it did at commit , not that the judge accepted the values.

## Lessons Learned

- The clock, as far as it can be read. AGENTS.md puts releases at 09:00
- Nothing from the first solve was kept. The Homebase solver was never
- No judged key could be frozen. tools/freeze_keys.py writes a key.json
- The solver's command line does not open nested zips. Pointed at the
- The filename question depends on there being one file. This was tested
- The id scan can match a look-alike. In file_properties.py,
- Bytes, not characters. 240 against 238 for our base note (section 3).

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-01/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-01/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
