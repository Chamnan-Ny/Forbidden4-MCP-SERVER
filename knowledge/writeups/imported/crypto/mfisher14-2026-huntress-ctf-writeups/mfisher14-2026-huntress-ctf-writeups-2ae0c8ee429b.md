# Eight Is Enough: Day 6, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB4B8DED16672D35`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-06/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-06/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set28.message. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is neither encrypted nor compressed. It holds 28 stored members, blob-01.txt to blob-28.txt, of 386 to 410 bytes each. Each of its 28 questions is the question above, names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7.

## Concept

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set28.message. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is neither encrypted nor compressed. It holds 28 stored members, blob-01.txt to blob-28.txt, of 386 to 410 bytes each. Each of its 28 questions is the question above, names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7.

## Objective

Reproduce the documented solution for Eight Is Enough: Day 6, Warmups lane and recover the flag.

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

Work on a copy (the "Reproduce offline" section has the copy command). The commands below were run from /tmp/wu-day06. 1. Look at the blob. It is a single line of space-separated numbers with no newline at the end: The digits 8 and 9 never occur. Every number has exactly three digits, small values keep a leading zero (040, 055), and the numbers run from 040 to 171. That fits octal byte values. Octal 040 is 32, a space. Octal 055 is 45, a hyphen. Octal 060 to 071 are the digits 0 to 9, and octal

```bash
head -c 48 artifact/blob.txt                 # 116 151 143 145 040 167 157 162 153 040 144 145
tr -d '0-7 ' < artifact/blob.txt | wc -c     # 0: only the digits 0 to 7, and spaces
wc -w < artifact/blob.txt                    # 109 numbers
tr ' ' '\n' < artifact/blob.txt | awk '{print length}' | sort -u   # 3: every number has three digits
tr ' ' '\n' < artifact/blob.txt | sort | sed -n '1p;$p'            # smallest 040, largest 171
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: hearty-raven-clover-39

### exploitation: The solve path by hand (command 2)

Work on a copy (the "Reproduce offline" section has the copy command). The commands below were run from /tmp/wu-day06. 1. Look at the blob. It is a single line of space-separated numbers with no newline at the end: The digits 8 and 9 never occur. Every number has exactly three digits, small values keep a leading zero (040, 055), and the numbers run from 040 to 171. That fits octal byte values. Octal 040 is 32, a space. Octal 055 is 45, a hyphen. Octal 060 to 071 are the digits 0 to 9, and octal

```bash
perl -lane 'print pack "C*", map { oct } @F' artifact/blob.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: hearty-raven-clover-39

### exploitation: The solve path by hand (command 3)

Work on a copy (the "Reproduce offline" section has the copy command). The commands below were run from /tmp/wu-day06. 1. Look at the blob. It is a single line of space-separated numbers with no newline at the end: The digits 8 and 9 never occur. Every number has exactly three digits, small values keep a leading zero (040, 055), and the numbers run from 040 to 171. That fits octal byte values. Octal 040 is 32, a space. Octal 055 is 45, a hyphen. Octal 060 to 071 are the digits 0 to 9, and octal

```bash
cut -d' ' -f88- artifact/blob.txt | perl -lane 'print pack "C*", map { oct } @F'
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: hearty-raven-clover-39

### analysis: Reproduce offline

None of this makes a Game Master request. Work on a copy: tools/run.py offline writes answers.dry-run.json into the folder it replays. Expected results: The three hashes equal the three sha256 values printed from the attempt.json files. The command line prints [octal] for the two single blobs, and [b64 | rot13 | hex | binary | decimal | octal] for each of the 28 Mastery blobs, with the slug first on each line. Each --replay prints "equals_key": true with "answered" 1, 1 and 28 ("seconds" a few t

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
rm -rf /tmp/wu-day06 && cp -R $REPO/challenges/day-06/warmups-day-06 /tmp/wu-day06
cd /tmp/wu-day06

# the bytes are the ones the attempts name
shasum -a 256 artifact/blob.txt time_trial/artifact/blob.txt \
  mastery/artifact/warmups-day-06-mastery.zip
grep -ho '"sha256": "[0-9a-f]*"' attempt.json time_trial/attempt.json \
  mastery/attempt.json | sort -u

# solver command line: slug, decoder chain per record, time, decoded text
unzip -q mastery/artifact/warmups-day-06-mastery.zip -d mastery/x
$PY $REPO/solvers/warmups/crib_decode.py artifact/blob.txt \
  time_trial/artifact/blob.txt mastery/x/blob-*.txt

# the gate's replay: the solver against each attempt's key.json, nothing written
for sub in . time_trial mastery; do
  $PY $REPO/tools/preflight.py --replay /tmp/wu-day06/$sub \
    --solver $REPO/solvers/warmups/crib_decode.py |
    grep -E '"(questions|answered|equals_key|seconds)"'
done

# the same through the runner, compared with the judged answers
for sub in . time_trial mastery; do
  $PY $REPO/tools/run.py warmups-day-06 $REPO/solvers/warmups/crib_decode.py \
    --offline /tmp/wu-day06/$sub --quiet
  $PY -c 'import json,sys; d=sys.argv[1]; print("equal to key.json:", json.load(open(d+"/answers.dry-run.json"))==json.load(open(d+"/key.json"))["answers"])' $sub
done

# the judge's verdict on each of the three attempts
grep -o '"result": "[A-Za-z]*"' result.json time_trial/result.json mastery/result.json
```

### analysis: Reproduce offline (command 2)

None of this makes a Game Master request. Work on a copy: tools/run.py offline writes answers.dry-run.json into the folder it replays. Expected results: The three hashes equal the three sha256 values printed from the attempt.json files. The command line prints [octal] for the two single blobs, and [b64 | rot13 | hex | binary | decimal | octal] for each of the 28 Mastery blobs, with the slug first on each line. Each --replay prints "equals_key": true with "answered" 1, 1 and 28 ("seconds" a few t

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
rm -rf /tmp/wu-root && mkdir -p /tmp/wu-root
for n in 01 02 03 04 05; do
  mkdir -p /tmp/wu-root/day-$n
  cp -R $REPO/challenges/day-$n/warmups-day-$n /tmp/wu-root/day-$n/
done
mkdir -p /tmp/wu-root/day-06/warmups-day-06
cp -R $REPO/challenges/day-06/warmups-day-06/artifact $REPO/challenges/day-06/warmups-day-06/key.json \
  $REPO/challenges/day-06/warmups-day-06/time_trial /tmp/wu-root/day-06/warmups-day-06/
HUNTRESS_CHALLENGES=/tmp/wu-root $PY $REPO/tools/preflight.py \
  --replay /tmp/wu-day06/mastery --solver $REPO/solvers/warmups/crib_decode.py |
  grep -E '"(answered|equals_key)"'
```

## Lessons Learned

- Waiting at the barrier: about 9.7 s. The base was CORRECT at 09:00:02.98,
- The base submission: 1.38 s, against 0.46 s and 0.51 s for the timed
- Solving: 0.38 s across the three runs.
- Two things vouched for the Mastery answers, and either would have done.
- Octal text is also valid decimal and base64 input. The base blob (digits

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-06/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-06/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
