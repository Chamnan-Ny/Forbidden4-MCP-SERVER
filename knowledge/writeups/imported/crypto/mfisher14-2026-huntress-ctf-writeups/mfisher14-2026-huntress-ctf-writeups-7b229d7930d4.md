# Backup Spill (Day 5, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E646C003E1666AC8`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-05/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-05/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Extract synthetic application state admitted by a flawed backup boundary. Delivered: one APK per question, 12,704 bytes each. The base delivers backup_spill.apk, the Time Trial backup_spill_time_trial.apk, and the Mastery three files, backup_spill_mastery_01.apk to _03.apk, as three deliveries. None is encrypted. Questions: one per APK, all with the same wording.

## Concept

The prompt, identical in all three modes: Extract synthetic application state admitted by a flawed backup boundary. Delivered: one APK per question, 12,704 bytes each. The base delivers backup_spill.apk, the Time Trial backup_spill_time_trial.apk, and the Mastery three files, backup_spill_mastery_01.apk to _03.apk, as three deliveries. None is encrypted. Questions: one per APK, all with the same wording.

## Objective

Reproduce the documented solution for Backup Spill (Day 5, Mobile Android) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, strings, file, git

## Phases

### exploitation: 3. The solve path by hand

The prompt describes an Android backup weakness. The answer needs none of it: the code is stored in the APK, cut into pieces. Work on a copy. Section 8 makes one under /tmp/mob-d05 and sets PYTHONDONTWRITEBYTECODE=1, so that the Python commands write no cache files into the repo. The archive has six members: AndroidManifest.xml (3,488 bytes), classes.dex (2,588 bytes), assets/huntress_puzzle.json (127 bytes) and three signing files under META-INF/. Step 1: see what the app does. The dex is small

```bash
cd /tmp/mob-d05/day-05/mobile-android-day-05-backup-spill
APK=artifact/backup_spill.apk
shasum -a 256 $APK      # must equal the sha256 in attempt.json
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":5,"codec":"split","data":"","parts":["0A353BE7B","ANS-5","709E18"],"order":[2,0,1]}

### exploitation: 3. The solve path by hand (command 2)

The prompt describes an Android backup weakness. The answer needs none of it: the code is stored in the APK, cut into pieces. Work on a copy. Section 8 makes one under /tmp/mob-d05 and sets PYTHONDONTWRITEBYTECODE=1, so that the Python commands write no cache files into the repo. The archive has six members: AndroidManifest.xml (3,488 bytes), classes.dex (2,588 bytes), assets/huntress_puzzle.json (127 bytes) and three signing files under META-INF/. Step 1: see what the app does. The dex is small

```bash
unzip -p $APK classes.dex | strings -n 4
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":5,"codec":"split","data":"","parts":["0A353BE7B","ANS-5","709E18"],"order":[2,0,1]}

### exploitation: 3. The solve path by hand (command 3)

The prompt describes an Android backup weakness. The answer needs none of it: the code is stored in the APK, cut into pieces. Work on a copy. Section 8 makes one under /tmp/mob-d05 and sets PYTHONDONTWRITEBYTECODE=1, so that the Python commands write no cache files into the repo. The archive has six members: AndroidManifest.xml (3,488 bytes), classes.dex (2,588 bytes), assets/huntress_puzzle.json (127 bytes) and three signing files under META-INF/. Step 1: see what the app does. The dex is small

```bash
~/huntress-ctf/.venv/bin/python -c '
import zipfile
from androguard.core.dex import DEX
d = DEX(zipfile.ZipFile("artifact/backup_spill.apk").read("classes.dex"))
for c in d.get_classes():
    for f in c.get_fields():
        v = f.get_init_value()
        print(c.get_name(), f.get_name(), "=", v.get_value() if v else None)
    for m in c.get_methods():
        print(c.get_name(), m.get_name())
        for i in (m.get_code().get_bc().get_instructions() if m.get_code() else []):
            print("   ", i.get_name(), i.get_output())' 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":5,"codec":"split","data":"","parts":["0A353BE7B","ANS-5","709E18"],"order":[2,0,1]}

### analysis: 8. Reproduce offline

These commands make no Game Master request and write only under /tmp. tools/run.py --offline writes answers.dry-run.json into the folder it is given, which is why it is pointed at a copy. The copy keeps a day-05/ folder in its path so that tools/preflight.py --replay can tell the lane. Step 2 prints the five answers in the table of section 5. Today it prints them plain, because the ledger and the seed now hold the accepted route. At the base probe the route was still unsure: solver.stderr.txt in

```bash
cd ~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
ID=mobile-android-day-05-backup-spill
S=solvers/mobile-android
rm -rf /tmp/mob-d05 && mkdir -p /tmp/mob-d05/day-05
cp -R challenges/day-05/$ID /tmp/mob-d05/day-05/
R=/tmp/mob-d05/day-05/$ID

# 1. The bytes are the ones the Game Master listed (compare with each attempt.json).
shasum -a 256 $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk

# 2. The order route on its own: prints one answer per APK.
.venv/bin/python $S/day_patch.py $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk

# 3. The shipped solver without the patch: prints None for each APK.
.venv/bin/python $S/codec_search.py $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk

# 4. Each saved attempt against its key, with the lane's solver (split_order.py).
for m in . time_trial mastery; do .venv/bin/python tools/preflight.py --replay $R/$m | grep -E '"(solver|answered|equals_key|seconds)"'; done

# 5. The same with the shipped solver plus day_patch.py: also equals the key, at 0.40 s per APK.
for m in . time_trial mastery; do .venv/bin/python tools/preflight.py --replay $R/$m --solver $S/codec_search.py | grep -E '"(answered|equals_key|seconds)"'; done

# 6. The same through the runner, one saved attempt at a time.
.venv/bin/python tools/run.py $ID            $S/split_order.py --offline $R
.venv/bin/python tools/run.py $ID/time_trial $S/split_order.py --offline $R/time_trial
.venv/bin/python tools/run.py $ID/mastery    $S/split_order.py --offline $R/mastery

# 7. The runner's answers equal the judged keys (prints True three times).
for m in . time_trial mastery; do .venv/bin/python -c '
import json, sys
d = sys.argv[1]
print(json.load(open(d + "/answers.dry-run.json")) == json.load(open(d + "/key.json"))["answers"])' $R/$m; done

# 8. Every order of a synthetic split document, shipped path against split_order.py.
.venv/bin/python $S/scratch_standby_2.py
```

## Lessons Learned

- The shipped solver knew the codec's name but not its field. split was
- The hold cost about 19 minutes. The base was CORRECT at 09:08. The
- In hindsight the hold was not needed. All five documents of the day had
- The solver switch went through the policy file. Per the lane notes and the
- challenges/_policy.json still names split_order.py, and Layer 1 reads the
- Better still, per the lane notes: fold the split plus order route into
- day_patch.py is loaded by codec_search.py on every day, not only Day 5.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-05/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-05/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
