# Predictable Crypto (Day 14, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28908731FA52C64A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-14/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-14/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Exploit seeded nonces or weak derivation without bypassing earlier storage gates. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers predictable_crypto.apk, the Time Trial predictable_crypto_time_trial.apk, and the Mastery three files predictable_crypto_mastery_01.apk to _03.apk as three deliveries. Every saved APK's SHA-256 equals the sha256 its attempt reported (the base's starts b6d3fff1). Questions: one per APK, all with the same wording. Our base case was MOB-14-B14DCCA3D9 in package com.huntress.mobile.d14.vb14dcca3d9ae (variant-specific); as on earlier days the case id is the first ten hex digits of the package suffix in upper case. drift.md (written by tools/qdiff.py when the base was started) compares the question with Day 13's: the one shared id answer changed in its text only (case, package and prompt

## Concept

The prompt, identical in all three modes: Exploit seeded nonces or weak derivation without bypassing earlier storage gates. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers predictable_crypto.apk, the Time Trial predictable_crypto_time_trial.apk, and the Mastery three files predictable_crypto_mastery_01.apk to _03.apk as three deliveries. Every saved APK's SHA-256 equals the sha256 its attempt reported (the base's starts b6d3fff1). Questions: one per APK, all with the same wording. Our base case was MOB-14-B14DCCA3D9 in package com.huntress.mobile.d14.vb14dcca3d9ae (variant-specific); as on earlier days the case id is the first ten hex digits of the package suffix in upper case. drift.md (written by tools/qdiff.py when the base was started) compares the question with Day 13's: the one shared id answer changed in its text only (case, package and prompt

## Objective

Reproduce the documented solution for Predictable Crypto (Day 14, Mobile Android) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, strings, file, openssl, git

## Phases

### exploitation: 3. The solve path by hand

The prompt names a real class of flaw: an app whose nonces come from a seeded (predictable) random number generator, or whose keys come from a weak derivation, so the "encrypted" data can be recomputed. The APK implements none of it. There is no random number generator, no nonce, no key derivation and no cipher in the code. The answer sits in the APK's puzzle asset, as on every earlier day of this lane, under the same keyed shift Day 7 used, named caesar. Work on a copy (section 8 makes one unde

```bash
cd /tmp/mob-d14/day-14/mobile-android-day-14-predictable-crypto
APK=artifact/predictable_crypto.apk
shasum -a 256 $APK      # must equal "sha256" in attempt.json (b6d3fff1… for our base)
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":14,"codec":"caesar","data":"JW\\6L\u003e\u003cBL=A;OL\u003eNN:=?","key":9}

### exploitation: 3. The solve path by hand (command 2)

The prompt names a real class of flaw: an app whose nonces come from a seeded (predictable) random number generator, or whose keys come from a weak derivation, so the "encrypted" data can be recomputed. The APK implements none of it. There is no random number generator, no nonce, no key derivation and no cipher in the code. The answer sits in the APK's puzzle asset, as on every earlier day of this lane, under the same keyed shift Day 7 used, named caesar. Work on a copy (section 8 makes one unde

```bash
unzip -p $APK classes.dex | strings | grep -E '^L(android|java)/'
unzip -p $APK classes.dex | strings | grep -i -E 'random|cipher|nonce|seed|ANS-'
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":14,"codec":"caesar","data":"JW\\6L\u003e\u003cBL=A;OL\u003eNN:=?","key":9}

### exploitation: 3. The solve path by hand (command 3)

The prompt names a real class of flaw: an app whose nonces come from a seeded (predictable) random number generator, or whose keys come from a weak derivation, so the "encrypted" data can be recomputed. The APK implements none of it. There is no random number generator, no nonce, no key derivation and no cipher in the code. The answer sits in the APK's puzzle asset, as on every earlier day of this lane, under the same keyed shift Day 7 used, named caesar. Work on a copy (section 8 makes one unde

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import sys, zipfile
from androguard.core.axml import AXMLPrinter
print(AXMLPrinter(zipfile.ZipFile(sys.argv[1]).read("AndroidManifest.xml")).get_xml().decode())' $APK 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":14,"codec":"caesar","data":"JW\\6L\u003e\u003cBL=A;OL\u003eNN:=?","key":9}

### analysis: 8. Reproduce offline

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. They were run for this write-up with T pointing at a folder under /private/tmp; afterwards diff -rq found the copy identical to the saved attempt. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [] and "answered" 1, 1 and 3, and exits 0; its solver_stderr holds the NOTE mobile set lines with route caesar. The deco

```bash
R=~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
T=/tmp/mob-d14
rm -rf $T && mkdir -p $T/day-14
cp -R $R/challenges/day-14/mobile-android-day-14-predictable-crypto $T/day-14/
A=$T/day-14/mobile-android-day-14-predictable-crypto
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

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. They were run for this write-up with T pointing at a folder under /private/tmp; afterwards diff -rq found the copy identical to the saved attempt. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [] and "answered" 1, 1 and 3, and exits 0; its solver_stderr holds the NOTE mobile set lines with route caesar. The deco

```bash
for f in $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk; do
  unzip -p "$f" assets/huntress_puzzle.json |
    python3 -I -c 'import json,sys; d=json.load(sys.stdin); k=d["key"]; s=d["data"]; print(d["codec"], k, "".join(chr(ord(c)-k) for c in s), min(map(ord,s)), max(map(ord,s)))'
done
```

## Lessons Learned

- The story is not the mechanism, again. "Seeded nonces", "weak derivation" and "storage gates" appear
- The forecast's third-pass idea did not hold. The look-ahead noted that if Day 13 had begun a third pass
- The judged name is per lane and per key. Warmups also had a Caesar day today and spent one base probe
- The Time Trial waited 0.89 s behind the bank barrier. Its gate was green at 09:00:03.03; with
- The round trips were the long steps. The three submits took 0.86, 0.80 and 0.72 s to come back, and the
- The Mastery gate projected against yesterday's window. Its budget line reads "the shape of
- The start=regular alert now describes the attempt. Day 13's text said "no deadline" of an attempt
- Clocks. The six server stamps against the Mac's send and receive times fit the Mac being between 0.206 and 0.225 s

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-14/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-14/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
