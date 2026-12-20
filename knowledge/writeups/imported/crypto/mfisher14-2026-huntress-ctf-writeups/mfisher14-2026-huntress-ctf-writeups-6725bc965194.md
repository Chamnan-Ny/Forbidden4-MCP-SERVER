# A Little Based: Day 1, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-52D75072EC3B883A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-01/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-01/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message (Mastery: set1.message, set2.message, set3.message). Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. What is delivered (sizes and hashes are of our variants): The Mastery zip is not encrypted and not compressed: three stored members, blob-01.txt (147 bytes), blob-02.txt and blob-03.txt (151 bytes each). Each of its three questions is the same question as above, names its member in the artifact field (blob-02.txt for set 2) and carries "set": 2.

## Concept

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message (Mastery: set1.message, set2.message, set3.message). Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. What is delivered (sizes and hashes are of our variants): The Mastery zip is not encrypted and not compressed: three stored members, blob-01.txt (147 bytes), blob-02.txt and blob-03.txt (151 bytes each). Each of its three questions is the same question as above, names its member in the artifact field (blob-02.txt for set 2) and carries "set": 2.

## Objective

Reproduce the documented solution for A Little Based: Day 1, Warmups lane and recover the flag.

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

Work on a copy. The commands below use $COPY, set in "Reproduce offline". 1. Look at the blob. It is a single line with no newline at the end: The tr line deletes every character of the base64 alphabet and counts what is left: nothing. Four things say base64: only letters, digits and = appear (our variants happen to contain no + or /); upper and lower case are mixed with no spaces or punctuation; the length is a multiple of 4; and the text ends in = padding (== on our base variant). The prompt s

```bash
file $COPY/artifact/blob.txt        # ASCII text, with no line terminators
head -c 24 $COPY/artifact/blob.txt  # TmljZSB3b3JrIGRlY29kaW5n
tr -d 'A-Za-z0-9+/=' < $COPY/artifact/blob.txt | wc -c   # 0
awk '{print length($0), length($0) % 4}' $COPY/artifact/blob.txt   # 148 0
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: dashing-tent-mosaic-17

### exploitation: The solve path by hand (command 2)

Work on a copy. The commands below use $COPY, set in "Reproduce offline". 1. Look at the blob. It is a single line with no newline at the end: The tr line deletes every character of the base64 alphabet and counts what is left: nothing. Four things say base64: only letters, digits and = appear (our variants happen to contain no + or /); upper and lower case are mixed with no spaces or punctuation; the length is a multiple of 4; and the text ends in = padding (== on our base variant). The prompt s

```bash
base64 -d < $COPY/artifact/blob.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: dashing-tent-mosaic-17

### exploitation: The solve path by hand (command 3)

Work on a copy. The commands below use $COPY, set in "Reproduce offline". 1. Look at the blob. It is a single line with no newline at the end: The tr line deletes every character of the base64 alphabet and counts what is left: nothing. Four things say base64: only letters, digits and = appear (our variants happen to contain no + or /); upper and lower case are mixed with no spaces or punctuation; the length is a multiple of 4; and the text ends in = padding (== on our base variant). The prompt s

```bash
base64 -d < $COPY/artifact/blob.txt | grep -oE '[a-z]+-[a-z]+-[a-z]+-[0-9]{2}$'
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: dashing-tent-mosaic-17

### analysis: Reproduce offline

No Game Master request is made by any of this. The copy matters: the runner writes into the folder it replays. Expected: the three hashes equal the sha256 values in the three attempt.json files. The hand decoding prints the sentence five times, each with its own slug. The solver's command line prints [b64] for all five blobs, with the slug first on each line. Each runner pass prints answered=1 (or answered=3), format_problems=0, offline replay: no Game Master call was made, and the cmp line. The

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
COPY=/tmp/wu-day01
rm -rf $COPY && cp -R $REPO/challenges/day-01/warmups-day-01 $COPY

# the bytes are the ones the attempts name (compare with "sha256" in attempt.json)
shasum -a 256 $COPY/artifact/blob.txt $COPY/time_trial/artifact/blob.txt \
  $COPY/mastery/artifact/warmups-day-01-mastery.zip
grep -h '"sha256"' $COPY/attempt.json $COPY/time_trial/attempt.json \
  $COPY/mastery/attempt.json

# by hand: one sentence per blob, the slug last
base64 -d < $COPY/artifact/blob.txt; echo
base64 -d < $COPY/time_trial/artifact/blob.txt; echo
unzip -oq $COPY/mastery/artifact/warmups-day-01-mastery.zip -d $COPY/mastery/x
for f in $COPY/mastery/x/blob-*.txt; do cut -f2 "$f" | base64 -d; echo; done

# solver command line: slug, decoder chain per record, time, decoded text
$PY $REPO/solvers/warmups/layered_decode.py $COPY/artifact/blob.txt \
  $COPY/time_trial/artifact/blob.txt $COPY/mastery/x/blob-*.txt

# the same through the runner, compared with the saved answers.json
for sub in . time_trial mastery; do
  cp $COPY/$sub/answers.json $COPY-saved.json
  $PY $REPO/tools/run.py warmups-day-01 $REPO/solvers/warmups/layered_decode.py \
    --offline $COPY/$sub --quiet
  cmp $COPY/$sub/answers.json $COPY-saved.json && echo "same answers as saved: $sub"
done

# what the Game Master said about each attempt when it was read on Day 4
grep -o '"result": "[A-Za-z]*"' $COPY/attempt.json $COPY/time_trial/attempt.json \
  $COPY/mastery/attempt.json
```

**Expected:** shows only that the solver still gives what it gave on Day 4: the saved answers.

## Lessons Learned

- The start was late and the lane was slow by later standards. AGENTS.md
- No judged key exists for Day 1. Nothing from the original solve is on
- The regression test cost Day 4 time. Re-fetching and dry-running the
- The record number is easy to miss. The base blob never shows the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-01/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-01/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
