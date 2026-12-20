# Hex Appeal: Day 3, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DBEE53E8B50DC821`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-03/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-03/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message (Mastery: set1.message to set13.message). Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. What is delivered (sizes and hashes are of our variants): The Mastery asks the same question 13 times. Each question carries a set number ("set": 7) and names its artifact blob-07.txt. No delivered file has that name: all 13 deliveries are called blob.txt, and set 7 is simply the seventh delivery. On disk they are mastery/artifact/delivery-01/blob.txt to delivery-13/blob.txt.

## Concept

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message (Mastery: set1.message to set13.message). Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. What is delivered (sizes and hashes are of our variants): The Mastery asks the same question 13 times. Each question carries a set number ("set": 7) and names its artifact blob-07.txt. No delivered file has that name: all 13 deliveries are called blob.txt, and set 7 is simply the seventh delivery. On disk they are mastery/artifact/delivery-01/blob.txt to delivery-13/blob.txt.

## Objective

Reproduce the documented solution for Hex Appeal: Day 3, Warmups lane and recover the flag.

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

Work on a copy (see "Reproduce offline"). Below, $W is that copy. 1. Look at the blob. It is one line with no newline at the end: Sixteen symbols, an even length, and pairs that all fall in the printable ASCII range (4e 69 63 65 is Nice, 20 is a space): each pair of digits is one byte in base 16. The prompt says the same thing ("sixteen ... fingers"). Days 1 and 2 hinted the same way: "sixty-four is a good base" (base64) and "Thirteen steps forward" (rot13). 2. Turn each pair into a byte. This p

```bash
head -c 40 $W/artifact/blob.txt              # 4e69636520776f726b206465636f64696e672074
tr -d '0-9a-f' < $W/artifact/blob.txt | wc -c   # 0: nothing but 0-9 and a-f
wc -c < $W/artifact/blob.txt                 # 224, an even number
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: nimble-scooter-boulder-88
...
01	TmljZSB3b3JrIGRlY29kaW5nIHRoaXMgd2FybXVwISBUbyBz
02	byir, fhozvg guvf rknpg nafjre gb gu
03	652047616d65204d61737465723a206a61756e74792d6261736b65742

### exploitation: The solve path by hand (command 2)

Work on a copy (see "Reproduce offline"). Below, $W is that copy. 1. Look at the blob. It is one line with no newline at the end: Sixteen symbols, an even length, and pairs that all fall in the printable ASCII range (4e 69 63 65 is Nice, 20 is a space): each pair of digits is one byte in base 16. The prompt says the same thing ("sixteen ... fingers"). Days 1 and 2 hinted the same way: "sixty-four is a good base" (base64) and "Thirteen steps forward" (rot13). 2. Turn each pair into a byte. This p

```bash
xxd -r -p $W/artifact/blob.txt; echo
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: nimble-scooter-boulder-88
...
01	TmljZSB3b3JrIGRlY29kaW5nIHRoaXMgd2FybXVwISBUbyBz
02	byir, fhozvg guvf rknpg nafjre gb gu
03	652047616d65204d61737465723a206a61756e74792d6261736b65742

### exploitation: The solve path by hand (command 3)

Work on a copy (see "Reproduce offline"). Below, $W is that copy. 1. Look at the blob. It is one line with no newline at the end: Sixteen symbols, an even length, and pairs that all fall in the printable ASCII range (4e 69 63 65 is Nice, 20 is a space): each pair of digits is one byte in base 16. The prompt says the same thing ("sixteen ... fingers"). Days 1 and 2 hinted the same way: "sixty-four is a good base" (base64) and "Thirteen steps forward" (rot13). 2. Turn each pair into a byte. This p

```bash
cut -c1-60 $W/mastery/artifact/delivery-01/blob.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: nimble-scooter-boulder-88
...
01	TmljZSB3b3JrIGRlY29kaW5nIHRoaXMgd2FybXVwISBUbyBz
02	byir, fhozvg guvf rknpg nafjre gb gu
03	652047616d65204d61737465723a206a61756e74792d6261736b65742

### analysis: Reproduce offline

No Game Master request is made by any of this. The copy matters: the runner writes answers.json and answers.dry-run.json into the folder it replays. Expected: the 15 hashes equal the 15 sha256 values in the three attempt.json files (the runner also checks this and stops on a mismatch). The hand commands print the sentence 15 times, each ending in a different slug. The solver's command line prints [hex] for the two single blobs and [b64 | rot13 | hex] for each of the 13 Mastery blobs, with the sl

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
W=/tmp/wu-day03                      # any scratch folder outside the repository
rm -rf $W && cp -R $REPO/challenges/day-03/warmups-day-03 $W

# the bytes are the ones the attempts name
shasum -a 256 $W/artifact/blob.txt $W/time_trial/artifact/blob.txt \
  $W/mastery/artifact/delivery-*/blob.txt
grep -h '"sha256"' $W/attempt.json $W/time_trial/attempt.json $W/mastery/attempt.json

# by hand: base, time trial, then the 13 Mastery blobs
xxd -r -p $W/artifact/blob.txt; echo
xxd -r -p $W/time_trial/artifact/blob.txt; echo
for f in $W/mastery/artifact/delivery-*/blob.txt; do
  { sed -n 1p $f | cut -f2 | base64 -d
    sed -n 2p $f | cut -f2 | tr 'A-Za-z' 'N-ZA-Mn-za-m' | tr -d '\n'
    sed -n 3p $f | cut -f2 | xxd -r -p; echo; }
done

# solver command line: slug, decoder chain per record, time, decoded text
$PY $REPO/solvers/warmups/layered_decode.py $W/artifact/blob.txt \
  $W/time_trial/artifact/blob.txt $W/mastery/artifact/delivery-*/blob.txt

# the same through the runner, compared with the saved answers.json
for sub in . time_trial mastery; do
  cp $W/$sub/answers.json $W-saved.json
  $PY $REPO/tools/run.py warmups-day-03 $REPO/solvers/warmups/layered_decode.py \
    --offline $W/$sub --quiet
  cmp $W/$sub/answers.json $W-saved.json && echo "same answers as saved: $sub"
done

# the Game Master's status of the three attempts, as read on Day 4
grep -o '"result": "[A-Za-z]*"' $W/attempt.json $W/time_trial/attempt.json \
  $W/mastery/attempt.json
```

**Expected:** shows only that the solver still gives what it gave on Day 4.

## Lessons Learned

- The lane was fast on Day 3. Base start to Mastery deadline was 105 s.
- Rebuilding cost Day 4 time. With the Homebase files gone, these Day 3
- These folders never held a submission record. The Day 3 answers were
- A well-formed wrong slug is one step away. The rot13 image of the slug
- The delivered name does not match the question. A solver that insists on

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-03/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-03/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
