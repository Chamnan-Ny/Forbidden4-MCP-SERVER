# Deep Link Drift (Day 2, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-516BE54B7AB34A96`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-02/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-02/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Day 1 taught you the roads. Now learn which ones are actually guarded — tell verified routing apart from a scheme and host that wave everybody through. Delivered: one APK per question, 12,704 bytes each. The base delivers deep_link_drift.apk, the Time Trial deep_link_drift_time_trial.apk, and the Mastery three files, deep_link_drift_mastery_01.apk to _03.apk, as three deliveries. Questions: one per APK, all with the same wording.

## Concept

The prompt, identical in all three modes: Day 1 taught you the roads. Now learn which ones are actually guarded — tell verified routing apart from a scheme and host that wave everybody through. Delivered: one APK per question, 12,704 bytes each. The base delivers deep_link_drift.apk, the Time Trial deep_link_drift_time_trial.apk, and the Mastery three files, deep_link_drift_mastery_01.apk to _03.apk, as three deliveries. Questions: one per APK, all with the same wording.

## Objective

Reproduce the documented solution for Deep Link Drift (Day 2, Mobile Android) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 7. Dead ends and lessons

## Tools

python, strings, file, git

## Phases

### exploitation: 3. The solve path by hand

The prompt describes a deep-link routing problem and asks for a code that a backend returns. The APK needs neither: the answer code is stored inside the APK, written backwards. Work on a copy. Section 8 makes one and sets PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands below from writing cache files into the repo. With P and R set as in section 8: The archive has six members: AndroidManifest.xml (3,524 bytes), classes.dex (2,628 bytes), assets/huntress_puzzle.json (94 bytes) and three

```bash
APK=$R/artifact/deep_link_drift.apk
shasum -a 256 $APK      # must equal the sha256 in $R/attempt.json
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":2,"codec":"reverse","data":"94AEE0A765B0097A-SNA"}

### exploitation: 3. The solve path by hand (command 2)

The prompt describes a deep-link routing problem and asks for a code that a backend returns. The APK needs neither: the answer code is stored inside the APK, written backwards. Work on a copy. Section 8 makes one and sets PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands below from writing cache files into the repo. With P and R set as in section 8: The archive has six members: AndroidManifest.xml (3,524 bytes), classes.dex (2,628 bytes), assets/huntress_puzzle.json (94 bytes) and three

```bash
unzip -p $APK classes.dex | strings -n 4
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":2,"codec":"reverse","data":"94AEE0A765B0097A-SNA"}

### exploitation: 3. The solve path by hand (command 3)

The prompt describes a deep-link routing problem and asks for a code that a backend returns. The APK needs neither: the answer code is stored inside the APK, written backwards. Work on a copy. Section 8 makes one and sets PYTHONDONTWRITEBYTECODE=1, which keeps the Python commands below from writing cache files into the repo. With P and R set as in section 8: The archive has six members: AndroidManifest.xml (3,524 bytes), classes.dex (2,628 bytes), assets/huntress_puzzle.json (94 bytes) and three

```bash
$P/.venv/bin/python -c '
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

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":2,"codec":"reverse","data":"94AEE0A765B0097A-SNA"}

### analysis: 7. Dead ends and lessons

The original dead ends are not on disk: the Day 2 working files stayed on the Homebase VM. What the files here support: The prompt points the wrong way. It talks about verified and unverified deep-link routing and asks for a backend code. The dex has no validation code at all, and the backend is unreachable from this machine. The asset is the whole solve. Read the last four characters. -SNA at the end of data identifies the codec before the codec field is even read. Nothing recorded what was sub

```bash
PYTHONDONTWRITEBYTECODE=1 ~/huntress-ctf/.venv/bin/python -c '
import sys, json
sys.path.insert(0, "~/huntress-ctf/solvers/mobile-android")
import puzzle_asset_codec as s
print(s.solve_puzzle(json.dumps({"codec": "reverse", "data": "ANS-94AEE0A765B0097A"}).encode()))'
```

**Expected:** output.

### analysis: 8. Reproduce offline

These commands make no Game Master request and write only under the scratch directory T. --offline writes answers.json and answers.dry-run.json into the folder it is given, which is why it is pointed at a copy. Steps 2 and 6 print the five answers in the table of section 5. Each run in step 3 ends with offline replay: no Game Master call was made. Step 5 compares with golden.json, which is a solver snapshot: it shows the solver has not changed since commit , not that the judge accepted these val

```bash
export PYTHONDONTWRITEBYTECODE=1
P=~/huntress-ctf
T=/tmp/mob-d02                      # any scratch directory outside the repo
ID=mobile-android-day-02-deep-link-drift
S=$P/solvers/mobile-android/puzzle_asset_codec.py
rm -rf $T && mkdir -p $T && cp -R $P/challenges/day-02/$ID $T/
R=$T/$ID

# 1. The bytes are the ones the Game Master listed: the two lists must match.
shasum -a 256 $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk
$P/.venv/bin/python -c '
import json, sys
for m in ("", "time_trial/", "mastery/"):
    for a in json.load(open(sys.argv[1] + "/" + m + "attempt.json"))["artifacts"]:
        print(a["sha256"], a["filename"])' $R

# 2. The solver on its own: prints one answer per APK.
$P/.venv/bin/python $S $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk

# 3. The same through the runner, one saved attempt at a time.
$P/.venv/bin/python $P/tools/run.py $ID            $S --offline $R
$P/.venv/bin/python $P/tools/run.py $ID/time_trial $S --offline $R/time_trial
$P/.venv/bin/python $P/tools/run.py $ID/mastery    $S --offline $R/mastery

# 4. The replayed answers equal the saved ones (no output means identical).
for m in . time_trial mastery; do diff $R/$m/answers.json $P/challenges/day-02/$ID/$m/answers.json; done

# 5. The replay equals each solver snapshot (prints True per file).
for k in $R/golden.json $R/time_trial/golden.json $R/mastery/golden.json; do
  $P/.venv/bin/python -c '
import json, os, sys
k = sys.argv[1]
print(json.load(open(k))["answers"] == json.load(open(os.path.join(os.path.dirname(k), "answers.json"))))' $k
done

# 6. By hand, without the solver: prints "reverse" and the answer per APK.
for a in $R/artifact/*.apk $R/time_trial/artifact/*.apk $R/mastery/artifact/delivery-0*/*.apk; do
  unzip -p $a assets/huntress_puzzle.json | python3 -c '
import sys, json
p = json.load(sys.stdin)
print(p["codec"], p["data"][::-1])'
done
```

**Expected:** shows the solver has not changed since commit , not that the judge accepted these values.

## Lessons Learned

- The prompt points the wrong way. It talks about verified and unverified
- Read the last four characters. -SNA at the end of data identifies
- Nothing recorded what was submitted on Day 2. The folders hold no
- The Day 4 regression used live calls. The Day 1 to 3 mobile folders
- The base was started 3 min 40 s after release, and the Time Trial 85 s
- A reversal that keeps the prefix would be answered wrongly. If a
- If the answer leaves the asset, it cannot be solved here. The

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-02/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-02/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
