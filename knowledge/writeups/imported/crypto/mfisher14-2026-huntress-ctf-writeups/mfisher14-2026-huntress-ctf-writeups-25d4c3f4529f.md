# Network Config Split (Day 10, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9B46F03EDAF0E9E7`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-10/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-10/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Diff manifest and Network Security Config variants to locate the true transport exception. Delivered: one APK per question, 12,845 bytes each, none encrypted. The base delivers network_config_split.apk, the Time Trial network_config_split_time_trial.apk, and the Mastery three files network_config_split_mastery_01.apk to _03.apk as three deliveries. Every saved APK's SHA-256 matches the sha256 its attempt reported (the base's starts c4a967db). Questions: one per APK, all with the same wording. Our base case was MOB-10-A4B83C4513 in package com.huntress.mobile.d10.va4b83c45132b (variant-specific). As on Day 9, the case id is the first ten hex digits of the package suffix in upper case, in all five APKs.

## Concept

The prompt, identical in all three modes: Diff manifest and Network Security Config variants to locate the true transport exception. Delivered: one APK per question, 12,845 bytes each, none encrypted. The base delivers network_config_split.apk, the Time Trial network_config_split_time_trial.apk, and the Mastery three files network_config_split_mastery_01.apk to _03.apk as three deliveries. Every saved APK's SHA-256 matches the sha256 its attempt reported (the base's starts c4a967db). Questions: one per APK, all with the same wording. Our base case was MOB-10-A4B83C4513 in package com.huntress.mobile.d10.va4b83c45132b (variant-specific). As on Day 9, the case id is the first ten hex digits of the package suffix in upper case, in all five APKs.

## Objective

Reproduce the documented solution for Network Config Split (Day 10, Mobile Android) and recover the flag.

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

The prompt asks for a comparison of the manifest with a Network Security Config to find a "transport exception", and then for a code the "backend" returns. The APK does carry a Network Security Config this time (Day 9's had no res/ folder), but the answer is not in it and the app never receives a code from anywhere. The answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is split, which Day 5 already used, in exactly Day 5's shape. Work on a copy (section 8 mak

```bash
cd /tmp/mob-d10/day-10/mobile-android-day-10-network-config-split
APK=artifact/network_config_split.apk
shasum -a 256 $APK      # must equal "sha256" in attempt.json (c4a967db… for our base)
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":10,"codec":"split","data":"","parts":["56C4B5B0D","ANS-4","9D8953"],"order":[2,0,1]}

### exploitation: 3. The solve path by hand (command 2)

The prompt asks for a comparison of the manifest with a Network Security Config to find a "transport exception", and then for a code the "backend" returns. The APK does carry a Network Security Config this time (Day 9's had no res/ folder), but the answer is not in it and the app never receives a code from anywhere. The answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is split, which Day 5 already used, in exactly Day 5's shape. Work on a copy (section 8 mak

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import sys, zipfile
from androguard.core.axml import AXMLPrinter
z = zipfile.ZipFile(sys.argv[1])
for m in ("AndroidManifest.xml", "res/xml/network_security_config.xml"):
    print(AXMLPrinter(z.read(m)).get_xml().decode())' $APK 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":10,"codec":"split","data":"","parts":["56C4B5B0D","ANS-4","9D8953"],"order":[2,0,1]}

### exploitation: 3. The solve path by hand (command 3)

The prompt asks for a comparison of the manifest with a Network Security Config to find a "transport exception", and then for a code the "backend" returns. The APK does carry a Network Security Config this time (Day 9's had no res/ folder), but the answer is not in it and the app never receives a code from anywhere. The answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is split, which Day 5 already used, in exactly Day 5's shape. Work on a copy (section 8 mak

Documented artifact:

  
    127.0.0.1

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":10,"codec":"split","data":"","parts":["56C4B5B0D","ANS-4","9D8953"],"order":[2,0,1]}

### analysis: 8. Reproduce offline

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [], and "answered" 1, 1 and 3, and exits 0. Its "dir" reads /private/tmp/mob-d10/…, because /tmp is a link to /private/tmp on macOS. The assembly by hand for all five puzzle documents, with no repo code: Each line is split [2, 0, 1] ANS-… and equals the matching key.

```bash
R=~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
rm -rf /tmp/mob-d10 && mkdir -p /tmp/mob-d10/day-10
cp -R $R/challenges/day-10/mobile-android-day-10-network-config-split /tmp/mob-d10/day-10/
A=/tmp/mob-d10/day-10/mobile-android-day-10-network-config-split
cd $R

# 1. The solver on all five APKs: each line ends "[high] split:by-order".
.venv/bin/python solvers/mobile-android/codec_search.py \
  $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk

# 2. Replay each attempt against its key.json (the copy must sit under a day-NN/ folder).
for d in $A $A/time_trial $A/mastery; do
  .venv/bin/python tools/preflight.py --replay $d
done
```

### analysis: 8. Reproduce offline (command 2)

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [], and "answered" 1, 1 and 3, and exits 0. Its "dir" reads /private/tmp/mob-d10/…, because /tmp is a link to /private/tmp on macOS. The assembly by hand for all five puzzle documents, with no repo code: Each line is split [2, 0, 1] ANS-… and equals the matching key.

```bash
for f in $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk; do
  unzip -p "$f" assets/huntress_puzzle.json |
    python3 -I -c 'import json,sys; d=json.load(sys.stdin); print(d["codec"], d["order"], "".join(p for _, p in sorted(zip(d["order"], d["parts"]))))'
done
```

## Lessons Learned

- The solve had no dead end. The shipped solver answered all five APKs plain in a few
- The prompt is a story, not a route. "Diff manifest and Network Security Config variants"
- The class name is the codec. The dex constant CODEC = split named the asset's codec again
- Day 5's lesson paid off. On Day 5 the same document shape stopped Layer 1 (the solver then
- The forecast missed, harmlessly. docs/retro/day-09/retro.md expected xor for Day 10 (Days 8
- Parallel chains removed the queue. On Day 9 Mobile waited about 6.4 s for Warmups' clocks
- What to check first next time: unzip -p assets/huntress_puzzle.json and the CODEC

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-10/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-10/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
