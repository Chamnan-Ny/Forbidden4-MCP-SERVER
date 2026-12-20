# Warmups - Day 16 - "Dot Com" (lane: warmups)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DAE1E6E04D474F78`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-16/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-16/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same in all three modes): Sixteen little symbols are calling. Dot dot dot. "Sixteen symbols" points at the 16 hex digits, and "dot dot dot" (and the name "Dot Com") points at Morse. What is delivered Base and Time Trial: one file, blob.txt. Our base was 1,257 bytes (sha256 b1c532df...e732ca04) and our Time Trial 1,261 bytes. Each is one line of 218 Morse codes separated by single spaces, with no word separator and no trailing newline. 218 hex digits are 109 bytes of text. Mastery: one delivery, warmups-day-16-mastery.zip (41,661 bytes, not encrypted), holding 78 members blob-01.txt ... blob-78.txt, one per set, about 430 bytes each. Their layout is in section 3 (Mastery) and section 5. Question. Every mode asks one question under answer id message. The Mastery asks it once per set as set1.message ... set78.message, each pointing at its own blob-NN.txt: Decode the assigned blo

## Concept

Prompt (the same in all three modes): Sixteen little symbols are calling. Dot dot dot. "Sixteen symbols" points at the 16 hex digits, and "dot dot dot" (and the name "Dot Com") points at Morse. What is delivered Base and Time Trial: one file, blob.txt. Our base was 1,257 bytes (sha256 b1c532df...e732ca04) and our Time Trial 1,261 bytes. Each is one line of 218 Morse codes separated by single spaces, with no word separator and no trailing newline. 218 hex digits are 109 bytes of text. Mastery: one delivery, warmups-day-16-mastery.zip (41,661 bytes, not encrypted), holding 78 members blob-01.txt ... blob-78.txt, one per set, about 430 bytes each. Their layout is in section 3 (Mastery) and section 5. Question. Every mode asks one question under answer id message. The Mastery asks it once per set as set1.message ... set78.message, each pointing at its own blob-NN.txt: Decode the assigned blo

## Objective

Reproduce the documented solution for Warmups - Day 16 - "Dot Com" (lane: warmups) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Mastery
- 8. Reproduce offline
- 8. Reproduce offline (command 2)
- 8. Reproduce offline (command 3)

## Tools

python, strings, file

## Phases

### analysis: Mastery

1. Unzip the delivery. It is a plain zip with no password: <REDACTED_SECRET> -m zipfile -e warmups-day-16-mastery.zip out/ (this machine has python3, no python). 2. Each blob-NN.txt has 16 lines of the form NNpayload (the last one without a newline). Record N is a piece of the same sentence-plus-slug, encoded the way Day N encoded its warmup. Set 1 of our delivery (variant-specific) decodes like this: 3. Join the 16 pieces with nothing in between. You get the sentence plus droll-sunset-maple-64. In set 1,

```bash
.venv/bin/python -I solvers/warmups/day_patch.py out/blob-01.txt out/blob-12.txt
# out/blob-01.txt: droll-sunset-maple-64
# out/blob-12.txt: nimble-meadow-pebble-46
```

### analysis: 8. Reproduce offline

Never run the tools on the saved folders. They can rewrite files. Work on a copy: To see the shipped behaviour without the live fix (55 of 78, the 23 sets of section 7 missing), copy the solver tree without day_patch.py, and point it at the real challenges/ for the saved day blobs and the ledger (read only): To see how far the cheap walk gets on each set (section 7), with the patch-free copy above, save this as walk_count.py outside the attempt folder and run it on the copy's members: HUNTRESS_C

```bash
REPO=~/huntress-ctf
T=$(mktemp -d); cp -R $REPO/challenges/day-16/warmups-day-16 $T/w16
cd $REPO

# the base and the Time Trial by the lane solver (one answer each, equals_key true)
.venv/bin/python tools/preflight.py --replay $T/w16 --solver solvers/warmups/crib_decode.py
.venv/bin/python tools/preflight.py --replay $T/w16/time_trial --solver solvers/warmups/crib_decode.py

# the Mastery with today's day_patch.py beside the solver (78 of 78, about 3.1 s)
.venv/bin/python tools/preflight.py --replay $T/w16/mastery --solver solvers/warmups/crib_decode.py

# the solver's own reading of a blob
.venv/bin/python solvers/warmups/crib_decode.py $T/w16/artifact/blob.txt
```

### analysis: 8. Reproduce offline (command 2)

Never run the tools on the saved folders. They can rewrite files. Work on a copy: To see the shipped behaviour without the live fix (55 of 78, the 23 sets of section 7 missing), copy the solver tree without day_patch.py, and point it at the real challenges/ for the saved day blobs and the ledger (read only): To see how far the cheap walk gets on each set (section 7), with the patch-free copy above, save this as walk_count.py outside the attempt folder and run it on the copy's members: HUNTRESS_C

```bash
mkdir -p $T/tree/solvers && cp -R solvers/common solvers/warmups $T/tree/solvers/
rm $T/tree/solvers/warmups/day_patch.py
HUNTRESS_CHALLENGES=$REPO/challenges .venv/bin/python tools/preflight.py \
  --replay $T/w16/mastery --solver $T/tree/solvers/warmups/crib_decode.py
```

### analysis: 8. Reproduce offline (command 3)

Never run the tools on the saved folders. They can rewrite files. Work on a copy: To see the shipped behaviour without the live fix (55 of 78, the 23 sets of section 7 missing), copy the solver tree without day_patch.py, and point it at the real challenges/ for the saved day blobs and the ledger (read only): To see how far the cheap walk gets on each set (section 7), with the patch-free copy above, save this as walk_count.py outside the attempt folder and run it on the copy's members: HUNTRESS_C

```python
import sys, glob, time, collections
sys.path.insert(0, sys.argv[1])            # the solver copy's solvers/warmups
import crib_decode as C
blobs = {int(f[-6:-4]): open(f, 'rb').read() for f in sorted(glob.glob(sys.argv[2] + '/blob-*.txt'))}
C._PINS = C.consensus(blobs)               # as solve_set sets it from ctx["siblings"]
reach = collections.Counter(len(C._day_walk(C.numbered(b), time.perf_counter() + 5)[0]) for b in blobs.values())
print('records read by the walk -> sets:', dict(reach))
```

## Lessons Learned

- The row-308 fold did not fire on 45 of 78 sets, and the reason is record 9, not
- The patch was asked too late. _solve_delivery_set asks a live day_patch.py
- The gate's budget projection is computed from the base, not the Mastery. It said
- The look-ahead saw this coming in general terms. docs/retro/day-16/predictions-simple.md
- What to check first next time: (1) decode the base by hand (one minute here);

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-16/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-16/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
