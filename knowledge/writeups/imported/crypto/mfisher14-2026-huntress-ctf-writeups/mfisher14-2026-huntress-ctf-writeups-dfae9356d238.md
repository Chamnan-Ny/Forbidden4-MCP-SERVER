# Pending Intent Relay (Day 4, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B13DB4CCB76EC8B`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-04/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-04/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Recover and redirect a mutable PendingIntent while preserving every earlier component check. Delivered: one APK per question, 12,704 bytes each. The base delivers pending_intent_relay.apk, the Time Trial pending_intent_relay_time_trial.apk, and the Mastery three files, pending_intent_relay_mastery_01.apk to _03.apk, as three deliveries. Questions: one per APK, all with the same wording.

## Concept

The prompt, identical in all three modes: Recover and redirect a mutable PendingIntent while preserving every earlier component check. Delivered: one APK per question, 12,704 bytes each. The base delivers pending_intent_relay.apk, the Time Trial pending_intent_relay_time_trial.apk, and the Mastery three files, pending_intent_relay_mastery_01.apk to _03.apk, as three deliveries. Questions: one per APK, all with the same wording.

## Objective

Reproduce the documented solution for Pending Intent Relay (Day 4, Mobile Android) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 7. Dead ends and lessons

## Tools

python, strings, file

## Phases

### exploitation: 3. The solve path by hand

The prompt describes a dynamic Android exploit. The APK needs none of it: the answer code is stored inside the APK, lightly encoded. Work on a copy. Section 8 makes one at /tmp/mob-d04 and sets PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands below from writing cache files into the repo's .venv. The archive has six members: AndroidManifest.xml (3,508 bytes), classes.dex (2,608 bytes), assets/huntress_puzzle.json (107 bytes in the base) and three signing files under META-INF/. Step 1: s

```bash
cd /tmp/mob-d04/mobile-android-day-04-pending-intent-relay
APK=artifact/pending_intent_relay.apk
shasum -a 256 $APK      # must equal the sha256 in attempt.json
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":4,"codec":"xor","data":"XFNOMCstXCxeXCVYJSQkKiUpKy8=","key":29}

### exploitation: 3. The solve path by hand (command 2)

The prompt describes a dynamic Android exploit. The APK needs none of it: the answer code is stored inside the APK, lightly encoded. Work on a copy. Section 8 makes one at /tmp/mob-d04 and sets PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands below from writing cache files into the repo's .venv. The archive has six members: AndroidManifest.xml (3,508 bytes), classes.dex (2,608 bytes), assets/huntress_puzzle.json (107 bytes in the base) and three signing files under META-INF/. Step 1: s

```bash
unzip -p $APK classes.dex | strings -n 4
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":4,"codec":"xor","data":"XFNOMCstXCxeXCVYJSQkKiUpKy8=","key":29}

### exploitation: 3. The solve path by hand (command 3)

The prompt describes a dynamic Android exploit. The APK needs none of it: the answer code is stored inside the APK, lightly encoded. Work on a copy. Section 8 makes one at /tmp/mob-d04 and sets PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands below from writing cache files into the repo's .venv. The archive has six members: AndroidManifest.xml (3,508 bytes), classes.dex (2,608 bytes), assets/huntress_puzzle.json (107 bytes in the base) and three signing files under META-INF/. Step 1: s

```bash
~/huntress-ctf/.venv/bin/python -c '
import zipfile
from androguard.core.dex import DEX
d = DEX(zipfile.ZipFile("artifact/pending_intent_relay.apk").read("classes.dex"))
for c in d.get_classes():
    for f in c.get_fields():
        v = f.get_init_value()
        print(c.get_name(), f.get_name(), "=", v.get_value() if v else None)
    for m in c.get_methods():
        print(c.get_name(), m.get_name())
        for i in (m.get_code().get_bc().get_instructions() if m.get_code() else []):
            print("   ", i.get_name(), i.get_output())' 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":4,"codec":"xor","data":"XFNOMCstXCxeXCVYJSQkKiUpKy8=","key":29}

### analysis: 7. Dead ends and lessons

Nothing on disk records a wrong turn in the solve itself. What cost time, and what could go wrong next time: The prompt points the wrong way. It asks for a PendingIntent redirect and a backend code. The dex never references the PendingIntent class, and the backend is unreachable from this machine. The asset is the whole solve. Day 3's decode alone is not enough. Base64-decoding data gives 20 bytes that are not an answer. The extra key field is the sign that a second step exists. Most of the time

```bash
cd ~/huntress-ctf
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -c '
import sys, json
sys.path.insert(0, "solvers/mobile-android")
import puzzle_asset_codec as s
print(s.solve_puzzle(json.dumps({"codec": "rot5", "data": "ANS-49423723492BEC09"}).encode()))'
```

**Expected:** return a well-formed wrong answer.

### analysis: 8. Reproduce offline

These commands make no Game Master request and write only under /tmp. offline writes answers.json and answers.dry-run.json into the folder it is given, which is why it is pointed at a copy. Step 2 prints the five answers in the table of section 5. Each run in step 3 ends with offline replay: no Game Master call was made. Step 5 uses the key files that were added to the attempt folder on 2026-10-04 at 12:17: time_trial/key.json and mastery/key.json hold the answers written next to a CORRECT resul

```bash
cd ~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
ID=mobile-android-day-04-pending-intent-relay
S=solvers/mobile-android/puzzle_asset_codec.py
rm -rf /tmp/mob-d04 && mkdir -p /tmp/mob-d04
cp -R challenges/day-04/$ID /tmp/mob-d04/
R=/tmp/mob-d04/$ID

# 1. The bytes are the ones the Game Master listed (compare with deliveries.json).
shasum -a 256 $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk

# 2. The solver on its own: prints one answer per APK.
.venv/bin/python $S $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk

# 3. The same through the runner, one saved attempt at a time.
.venv/bin/python tools/run.py $ID            $S --offline $R
.venv/bin/python tools/run.py $ID/time_trial $S --offline $R/time_trial
.venv/bin/python tools/run.py $ID/mastery    $S --offline $R/mastery

# 4. The replayed answers equal the saved ones (no output means identical).
for m in . time_trial mastery; do diff $R/$m/answers.json challenges/day-04/$ID/$m/answers.json; done

# 5. Where a key file exists, the replay equals it too (prints True per file).
for k in $R/golden.json $R/time_trial/key.json $R/mastery/key.json; do
  [ -f $k ] && .venv/bin/python -c '
import json, os, sys
k = sys.argv[1]
print(json.load(open(k))["answers"] == json.load(open(os.path.join(os.path.dirname(k), "answers.json"))))' $k
done
```

## Lessons Learned

- The prompt points the wrong way. It asks for a PendingIntent redirect
- Day 3's decode alone is not enough. Base64-decoding data gives 20
- Most of the time was not solving. From the retrospective and file times:
- The shared runner did not handle the live attempt shape. The fix went
- Regression used live calls. At 09:10:29 to 09:10:34 the nine Day 1 to 3
- The solver can return a well-formed wrong answer. by_search first
- The solver says little when it misses. It returns None with no
- If the answer leaves the asset, it cannot be solved here. The

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-04/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-04/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
