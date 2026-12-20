# Half a Turn: Day 2, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E6537625430BC53`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-02/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-02/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message (Mastery: set1.message to set8.message). Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. What is delivered (sizes and hashes are of our variants): The Mastery zip is not encrypted and not compressed (8 stored members, blob-01.txt to blob-08.txt, 132 to 139 bytes each). Each of its 8 questions is the same question as above, names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7.

## Concept

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message (Mastery: set1.message to set8.message). Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. What is delivered (sizes and hashes are of our variants): The Mastery zip is not encrypted and not compressed (8 stored members, blob-01.txt to blob-08.txt, 132 to 139 bytes each). Each of its 8 questions is the same question as above, names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7.

## Objective

Reproduce the documented solution for Half a Turn: Day 2, Warmups lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The solve path by hand
- The solve path by hand (command 2)
- The solve path by hand (command 3)
- Reproduce offline

## Tools

python, strings, file

## Phases

### exploitation: The solve path by hand

Work on a copy (see "Reproduce offline" for the copy command). $W below is the copy, /tmp/wu-day02. 1. Look at the blob. It is one line of 108 bytes with no newline at the end: (The tail of that line is variant-specific.) What to look for: It has the shape of an English sentence. Spaces, !, , and : are where punctuation belongs, capital letters start words, and the word lengths are ordinary. guvf appears twice. The last token already has the shape the answer format asks for: three lowercase word

```bash
cat $W/artifact/blob.txt
tr -d 'A-Za-z0-9 !,:-' < $W/artifact/blob.txt | wc -c    # 0: nothing else in it
```

**Expected:** Avpr jbex qrpbqvat guvf jnezhc! Gb fbyir, fhozvg guvf rknpg nafjre gb gur Tnzr Znfgre: cyhpxl-pybpx-syvag-94
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: plucky-clock-flint-94
...
01	TmljZSB3b3JrIGRlY29kaW5nIHRoaXMgd2FybXVwISBUbyBzb2x2ZSwgc
02	knpg nafjre gb gur Tnzr Znfgre: avzoyr-puvzarl-syvag-30

### exploitation: The solve path by hand (command 2)

Work on a copy (see "Reproduce offline" for the copy command). $W below is the copy, /tmp/wu-day02. 1. Look at the blob. It is one line of 108 bytes with no newline at the end: (The tail of that line is variant-specific.) What to look for: It has the shape of an English sentence. Spaces, !, , and : are where punctuation belongs, capital letters start words, and the word lengths are ordinary. guvf appears twice. The last token already has the shape the answer format asks for: three lowercase word

```bash
tr 'A-Za-z' 'N-ZA-Mn-za-m' < $W/artifact/blob.txt
```

**Expected:** Avpr jbex qrpbqvat guvf jnezhc! Gb fbyir, fhozvg guvf rknpg nafjre gb gur Tnzr Znfgre: cyhpxl-pybpx-syvag-94
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: plucky-clock-flint-94
...
01	TmljZSB3b3JrIGRlY29kaW5nIHRoaXMgd2FybXVwISBUbyBzb2x2ZSwgc
02	knpg nafjre gb gur Tnzr Znfgre: avzoyr-puvzarl-syvag-30

### exploitation: The solve path by hand (command 3)

Work on a copy (see "Reproduce offline" for the copy command). $W below is the copy, /tmp/wu-day02. 1. Look at the blob. It is one line of 108 bytes with no newline at the end: (The tail of that line is variant-specific.) What to look for: It has the shape of an English sentence. Spaces, !, , and : are where punctuation belongs, capital letters start words, and the word lengths are ordinary. guvf appears twice. The last token already has the shape the answer format asks for: three lowercase word

```bash
tr 'A-Za-z' 'N-ZA-Mn-za-m' < $W/artifact/blob.txt | tr 'A-Za-z' 'N-ZA-Mn-za-m' |
  cmp - $W/artifact/blob.txt && echo "twice = original"
```

**Expected:** Avpr jbex qrpbqvat guvf jnezhc! Gb fbyir, fhozvg guvf rknpg nafjre gb gur Tnzr Znfgre: cyhpxl-pybpx-syvag-94
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: plucky-clock-flint-94
...
01	TmljZSB3b3JrIGRlY29kaW5nIHRoaXMgd2FybXVwISBUbyBzb2x2ZSwgc
02	knpg nafjre gb gur Tnzr Znfgre: avzoyr-puvzarl-syvag-30

### analysis: Reproduce offline

No Game Master request is made by any of this. The copy matters: the runner writes answers.json and answers.dry-run.json into the folder it replays. Expected: the three hashes equal the three sha256 values. The hand pass prints the full sentence twice and then eight sentence tails, each ending in a slug. The solver's command line prints [rot13] for the two single blobs and [b64 | rot13] for each of the 8 Mastery blobs, with the slug right after the file name on each line. Each runner pass prints

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
W=/tmp/wu-day02
rm -rf $W && cp -R $REPO/challenges/day-02/warmups-day-02 $W

# the bytes are the ones the attempts name (compare with "sha256" in each attempt.json)
shasum -a 256 $W/artifact/blob.txt $W/time_trial/artifact/blob.txt \
  $W/mastery/artifact/warmups-day-02-mastery.zip
grep -o '"sha256": "[0-9a-f]*"' $W/attempt.json $W/time_trial/attempt.json $W/mastery/attempt.json

# by hand: one rot13 pass over each single blob, and over record 02 of each Mastery blob
tr 'A-Za-z' 'N-ZA-Mn-za-m' < $W/artifact/blob.txt; echo
tr 'A-Za-z' 'N-ZA-Mn-za-m' < $W/time_trial/artifact/blob.txt; echo
unzip -q $W/mastery/artifact/warmups-day-02-mastery.zip -d $W/mastery/x
for f in $W/mastery/x/blob-*.txt; do
  sed -n 2p "$f" | cut -f2 | tr 'A-Za-z' 'N-ZA-Mn-za-m'
done

# solver command line: slug, decoder chain per record, time, decoded text
$PY $REPO/solvers/warmups/layered_decode.py $W/artifact/blob.txt \
  $W/time_trial/artifact/blob.txt $W/mastery/x/blob-*.txt

# the same through the runner, compared with the saved answers.json
for sub in . time_trial mastery; do
  cp $W/$sub/answers.json $W/saved-answers.json
  $PY $REPO/tools/run.py warmups-day-02 $REPO/solvers/warmups/layered_decode.py \
    --offline $W/$sub --quiet
  cmp $W/$sub/answers.json $W/saved-answers.json && echo "same answers as saved: $sub"
done

# what the Game Master's status response says about each attempt
grep -o '"result": "[A-Za-z]*"' $W/attempt.json $W/time_trial/attempt.json $W/mastery/attempt.json

# optional: the retrospective's synthetic test of the weak point (see "Dead ends and lessons")
cp -R $REPO/prototypes/wu $W/wu
PYTHONPATH=$W/wu:$REPO/solvers/warmups $PY $W/wu/robust.py layered_decode 300 \
  "caesar +3,atbash,rot18 (rot13+rot5 digits),rot5 digits only"
```

**Expected:** shows only that the solver still answers what it answered at 09:21 on Day 4.

## Lessons Learned

- The start came 2 minutes 54 seconds after release. Why is not recorded.
- Day 2's files cost time on Day 4. The base folder was fetched at
- No submission record reached this machine. The only answer files here
- The letter score alone does not tell rot13 from English. The margin was
- The same mechanism is the lane's known weak point. The retrospective

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-02/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-02/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
