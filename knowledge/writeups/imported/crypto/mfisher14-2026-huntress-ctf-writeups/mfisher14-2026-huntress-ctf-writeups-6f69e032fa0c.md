# Provider Paths (Day 6, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C282B4C9AC288518`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-06/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-06/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Abuse an overbroad provider path and correlate its records with prior intent evidence. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers provider_paths.apk, the Time Trial provider_paths_time_trial.apk, and the Mastery three files provider_paths_mastery_01.apk to _03.apk as three deliveries. Questions: one per APK, all with the same wording. Our base case was MOB-06-E69BAAF4FE in package com.huntress.mobile.d06.ve69baaf4fe7f (variant-specific).

## Concept

The prompt, identical in all three modes: Abuse an overbroad provider path and correlate its records with prior intent evidence. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers provider_paths.apk, the Time Trial provider_paths_time_trial.apk, and the Mastery three files provider_paths_mastery_01.apk to _03.apk as three deliveries. Questions: one per APK, all with the same wording. Our base case was MOB-06-E69BAAF4FE in package com.huntress.mobile.d06.ve69baaf4fe7f (variant-specific).

## Objective

Reproduce the documented solution for Provider Paths (Day 6, Mobile Android) and recover the flag.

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

The prompt describes an Android ContentProvider weakness. As on every earlier day of this lane, the answer needs none of it: the code is stored in the APK's puzzle asset, this time hex-encoded. Work on a copy (section 8 makes one under /tmp/mob-d06; PYTHONDONTWRITEBYTECODE=1 keeps the Python commands from writing cache files, and -I keeps Python from importing anything that sits in the folder of untrusted files you are standing in). Six members: AndroidManifest.xml (3,888 bytes), classes.dex (3,

```bash
cd /tmp/mob-d06/day-06/mobile-android-day-06-provider-paths
APK=artifact/provider_paths.apk
shasum -a 256 $APK      # must equal "sha256" in attempt.json
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":6,"codec":"hex","data":"414e532d…"}

### exploitation: 3. The solve path by hand (command 2)

The prompt describes an Android ContentProvider weakness. As on every earlier day of this lane, the answer needs none of it: the code is stored in the APK's puzzle asset, this time hex-encoded. Work on a copy (section 8 makes one under /tmp/mob-d06; PYTHONDONTWRITEBYTECODE=1 keeps the Python commands from writing cache files, and -I keeps Python from importing anything that sits in the folder of untrusted files you are standing in). Six members: AndroidManifest.xml (3,888 bytes), classes.dex (3,

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import zipfile
from androguard.core.axml import AXMLPrinter
print(AXMLPrinter(zipfile.ZipFile("artifact/provider_paths.apk").read("AndroidManifest.xml")).get_xml().decode())' 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":6,"codec":"hex","data":"414e532d…"}

### exploitation: 3. The solve path by hand (command 3)

The prompt describes an Android ContentProvider weakness. As on every earlier day of this lane, the answer needs none of it: the code is stored in the APK's puzzle asset, this time hex-encoded. Work on a copy (section 8 makes one under /tmp/mob-d06; PYTHONDONTWRITEBYTECODE=1 keeps the Python commands from writing cache files, and -I keeps Python from importing anything that sits in the folder of untrusted files you are standing in). Six members: AndroidManifest.xml (3,888 bytes), classes.dex (3,

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import zipfile
from androguard.core.dex import DEX
d = DEX(zipfile.ZipFile("artifact/provider_paths.apk").read("classes.dex"))
for c in d.get_classes():
    for f in c.get_fields():
        v = f.get_init_value()
        print(c.get_name(), f.get_name(), "=", v.get_value() if v else None)
    for m in c.get_methods():
        print(c.get_name(), m.get_name())
        for i in (m.get_code().get_bc().get_instructions() if m.get_code() else []):
            print("   ", i.get_name(), i.get_output())' 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":6,"codec":"hex","data":"414e532d…"}

### analysis: 8. Reproduce offline

No Game Master request is made by any of these. Copy the saved attempt first; never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "unsure": [], and "answered" 1, 1 and 3. To see the answer as the solver gave it at 09:00, before the judge had accepted hex, hide the ledger and mask the seed's entry (a rehearsal switch that labels.py honours only with HUNTRESS_TESTING=1): It prints unsure ANS-46A24BCDAE5C6E1B (key mobile.codec/hex) [high] hex, which is

```bash
R=~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
rm -rf /tmp/mob-d06 && mkdir -p /tmp/mob-d06/day-06 /tmp/mob-d06/empty
cp -R $R/challenges/day-06/mobile-android-day-06-provider-paths /tmp/mob-d06/day-06/
A=/tmp/mob-d06/day-06/mobile-android-day-06-provider-paths
cd $R

# 1. The solver on all five APKs: each line ends "[high] hex".
.venv/bin/python solvers/mobile-android/codec_search.py \
  $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk

# 2. Replay each attempt against its key.json (the copy must sit under a day-NN/ folder).
for d in $A $A/time_trial $A/mastery; do
  .venv/bin/python tools/preflight.py --replay $d
done
```

### analysis: 8. Reproduce offline (command 2)

No Game Master request is made by any of these. Copy the saved attempt first; never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "unsure": [], and "answered" 1, 1 and 3. To see the answer as the solver gave it at 09:00, before the judge had accepted hex, hide the ledger and mask the seed's entry (a rehearsal switch that labels.py honours only with HUNTRESS_TESTING=1): It prints unsure ANS-46A24BCDAE5C6E1B (key mobile.codec/hex) [high] hex, which is

```bash
HUNTRESS_CHALLENGES=/tmp/mob-d06/empty HUNTRESS_TESTING=1 HUNTRESS_LEDGER_MASK=mobile.codec/hex \
  .venv/bin/python solvers/mobile-android/codec_search.py $A/artifact/provider_paths.apk
```

### exploitation: 3. The solve path by hand

The prompt describes a WebView whose JavaScript bridge trusts any origin. As on every earlier day of this lane, the answer needs none of that: the code sits in the APK's puzzle asset, this time under a new codec, caesar. Work on a copy (section 8 makes one under /tmp/mob-d07). -I keeps Python from importing anything from the folder of untrusted files you are standing in. Six members: AndroidManifest.xml (3,496 bytes), classes.dex (2,600), assets/huntress_puzzle.json (107) and three signing files

```bash
cd /tmp/mob-d07/day-07/mobile-android-day-07-webview-bridge
APK=artifact/webview_bridge.apk
shasum -a 256 $APK      # must equal "sha256" in attempt.json (160ca9fa… for our base)
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":7,"codec":"caesar","data":"KX]7BKPOK?>:CCP=;:@O","key":10}

### exploitation: 3. The solve path by hand (command 2)

The prompt describes a WebView whose JavaScript bridge trusts any origin. As on every earlier day of this lane, the answer needs none of that: the code sits in the APK's puzzle asset, this time under a new codec, caesar. Work on a copy (section 8 makes one under /tmp/mob-d07). -I keeps Python from importing anything from the folder of untrusted files you are standing in. Six members: AndroidManifest.xml (3,496 bytes), classes.dex (2,600), assets/huntress_puzzle.json (107) and three signing files

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import zipfile
from androguard.core.axml import AXMLPrinter
print(AXMLPrinter(zipfile.ZipFile("artifact/webview_bridge.apk").read("AndroidManifest.xml")).get_xml().decode())' 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":7,"codec":"caesar","data":"KX]7BKPOK?>:CCP=;:@O","key":10}

### exploitation: 3. The solve path by hand (command 3)

The prompt describes a WebView whose JavaScript bridge trusts any origin. As on every earlier day of this lane, the answer needs none of that: the code sits in the APK's puzzle asset, this time under a new codec, caesar. Work on a copy (section 8 makes one under /tmp/mob-d07). -I keeps Python from importing anything from the folder of untrusted files you are standing in. Six members: AndroidManifest.xml (3,496 bytes), classes.dex (2,600), assets/huntress_puzzle.json (107) and three signing files

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import zipfile
from androguard.core.dex import DEX
d = DEX(zipfile.ZipFile("artifact/webview_bridge.apk").read("classes.dex"))
for c in d.get_classes():
    for f in c.get_fields():
        v = f.get_init_value()
        print(c.get_name(), f.get_name(), "=", v.get_value() if v else None)
    for m in c.get_methods():
        print(c.get_name(), m.get_name())
        for i in (m.get_code().get_bc().get_instructions() if m.get_code() else []):
            print("   ", i.get_name(), i.get_output())' 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":7,"codec":"caesar","data":"KX]7BKPOK?>:CCP=;:@O","key":10}

### analysis: 8. Reproduce offline

No Game Master request is made by any of these. Copy the saved attempt first; never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "unsure": [], and "answered" 1, 1 and 3. To see the answer as the solver gave it at 09:00, before the judge had accepted caesar, hide the ledger and mask the seed's entry (a rehearsal switch that labels.py honours only with HUNTRESS_TESTING=1): It prints unsure ANS-8AFEA54099F3106E (key mobile.codec/caesar) [high] caesar,

```bash
R=~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
rm -rf /tmp/mob-d07 && mkdir -p /tmp/mob-d07/day-07 /tmp/mob-d07/empty
cp -R $R/challenges/day-07/mobile-android-day-07-webview-bridge /tmp/mob-d07/day-07/
A=/tmp/mob-d07/day-07/mobile-android-day-07-webview-bridge
cd $R

# 1. The solver on all five APKs: each line ends "[high] caesar".
.venv/bin/python solvers/mobile-android/codec_search.py \
  $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk

# 2. Replay each attempt against its key.json (the copy must sit under a day-NN/ folder).
for d in $A $A/time_trial $A/mastery; do
  .venv/bin/python tools/preflight.py --replay $d
done
```

### analysis: 8. Reproduce offline (command 2)

No Game Master request is made by any of these. Copy the saved attempt first; never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "unsure": [], and "answered" 1, 1 and 3. To see the answer as the solver gave it at 09:00, before the judge had accepted caesar, hide the ledger and mask the seed's entry (a rehearsal switch that labels.py honours only with HUNTRESS_TESTING=1): It prints unsure ANS-8AFEA54099F3106E (key mobile.codec/caesar) [high] caesar,

```bash
HUNTRESS_CHALLENGES=/tmp/mob-d07/empty HUNTRESS_TESTING=1 HUNTRESS_LEDGER_MASK=mobile.codec/caesar \
  .venv/bin/python solvers/mobile-android/codec_search.py $A/artifact/webview_bridge.apk
```

### analysis: 8. Reproduce offline (command 3)

No Game Master request is made by any of these. Copy the saved attempt first; never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "unsure": [], and "answered" 1, 1 and 3. To see the answer as the solver gave it at 09:00, before the judge had accepted caesar, hide the ledger and mask the seed's entry (a rehearsal switch that labels.py honours only with HUNTRESS_TESTING=1): It prints unsure ANS-8AFEA54099F3106E (key mobile.codec/caesar) [high] caesar,

```bash
for f in $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk; do
  unzip -p "$f" assets/huntress_puzzle.json |
    python3 -I -c 'import json,sys; d=json.load(sys.stdin); k=d["key"]; print(k, "".join(chr(ord(c)-k) for c in d["data"]))'
done
```

## Lessons Learned

- There were none on the day. The opener logged the listing at 09:00:00; the base was
- The prompt is a story, not a route. The manifest really does export a ContentProvider
- A new codec costs one probe, by design. The decoder was ready (the Day 4 solver has
- What to check first next time: unzip -p assets/huntress_puzzle.json and the
- There were none on the day. The base was CORRECT at 09:00:04.1 and the Mastery at
- The prompt is a story, not a route. The app does load a URL in a WebView, but it
- The author's caesar is a byte shift. It moves digits and the dash as well as letters,
- A new codec costs one probe, by design. The decoder was armed the day before, but the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-06/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-06/mobile-android.md
- Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-07/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
