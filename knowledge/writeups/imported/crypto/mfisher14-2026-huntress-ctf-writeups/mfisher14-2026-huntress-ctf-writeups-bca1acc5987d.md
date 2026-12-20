# Percent Chance: Day 7, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-56FE3D18E7E48FD2`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-07/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-07/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set38.message. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is neither encrypted nor compressed (unzip -v shows every member as Stored, and no member has the encryption flag). It holds 38 members, blob-01.txt to blob-38.txt, of 421 to 444 bytes each. Each of its 38 questions is the question above. Each names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7.

## Concept

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set38.message. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is neither encrypted nor compressed (unzip -v shows every member as Stored, and no member has the encryption flag). It holds 38 members, blob-01.txt to blob-38.txt, of 421 to 444 bytes each. Each of its 38 questions is the question above. Each names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7.

## Objective

Reproduce the documented solution for Entity Relations: Day 8, Warmups lane and recover the flag.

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

Work on a copy (the "Reproduce offline" section has the copy command). Run the commands below from the copy's top folder. They were tested in bash and zsh. 1. Look at the blob. It is one line with no newline at the end: Every byte of the message is written as %XX, with lowercase hex digits and nothing between the escapes. That is percent encoding, the escaping used in URLs (%20 is a space). The prompt points the same way: the address bar is where URLs live, and the title "Percent Chance" names t

```bash
head -c 48 artifact/blob.txt                # %4e%69%63%65%20%77%6f%72%6b%20%64%65%63%6f%64%69
tr -d '%0-9a-f' < artifact/blob.txt | wc -c # 0: only '%' and lowercase hex digits
grep -o '%' artifact/blob.txt | wc -l       # 106 escapes; 106 x 3 = 318 bytes, nothing else
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: witty-storm-fern-77

### exploitation: The solve path by hand (command 2)

Work on a copy (the "Reproduce offline" section has the copy command). Run the commands below from the copy's top folder. They were tested in bash and zsh. 1. Look at the blob. It is one line with no newline at the end: Every byte of the message is written as %XX, with lowercase hex digits and nothing between the escapes. That is percent encoding, the escaping used in URLs (%20 is a space). The prompt points the same way: the address bar is where URLs live, and the title "Percent Chance" names t

```bash
tr -d '%' < artifact/blob.txt | xxd -r -p; echo
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: witty-storm-fern-77

### exploitation: The solve path by hand (command 3)

Work on a copy (the "Reproduce offline" section has the copy command). Run the commands below from the copy's top folder. They were tested in bash and zsh. 1. Look at the blob. It is one line with no newline at the end: Every byte of the message is written as %XX, with lowercase hex digits and nothing between the escapes. That is percent encoding, the escaping used in URLs (%20 is a space). The prompt points the same way: the address bar is where URLs live, and the title "Percent Chance" names t

```bash
python3 -c 'import sys, urllib.parse; print(urllib.parse.unquote(open(sys.argv[1]).read()))' artifact/blob.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: witty-storm-fern-77

### analysis: Reproduce offline

None of this makes a Game Master request. Work on a copy: tools/run.py --offline writes answers.dry-run.json into the folder it replays. This block was run in bash and zsh, and every check printed true or True. Expected: the three hashes match the three sha256 values. The solver prints witty-storm-fern-77 [url], happy-starfish-quartz-38 [url] and eager-island-petal-75 [b64 | rot13 | hex | binary | decimal | octal | url] (variant-specific). Each replay shows "equals_key": true (the Mastery: 33 of

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
WU=/tmp/wu-day07
export PYTHONDONTWRITEBYTECODE=1
rm -rf $WU && cp -R $REPO/challenges/day-07/warmups-day-07 $WU
cd $WU

# the bytes are the ones the attempts name
shasum -a 256 artifact/blob.txt time_trial/artifact/blob.txt \
  mastery/artifact/warmups-day-07-mastery.zip
grep -ho '"sha256": "[0-9a-f]*"' attempt.json time_trial/attempt.json \
  mastery/attempt.json | sort -u

# solver command line: slug, decoder chain per record, time, decoded text
unzip -q mastery/artifact/warmups-day-07-mastery.zip -d mastery/x
$PY $REPO/solvers/warmups/crib_decode.py artifact/blob.txt \
  time_trial/artifact/blob.txt mastery/x/blob-01.txt

# the gate's replay: the solver against each attempt's key.json, nothing written
for sub in . time_trial mastery; do
  $PY $REPO/tools/preflight.py --replay $WU/$sub \
    --solver $REPO/solvers/warmups/crib_decode.py |
    grep -E '"(questions|answered|equals_key|seconds)"'
done

# the same through the runner, compared with the judged answers
for sub in . time_trial mastery; do
  $PY $REPO/tools/run.py warmups-day-07 $REPO/solvers/warmups/crib_decode.py \
    --offline $WU/$sub --quiet | grep -E '^(timing|RUN)'
  $PY -c 'import json,sys; d=sys.argv[1]; print("equal to key.json:", json.load(open(d+"/answers.dry-run.json"))==json.load(open(d+"/key.json"))["answers"])' $sub
done

# the judge's verdict on each of the three attempts
grep -o '"result": "[A-Za-z]*"' result.json time_trial/result.json mastery/result.json
```

**Expected:** shows "equals_key": true (the Mastery: 33 of 33 in about 0.

### exploitation: The solve path by hand

Work on a copy (the "Reproduce offline" section has the copy command). Run the commands below from the copy's top folder. They were tested in bash and zsh. 1. Look at the blob. It is one line with no newline at the end: Every character of the message is written as &#NN;, a decimal number between &# and ;, with nothing between the entities. These are HTML numeric character references: a browser shows &#78; as the character with code 78, N. The prompt and the title point the same way: "the browser

```bash
head -c 48 artifact/blob.txt; echo          # &#78;&#105;&#99;&#101;&#32;&#119;&#111;&#114;&#1
tr -d '&#;0-9' < artifact/blob.txt | wc -c  # 0: only '&', '#', ';' and decimal digits
grep -o '&#' artifact/blob.txt | wc -l      # 110 entities
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: jovial-rocket-marble-82

### exploitation: The solve path by hand (command 2)

Work on a copy (the "Reproduce offline" section has the copy command). Run the commands below from the copy's top folder. They were tested in bash and zsh. 1. Look at the blob. It is one line with no newline at the end: Every character of the message is written as &#NN;, a decimal number between &# and ;, with nothing between the entities. These are HTML numeric character references: a browser shows &#78; as the character with code 78, N. The prompt and the title point the same way: "the browser

```bash
python3 -c 'import sys, html; print(html.unescape(open(sys.argv[1]).read()))' artifact/blob.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: jovial-rocket-marble-82

### exploitation: The solve path by hand (command 3)

Work on a copy (the "Reproduce offline" section has the copy command). Run the commands below from the copy's top folder. They were tested in bash and zsh. 1. Look at the blob. It is one line with no newline at the end: Every character of the message is written as &#NN;, a decimal number between &# and ;, with nothing between the entities. These are HTML numeric character references: a browser shows &#78; as the character with code 78, N. The prompt and the title point the same way: "the browser

```bash
sed 's/&#\([0-9]*\);/\1 /g' artifact/blob.txt | perl -lane 'print pack "C*", @F'
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: jovial-rocket-marble-82

### analysis: Reproduce offline

None of this makes a Game Master request. Work on a copy: tools/run.py --offline writes answers.dry-run.json into the folder it replays. This block was run in bash and zsh, and every check printed true, True or CORRECT. Expected: the three hashes match the three sha256 values. The solver prints jovial-rocket-marble-82 [html], bright-blanket-ivy-12 [html] and calm-basket-maple-31 [b64 | rot13 | hex | binary | decimal | octal | url | html] (variant-specific). Each replay shows "equals_key": true (

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
WU=/tmp/wu-day08
export PYTHONDONTWRITEBYTECODE=1
rm -rf $WU && cp -R $REPO/challenges/day-08/warmups-day-08 $WU
cd $WU

# the bytes are the ones the attempts name
shasum -a 256 artifact/blob.txt time_trial/artifact/blob.txt \
  mastery/artifact/warmups-day-08-mastery.zip
grep -ho '"sha256": "[0-9a-f]*"' attempt.json time_trial/attempt.json \
  mastery/attempt.json | sort -u

# solver command line: slug, decoder chain per record, time, decoded text
unzip -q mastery/artifact/warmups-day-08-mastery.zip -d mastery/x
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
  $PY $REPO/tools/run.py warmups-day-08 $REPO/solvers/warmups/crib_decode.py \
    --offline $WU/$sub --quiet | grep -E '^(timing|RUN)'
  $PY -c 'import json,sys; d=sys.argv[1]; print("equal to key.json:", json.load(open(d+"/answers.dry-run.json"))==json.load(open(d+"/key.json"))["answers"])' $sub
done

# the judge's verdict on each of the three attempts, and the missing clock
grep -o '"result": "[A-Za-z]*"' result.json time_trial/result.json mastery/result.json
grep -E '"(deadline|run_for_time|hall_of_fame_eligible)"' time_trial/attempt.json mastery/attempt.json
```

**Expected:** shows "equals_key": true (the Mastery: 38 of 38 in about 0.

## Lessons Learned

- The base: 3.6 s from the listing to CORRECT (verify.py exited after
- Gates: 0.55 s for the two (0.28 s and 0.27 s).
- The two run.py processes: 4.5 s (exits after 1.75 s and 2.73 s). Of
- Two things vouched for record 07, and either would have done. The day pin
- "Percent encoding" here means every byte escaped. tr -d '%' | xxd -r -p
- Payload white space is data. One Mastery record ended with the space
- A timed id came back untimed, and nothing noticed. run.py reported
- Warmups' timed starts went through before the refusals began. It was the
- Two things vouched for record 08, and either would have done. The day pin
- HTML entities here mean every character escaped, in decimal. The

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-07/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-07/warmups.md
- Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-08/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
