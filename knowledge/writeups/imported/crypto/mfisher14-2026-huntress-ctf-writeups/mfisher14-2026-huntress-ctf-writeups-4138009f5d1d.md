# Cleartext Session (Day 8, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8945FB56E3204B4C`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-08/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-08/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Exploit a challenge CA accepted by a permissive trust implementation. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers trust_everyone.apk, the Time Trial trust_everyone_time_trial.apk, and the Mastery five files trust_everyone_mastery_01.apk to _05.apk as five deliveries. Every saved APK's SHA-256 matches the sha256 its attempt reported (the base's starts 7c1f182a). Questions: one per APK, all with the same wording. Our base case was MOB-09-FA83E02832 in package com.huntress.mobile.d09.vfa83e028326f (variant-specific). In all seven APKs the case id is the first ten hex digits of the package suffix in upper case.

## Concept

The prompt, identical in all three modes: Exploit a challenge CA accepted by a permissive trust implementation. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers trust_everyone.apk, the Time Trial trust_everyone_time_trial.apk, and the Mastery five files trust_everyone_mastery_01.apk to _05.apk as five deliveries. Every saved APK's SHA-256 matches the sha256 its attempt reported (the base's starts 7c1f182a). Questions: one per APK, all with the same wording. Our base case was MOB-09-FA83E02832 in package com.huntress.mobile.d09.vfa83e028326f (variant-specific). In all seven APKs the case id is the first ten hex digits of the package suffix in upper case.

## Objective

Reproduce the documented solution for Cleartext Session (Day 8, Mobile Android) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, strings, file, openssl

## Phases

### exploitation: 3. The solve path by hand

The prompt talks about cleartext traffic, a session and a backend. The bytes show an app that is allowed to talk plain HTTP and that forwards an answer to a loopback URL. The answer itself sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is reverse, which Day 2 already used. Work on a copy (section 8 makes one under /tmp/mob-d08). -I keeps Python from importing anything from the folder of untrusted files you are standing in. There are six members: AndroidManifest.x

```bash
cd /tmp/mob-d08/day-08/mobile-android-day-08-cleartext-session
APK=artifact/cleartext_session.apk
shasum -a 256 $APK      # must equal "sha256" in attempt.json (60fb542d… for our base)
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":8,"codec":"reverse","data":"6667D24E8BC6DE39-SNA"}

### exploitation: 3. The solve path by hand (command 2)

The prompt talks about cleartext traffic, a session and a backend. The bytes show an app that is allowed to talk plain HTTP and that forwards an answer to a loopback URL. The answer itself sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is reverse, which Day 2 already used. Work on a copy (section 8 makes one under /tmp/mob-d08). -I keeps Python from importing anything from the folder of untrusted files you are standing in. There are six members: AndroidManifest.x

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import zipfile
from androguard.core.axml import AXMLPrinter
print(AXMLPrinter(zipfile.ZipFile("artifact/cleartext_session.apk").read("AndroidManifest.xml")).get_xml().decode())' 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":8,"codec":"reverse","data":"6667D24E8BC6DE39-SNA"}

### exploitation: 3. The solve path by hand (command 3)

The prompt talks about cleartext traffic, a session and a backend. The bytes show an app that is allowed to talk plain HTTP and that forwards an answer to a loopback URL. The answer itself sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is reverse, which Day 2 already used. Work on a copy (section 8 makes one under /tmp/mob-d08). -I keeps Python from importing anything from the folder of untrusted files you are standing in. There are six members: AndroidManifest.x

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import zipfile
from androguard.core.dex import DEX
d = DEX(zipfile.ZipFile("artifact/cleartext_session.apk").read("classes.dex"))
for c in d.get_classes():
    print(c.get_name())
    for f in c.get_fields():
        v = f.get_init_value()
        print("  field", f.get_name(), "=", v.get_value() if v else None)
    for m in c.get_methods():
        for i in m.get_instructions():
            if i.get_name() == "const-string" or "loadUrl" in i.get_output():
                print("  " + m.get_name() + ":", i.get_output())' 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":8,"codec":"reverse","data":"6667D24E8BC6DE39-SNA"}

### analysis: 8. Reproduce offline

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "unsure": [], and "answered" 1, 1 and 5. The decode by hand for all seven puzzle documents, with no repo code: Each line is reverse ANS-… and equals the matching key.json entry.

```bash
R=~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
rm -rf /tmp/mob-d08 && mkdir -p /tmp/mob-d08/day-08
cp -R $R/challenges/day-08/mobile-android-day-08-cleartext-session /tmp/mob-d08/day-08/
A=/tmp/mob-d08/day-08/mobile-android-day-08-cleartext-session
cd $R

# 1. The solver on all seven APKs: each line ends "[high] reverse".
.venv/bin/python solvers/mobile-android/codec_search.py \
  $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk

# 2. Replay each attempt against its key.json (the copy must sit under a day-NN/ folder).
for d in $A $A/time_trial $A/mastery; do
  .venv/bin/python tools/preflight.py --replay $d
done
```

### analysis: 8. Reproduce offline (command 2)

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "unsure": [], and "answered" 1, 1 and 5. The decode by hand for all seven puzzle documents, with no repo code: Each line is reverse ANS-… and equals the matching key.json entry.

```bash
for f in $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk; do
  unzip -p "$f" assets/huntress_puzzle.json |
    python3 -I -c 'import json,sys; d=json.load(sys.stdin); print(d["codec"], d["data"][::-1])'
done
```

### exploitation: 3. The solve path by hand

The prompt talks about a certificate authority, a trust implementation and a backend that returns the code. The bytes hold none of the three. The app has no TLS code at all, and the answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is base64, which Day 3 already used. Work on a copy (section 8 makes one under /tmp/mob-d09). -I keeps Python from importing anything from the folder of untrusted files you are standing in. There are six members: AndroidManifest.xm

```bash
cd /tmp/mob-d09/day-09/mobile-android-day-09-trust-everyone
APK=artifact/trust_everyone.apk
shasum -a 256 $APK      # must equal "sha256" in attempt.json (7c1f182a… for our base)
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":9,"codec":"base64","data":"QU5TLTNEM0I4MDM5NTI0MEI4RUU="}

### exploitation: 3. The solve path by hand (command 2)

The prompt talks about a certificate authority, a trust implementation and a backend that returns the code. The bytes hold none of the three. The app has no TLS code at all, and the answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is base64, which Day 3 already used. Work on a copy (section 8 makes one under /tmp/mob-d09). -I keeps Python from importing anything from the folder of untrusted files you are standing in. There are six members: AndroidManifest.xm

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import zipfile
from androguard.core.axml import AXMLPrinter
print(AXMLPrinter(zipfile.ZipFile("artifact/trust_everyone.apk").read("AndroidManifest.xml")).get_xml().decode())' 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":9,"codec":"base64","data":"QU5TLTNEM0I4MDM5NTI0MEI4RUU="}

### exploitation: 3. The solve path by hand (command 3)

The prompt talks about a certificate authority, a trust implementation and a backend that returns the code. The bytes hold none of the three. The app has no TLS code at all, and the answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is base64, which Day 3 already used. Work on a copy (section 8 makes one under /tmp/mob-d09). -I keeps Python from importing anything from the folder of untrusted files you are standing in. There are six members: AndroidManifest.xm

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import zipfile
from androguard.core.dex import DEX
d = DEX(zipfile.ZipFile("artifact/trust_everyone.apk").read("classes.dex"))
for c in d.get_classes():
    print(c.get_name(), "extends", c.get_superclassname(), "implements", c.get_interfaces())
    for f in c.get_fields():
        v = f.get_init_value()
        print("  field", f.get_name(), "=", v.get_value() if v else None)
    for m in c.get_methods():
        for i in m.get_instructions():
            if i.get_name() == "const-string" or "loadUrl" in i.get_output():
                print("  " + m.get_name() + ":", i.get_output())' 2>/dev/null
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":9,"codec":"base64","data":"QU5TLTNEM0I4MDM5NTI0MEI4RUU="}

### analysis: 8. Reproduce offline

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [], and "answered" 1, 1 and 5, and exits 0. Its "dir" reads /private/tmp/mob-d09/…, because /tmp is a link to /private/tmp on macOS. The decode by hand for all seven puzzle documents, with no repo code: Each line is base64 ANS-… and equals the matching key.json entry

```bash
R=~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
rm -rf /tmp/mob-d09 && mkdir -p /tmp/mob-d09/day-09
cp -R $R/challenges/day-09/mobile-android-day-09-trust-everyone /tmp/mob-d09/day-09/
A=/tmp/mob-d09/day-09/mobile-android-day-09-trust-everyone
cd $R

# 1. The solver on all seven APKs: each line ends "[high] base64".
.venv/bin/python solvers/mobile-android/codec_search.py \
  $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk

# 2. Replay each attempt against its key.json (the copy must sit under a day-NN/ folder).
for d in $A $A/time_trial $A/mastery; do
  .venv/bin/python tools/preflight.py --replay $d
done
```

### analysis: 8. Reproduce offline (command 2)

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [], and "answered" 1, 1 and 5, and exits 0. Its "dir" reads /private/tmp/mob-d09/…, because /tmp is a link to /private/tmp on macOS. The decode by hand for all seven puzzle documents, with no repo code: Each line is base64 ANS-… and equals the matching key.json entry

```bash
for f in $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk; do
  unzip -p "$f" assets/huntress_puzzle.json |
    python3 -I -c 'import base64,json,sys; d=json.load(sys.stdin); print(d["codec"], base64.b64decode(d["data"]).decode())'
done
```

## Lessons Learned

- The solve had no dead end. The shipped solver answered all seven APKs plain in a few
- The whole cost was an API change. About six minutes passed between the base CORRECT
- The prompt is a story, not a route. "Replay it against the backend" points at
- What to check first next time: if a timed start fails with an unknown error, read the
- The solve had no dead end. The shipped solver answered all seven APKs plain in about a
- The only time that was not play was a queue. The Time Trial gate ran at 09:00:02 and
- The prompt is a story, not a route. "Exploit a challenge CA", "permissive trust
- The class name is a decoy for a reader, too. TrustEveryone reads like a trust-all
- The forecast held. docs/retro/day-08/retro.md expected for this lane "A judged codec (plain,
- What to check first next time: unzip -p assets/huntress_puzzle.json, and the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-08/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-08/mobile-android.md
- Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-09/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
