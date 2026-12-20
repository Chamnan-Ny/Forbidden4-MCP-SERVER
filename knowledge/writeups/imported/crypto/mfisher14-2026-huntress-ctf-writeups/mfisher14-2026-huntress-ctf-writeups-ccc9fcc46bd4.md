# Exported Trust (Day 1, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E722D21DE355B5BD`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-01/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-01/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Identify an exported deep-link Activity that attaches an embedded client credential, invoke it with the correct case reference, and return the backend evidence code. Delivered: one APK per question, 12,704 bytes each. The base delivers exported_trust.apk, the Time Trial exported_trust_time_trial.apk, and the Mastery three files, exported_trust_mastery_01.apk to _03.apk, as three deliveries. None is encrypted. Questions: one per APK, all with the same wording.

## Concept

The prompt, identical in all three modes: Identify an exported deep-link Activity that attaches an embedded client credential, invoke it with the correct case reference, and return the backend evidence code. Delivered: one APK per question, 12,704 bytes each. The base delivers exported_trust.apk, the Time Trial exported_trust_time_trial.apk, and the Mastery three files, exported_trust_mastery_01.apk to _03.apk, as three deliveries. None is encrypted. Questions: one per APK, all with the same wording.

## Objective

Reproduce the documented solution for Exported Trust (Day 1, Mobile Android) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, strings, file

## Phases

### exploitation: 3. The solve path by hand

The prompt describes a dynamic exploit against a backend. The answer code is also stored in the APK, on Day 1 in clear text, and that is where the solver takes it from. Which route the original Day 1 solve took is not recorded. Work on a copy. Run the first block of section 8 up to the R= line before anything here: it copies the attempt to /tmp/mob-d01, sets R to the copy, and sets PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands below from writing cache files into the repo. The archiv

```bash
R=/tmp/mob-d01/mobile-android-day-01-exported-trust    # the copy made in section 8
APK=$R/artifact/exported_trust.apk
shasum -a 256 $APK      # must equal the sha256 in $R/attempt.json
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":1,"codec":"plain","data":"ANS-DACC86F43B0B1C1A"}

### exploitation: 3. The solve path by hand (command 2)

The prompt describes a dynamic exploit against a backend. The answer code is also stored in the APK, on Day 1 in clear text, and that is where the solver takes it from. Which route the original Day 1 solve took is not recorded. Work on a copy. Run the first block of section 8 up to the R= line before anything here: it copies the attempt to /tmp/mob-d01, sets R to the copy, and sets PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands below from writing cache files into the repo. The archiv

```bash
~/huntress-ctf/.venv/bin/python -c '
import sys
from androguard.core.apk import APK
from lxml import etree
a = APK(sys.argv[1])
print(etree.tostring(a.get_android_manifest_xml(), pretty_print=True).decode())' $APK 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":1,"codec":"plain","data":"ANS-DACC86F43B0B1C1A"}

### exploitation: 3. The solve path by hand (command 3)

The prompt describes a dynamic exploit against a backend. The answer code is also stored in the APK, on Day 1 in clear text, and that is where the solver takes it from. Which route the original Day 1 solve took is not recorded. Work on a copy. Run the first block of section 8 up to the R= line before anything here: it copies the attempt to /tmp/mob-d01, sets R to the copy, and sets PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands below from writing cache files into the repo. The archiv

```bash
unzip -p $APK classes.dex | strings -n 4
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":1,"codec":"plain","data":"ANS-DACC86F43B0B1C1A"}

### analysis: 8. Reproduce offline

These commands make no Game Master request and write only under /tmp. offline writes answers.json and answers.dry-run.json into the folder it is given, which is why it is pointed at a copy. Step 1 prints the five hashes listed in the three attempt.json files. Steps 2 and 3 show the five answers in the table of section 5. Each run in step 4 ends with offline replay: no Game Master call was made and reports answered= equal to questions= (1, 1 and 3). Step 6 prints True three times. That agreement

```bash
REPO=~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
ID=mobile-android-day-01-exported-trust
S=$REPO/solvers/mobile-android/puzzle_asset_codec.py
W=/tmp/mob-d01
rm -rf $W && mkdir -p $W
cp -R $REPO/challenges/day-01/$ID $W/
R=$W/$ID

# 1. The bytes are the ones the Game Master listed (compare with the sha256 values in attempt.json).
shasum -a 256 $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk

# 2. By hand: the puzzle document of each APK.
for a in $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk; do
  unzip -p $a assets/huntress_puzzle.json; echo
done

# 3. The solver on its own: prints one answer per APK.
$REPO/.venv/bin/python $S $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk

# 4. The same through the runner, one saved attempt at a time.
$REPO/.venv/bin/python $REPO/tools/run.py $ID            $S --offline $R
$REPO/.venv/bin/python $REPO/tools/run.py $ID/time_trial $S --offline $R/time_trial
$REPO/.venv/bin/python $REPO/tools/run.py $ID/mastery    $S --offline $R/mastery

# 5. The replayed answers equal the saved ones (no output means identical).
for m in . time_trial mastery; do diff $R/$m/answers.json $REPO/challenges/day-01/$ID/$m/answers.json; done

# 6. The replay equals each golden.json (prints True per file).
for k in $R/golden.json $R/time_trial/golden.json $R/mastery/golden.json; do
  $REPO/.venv/bin/python -c '
import json, os, sys
k = sys.argv[1]
print(json.load(open(k))["answers"] == json.load(open(os.path.join(os.path.dirname(k), "answers.json"))))' $k
done
```

**Expected:** show the five answers in the table of section 5.

## Lessons Learned

- The prompt points at a route the APK does not need. It asks to invoke
- No judged key was kept for Day 1. The retrospective asks whether the
- No notes were kept for Day 1. There is no notes.md in this folder.
- The Day 1 folder exists because of a live regression on Day 4. The
- answers.json is not a submission record here. It was written by a dry
- plain has no internal cross-check. The only test is the answer's
- The codec is the part that changes. Days 1 to 4 named plain,

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-01/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-01/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
