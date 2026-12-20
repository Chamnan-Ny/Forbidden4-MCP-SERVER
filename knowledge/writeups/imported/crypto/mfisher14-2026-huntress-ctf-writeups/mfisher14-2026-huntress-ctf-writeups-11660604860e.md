# Keystore Misuse (Day 13, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D4A03118A39D9AFB`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-13/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-13/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Recover data protected by an app-controlled wrapping key despite nominal Keystore use. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers keystore_misuse.apk, the Time Trial keystore_misuse_time_trial.apk, and the Mastery three files keystore_misuse_mastery_01.apk to _03.apk as three deliveries. Every saved APK's SHA-256 equals the sha256 its attempt reported (the base's starts 80795a1f). Questions: one per APK, all with the same wording. Our base case was MOB-13-BECFE8C675 in package com.huntress.mobile.d13.vbecfe8c67588 (variant-specific). In all five APKs the case id is the first ten hex digits of the package suffix in upper case. Against Day 12 the question differs only in the case, the package and the prompt sentence. The answer format is word for word the same (drift.md, written by tools/qdiff.py at the st

## Concept

The prompt, identical in all three modes: Recover data protected by an app-controlled wrapping key despite nominal Keystore use. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers keystore_misuse.apk, the Time Trial keystore_misuse_time_trial.apk, and the Mastery three files keystore_misuse_mastery_01.apk to _03.apk as three deliveries. Every saved APK's SHA-256 equals the sha256 its attempt reported (the base's starts 80795a1f). Questions: one per APK, all with the same wording. Our base case was MOB-13-BECFE8C675 in package com.huntress.mobile.d13.vbecfe8c67588 (variant-specific). In all five APKs the case id is the first ten hex digits of the package suffix in upper case. Against Day 12 the question differs only in the case, the package and the prompt sentence. The answer format is word for word the same (drift.md, written by tools/qdiff.py at the st

## Objective

Reproduce the documented solution for Keystore Misuse (Day 13, Mobile Android) and recover the flag.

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

The prompt describes a real class of flaw: an app that says it uses the Android Keystore but protects its data with a key the app itself holds, so anyone with the APK can unwrap the data. The APK implements none of it. It holds no keystore, no key and no cipher, and its code calls no cryptographic API. The answer sits in the APK's puzzle asset, as on every earlier day of this lane, and the only "protection" is base64. Day 3 and Day 9 used the same codec in exactly this shape (the same four field

```bash
cd /tmp/mob-d13/day-13/mobile-android-day-13-keystore-misuse
APK=artifact/keystore_misuse.apk
shasum -a 256 $APK      # must equal "sha256" in attempt.json (80795a1f… for our base)
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":13,"codec":"base64","data":"QU5TLTc3Mzc2MkU4NTc5NzA2NEM="}

### exploitation: 3. The solve path by hand (command 2)

The prompt describes a real class of flaw: an app that says it uses the Android Keystore but protects its data with a key the app itself holds, so anyone with the APK can unwrap the data. The APK implements none of it. It holds no keystore, no key and no cipher, and its code calls no cryptographic API. The answer sits in the APK's puzzle asset, as on every earlier day of this lane, and the only "protection" is base64. Day 3 and Day 9 used the same codec in exactly this shape (the same four field

```bash
unzip -l $APK | grep -c -i -E 'res/|shared_prefs|\.jks|\.bks|\.keystore|\.p12|\.pfx|\.so$'
for m in $(unzip -Z1 $APK); do
  unzip -p $APK "$m" | grep -a -c -E 'KeyStore|KeyGenerator|SecretKey|javax/crypto|android/security|Base64|ANS-'
done
unzip -p $APK classes.dex | strings | grep -E '^L(android|java)/'
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":13,"codec":"base64","data":"QU5TLTc3Mzc2MkU4NTc5NzA2NEM="}

### exploitation: 3. The solve path by hand (command 3)

The prompt describes a real class of flaw: an app that says it uses the Android Keystore but protects its data with a key the app itself holds, so anyone with the APK can unwrap the data. The APK implements none of it. It holds no keystore, no key and no cipher, and its code calls no cryptographic API. The answer sits in the APK's puzzle asset, as on every earlier day of this lane, and the only "protection" is base64. Day 3 and Day 9 used the same codec in exactly this shape (the same four field

```bash
python3 -I -c '
import struct, sys
b = open(sys.argv[1], "rb").read()
eocd = b.rfind(b"PK\x05\x06")
cd = struct.unpack("<I", b[eocd+16:eocd+20])[0]
size = struct.unpack("<Q", b[cd-24:cd-16])[0]
pos, end = cd - size, cd - 24
print(len(b), "bytes; central directory at", cd, "; signing block from", cd - size - 8, b[cd-16:cd])
while pos < end:
    n, i = struct.unpack("<QI", b[pos:pos+12])
    v = b[pos+12:pos+8+n]
    print("  pair id 0x%08x, %d bytes, %d of them zero" % (i, len(v), v.count(0)))
    pos += 8 + n' $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":13,"codec":"base64","data":"QU5TLTc3Mzc2MkU4NTc5NzA2NEM="}

### analysis: 8. Reproduce offline

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. They were run for this write-up with T pointing at another temporary folder under /private/tmp; afterwards diff -rq found the copy identical to the saved attempt. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [], and "answered" 1, 1 and 3, and exits 0. Its "dir" shows the folder's resolved path, which starts /pr

```bash
R=~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
T=/tmp/mob-d13
rm -rf $T && mkdir -p $T/day-13
cp -R $R/challenges/day-13/mobile-android-day-13-keystore-misuse $T/day-13/
A=$T/day-13/mobile-android-day-13-keystore-misuse
cd $R

# 1. The solver on all five APKs: each line ends "[high] base64".
.venv/bin/python solvers/mobile-android/codec_search.py \
  $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk

# 2. Replay each attempt against its key.json (the copy must sit under a day-NN/ folder).
for d in $A $A/time_trial $A/mastery; do
  .venv/bin/python tools/preflight.py --replay $d
done
```

**Expected:** shows the folder's resolved path, which starts /private/tmp/ because /tmp is a link on macOS.

### analysis: 8. Reproduce offline (command 2)

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. They were run for this write-up with T pointing at another temporary folder under /private/tmp; afterwards diff -rq found the copy identical to the saved attempt. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [], and "answered" 1, 1 and 3, and exits 0. Its "dir" shows the folder's resolved path, which starts /pr

```bash
for f in $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk; do
  unzip -p "$f" assets/huntress_puzzle.json |
    python3 -I -c 'import base64,json,sys; d=json.load(sys.stdin); print(d["codec"], base64.b64decode(d["data"], validate=True).decode())'
done
```

**Expected:** shows the folder's resolved path, which starts /private/tmp/ because /tmp is a link on macOS.

## Lessons Learned

- The story is not the mechanism, again. "Keystore" is a word in four dex
- The forecast put this third. docs/retro/day-13/predictions-simple.md ranked the same
- The Time Trial waited 0.81 s behind the bank barrier. Its gate was green at 09:00:03.39.
- The round trips were the long steps. The list call that found the day was sent 0.27 s
- The two clocks do not agree to a tenth of a second. The base's started_at
- The day's start=regular alert does not describe this lane. Its text says "points count,
- The Mastery gate's projection used yesterday's window. It checked the solve against Day
- One attempt per timed mode. With unique_attempts_remaining 0, each clock was the only

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-13/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-13/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
