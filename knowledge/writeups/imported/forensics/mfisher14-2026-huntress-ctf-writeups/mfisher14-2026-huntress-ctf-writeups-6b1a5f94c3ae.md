# BOM Voyage (Day 3, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B49CCBBF70427B4`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-03/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-03/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Day 3 was played on its release day, 2026-10-03, from the Homebase VM. The retrospective says so ("Day 3 was solved in Homebase, so its accepted answers are not on disk", challenges/_retro/deep-dive-batch-dotnet.json; "the VM that was just powered down", challenges/_retro/understand-day4.json), and that machine's working files are not in this repository. Everything on disk here was read back from the Game Master on Day 4 (2026-10-04), so this table reports what the server says about the attempts, not what our own logs say. Times are Eastern (UTC-4) on 2026-10-03. What each of these rests on: Judge evidence. "result": "CORRECT", started_at and deadline come from the Game Master's own status responses. They are saved as time_trial/attempt.json and mastery/attempt.json, and for all three modes in challenges/day-04/metadata-forensics-day-04-picture-this/work/prev-status.json (written 2026-10

## Concept

Day 3 was played on its release day, 2026-10-03, from the Homebase VM. The retrospective says so ("Day 3 was solved in Homebase, so its accepted answers are not on disk", challenges/_retro/deep-dive-batch-dotnet.json; "the VM that was just powered down", challenges/_retro/understand-day4.json), and that machine's working files are not in this repository. Everything on disk here was read back from the Game Master on Day 4 (2026-10-04), so this table reports what the server says about the attempts, not what our own logs say. Times are Eastern (UTC-4) on 2026-10-03. What each of these rests on: Judge evidence. "result": "CORRECT", started_at and deadline come from the Game Master's own status responses. They are saved as time_trial/attempt.json and mastery/attempt.json, and for all three modes in challenges/day-04/metadata-forensics-day-04-picture-this/work/prev-status.json (written 2026-10

## Objective

Reproduce the documented solution for BOM Voyage (Day 3, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, file, exiftool, git

## Phases

### exploitation: 3. The solve path by hand

The base artifact is not on disk, so this section uses the saved timed attempts. The method is the same for any variant. Work on a copy, never in the saved attempt: Step 1. Check the delivery and see what is really in it. The SHA-256 must match the one in attempt.json (section 2). No password is needed. The listing shows one member, export-002-clean.txt, 29 bytes. The question asked about roster.csv, which is not there. Print the question next to the id the judge keys on (answer_ids, aligned wit

```bash
REPO=~/huntress-ctf
ID=metadata-forensics-day-03-bom-voyage
W=/tmp/mdf-day03
rm -rf $W && mkdir -p $W && cp -R $REPO/challenges/day-03/$ID $W/attempt
```

**Expected:** shows one member, export-002-clean.

### exploitation: 3. The solve path by hand (command 2)

The base artifact is not on disk, so this section uses the saved timed attempts. The method is the same for any variant. Work on a copy, never in the saved attempt: Step 1. Check the delivery and see what is really in it. The SHA-256 must match the one in attempt.json (section 2). No password is needed. The listing shows one member, export-002-clean.txt, 29 bytes. The question asked about roster.csv, which is not there. Print the question next to the id the judge keys on (answer_ids, aligned wit

```bash
shasum -a 256 $W/attempt/time_trial/artifact/metadata-day-03-evidence.zip
unzip -l $W/attempt/time_trial/artifact/metadata-day-03-evidence.zip
unzip -o -q $W/attempt/time_trial/artifact/metadata-day-03-evidence.zip -d $W/tt
```

**Expected:** shows one member, export-002-clean.

### exploitation: 3. The solve path by hand (command 3)

The base artifact is not on disk, so this section uses the saved timed attempts. The method is the same for any variant. Work on a copy, never in the saved attempt: Step 1. Check the delivery and see what is really in it. The SHA-256 must match the one in attempt.json (section 2). No password is needed. The listing shows one member, export-002-clean.txt, 29 bytes. The question asked about roster.csv, which is not there. Print the question next to the id the judge keys on (answer_ids, aligned wit

```bash
$REPO/.venv/bin/python - $W/attempt/time_trial/attempt.json $W/attempt/mastery/attempt.json  roster.csv
#   answer id  : d03-text-002-text-utf8-bom-present
#   delivery 1: metadata-day-03-evidence.zip 207 bytes 8fce59592464d8c8c2e0ac26c1aa01323668011e21d474236c2cd8fd56a14354
# (then the same for the Mastery: two questions, two deliveries; see the table in section 2)
```

**Expected:** shows one member, export-002-clean.

### analysis: 8. Reproduce offline

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read. Only the two timed attempts can be replayed; the base is not on disk. Each run should print its answers, a NOTE that the question ids differ from answer_ids, answered=1 (answered=2 for Mastery), format_problems=0 and offline replay: no Game Master call was made. The loop should print two identical lines. load_offline also chec

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
ID=metadata-forensics-day-03-bom-voyage
SOLVER=$REPO/solvers/metadata-forensics/file_properties.py
W=/tmp/mdf-day03-replay

rm -rf $W && cp -R $REPO/challenges/day-03/$ID $W

$PY $REPO/tools/run.py $ID/time_trial $SOLVER --offline $W/time_trial
$PY $REPO/tools/run.py $ID/mastery    $SOLVER --offline $W/mastery

for sub in time_trial mastery; do
  cmp $REPO/challenges/day-03/$ID/$sub/answers.json $W/$sub/answers.json \
    && echo "$sub: identical to the saved answers"
done
```

### analysis: 8. Reproduce offline (command 2)

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read. Only the two timed attempts can be replayed; the base is not on disk. Each run should print its answers, a NOTE that the question ids differ from answer_ids, answered=1 (answered=2 for Mastery), format_problems=0 and offline replay: no Game Master call was made. The loop should print two identical lines. load_offline also chec

```bash
$PY - "$W" <<'EOF'
import json, sys
REPO = "~/huntress-ctf"
ID = "metadata-forensics-day-03-bom-voyage"
for sub in ("time_trial", "mastery"):
    golden = json.load(open(f"{REPO}/challenges/day-03/{ID}/{sub}/golden.json"))["answers"]
    got = json.load(open(f"{sys.argv[1]}/{sub}/answers.json"))
    print(sub, "equals golden.json" if got == golden else "DIFFERS from golden.json")
EOF
```

### analysis: 8. Reproduce offline (command 3)

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read. Only the two timed attempts can be replayed; the base is not on disk. Each run should print its answers, a NOTE that the question ids differ from answer_ids, answered=1 (answered=2 for Mastery), format_problems=0 and offline replay: no Game Master call was made. The loop should print two identical lines. load_offline also chec

```bash
$PY $REPO/tools/check_sets.py $W/mastery $W/time_trial
$PY $REPO/solvers/metadata-forensics/properties_strict.py --coverage $W/time_trial/attempt.json
$PY $REPO/solvers/metadata-forensics/properties_strict.py --coverage $W/mastery/attempt.json
```

## Lessons Learned

- The base cannot be replayed. The base folder holds only time_trial/
- There is no judged key for any of the three modes. The saved answers are
- A solver that looks up the file the question names finds nothing. The
- A solver or a person that trusts the file name gets set 2 wrong. See
- Decoding before testing hides the mark. See the end of section 3.
- The strict wrapper's file listing does not print this property.
- Replaying these attempts cost time on Day 4. The folders here were

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-03/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-03/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
