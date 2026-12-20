# By the Numbers: Day 5, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F9C943EABD0B5C0A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-05/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-05/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message (Mastery: set1.message to set23.message). Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. What is delivered (sizes and hashes are of our variants): The Mastery zip is not encrypted and not compressed: 23 stored members, blob-01.txt to blob-23.txt, 374 to 406 bytes each. Each of its 23 questions is the question above, names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7.

## Concept

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message (Mastery: set1.message to set23.message). Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. What is delivered (sizes and hashes are of our variants): The Mastery zip is not encrypted and not compressed: 23 stored members, blob-01.txt to blob-23.txt, 374 to 406 bytes each. Each of its 23 questions is the question above, names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7.

## Objective

Reproduce the documented solution for By the Numbers: Day 5, Warmups lane and recover the flag.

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

Work on a copy (see "Reproduce offline" for the copy command). The commands below were run from /tmp/wu-day05. 1. Look at the blob. It is a single line with no newline at the end: Numbers of two or three digits, all between 32 and 121: that is the range of printable ASCII (32 is a space, 45 a hyphen, 48 to 57 the digits, 97 to 122 the lowercase letters). Each number is one character's code. The prompt says the same thing ("reduced to numbers"), as earlier days hinted at base64, rot13, hex and bi

```bash
head -c 60 artifact/blob.txt                 # 78 105 99 101 32 119 111 114 107 32 ...
tr -d '0-9 ' < artifact/blob.txt | wc -c     # 0: nothing but digits and spaces
wc -w < artifact/blob.txt                    # 108 numbers
tr ' ' '\n' < artifact/blob.txt | sort -n | sed -n '1p;$p'   # smallest 32, largest 121
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: sturdy-river-grove-57

### exploitation: The solve path by hand (command 2)

Work on a copy (see "Reproduce offline" for the copy command). The commands below were run from /tmp/wu-day05. 1. Look at the blob. It is a single line with no newline at the end: Numbers of two or three digits, all between 32 and 121: that is the range of printable ASCII (32 is a space, 45 a hyphen, 48 to 57 the digits, 97 to 122 the lowercase letters). Each number is one character's code. The prompt says the same thing ("reduced to numbers"), as earlier days hinted at base64, rot13, hex and bi

```bash
perl -lane 'print pack "C*", @F' artifact/blob.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: sturdy-river-grove-57

### exploitation: The solve path by hand (command 3)

Work on a copy (see "Reproduce offline" for the copy command). The commands below were run from /tmp/wu-day05. 1. Look at the blob. It is a single line with no newline at the end: Numbers of two or three digits, all between 32 and 121: that is the range of printable ASCII (32 is a space, 45 a hyphen, 48 to 57 the digits, 97 to 122 the lowercase letters). Each number is one character's code. The prompt says the same thing ("reduced to numbers"), as earlier days hinted at base64, rot13, hex and bi

```bash
cut -d' ' -f88- artifact/blob.txt | perl -lane 'print pack "C*", @F'
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: sturdy-river-grove-57

### analysis: Reproduce offline

No Game Master request is made by any of this. Work on a copy: tools/run.py offline writes answers.dry-run.json into the folder it replays. Expected: the three hashes equal the three sha256 values printed from the attempt.json files. The command line prints [decimal] for the two single blobs and [b64 | rot13 | hex | binary | decimal] for each of the 23 Mastery blobs, with the slug first on each line. Each --replay prints "equals_key": true with "answered" 1, 1 and 23 ("seconds" about 0.01, 0.01

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
rm -rf /tmp/wu-day05 && cp -R $REPO/challenges/day-05/warmups-day-05 /tmp/wu-day05
cd /tmp/wu-day05

# the bytes are the ones the attempts name
shasum -a 256 artifact/blob.txt time_trial/artifact/blob.txt \
  mastery/artifact/warmups-day-05-mastery.zip
grep -ho '"sha256": "[0-9a-f]*"' attempt.json time_trial/attempt.json \
  mastery/attempt.json | sort -u

# solver command line: slug, decoder chain per record, time, decoded text
unzip -q mastery/artifact/warmups-day-05-mastery.zip -d mastery/x
$PY $REPO/solvers/warmups/crib_decode.py artifact/blob.txt \
  time_trial/artifact/blob.txt mastery/x/blob-*.txt

# the gate's replay: the solver against each attempt's key.json, nothing written
for sub in . time_trial mastery; do
  $PY $REPO/tools/preflight.py --replay /tmp/wu-day05/$sub \
    --solver $REPO/solvers/warmups/crib_decode.py |
    grep -E '"(questions|answered|equals_key|key|seconds)"'
done

# the same through the runner, compared with the judged answers
for sub in . time_trial mastery; do
  $PY $REPO/tools/run.py warmups-day-05 $REPO/solvers/warmups/crib_decode.py \
    --offline /tmp/wu-day05/$sub --quiet
  $PY -c 'import json,sys; d=sys.argv[1]; print("equal to key.json:", json.load(open(d+"/answers.dry-run.json"))==json.load(open(d+"/key.json"))["answers"])' $sub
done

# the judge's verdict on each of the three attempts
grep -o '"result": "[A-Za-z]*"' result.json time_trial/result.json mastery/result.json
```

### analysis: Reproduce offline (command 2)

No Game Master request is made by any of this. Work on a copy: tools/run.py offline writes answers.dry-run.json into the folder it replays. Expected: the three hashes equal the three sha256 values printed from the attempt.json files. The command line prints [decimal] for the two single blobs and [b64 | rot13 | hex | binary | decimal] for each of the 23 Mastery blobs, with the slug first on each line. Each --replay prints "equals_key": true with "answered" 1, 1 and 23 ("seconds" about 0.01, 0.01

```bash
rm -rf /tmp/wu-root && mkdir -p /tmp/wu-root
for n in 01 02 03 04; do
  mkdir -p /tmp/wu-root/day-$n
  cp -R $REPO/challenges/day-$n/warmups-day-$n /tmp/wu-root/day-$n/
done
HUNTRESS_CHALLENGES=/tmp/wu-root $PY $REPO/tools/preflight.py \
  --replay /tmp/wu-day05/mastery --solver $REPO/solvers/warmups/crib_decode.py |
  grep -E '"(answered|equals_key)"'
```

## Lessons Learned

- Waiting for its turn. About five of the twelve seconds passed before the
- Round trips, not solving. Solving took 0.22 s in total across the three
- Process starts and gates. Each run.py process took 1.9 to 2.2 s wall
- The Mastery rested on the word list. No Mastery answer was pinned by the
- The risk the retrospective named did not materialize.
- Replays in the repo see today's keys. vocabulary() reads every

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-05/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-05/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
