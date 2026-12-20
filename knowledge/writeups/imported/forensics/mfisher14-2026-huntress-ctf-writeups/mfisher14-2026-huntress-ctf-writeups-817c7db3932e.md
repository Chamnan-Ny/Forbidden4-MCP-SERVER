# Looks Can Be Deceiving (Day 2, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FD636E266C0E427`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-02/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-02/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Times are Eastern (UTC-4) on 2026-10-02, the day's release day. Release was at 09:00 (AGENTS.md). What this table rests on: All three attempts are solved. The Game Master's status response for each one says "result": "CORRECT" and gives the server's started_at and deadline (UTC in the file: 13:03:41.670Z, 13:05:38.405Z, 13:05:54.672Z). For the two timed modes that response is the folder's attempt.json, a status read made on Day 4 (the files were written between 09:12:51 and 09:15:34 on 2026-10-04; the response has the solved-attempt shape, with result and an artifacts[] list carrying size and kind). For the base it survives only in challenges/day-04/metadata-forensics-day-04-picture-this/work/prev-status.json, written on Day 4 at 09:09:26, which holds the status of all three modes. This is judge evidence that the attempts are solved and when they were started. The start times are those o

## Concept

Times are Eastern (UTC-4) on 2026-10-02, the day's release day. Release was at 09:00 (AGENTS.md). What this table rests on: All three attempts are solved. The Game Master's status response for each one says "result": "CORRECT" and gives the server's started_at and deadline (UTC in the file: 13:03:41.670Z, 13:05:38.405Z, 13:05:54.672Z). For the two timed modes that response is the folder's attempt.json, a status read made on Day 4 (the files were written between 09:12:51 and 09:15:34 on 2026-10-04; the response has the solved-attempt shape, with result and an artifacts[] list carrying size and kind). For the base it survives only in challenges/day-04/metadata-forensics-day-04-picture-this/work/prev-status.json, written on Day 4 at 09:09:26, which holds the status of all three modes. This is judge evidence that the attempts are solved and when they were started. The start times are those o

## Objective

Reproduce the documented solution for Looks Can Be Deceiving (Day 2, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 5. Time Trial and Mastery

## Tools

python, file, git

## Phases

### exploitation: 3. The solve path by hand

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. The listing shows one member, roster.csv, 82 bytes. Step 2. Know which file is meant. The question's artifact field reads metadata-day-02-evidence.zip -> roster.csv: the file after the arrow, not the zip. The zip's own first sixteen bytes are also 32 hex characters, so answering about the container gives a wrong answ

```bash
REPO=~/huntress-ctf
ID=metadata-forensics-day-02-looks-can-be-deceiving
WORK=$(mktemp -d /tmp/mdf-day02.XXXXXX)
cp -R $REPO/challenges/day-02/$ID $WORK/attempt
mkdir $WORK/x
```

**Expected:** shows one member, roster.

### exploitation: 3. The solve path by hand (command 2)

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. The listing shows one member, roster.csv, 82 bytes. Step 2. Know which file is meant. The question's artifact field reads metadata-day-02-evidence.zip -> roster.csv: the file after the arrow, not the zip. The zip's own first sixteen bytes are also 32 hex characters, so answering about the container gives a wrong answ

```bash
shasum -a 256 $WORK/attempt/time_trial/artifact/metadata-day-02-evidence.zip
unzip -l      $WORK/attempt/time_trial/artifact/metadata-day-02-evidence.zip
unzip -o -q   $WORK/attempt/time_trial/artifact/metadata-day-02-evidence.zip -d $WORK/x/tt
```

**Expected:** shows one member, roster.

### exploitation: 3. The solve path by hand (command 3)

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. The listing shows one member, roster.csv, 82 bytes. Step 2. Know which file is meant. The question's artifact field reads metadata-day-02-evidence.zip -> roster.csv: the file after the arrow, not the zip. The zip's own first sixteen bytes are also 32 hex characters, so answering about the container gives a wrong answ

```bash
xxd -l 16 $WORK/x/tt/roster.csv
# 00000000: 616e 616c 7973 745f 6964 2c63 6173 655f  analyst_id,case_
```

**Expected:** shows one member, roster.

### analysis: 5. Time Trial and Mastery

What changes between variants. The file, and with it the id. The stems we saw are evidence-note (base), roster (Time Trial), evidence-note-copy and disguised-report (Mastery sets 1 and 2). The property, the question text and the answer format are identical in all four questions. Anything that only appeared in a timed variant? One thing, and it did not need new code: the file whose content disagrees with its extension (disguised-report.bin) is in Mastery set 2. The two other files on disk are pla

```bash
cp -R $WORK/attempt/mastery $WORK/describe
PYTHONDONTWRITEBYTECODE=1 $REPO/.venv/bin/python $REPO/tools/run.py $ID/mastery \
  $REPO/solvers/common/describe_sets.py --offline $WORK/describe
```

### analysis: 5. Time Trial and Mastery (command 2)

What changes between variants. The file, and with it the id. The stems we saw are evidence-note (base), roster (Time Trial), evidence-note-copy and disguised-report (Mastery sets 1 and 2). The property, the question text and the answer format are identical in all four questions. Anything that only appeared in a timed variant? One thing, and it did not need new code: the file whose content disagrees with its extension (disguised-report.bin) is in Mastery set 2. The two other files on disk are pla

```bash
PYTHONDONTWRITEBYTECODE=1 $REPO/.venv/bin/python $REPO/tools/check_sets.py $WORK/attempt/mastery
#   ok   set1: bundle member metadata-day-02-evidence-01.zip -> runner gave metadata-day-02-evidence-01.zip (295 B, 8bf333163256); ...
#   ok   set2: bundle member metadata-day-02-evidence-02.zip -> runner gave metadata-day-02-evidence-02.zip (271 B, 96434ff85c14); ...
# 1/1 attempts map correctly
```

### analysis: 8. Reproduce offline

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read: the offline path loads the attempt from disk and never opens a session, which is the only place the token is read. It also wrote nothing to the wire-state folder when checked with HUNTRESS_STATE_DIR pointed at an empty scratch path. Only the two timed attempts can be replayed; the base has no saved artifact. Each run should pr

```bash
export PYTHONDONTWRITEBYTECODE=1
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
ID=metadata-forensics-day-02-looks-can-be-deceiving
SOLVER=$REPO/solvers/metadata-forensics/file_properties.py

REPLAY=$(mktemp -d /tmp/mdf-day02-replay.XXXXXX)
cp -R $REPO/challenges/day-02/$ID/time_trial $REPO/challenges/day-02/$ID/mastery $REPLAY/

$PY $REPO/tools/run.py $ID/time_trial $SOLVER --offline $REPLAY/time_trial
$PY $REPO/tools/run.py $ID/mastery    $SOLVER --offline $REPLAY/mastery

for sub in time_trial mastery; do
  cmp $REPO/challenges/day-02/$ID/$sub/answers.json $REPLAY/$sub/answers.json \
    && echo "$sub: identical to the saved answers"
done
```

**Expected:** shows the solver has not changed its answers since that commit.

### analysis: 8. Reproduce offline (command 2)

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read: the offline path loads the attempt from disk and never opens a session, which is the only place the token is read. It also wrote nothing to the wire-state folder when checked with HUNTRESS_STATE_DIR pointed at an empty scratch path. Only the two timed attempts can be replayed; the base has no saved artifact. Each run should pr

```bash
$PY - "$REPLAY" <<'EOF'
import json, sys
for sub in ("time_trial", "mastery"):
    golden = json.load(open(f"{sys.argv[1]}/{sub}/golden.json"))
    got = json.load(open(f"{sys.argv[1]}/{sub}/answers.json"))
    print(sub, "equals golden.json" if got == golden["answers"] else "DIFFERS from golden.json", "-", golden["source"])
EOF
```

**Expected:** shows the solver has not changed its answers since that commit.

### analysis: 8. Reproduce offline (command 3)

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read: the offline path loads the attempt from disk and never opens a session, which is the only place the token is read. It also wrote nothing to the wire-state folder when checked with HUNTRESS_STATE_DIR pointed at an empty scratch path. Only the two timed attempts can be replayed; the base has no saved artifact. Each run should pr

```bash
unzip -p $REPLAY/time_trial/artifact/metadata-day-02-evidence.zip roster.csv | head -c 16 | xxd -p
# 616e616c7973745f69642c636173655f
for n in 01 02; do
  unzip -p $REPLAY/mastery/artifact/$ID-mastery.zip metadata-day-02-evidence-$n.zip > $REPLAY/set-$n.zip
  unzip -p $REPLAY/set-$n.zip | head -c 16 | xxd -p
done
# 48756e7472657373204d657461646174
# 255044462d312e370a252048756e7472
```

**Expected:** shows the solver has not changed its answers since that commit.

## Lessons Learned

- The base attempt was never saved. On Day 4 the lane read the status of
- answers.json is not a record of a submission. A dry run or an offline
- The regression replays were done inside Day 4. The Day 2 Mastery folder
- The solver's command line does not open nested zips. Pointed at the
- A disguised file that is itself a zip is answered wrongly by
- A file shorter than sixteen bytes gets a short answer. Both solvers
- The strict wrapper needs the id. With a made-up id that does not end in
- Look-alike resolution in file_properties.py. The retrospective found

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-02/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-02/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
