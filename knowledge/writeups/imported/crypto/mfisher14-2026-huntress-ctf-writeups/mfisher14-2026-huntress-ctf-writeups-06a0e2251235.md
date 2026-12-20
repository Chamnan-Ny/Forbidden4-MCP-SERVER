# Local Secrets (Day 11, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-50795ED4341FB565`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-11/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-11/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Separate active credentials from decoys across generated local stores. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers local_secrets.apk, the Time Trial local_secrets_time_trial.apk, and the Mastery three files local_secrets_mastery_01.apk to _03.apk as three deliveries. Every saved APK's SHA-256 matches the sha256 its attempt reported (the base's starts e049a897). Questions: one per APK, all with the same wording. Our base case was MOB-11-4049003462 in package com.huntress.mobile.d11.v40490034623b (variant-specific). As on Days 9 and 10, the case id is the first ten hex digits of the package suffix in upper case, in all five APKs.

## Concept

The prompt, identical in all three modes: Separate active credentials from decoys across generated local stores. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers local_secrets.apk, the Time Trial local_secrets_time_trial.apk, and the Mastery three files local_secrets_mastery_01.apk to _03.apk as three deliveries. Every saved APK's SHA-256 matches the sha256 its attempt reported (the base's starts e049a897). Questions: one per APK, all with the same wording. Our base case was MOB-11-4049003462 in package com.huntress.mobile.d11.v40490034623b (variant-specific). As on Days 9 and 10, the case id is the first ten hex digits of the package suffix in upper case, in all five APKs.

## Objective

Reproduce the documented solution for Local Secrets (Day 11, Mobile Android) and recover the flag.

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

The prompt speaks of "local stores" holding real and decoy credentials, and of a code the "backend" returns. The APK has no local store in it, no decoy, and the app never receives a code from anywhere. The answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is xor, which Day 4 already used, in exactly Day 4's shape. Work on a copy (section 8 makes one under /tmp/mob-d11). -I keeps Python from importing anything from the folder of untrusted files you are standin

```bash
cd /tmp/mob-d11/day-11/mobile-android-day-11-local-secrets
APK=artifact/local_secrets.apk
shasum -a 256 $APK      # must equal "sha256" in attempt.json (e049a897… for our base)
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":11,"codec":"xor","data":"EB8CfGkXY2NkZmVmYBUXZWkVYGU=","key":81}

### exploitation: 3. The solve path by hand (command 2)

The prompt speaks of "local stores" holding real and decoy credentials, and of a code the "backend" returns. The APK has no local store in it, no decoy, and the app never receives a code from anywhere. The answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is xor, which Day 4 already used, in exactly Day 4's shape. Work on a copy (section 8 makes one under /tmp/mob-d11). -I keeps Python from importing anything from the folder of untrusted files you are standin

```bash
unzip -l $APK | grep -c -E 'res/|shared_prefs|databases|\.db$'
unzip -p $APK classes.dex | strings | grep -E 'SharedPreferences|sqlite|openFileOutput|javax|https'
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":11,"codec":"xor","data":"EB8CfGkXY2NkZmVmYBUXZWkVYGU=","key":81}

### exploitation: 3. The solve path by hand (command 3)

The prompt speaks of "local stores" holding real and decoy credentials, and of a code the "backend" returns. The APK has no local store in it, no decoy, and the app never receives a code from anywhere. The answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is xor, which Day 4 already used, in exactly Day 4's shape. Work on a copy (section 8 makes one under /tmp/mob-d11). -I keeps Python from importing anything from the folder of untrusted files you are standin

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import sys, zipfile
from androguard.core.axml import AXMLPrinter
print(AXMLPrinter(zipfile.ZipFile(sys.argv[1]).read("AndroidManifest.xml")).get_xml().decode())' $APK 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":11,"codec":"xor","data":"EB8CfGkXY2NkZmVmYBUXZWkVYGU=","key":81}

### analysis: 8. Reproduce offline

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [], and "answered" 1, 1 and 3, and exits 0. Its "dir" reads /private/tmp/mob-d11/…, because /tmp is a link to /private/tmp on macOS. The decoding by hand for all five puzzle documents, with no repo code: The five lines are xor 81 ANS-…, xor 109 ANS-…, xor 205 ANS-…,

```bash
R=~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
rm -rf /tmp/mob-d11 && mkdir -p /tmp/mob-d11/day-11
cp -R $R/challenges/day-11/mobile-android-day-11-local-secrets /tmp/mob-d11/day-11/
A=/tmp/mob-d11/day-11/mobile-android-day-11-local-secrets
cd $R

# 1. The solver on all five APKs: each line ends "[high] xor".
.venv/bin/python solvers/mobile-android/codec_search.py \
  $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk

# 2. Replay each attempt against its key.json (the copy must sit under a day-NN/ folder).
for d in $A $A/time_trial $A/mastery; do
  .venv/bin/python tools/preflight.py --replay $d
done
```

### analysis: 8. Reproduce offline (command 2)

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [], and "answered" 1, 1 and 3, and exits 0. Its "dir" reads /private/tmp/mob-d11/…, because /tmp is a link to /private/tmp on macOS. The decoding by hand for all five puzzle documents, with no repo code: The five lines are xor 81 ANS-…, xor 109 ANS-…, xor 205 ANS-…,

```bash
for f in $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk; do
  unzip -p "$f" assets/huntress_puzzle.json |
    python3 -I -c 'import base64,json,sys; d=json.load(sys.stdin); print(d["codec"], d["key"], bytes(b ^ d["key"] for b in base64.b64decode(d["data"])).decode())'
done
```

## Lessons Learned

- The solve had no dead end. The shipped solver answered all five APKs plain in a few
- The prompt is a story, not a route. "Separate active credentials from decoys across
- The class constant is the codec. LocalSecrets.CODEC = xor named the asset's codec again.
- Decode the text before applying the key. The XOR-ed bytes are not printable text in
- The answer's fixed prefix is a free check. XOR the first four decoded bytes with ANS-:
- Day 4's work paid off. Day 4's write-up (writeups/day-04/mobile-android.md) puts the same
- The codec sequence so far is plain, reverse, base64, xor, split, hex, caesar, reverse,
- The three-request start was paid again. routes.json is kept per day, so the Time Trial's

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-11/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-11/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
