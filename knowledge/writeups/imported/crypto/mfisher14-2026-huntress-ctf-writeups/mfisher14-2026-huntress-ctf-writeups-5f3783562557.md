# Back at You: Day 12, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D4CBD32EC984333`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-12/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-12/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set58.message, one per set, all with the same question text. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is not encrypted (it unpacks with no password) and not compressed (unzip -v lists every member as Stored). It holds 58 members, blob-01.txt to blob-58.txt, of 396 to 420 bytes each. Each of the 58 questions names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7. The question text is the same in all thre

## Concept

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set58.message, one per set, all with the same question text. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is not encrypted (it unpacks with no password) and not compressed (unzip -v lists every member as Stored). It holds 58 members, blob-01.txt to blob-58.txt, of 396 to 420 bytes each. Each of the 58 questions names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7. The question text is the same in all thre

## Objective

Reproduce the documented solution for Back at You: Day 12, Warmups lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The solve path by hand
- The solve path by hand (command 2)
- The solve path by hand (command 3)
- Reproduce offline

## Tools

python, file

## Phases

### exploitation: The solve path by hand

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day12). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS 26. 1. Look at the blob. It is one line with no newline at the end: (Our base variant.) Nothing is encoded: the characters are letters, digits, spaces and the sentence's own punctuation. The line ends in krow eciN, which is "Nice work" backwards, and it begins with two digits and a hyphen, which is how

```bash
cat artifact/blob.txt; echo
wc -c artifact/blob.txt time_trial/artifact/blob.txt   # 109 and 108
```

**Expected:** 56-ztrauq-tesnus-ytsez :retsaM emaG eht ot rewsna tcaxe siht timbus ,evlos oT !pumraw siht gnidoced krow eciN
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: zesty-sunset-quartz-65

### exploitation: The solve path by hand (command 2)

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day12). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS 26. 1. Look at the blob. It is one line with no newline at the end: (Our base variant.) Nothing is encoded: the characters are letters, digits, spaces and the sentence's own punctuation. The line ends in krow eciN, which is "Nice work" backwards, and it begins with two digits and a hyphen, which is how

```bash
rev artifact/blob.txt
rev artifact/blob.txt | sed 's/.*Game Master: //'              # the slug
rev time_trial/artifact/blob.txt | sed 's/.*Game Master: //'
```

**Expected:** 56-ztrauq-tesnus-ytsez :retsaM emaG eht ot rewsna tcaxe siht timbus ,evlos oT !pumraw siht gnidoced krow eciN
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: zesty-sunset-quartz-65

### exploitation: The solve path by hand (command 3)

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day12). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS 26. 1. Look at the blob. It is one line with no newline at the end: (Our base variant.) Nothing is encoded: the characters are letters, digits, spaces and the sentence's own punctuation. The line ends in krow eciN, which is "Nice work" backwards, and it begins with two digits and a hyphen, which is how

```bash
python3 -c 'import sys; print(open(sys.argv[1]).read().strip()[::-1])' artifact/blob.txt
```

**Expected:** 56-ztrauq-tesnus-ytsez :retsaM emaG eht ot rewsna tcaxe siht timbus ,evlos oT !pumraw siht gnidoced krow eciN
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: zesty-sunset-quartz-65

### analysis: Reproduce offline

None of this makes a Game Master request. Work on a copy: tools/run.py --offline writes answers.dry-run.json into the folder it replays. The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked with find -newer after a run: no file under challenges/day-*, solvers/ or tools/ had changed). This block was run in bash and in zsh, and every check printed true, True or CORRECT. The later blocks use its REPO, PY and WU, so run them in

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
WU=/tmp/wu-day12
export PYTHONDONTWRITEBYTECODE=1
rm -rf $WU && cp -R $REPO/challenges/day-12/warmups-day-12 $WU
cd $WU

# the bytes are the ones the attempts name
shasum -a 256 artifact/blob.txt time_trial/artifact/blob.txt \
  mastery/artifact/warmups-day-12-mastery.zip
grep -ho '"sha256": "[0-9a-f]*"' attempt.json time_trial/attempt.json \
  mastery/attempt.json | sort -u

# solver command line: slug, decoder chain per record, time, decoded text
unzip -q mastery/artifact/warmups-day-12-mastery.zip -d mastery/x
$PY $REPO/solvers/warmups/crib_decode.py artifact/blob.txt \
  time_trial/artifact/blob.txt mastery/x/blob-01.txt

# the gate's replay: the solver against each attempt's key.json
for sub in . time_trial mastery; do
  $PY $REPO/tools/preflight.py --replay $WU/$sub \
    --solver $REPO/solvers/warmups/crib_decode.py |
    grep -E '"(questions|answered|equals_key|seconds)"'
done

# the same through the runner, compared with the judged answers
for sub in . time_trial mastery; do
  $PY $REPO/tools/run.py warmups-day-12 $REPO/solvers/warmups/crib_decode.py \
    --offline $WU/$sub --quiet | grep -E '^(timing|RUN)'
  $PY -c 'import json,sys; d=sys.argv[1]; print("equal to key.json:", json.load(open(d+"/answers.dry-run.json"))==json.load(open(d+"/key.json"))["answers"])' $sub
done

# the judge's verdict on each of the three attempts, and the clocks
grep -o '"result": "[A-Za-z]*"' result.json time_trial/result.json mastery/result.json
grep -E '"(deadline|started_at|hall_of_fame_eligible|unique_attempts_remaining)"' time_trial/attempt.json mastery/attempt.json
```

**Expected:** shows "equals_key": true (the Mastery: 58 of 58 in about 0.

### analysis: Reproduce offline (command 2)

None of this makes a Game Master request. Work on a copy: tools/run.py --offline writes answers.dry-run.json into the folder it replays. The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked with find -newer after a run: no file under challenges/day-*, solvers/ or tools/ had changed). This block was run in bash and in zsh, and every check printed true, True or CORRECT. The later blocks use its REPO, PY and WU, so run them in

```bash
HUNTRESS_CHALLENGES=$REPO/challenges $PY $REPO/tools/preflight.py --replay $WU/mastery \
  --solver /solvers/warmups/crib_decode.py |
  grep -E '"(answered|equals_key|seconds)"'
```

**Expected:** shows "equals_key": true (the Mastery: 58 of 58 in about 0.

### analysis: Reproduce offline (command 3)

None of this makes a Game Master request. Work on a copy: tools/run.py --offline writes answers.dry-run.json into the folder it replays. The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked with find -newer after a run: no file under challenges/day-*, solvers/ or tools/ had changed). This block was run in bash and in zsh, and every check printed true, True or CORRECT. The later blocks use its REPO, PY and WU, so run them in

```bash
THEN=${WU}-then                  # the Warmups folders as they were when the Mastery started
rm -rf $THEN && mkdir $THEN
for d in $REPO/challenges/day-*/warmups-day-*; do
  day=$(basename $(dirname $d)); mkdir -p $THEN/$day && cp -R $d $THEN/$day/
done
rm -rf $THEN/day-12/warmups-day-12/mastery
replay() { HUNTRESS_CHALLENGES=$THEN $PY $REPO/tools/preflight.py --replay $WU/mastery \
  --solver $REPO/solvers/warmups/crib_decode.py | grep -E '"(answered|equals_key)"' | tr -d '\n'; echo; }
replay                                                   # 58, true
rm -rf $THEN/day-12/warmups-day-12/time_trial; replay    # 0, false: the base blob alone proves no chain
rm -rf $THEN/day-12; replay                              # 0, false
```

**Expected:** shows "equals_key": true (the Mastery: 58 of 58 in about 0.

## Lessons Learned

- The day was won the day before. The base and the Time Trial did not
- A rival reading that says the same thing is not a rival. The guard that
- The same weakness is one record further in tomorrow. consensus()
- The memo is no longer a margin, it is what makes the cap. About 0.5 s
- The Mastery depends on two files written seconds earlier. Record 12 is
- Regular attempts again. Both clocks were dealt with
- The Time Trial took longer than on Day 11 with fewer requests. 2.71 s
- The gate's Mastery projection still uses yesterday's shape and the base

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-12/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-12/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
