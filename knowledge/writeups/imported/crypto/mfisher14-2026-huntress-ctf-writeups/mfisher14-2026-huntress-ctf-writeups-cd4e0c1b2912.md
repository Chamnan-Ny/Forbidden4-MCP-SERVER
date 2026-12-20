# Intent Injection (Day 3, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1677B46BC5429B07`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-03/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-03/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Trace attacker-controlled extras through an internal navigation boundary. Delivered: one APK per question, 12,704 bytes each. The base delivers intent_injection.apk, the Time Trial intent_injection_time_trial.apk, and the Mastery three files, intent_injection_mastery_01.apk to _03.apk, as three deliveries. Questions: one per APK, all with the same wording. In all three saved attempts the question ids equal the answer_ids.

## Concept

The prompt, identical in all three modes: Trace attacker-controlled extras through an internal navigation boundary. Delivered: one APK per question, 12,704 bytes each. The base delivers intent_injection.apk, the Time Trial intent_injection_time_trial.apk, and the Mastery three files, intent_injection_mastery_01.apk to _03.apk, as three deliveries. Questions: one per APK, all with the same wording. In all three saved attempts the question ids equal the answer_ids.

## Objective

Reproduce the documented solution for Intent Injection (Day 3, Mobile Android) and recover the flag.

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

The prompt describes an Android exploit (a nested Intent forwarded across an internal boundary) and asks for a code that a backend returns. The APK needs neither: the answer code is stored inside the APK as base64 text. Work on a copy. The first lines below make one (section 8 starts the same way) and set PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands from writing cache files into the repo. Every later command in this section uses $P, $R and $APK from this block. The archive has six

```bash
REPO=~/huntress-ctf
P=$REPO/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
ID=mobile-android-day-03-intent-injection
W=/tmp/mob-d03
rm -rf $W && mkdir -p $W && cp -R $REPO/challenges/day-03/$ID $W/
R=$W/$ID

APK=$R/artifact/intent_injection.apk
shasum -a 256 $APK      # must equal the sha256 in $R/attempt.json
unzip -lv $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":3,"codec":"base64","data":"QU5TLUU0QzhFMzVBOEE5QjVENjc="}

### exploitation: 3. The solve path by hand (command 2)

The prompt describes an Android exploit (a nested Intent forwarded across an internal boundary) and asks for a code that a backend returns. The APK needs neither: the answer code is stored inside the APK as base64 text. Work on a copy. The first lines below make one (section 8 starts the same way) and set PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands from writing cache files into the repo. Every later command in this section uses $P, $R and $APK from this block. The archive has six

```bash
unzip -p $APK classes.dex | strings -n 4
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":3,"codec":"base64","data":"QU5TLUU0QzhFMzVBOEE5QjVENjc="}

### exploitation: 3. The solve path by hand (command 3)

The prompt describes an Android exploit (a nested Intent forwarded across an internal boundary) and asks for a code that a backend returns. The APK needs neither: the answer code is stored inside the APK as base64 text. Work on a copy. The first lines below make one (section 8 starts the same way) and set PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands from writing cache files into the repo. Every later command in this section uses $P, $R and $APK from this block. The archive has six

```bash
$P -c '
import sys, zipfile
from androguard.core.dex import DEX
d = DEX(zipfile.ZipFile(sys.argv[1]).read("classes.dex"))
for c in d.get_classes():
    for f in c.get_fields():
        v = f.get_init_value()
        print(c.get_name(), f.get_name(), "=", v.get_value() if v else None)
    for m in c.get_methods():
        print(c.get_name(), m.get_name())
        for i in (m.get_code().get_bc().get_instructions() if m.get_code() else []):
            print("   ", i.get_name(), i.get_output())' $APK 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":3,"codec":"base64","data":"QU5TLUU0QzhFMzVBOEE5QjVENjc="}

### analysis: 8. Reproduce offline

These commands make no Game Master request and write only under /tmp. offline writes answers.json and answers.dry-run.json into the folder it is given, which is why it is pointed at a copy. Step 2 and step 6 print the five answers in the table of section 5. Each run in step 3 ends with offline replay: no Game Master call was made. Step 5 compares against golden.json, which is a solver snapshot and not a judge record; the only judge record in these folders is the CORRECT that step 7 prints. All s

```bash
REPO=~/huntress-ctf
P=$REPO/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
ID=mobile-android-day-03-intent-injection
S=$REPO/solvers/mobile-android/puzzle_asset_codec.py
W=/tmp/mob-d03
rm -rf $W && mkdir -p $W && cp -R $REPO/challenges/day-03/$ID $W/
R=$W/$ID

# 1. The bytes are the ones the Game Master listed: the two lists must match.
shasum -a 256 $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk | awk '{print $1}'
for m in . time_trial mastery; do $P -c '
import json, sys
for a in json.load(open(sys.argv[1]))["artifacts"]: print(a["sha256"])' $R/$m/attempt.json; done

# 2. The solver on its own: prints one answer per APK.
$P $S $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk

# 3. The same through the runner, one saved attempt at a time.
$P $REPO/tools/run.py $ID            $S --offline $R
$P $REPO/tools/run.py $ID/time_trial $S --offline $R/time_trial
$P $REPO/tools/run.py $ID/mastery    $S --offline $R/mastery

# 4. The replayed answers equal the saved ones (no output means identical).
for m in . time_trial mastery; do diff $R/$m/answers.json $REPO/challenges/day-03/$ID/$m/answers.json; done

# 5. The replay equals each solver snapshot (prints True per file).
for m in . time_trial mastery; do $P -c '
import json, sys
d = sys.argv[1]
print(json.load(open(d + "/golden.json"))["answers"] == json.load(open(d + "/answers.json")))' $R/$m; done

# 6. By hand, without the solver: prints "base64" and the answer per APK.
for f in $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk; do
  unzip -p $f assets/huntress_puzzle.json | python3 -c '
import sys, json, base64
p = json.load(sys.stdin)
print(p["codec"], base64.b64decode(p["data"]).decode())'
done

# 7. The Game Master's status of the three attempts, as read on Day 4.
for m in . time_trial mastery; do $P -c '
import json, sys
a = json.load(open(sys.argv[1]))
print(a["mode"], a["result"], a["started_at"], a["deadline"])' $R/$m/attempt.json; done
```

## Lessons Learned

- The prompt points the wrong way. It asks to trace extras through a
- The codec changes daily, and the document says which. plain on Day 1,
- The Day 3 solver was not kept, and Day 4 paid for it. Per the
- No answer key was saved at the time of the verdict. For Day 3 the only
- The regression on Day 4 used live calls. The lane's runner makes one
- The solver's leniency cuts both ways. It decodes the Day 3 document
- If the answer leaves the asset, it cannot be solved here. The

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-03/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-03/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
