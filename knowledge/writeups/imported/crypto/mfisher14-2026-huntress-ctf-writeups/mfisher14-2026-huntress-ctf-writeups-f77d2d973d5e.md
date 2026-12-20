# Thirty-Two Below: Day 10, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-748E730EC02E828C`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-10/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-10/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set48.message, one per set, all with the same question. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is not encrypted (it unpacks with no password) and not compressed (unzip -v lists every member as Stored). It holds 48 members, blob-01.txt to blob-48.txt, of 444 to 458 bytes each. Each of the 48 questions names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7. Day 9's timed questions ended with an [assigne

## Concept

The Game Master hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set48.message, one per set, all with the same question. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is not encrypted (it unpacks with no password) and not compressed (unzip -v lists every member as Stored). It holds 48 members, blob-01.txt to blob-48.txt, of 444 to 458 bytes each. Each of the 48 questions names its member in the artifact field (blob-07.txt for set 7) and carries "set": 7. Day 9's timed questions ended with an [assigne

## Objective

Reproduce the documented solution for Thirty-Two Below: Day 10, Warmups lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The solve path by hand
- The solve path by hand (command 2)
- The solve path by hand (command 3)
- Reproduce offline

## Tools

python, file, openssl

## Phases

### exploitation: The solve path by hand

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day10). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS. 1. Look at the blob. It is one line with no newline at the end: Only uppercase letters, the digits 2 to 7 and = padding: that is exactly the RFC 4648 base32 alphabet. Base32 writes every 5 bytes as 8 symbols of 5 bits each, and pads the last group with = to a multiple of 8 symbols. The lengths check ou

```bash
head -c 48 artifact/blob.txt; echo          # JZUWGZJAO5XXE2ZAMRSWG33ENFXGOIDUNBUXGIDXMFZG25LQ
tr -d 'A-Z2-7=' < artifact/blob.txt | wc -c  # 0: only A-Z, 2-7 and '='
wc -c artifact/blob.txt time_trial/artifact/blob.txt   # 184 and 176
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: groovy-starfish-willow-93

### exploitation: The solve path by hand (command 2)

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day10). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS. 1. Look at the blob. It is one line with no newline at the end: Only uppercase letters, the digits 2 to 7 and = padding: that is exactly the RFC 4648 base32 alphabet. Base32 writes every 5 bytes as 8 symbols of 5 bits each, and pads the last group with = to a multiple of 8 symbols. The lengths check ou

```bash
python3 -c 'import sys, base64; print(base64.b32decode(open(sys.argv[1]).read().strip()).decode())' artifact/blob.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: groovy-starfish-willow-93

### exploitation: The solve path by hand (command 3)

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day10). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS. 1. Look at the blob. It is one line with no newline at the end: Only uppercase letters, the digits 2 to 7 and = padding: that is exactly the RFC 4648 base32 alphabet. Base32 writes every 5 bytes as 8 symbols of 5 bits each, and pads the last group with = to a multiple of 8 symbols. The lengths check ou

```bash
python3 -c 'import sys, base64; print(base64.b32decode(open(sys.argv[1]).read().strip()).decode())' \
  time_trial/artifact/blob.txt | sed 's/.*Game Master: //'
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: groovy-starfish-willow-93

### analysis: Reproduce offline

None of this makes a Game Master request. Work on a copy: tools/run.py --offline writes answers.dry-run.json into the folder it replays. The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked: no file under the repo was newer after a run). This block was run in bash and in zsh, and every check printed true, True or CORRECT. Expected: the three hashes match the three sha256 values. The solver prints one line per file with the s

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
WU=/tmp/wu-day10
export PYTHONDONTWRITEBYTECODE=1
rm -rf $WU && cp -R $REPO/challenges/day-10/warmups-day-10 $WU
cd $WU

# the bytes are the ones the attempts name
shasum -a 256 artifact/blob.txt time_trial/artifact/blob.txt \
  mastery/artifact/warmups-day-10-mastery.zip
grep -ho '"sha256": "[0-9a-f]*"' attempt.json time_trial/attempt.json \
  mastery/attempt.json | sort -u

# solver command line: slug, decoder chain per record, time, decoded text
unzip -q mastery/artifact/warmups-day-10-mastery.zip -d mastery/x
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
  $PY $REPO/tools/run.py warmups-day-10 $REPO/solvers/warmups/crib_decode.py \
    --offline $WU/$sub --quiet | grep -E '^(timing|RUN)'
  $PY -c 'import json,sys; d=sys.argv[1]; print("equal to key.json:", json.load(open(d+"/answers.dry-run.json"))==json.load(open(d+"/key.json"))["answers"])' $sub
done

# the judge's verdict on each of the three attempts, and the clocks
grep -o '"result": "[A-Za-z]*"' result.json time_trial/result.json mastery/result.json
grep -E '"(deadline|started_at|hall_of_fame_eligible)"' time_trial/attempt.json mastery/attempt.json
```

**Expected:** shows "equals_key": true (the Mastery: 48 of 48 in about 0.

### analysis: Reproduce offline (command 2)

None of this makes a Game Master request. Work on a copy: tools/run.py --offline writes answers.dry-run.json into the folder it replays. The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked: no file under the repo was newer after a run). This block was run in bash and in zsh, and every check printed true, True or CORRECT. Expected: the three hashes match the three sha256 values. The solver prints one line per file with the s

```bash
$PY $REPO/tools/preflight.py --replay $WU/mastery \
  --solver /solvers/warmups/crib_decode.py |
  grep -E '"(answered|equals_key|seconds)"'
```

**Expected:** shows "equals_key": true (the Mastery: 48 of 48 in about 0.

### exploitation: The solve path by hand

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day11). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS 26. 1. Look at the blob. It is one line with no newline at the end: Mixed-case letters and digits, starting TmljZSB3b3Jr, the same twelve symbols that begin the saved Day 1 blob (which ends in ==) and record 01 of every blob in the saved Mastery zips (Days 4, 5, 7, 8, 9, 10 and today): this is base64 of

```bash
head -c 48 artifact/blob.txt; echo             # TmljZSB3b3JrIGRlY29kaW5nIHRoaXMgd2FybXVwISBUbyBz
tr -d 'A-Za-z0-9' < artifact/blob.txt | wc -c   # 0: letters and digits only
wc -c artifact/blob.txt time_trial/artifact/blob.txt   # 147 and 144
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: crisp-starfish-petal-89

### exploitation: The solve path by hand (command 2)

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day11). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS 26. 1. Look at the blob. It is one line with no newline at the end: Mixed-case letters and digits, starting TmljZSB3b3Jr, the same twelve symbols that begin the saved Day 1 blob (which ends in ==) and record 01 of every blob in the saved Mastery zips (Days 4, 5, 7, 8, 9, 10 and today): this is base64 of

```bash
python3 -c 'import base64,itertools,string; a=string.ascii_letters+string.digits+" !,:-"; print(sum(1 for t in itertools.product(a,repeat=3) if set(base64.b64encode("".join(t).encode()))&set(b"+/")))'   # 0
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: crisp-starfish-petal-89

### exploitation: The solve path by hand (command 3)

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day11). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS 26. 1. Look at the blob. It is one line with no newline at the end: Mixed-case letters and digits, starting TmljZSB3b3Jr, the same twelve symbols that begin the saved Day 1 blob (which ends in ==) and record 01 of every blob in the saved Mastery zips (Days 4, 5, 7, 8, 9, 10 and today): this is base64 of

```bash
python3 -c 'import sys, base64; s=open(sys.argv[1]).read().strip(); print(base64.urlsafe_b64decode(s + "=" * (-len(s) % 4)).decode())' artifact/blob.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: crisp-starfish-petal-89

### analysis: Reproduce offline

None of this makes a Game Master request. Work on a copy: tools/run.py --offline writes answers.dry-run.json into the folder it replays. The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked: no file under the repo was newer after a run). This block was run in bash and in zsh, and every check printed true, True or CORRECT. Expected: the three hashes match the three sha256 values. The solver prints one line per file with the s

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
WU=/tmp/wu-day11
export PYTHONDONTWRITEBYTECODE=1
rm -rf $WU && cp -R $REPO/challenges/day-11/warmups-day-11 $WU
cd $WU

# the bytes are the ones the attempts name
shasum -a 256 artifact/blob.txt time_trial/artifact/blob.txt \
  mastery/artifact/warmups-day-11-mastery.zip
grep -ho '"sha256": "[0-9a-f]*"' attempt.json time_trial/attempt.json \
  mastery/attempt.json | sort -u

# solver command line: slug, decoder chain per record, time, decoded text
unzip -q mastery/artifact/warmups-day-11-mastery.zip -d mastery/x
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
  $PY $REPO/tools/run.py warmups-day-11 $REPO/solvers/warmups/crib_decode.py \
    --offline $WU/$sub --quiet | grep -E '^(timing|RUN)'
  $PY -c 'import json,sys; d=sys.argv[1]; print("equal to key.json:", json.load(open(d+"/answers.dry-run.json"))==json.load(open(d+"/key.json"))["answers"])' $sub
done

# the judge's verdict on each of the three attempts, and the clocks
grep -o '"result": "[A-Za-z]*"' result.json time_trial/result.json mastery/result.json
grep -E '"(deadline|started_at|hall_of_fame_eligible)"' time_trial/attempt.json mastery/attempt.json
```

**Expected:** shows "equals_key": true (the Mastery: 53 of 53 in about 0.

### analysis: Reproduce offline (command 3)

None of this makes a Game Master request. Work on a copy: tools/run.py --offline writes answers.dry-run.json into the folder it replays. The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked: no file under the repo was newer after a run). This block was run in bash and in zsh, and every check printed true, True or CORRECT. Expected: the three hashes match the three sha256 values. The solver prints one line per file with the s

```bash
$PY - <<'EOF'
import sys, time, zipfile
REPO = "~/huntress-ctf"
sys.path[:0] = [REPO + "/solvers/warmups", REPO + "/solvers/common"]
import crib_decode as C
C.readings = lambda payload, deadline: dict(C._readings(payload, deadline))
z = zipfile.ZipFile("/tmp/wu-day11/mastery/artifact/warmups-day-11-mastery.zip")
t = time.perf_counter()
ok = all(C.solve_blob(z.read(n), 0.123, 11) for n in z.namelist())
print(ok, round(time.perf_counter() - t, 2), "s")
EOF
```

**Expected:** shows "equals_key": true (the Mastery: 53 of 53 in about 0.

## Lessons Learned

- Yesterday's lesson was acted on in time. The Day 9 write-up warned that
- Base32 without padding is valid base64. The Time Trial blob (176
- The Game Master's contract changed at the release. The run_for_time
- The gate's Mastery projection still uses yesterday's shape. It assumed
- Missing padding is the trap, and the system tool hides it. macOS's
- The chain name is not the alphabet. The solver printed b64 for a day
- The Mastery solve time went up again, and the memo is why it still fits.
- The gate's Mastery projection still uses yesterday's shape and the base
- The windows shrank again. 10 s and 8 s, after 12 s and 11 s on Day 10.
- The refused start body was paid for a second day. run_for_time is

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-10/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-10/warmups.md
- Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-11/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
