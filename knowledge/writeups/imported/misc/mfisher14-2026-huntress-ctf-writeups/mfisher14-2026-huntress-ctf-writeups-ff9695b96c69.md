# Opposite Day: Day 13, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7005CC30C828364`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-13/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-13/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

The Game Master's name for the challenge is "Opposite Day" (with a baby emoji in front). It hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set63.message, one per set, all with the same question text. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. The question, the format and the normalization are word for word Day 12's (drift.md beside the base attempt: 1 id shared, 0 changed). These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is not encrypted and not compressed (unzip -v lists every member as Stored). It holds 63 members, blob-01.txt to blob-63.tx

## Concept

The Game Master's name for the challenge is "Opposite Day" (with a baby emoji in front). It hands out one text file and asks one question about it: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer id: message. In the Mastery the ids are set1.message to set63.message, one per set, all with the same question text. Answer format: kind pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. The question, the format and the normalization are word for word Day 12's (drift.md beside the base attempt: 1 id shared, 0 changed). These are the deliveries. Sizes and hashes are those of our variants: The Mastery zip is not encrypted and not compressed (unzip -v lists every member as Stored). It holds 63 members, blob-01.txt to blob-63.tx

## Objective

Reproduce the documented solution for Opposite Day: Day 13, Warmups lane and recover the flag.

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

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day13). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS 26. 1. Look at the blob. It is one line with no newline at the end: (Our base variant.) Nothing is packed into another alphabet: the spaces, the !, the ,, the :, the hyphens and the capital letters are where the usual sentence has them, and the word lengths are those of "Nice work decoding this warmup!

```bash
cat artifact/blob.txt; echo
wc -c artifact/blob.txt time_trial/artifact/blob.txt   # 109 and 110
```

**Expected:** Mrxv dlip wvxlwrmt gsrh dzinfk! Gl hloev, hfynrg gsrh vczxg zmhdvi gl gsv Tznv Nzhgvi: szmwb-xzmwov-jfziga-31
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: handy-candle-quartz-31

### exploitation: The solve path by hand (command 2)

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day13). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS 26. 1. Look at the blob. It is one line with no newline at the end: (Our base variant.) Nothing is packed into another alphabet: the spaces, the !, the ,, the :, the hyphens and the capital letters are where the usual sentence has them, and the word lengths are those of "Nice work decoding this warmup!

```bash
atbash() { tr 'A-Za-z' 'ZYXWVUTSRQPONMLKJIHGFEDCBAzyxwvutsrqponmlkjihgfedcba'; }
atbash < artifact/blob.txt; echo
atbash < artifact/blob.txt | sed 's/.*Game Master: //'; echo              # the slug
atbash < time_trial/artifact/blob.txt | sed 's/.*Game Master: //'; echo
```

**Expected:** Mrxv dlip wvxlwrmt gsrh dzinfk! Gl hloev, hfynrg gsrh vczxg zmhdvi gl gsv Tznv Nzhgvi: szmwb-xzmwov-jfziga-31
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: handy-candle-quartz-31

### exploitation: The solve path by hand (command 3)

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/wu-day13). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS 26. 1. Look at the blob. It is one line with no newline at the end: (Our base variant.) Nothing is packed into another alphabet: the spaces, the !, the ,, the :, the hyphens and the capital letters are where the usual sentence has them, and the word lengths are those of "Nice work decoding this warmup!

```bash
python3 -I -c 'import sys,string as s; a=s.ascii_lowercase; A=s.ascii_uppercase; print(open(sys.argv[1]).read().translate(str.maketrans(a+A, a[::-1]+A[::-1])))' artifact/blob.txt
```

**Expected:** Mrxv dlip wvxlwrmt gsrh dzinfk! Gl hloev, hfynrg gsrh vczxg zmhdvi gl gsv Tznv Nzhgvi: szmwb-xzmwov-jfziga-31
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: handy-candle-quartz-31

### analysis: Reproduce offline

None of this makes a Game Master request. Work on a copy: tools/run.py offline writes answers.dry-run.json into the folder it replays. The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked with find -newer after a run: no file under challenges/day-*, challenges/_ledger, solvers/ or tools/ had changed). The blocks were run in bash and in zsh. The later blocks use the first one's REPO, PY and WU, so run them in the same shell.

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
WU=/tmp/wu-day13
export PYTHONDONTWRITEBYTECODE=1
rm -rf $WU && cp -R $REPO/challenges/day-13/warmups-day-13 $WU
cd $WU

# the bytes are the ones the attempts name
shasum -a 256 artifact/blob.txt time_trial/artifact/blob.txt \
  mastery/artifact/warmups-day-13-mastery.zip
grep -ho '"sha256": "[0-9a-f]*"' attempt.json time_trial/attempt.json \
  mastery/attempt.json | sort -u

# solver command line: slug, decoder chain per record, time, decoded text
mkdir -p mastery/x && unzip -o -q mastery/artifact/warmups-day-13-mastery.zip -d mastery/x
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
  $PY $REPO/tools/run.py warmups-day-13 $REPO/solvers/warmups/crib_decode.py \
    --offline $WU/$sub --quiet | grep -E '^(timing|RUN)'
  $PY -I -c 'import json,sys; d=sys.argv[1]; print("equal to key.json:", json.load(open(d+"/answers.dry-run.json"))==json.load(open(d+"/key.json"))["answers"])' $sub
done

# the judge's verdict on each attempt, what the timed starts said, and the probe
grep -o '"result": "[A-Za-z]*"' result.json time_trial/result.json mastery/result.json
grep -E '"(deadline|started_at|run_for_time|hall_of_fame_eligible|regular_variants_remaining)"' \
  time_trial/attempt.json mastery/attempt.json
cat verdicts.jsonl
```

**Expected:** shows "equals_key": true (the Mastery: 63 of 63 in about 0.

### analysis: Reproduce offline (command 2)

None of this makes a Game Master request. Work on a copy: tools/run.py offline writes answers.dry-run.json into the folder it replays. The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked with find -newer after a run: no file under challenges/day-*, challenges/_ledger, solvers/ or tools/ had changed). The blocks were run in bash and in zsh. The later blocks use the first one's REPO, PY and WU, so run them in the same shell.

```bash
THEN=${WU}-then                  # the Warmups folders and the ledger as they were when the Mastery started
rm -rf $THEN && mkdir -p $THEN/_ledger
for d in $REPO/challenges/day-*/warmups-day-*; do
  day=$(basename $(dirname $d)); mkdir -p $THEN/$day && cp -R $d $THEN/$day/
done
rm -rf $THEN/day-13/warmups-day-13/mastery
cp $REPO/challenges/_ledger/warmups.jsonl $THEN/_ledger/
replay() { HUNTRESS_CHALLENGES=$THEN $PY $REPO/tools/preflight.py --replay $WU/mastery \
  --solver ${1:-$REPO/solvers/warmups/crib_decode.py} | $PY -I -c 'import json,sys; d=json.load(sys.stdin); print("answered", d["answered"], "unsure", len(d["unsure"]), "equals_key", d["equals_key"], d["seconds"], "s")'; }
replay                                                                      # as played
replay /solvers/warmups/crib_decode.py  # the solver armed for Day 12
mv $THEN/_ledger $THEN/_ledger.off; replay; mv $THEN/_ledger.off $THEN/_ledger   # no ledger row
mv $THEN/day-13/warmups-day-13/time_trial $THEN/tt.off; replay              # the base blob alone proves no chain
mv $THEN/tt.off $THEN/day-13/warmups-day-13/time_trial
```

**Expected:** shows "equals_key": true (the Mastery: 63 of 63 in about 0.

### analysis: Reproduce offline (command 3)

None of this makes a Game Master request. Work on a copy: tools/run.py offline writes answers.dry-run.json into the folder it replays. The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked with find -newer after a run: no file under challenges/day-*, challenges/_ledger, solvers/ or tools/ had changed). The blocks were run in bash and in zsh. The later blocks use the first one's REPO, PY and WU, so run them in the same shell.

```bash
WU=$WU HUNTRESS_CHALLENGES=$THEN $PY - <<'EOF'
import collections, json, os, sys, time, zipfile
REPO, WU = "~/huntress-ctf", os.environ["WU"]
sys.path[:0] = [REPO + "/solvers/warmups", REPO + "/solvers/common"]
import crib_decode as C
z = zipfile.ZipFile(WU + "/mastery/artifact/warmups-day-13-mastery.zip")
blobs = {i: z.read(n) for i, n in enumerate(sorted(z.namelist()), 1)}
key = json.load(open(WU + "/mastery/key.json"))["answers"]
recs = [C.numbered(b) for b in blobs.values()]
print("day chains:", [("+".join(C._day_proved(d) or ("?",))) for d in range(1, 14)])
print("row 109, the last record alone:", sorted(C._consensus_last(recs)))
t = time.perf_counter()
full = C.consensus(blobs)                      # what solve_set asks first, once per delivery
print("the delivery's pins:", dict(collections.Counter(p[:2] for p in full)), "%.2f s" % (time.perf_counter() - t))
for name, pins in (("both", full), ("record 13 only", {p for p in full if p[0] == 13}),
                   ("record 12 only", {p for p in full if p[0] == 12}), ("none", set())):
    C._PINS = frozenset(pins)
    t = time.perf_counter()
    got = {i: C.solve_blob(b, 0.35, 13) for i, b in blobs.items()}
    right = sum(bool(g) and g[0] == key["set%d.message" % i] for i, g in got.items())
    print(name, "- right:", right, "no answer:", sum(g is None for g in got.values()), "%.2f s" % (time.perf_counter() - t))
EOF
```

**Expected:** shows "equals_key": true (the Mastery: 63 of 63 in about 0.

### exploitation: The solve path by hand

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/warmups-day-14). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS. 1. Look at the blob. It is one line with no newline at the end: (Our base variant.) As on Day 13, nothing is packed into another alphabet: the spaces, !, ,, :, the hyphens and the two capitals stand where the usual sentence has them, and the word lengths are those of "Nice work decoding this warm

```bash
cat artifact/blob.txt; echo
wc -c artifact/blob.txt time_trial/artifact/blob.txt   # 111 and 109
```

**Expected:** Upjl dvyr kljvkpun aopz dhytbw! Av zvscl, zbitpa aopz lehja huzdly av aol Nhtl Thzaly: khwwly-zwyvba-ivbskly-71
...
[7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7]
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: dapper-sprout-boulder-71

### exploitation: The solve path by hand (command 2)

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/warmups-day-14). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS. 1. Look at the blob. It is one line with no newline at the end: (Our base variant.) As on Day 13, nothing is packed into another alphabet: the spaces, !, ,, :, the hyphens and the two capitals stand where the usual sentence has them, and the word lengths are those of "Nice work decoding this warm

```bash
python3 -I -c 'import sys; b=open(sys.argv[1]).read(); s="Nice work decoding"; print([(ord(c)-ord(p))%26 for c,p in zip(b,s) if c.isalpha()])' artifact/blob.txt
```

**Expected:** Upjl dvyr kljvkpun aopz dhytbw! Av zvscl, zbitpa aopz lehja huzdly av aol Nhtl Thzaly: khwwly-zwyvba-ivbskly-71
...
[7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7]
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: dapper-sprout-boulder-71

### exploitation: The solve path by hand (command 3)

Work on a copy (the "Reproduce offline" section has the copy command, which puts it at /tmp/warmups-day-14). Run the commands below from the copy's top folder. They were tested in bash and zsh on macOS. 1. Look at the blob. It is one line with no newline at the end: (Our base variant.) As on Day 13, nothing is packed into another alphabet: the spaces, !, ,, :, the hyphens and the two capitals stand where the usual sentence has them, and the word lengths are those of "Nice work decoding this warm

```bash
caesar7() { tr 'A-Za-z' 'T-ZA-St-za-s'; }   # undo a shift of +7
caesar7 < artifact/blob.txt; echo
caesar7 < artifact/blob.txt | sed 's/.*Game Master: //'; echo              # the slug
caesar7 < time_trial/artifact/blob.txt | sed 's/.*Game Master: //'; echo
```

**Expected:** Upjl dvyr kljvkpun aopz dhytbw! Av zvscl, zbitpa aopz lehja huzdly av aol Nhtl Thzaly: khwwly-zwyvba-ivbskly-71
...
[7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7]
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: dapper-sprout-boulder-71

### analysis: Reproduce offline

None of this makes a Game Master request. Work on a copy: tools/run.py offline writes answers.dry-run.json into the folder it replays. Keep day-14 in the copy's path (see "Dead ends and lessons"). The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked with find -newer after a run: no file under challenges/day-*, challenges/_ledger, solvers/ or tools/ had changed). The blocks were run in bash and in zsh. The later blocks use th

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
WU=/tmp/warmups-day-14
export PYTHONDONTWRITEBYTECODE=1
rm -rf $WU && cp -R $REPO/challenges/day-14/warmups-day-14 $WU
cd $WU

# the bytes are the ones the attempts name
shasum -a 256 artifact/blob.txt time_trial/artifact/blob.txt \
  mastery/artifact/warmups-day-14-mastery.zip
grep -ho '"sha256": "[0-9a-f]*"' attempt.json time_trial/attempt.json \
  mastery/attempt.json | sort -u

# solver command line: slug, decoder chain, time, decoded text
mkdir -p mastery/x && unzip -o -q mastery/artifact/warmups-day-14-mastery.zip -d mastery/x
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
  $PY $REPO/tools/run.py warmups-day-14 $REPO/solvers/warmups/crib_decode.py \
    --offline $WU/$sub --quiet | grep -E '^(timing|RUN)'
  $PY -I -c 'import json,sys; d=sys.argv[1]; print("equal to key.json:", json.load(open(d+"/answers.dry-run.json"))==json.load(open(d+"/key.json"))["answers"])' $sub
done

# the judge's verdict on each attempt, what the timed starts said, and the probe
grep -o '"result": "[A-Za-z]*"' result.json time_trial/result.json mastery/result.json
grep -E '"(deadline|started_at|unique_attempts_remaining|hall_of_fame_eligible)"' \
  time_trial/attempt.json mastery/attempt.json
cat verdicts.jsonl
```

**Expected:** shows "equals_key": true (the Mastery: 68 of 68 in about 0.

### analysis: Reproduce offline (command 2)

None of this makes a Game Master request. Work on a copy: tools/run.py offline writes answers.dry-run.json into the folder it replays. Keep day-14 in the copy's path (see "Dead ends and lessons"). The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked with find -newer after a run: no file under challenges/day-*, challenges/_ledger, solvers/ or tools/ had changed). The blocks were run in bash and in zsh. The later blocks use th

```bash
THEN=${WU}-then                  # the Warmups folders and the ledger as they were when the Mastery started
rm -rf $THEN && mkdir -p $THEN/_ledger
for d in $REPO/challenges/day-*/warmups-day-*; do
  day=$(basename $(dirname $d)); mkdir -p $THEN/$day && cp -R $d $THEN/$day/
done
rm -rf $THEN/day-14/warmups-day-14/mastery
cp $REPO/challenges/_ledger/warmups.jsonl $THEN/_ledger/
replay() { HUNTRESS_CHALLENGES=$THEN $PY $REPO/tools/preflight.py --replay $WU/mastery \
  --solver ${1:-$REPO/solvers/warmups/crib_decode.py} | $PY -I -c 'import json,sys; d=json.load(sys.stdin); print("answered", d["answered"], "unsure", len(d["unsure"]), "equals_key", d["equals_key"], d["seconds"], "s")'; }
replay                                                                      # as played
replay /solvers/warmups/crib_decode.py  # the solver armed for Day 13
mv $THEN/_ledger $THEN/_ledger.off; replay; mv $THEN/_ledger.off $THEN/_ledger   # no ledger row
mv $THEN/day-14/warmups-day-14/time_trial $THEN/tt.off; replay              # the base blob alone proves no chain
mv $THEN/tt.off $THEN/day-14/warmups-day-14/time_trial
mv $THEN/day-13 $THEN/d13.off; replay; mv $THEN/d13.off $THEN/day-13        # no Day 13 folder
```

**Expected:** shows "equals_key": true (the Mastery: 68 of 68 in about 0.

### analysis: Reproduce offline (command 3)

None of this makes a Game Master request. Work on a copy: tools/run.py offline writes answers.dry-run.json into the folder it replays. Keep day-14 in the copy's path (see "Dead ends and lessons"). The solver and the replay read the repo's saved attempts for their word list and day chains and write nothing there (checked with find -newer after a run: no file under challenges/day-*, challenges/_ledger, solvers/ or tools/ had changed). The blocks were run in bash and in zsh. The later blocks use th

```bash
WU=$WU HUNTRESS_CHALLENGES=$THEN $PY - <<'EOF'
import collections, json, os, sys, time, zipfile
REPO, WU = "~/huntress-ctf", os.environ["WU"]
sys.path[:0] = [REPO + "/solvers/warmups", REPO + "/solvers/common"]
import crib_decode as C
z = zipfile.ZipFile(WU + "/mastery/artifact/warmups-day-14-mastery.zip")
blobs = {i: z.read(n) for i, n in enumerate(sorted(z.namelist()), 1)}
key = json.load(open(WU + "/mastery/key.json"))["answers"]
recs = [C.numbered(b) for b in blobs.values()]
print("day chains:", [("+".join(C._day_proved(d) or ("?",))) for d in range(1, 15)])
print("row 109, the last record alone:", collections.Counter(p[:2] for p in C._consensus_last(recs)))
t = time.perf_counter()
full = C.consensus(blobs)                      # what solve_set asks first, once per delivery
print("the delivery's pins:", dict(collections.Counter(p[:2] for p in full)), "%.2f s" % (time.perf_counter() - t))
C._TWICE = C._second_way(blobs)
for name, pins in (("all", full), ("none", set())) + tuple(("without record %d" % r, {p for p in full if p[0] != r}) for r in (12, 13, 14)):
    C._PINS = frozenset(pins)
    t = time.perf_counter()
    got = {i: C.solve_blob(b, 0.35, 14) for i, b in blobs.items()}
    right = sum(bool(g) and g[0] == key["set%d.message" % i] for i, g in got.items())
    wrong = sum(bool(g) and not str(g[0]).startswith("??") and g[0] != key["set%d.message" % i] for i, g in got.items())
    print(name, "- right:", right, "wrong:", wrong, "no answer:", sum(g is None for g in got.values()), "%.2f s" % (time.perf_counter() - t))
EOF
```

**Expected:** shows "equals_key": true (the Mastery: 68 of 68 in about 0.

## Lessons Learned

- The probe cost nothing, and everything after it depended on it. The base
- The day was won the day before, a second time. The base and the Time
- The older last-record rule missed by one set. Row 109's rule would have
- Two slug-only loose records stand or fall together. Take either pin
- The Mastery depends on files written seconds earlier, and on yesterday's.
- A Mastery blob cannot be checked one file at a time. The solver's
- Regular attempts by choice this time. On Day 12 the list rows carried no
- Submits take about a second to come back at the release. 0.94 to 1.36 s
- The prompt named the cipher and its key. "Caesar took a week off" and
- The probe was again the gate for both clocks. The base had no confident
- Nothing new was needed, and that was checked, not assumed. The look-ahead
- Three loose slug records, and the delivery carried them. Records 12, 13
- A Mastery blob cannot be checked one file at a time. The solver's command
- The command line reads the day from the path. On a copy whose path has no
- Regular attempts with one start each. For the third morning running (Day

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-13/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-13/warmups.md
- Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-14/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
