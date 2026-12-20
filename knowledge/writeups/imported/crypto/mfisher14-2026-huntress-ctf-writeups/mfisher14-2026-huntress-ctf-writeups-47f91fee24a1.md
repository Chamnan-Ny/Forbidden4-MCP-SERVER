# Two of a Kind: Day 4, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F88132AB6B30D1B1`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-04/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-04/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message (Mastery: set1.message to set18.message). Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. What is delivered (sizes and hashes are of our variants): The Mastery zip is not encrypted and not compressed (18 stored members, blob-01.txt to blob-18.txt, 374 to 390 bytes each). Each of its 18 questions is the same question as above, names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7.

## Concept

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message (Mastery: set1.message to set18.message). Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. What is delivered (sizes and hashes are of our variants): The Mastery zip is not encrypted and not compressed (18 stored members, blob-01.txt to blob-18.txt, 374 to 390 bytes each). Each of its 18 questions is the same question as above, names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7.

## Objective

Reproduce the documented solution for Two of a Kind: Day 4, Warmups lane and recover the flag.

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

Work on a copy (see "Reproduce offline" for the copy command). The commands below were run from /tmp/wu-day04. 1. Look at the blob. It is a single line with no newline at the end: Only two symbols, in groups of eight: each group is one byte in base 2. The prompt says the same thing ("only two sides"). The earlier days hinted at the encoding the same way: sixty-four (base64), thirteen (rot13), sixteen (hex). 2. Turn each group into a byte. This prints one sentence. For our base variant: 3. Take t

```bash
head -c 71 artifact/blob.txt        # 01001110 01101001 01100011 01100101 ...
tr -d '01 ' < artifact/blob.txt | wc -c   # 0: nothing but 0, 1 and space
wc -w < artifact/blob.txt           # 111 groups, each 8 characters
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: witty-starfish-turtle-96

### exploitation: The solve path by hand (command 2)

Work on a copy (see "Reproduce offline" for the copy command). The commands below were run from /tmp/wu-day04. 1. Look at the blob. It is a single line with no newline at the end: Only two symbols, in groups of eight: each group is one byte in base 2. The prompt says the same thing ("only two sides"). The earlier days hinted at the encoding the same way: sixty-four (base64), thirteen (rot13), sixteen (hex). 2. Turn each group into a byte. This prints one sentence. For our base variant: 3. Take t

```bash
perl -lape '$_=pack"(B8)*",@F' artifact/blob.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: witty-starfish-turtle-96

### exploitation: The solve path by hand (command 3)

Work on a copy (see "Reproduce offline" for the copy command). The commands below were run from /tmp/wu-day04. 1. Look at the blob. It is a single line with no newline at the end: Only two symbols, in groups of eight: each group is one byte in base 2. The prompt says the same thing ("only two sides"). The earlier days hinted at the encoding the same way: sixty-four (base64), thirteen (rot13), sixteen (hex). 2. Turn each group into a byte. This prints one sentence. For our base variant: 3. Take t

```bash
unzip -q mastery/artifact/warmups-day-04-mastery.zip -d mastery/x
cut -c1-60 mastery/x/blob-01.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: witty-starfish-turtle-96

### analysis: Reproduce offline

No Game Master request is made by any of this. The copy matters: the runner writes into the folder it replays. Expected: the three hashes equal the sha256 values in the three attempt.json files. The command line prints [binary] for the two single blobs and [b64 | rot13 | hex | binary] for each of the 18 Mastery blobs, with the slug first on each line. Each runner pass prints answered=1 (or answered=18), format_problems=0, offline replay: no Game Master call was made, and the cmp line. The last c

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
rm -rf /tmp/wu-day04 && cp -R $REPO/challenges/day-04/warmups-day-04 /tmp/wu-day04
cd /tmp/wu-day04

# the bytes are the ones the attempts name (compare with "sha256" in attempt.json)
shasum -a 256 artifact/blob.txt time_trial/artifact/blob.txt \
  mastery/artifact/warmups-day-04-mastery.zip

# solver command line: slug, decoder chain per record, time, decoded text
unzip -q mastery/artifact/warmups-day-04-mastery.zip -d mastery/x
$PY $REPO/solvers/warmups/layered_decode.py artifact/blob.txt \
  time_trial/artifact/blob.txt mastery/x/blob-*.txt

# the same through the runner, compared with the saved answers.json
for sub in . time_trial mastery; do
  cp $sub/answers.json /tmp/wu-day04-key.json
  $PY $REPO/tools/run.py warmups-day-04 $REPO/solvers/warmups/layered_decode.py \
    --offline /tmp/wu-day04/$sub --quiet
  cmp $sub/answers.json /tmp/wu-day04-key.json && echo "same answers as saved: $sub"
done

# the judge's verdict on each of the three attempts
grep -o '"result": "[A-Za-z]*"' result.json time_trial/result.json mastery/result.json
```

**Expected:** output (see "Sets and deliveries" above), so there the cmp shows only that the solver is stable; what ties those two slugs to the judge is that each blob contains exactly one slug and the attempt's result.

## Lessons Learned

- Late start. Release was 09:00; the base was started at 09:08:29. The
- Testing inside the clock. Five minutes passed between base and Time
- The synthetic tests could not find the real weakness. They used only the
- The safety-net wrapper was not needed. Its download probe is not reached
- With a fifth record in a letter cipher other than rot13 (Caesar +3, atbash),
- 19 of 74 synthetic encodings are not decoded at all (base62, base91, packed
- The 0.35 s per-blob budget times the 23 sets expected on Day 5 is more than

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-04/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-04/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
