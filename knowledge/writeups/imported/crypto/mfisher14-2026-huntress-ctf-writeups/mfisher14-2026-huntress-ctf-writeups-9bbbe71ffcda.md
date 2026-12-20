# Escape Room: Day 9, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E28EE676F443A40`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-09/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-09/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set43.message. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is neither encrypted nor compressed (unzip -v shows every member as Stored; the only flag bit set is the UTF-8 name flag). It holds 43 members, blob-01.txt to blob-43.txt, of 457 to 478 bytes each. Each of its 43 questions is the question above. Each names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7. In the two timed attempts the question text

## Concept

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set43.message. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is neither encrypted nor compressed (unzip -v shows every member as Stored; the only flag bit set is the UTF-8 name flag). It holds 43 members, blob-01.txt to blob-43.txt, of 457 to 478 bytes each. Each of its 43 questions is the question above. Each names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7. In the two timed attempts the question text

## Objective

Reproduce the documented solution for Escape Room: Day 9, Warmups lane and recover the flag.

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

Work on a copy (the "Reproduce offline" section has the copy command). Run the commands below from the copy's top folder. They were tested in bash and zsh. 1. Look at the blob. It is one line with no newline at the end: The file starts and ends with a double quote. Between the quotes is nothing but \u followed by four hex digits, 107 times (2 + 107 x 6 = 644 bytes). \uXXXX is how JSON, JavaScript, Java and C# write one character by its Unicode code point: \u004e is U+004E, the letter N. With the

```bash
head -c 48 artifact/blob.txt; echo               # "\u004e\u0069\u0063\u0065\u0020\u0077\u006f\u007
tr -d '\\u0-9a-f"' < artifact/blob.txt | wc -c   # 0: only '"', '\', 'u' and lowercase hex digits
grep -o '\\u00' artifact/blob.txt | wc -l        # 107 escapes, every one \u00XX
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: happy-piano-whale-26

### exploitation: The solve path by hand (command 2)

Work on a copy (the "Reproduce offline" section has the copy command). Run the commands below from the copy's top folder. They were tested in bash and zsh. 1. Look at the blob. It is one line with no newline at the end: The file starts and ends with a double quote. Between the quotes is nothing but \u followed by four hex digits, 107 times (2 + 107 x 6 = 644 bytes). \uXXXX is how JSON, JavaScript, Java and C# write one character by its Unicode code point: \u004e is U+004E, the letter N. With the

```bash
python3 -c 'import sys, json; print(json.load(open(sys.argv[1])))' artifact/blob.txt
jq -r . artifact/blob.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: happy-piano-whale-26

### exploitation: The solve path by hand (command 3)

Work on a copy (the "Reproduce offline" section has the copy command). Run the commands below from the copy's top folder. They were tested in bash and zsh. 1. Look at the blob. It is one line with no newline at the end: The file starts and ends with a double quote. Between the quotes is nothing but \u followed by four hex digits, 107 times (2 + 107 x 6 = 644 bytes). \uXXXX is how JSON, JavaScript, Java and C# write one character by its Unicode code point: \u004e is U+004E, the letter N. With the

```bash
sed 's/"//g; s/\\u00//g' artifact/blob.txt | xxd -r -p; echo
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: happy-piano-whale-26

### analysis: Reproduce offline

None of this makes a Game Master request. Work on a copy: tools/run.py --offline writes answers.dry-run.json into the folder it replays. The solver and the replay read the repo's saved attempts for their word list and day chains, and write nothing there (checked: no file under the repo was newer after a run). This block was run in bash and zsh with WU set to another scratch folder, and every check printed true, True or CORRECT. Expected: the three hashes match the three sha256 values. The solver

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
WU=/tmp/wu-day09
export PYTHONDONTWRITEBYTECODE=1
rm -rf $WU && cp -R $REPO/challenges/day-09/warmups-day-09 $WU
cd $WU

# the bytes are the ones the attempts name
shasum -a 256 artifact/blob.txt time_trial/artifact/blob.txt \
  mastery/artifact/warmups-day-09-mastery.zip
grep -ho '"sha256": "[0-9a-f]*"' attempt.json time_trial/attempt.json \
  mastery/attempt.json | sort -u

# solver command line: slug, decoder chain per record, time, decoded text
unzip -q mastery/artifact/warmups-day-09-mastery.zip -d mastery/x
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
  $PY $REPO/tools/run.py warmups-day-09 $REPO/solvers/warmups/crib_decode.py \
    --offline $WU/$sub --quiet | grep -E '^(timing|RUN)'
  $PY -c 'import json,sys; d=sys.argv[1]; print("equal to key.json:", json.load(open(d+"/answers.dry-run.json"))==json.load(open(d+"/key.json"))["answers"])' $sub
done

# the judge's verdict on each of the three attempts, and the clocks
grep -o '"result": "[A-Za-z]*"' result.json time_trial/result.json mastery/result.json
grep -E '"(deadline|run_for_time|hall_of_fame_eligible)"' time_trial/attempt.json mastery/attempt.json
```

**Expected:** shows "equals_key": true (the Mastery: 43 of 43 in about 1.

## Lessons Learned

- The day was won the afternoon before. The solver armed for Day 8
- The Mastery's solve time is now two thirds of its cap. run.py lets the
- Trailing spaces in a record. 34 of the 43 blobs have a rot13 record that
- \uXXXX here means every character escaped, four lowercase hex digits,
- Two things vouched for record 09, and either would have done. The day pin

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-09/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-09/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
