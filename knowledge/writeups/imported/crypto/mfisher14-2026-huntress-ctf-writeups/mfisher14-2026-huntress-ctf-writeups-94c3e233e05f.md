# SQLite Assumptions (Day 12, Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-072F1D6346D9B7DC`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-12/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-12/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Reconstruct authorization from a synthetic SQLite cache and prove server-side impact. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers sqlite_assumptions.apk, the Time Trial sqlite_assumptions_time_trial.apk, and the Mastery three files sqlite_assumptions_mastery_01.apk to _03.apk as three deliveries. Every saved APK's SHA-256 equals the sha256 its attempt reported (the base's starts dc892f6e). Questions: one per APK, all with the same wording. Our base case was MOB-12-4B4FA1A323 in package com.huntress.mobile.d12.v4b4fa1a3235d (variant-specific). In all five APKs the case id is the first ten hex digits of the package suffix in upper case.

## Concept

The prompt, identical in all three modes: Reconstruct authorization from a synthetic SQLite cache and prove server-side impact. Delivered: one APK per question, 12,704 bytes each, none encrypted. The base delivers sqlite_assumptions.apk, the Time Trial sqlite_assumptions_time_trial.apk, and the Mastery three files sqlite_assumptions_mastery_01.apk to _03.apk as three deliveries. Every saved APK's SHA-256 equals the sha256 its attempt reported (the base's starts dc892f6e). Questions: one per APK, all with the same wording. Our base case was MOB-12-4B4FA1A323 in package com.huntress.mobile.d12.v4b4fa1a3235d (variant-specific). In all five APKs the case id is the first ten hex digits of the package suffix in upper case.

## Objective

Reproduce the documented solution for SQLite Assumptions (Day 12, Mobile Android) and recover the flag.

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

The prompt speaks of a SQLite cache that holds authorization state, and of a code the "backend" returns. The APK contains no database, the app opens none, and its code never reads a code out of anything: it only takes the answer as an input and passes it on in a loopback URL. The answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is hex, which Day 6 already used in exactly this shape (the same four fields, data 40 lower-case hex digits). Work on a copy (sectio

```bash
cd /tmp/mob-d12/day-12/mobile-android-day-12-sqlite-assumptions
APK=artifact/sqlite_assumptions.apk
shasum -a 256 $APK      # must equal "sha256" in attempt.json (dc892f6e… for our base)
unzip -l $APK
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":12,"codec":"hex","data":"414e532d30333946304439303731313131303530"}

### exploitation: 3. The solve path by hand (command 2)

The prompt speaks of a SQLite cache that holds authorization state, and of a code the "backend" returns. The APK contains no database, the app opens none, and its code never reads a code out of anything: it only takes the answer as an input and passes it on in a loopback URL. The answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is hex, which Day 6 already used in exactly this shape (the same four fields, data 40 lower-case hex digits). Work on a copy (sectio

```bash
unzip -l $APK | grep -c -E 'res/|shared_prefs|databases|\.db$|\.sqlite'
for m in $(unzip -Z1 $APK); do unzip -p $APK "$m" | grep -a -c 'SQLite format 3'; done
grep -a -c 'SQLite format 3' $APK
unzip -p $APK classes.dex | strings |
  grep -E 'SQLiteDatabase|SQLiteOpenHelper|openOrCreateDatabase|rawQuery|android/database|SharedPreferences|AssetManager|java/io'
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":12,"codec":"hex","data":"414e532d30333946304439303731313131303530"}

### exploitation: 3. The solve path by hand (command 3)

The prompt speaks of a SQLite cache that holds authorization state, and of a code the "backend" returns. The APK contains no database, the app opens none, and its code never reads a code out of anything: it only takes the answer as an input and passes it on in a loopback URL. The answer sits in the APK's puzzle asset, as on every earlier day of this lane. The codec is hex, which Day 6 already used in exactly this shape (the same four fields, data 40 lower-case hex digits). Work on a copy (sectio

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

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":12,"codec":"hex","data":"414e532d30333946304439303731313131303530"}

### analysis: 8. Reproduce offline

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. They were run for this write-up with T pointing at another temporary folder under /private/tmp. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [], and "answered" 1, 1 and 3, and exits 0. Its "dir" shows the folder's resolved path, which starts /private/tmp/ because /tmp is a link on macOS. The decoding by hand fo

```bash
R=~/huntress-ctf
export PYTHONDONTWRITEBYTECODE=1
T=/tmp/mob-d12
rm -rf $T && mkdir -p $T/day-12
cp -R $R/challenges/day-12/mobile-android-day-12-sqlite-assumptions $T/day-12/
A=$T/day-12/mobile-android-day-12-sqlite-assumptions
cd $R

# 1. The solver on all five APKs: each line ends "[high] hex".
.venv/bin/python solvers/mobile-android/codec_search.py \
  $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk

# 2. Replay each attempt against its key.json (the copy must sit under a day-NN/ folder).
for d in $A $A/time_trial $A/mastery; do
  .venv/bin/python tools/preflight.py --replay $d
done
```

**Expected:** shows the folder's resolved path, which starts /private/tmp/ because /tmp is a link on macOS.

### analysis: 8. Reproduce offline (command 2)

None of these commands makes a Game Master request. Copy the saved attempt first, and never run a tool on the folder under challenges/. They were run for this write-up with T pointing at another temporary folder under /private/tmp. Each replay prints JSON with "equals_key": true, "key": "key.json [A]", "unsure": [], "missing": [], and "answered" 1, 1 and 3, and exits 0. Its "dir" shows the folder's resolved path, which starts /private/tmp/ because /tmp is a link on macOS. The decoding by hand fo

```bash
for f in $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-0*/*.apk; do
  unzip -p "$f" assets/huntress_puzzle.json |
    python3 -I -c 'import json,sys; d=json.load(sys.stdin); print(d["codec"], bytes.fromhex(d["data"]).decode())'
done
```

**Expected:** shows the folder's resolved path, which starts /private/tmp/ because /tmp is a link on macOS.

## Lessons Learned

- The solve had no dead end. The shipped solver answered all five APKs plain in about a
- The prompt is a story, not a route. "Reconstruct authorization from a synthetic SQLite
- The class constant is the codec. SQLiteAssumptions.CODEC = hex named the asset's codec.
- A hex string can also be a base64 string. data decodes under both. The codec name and
- The forecast held. docs/retro/day-11/retro.md expected "the same template under a judged codec
- Day 6's probe paid off. Day 6 needed one probe on the base to learn hex. Today the
- Fewer requests, later stamps. The Time Trial's start was one request where Day 11's
- One attempt per timed mode. With unique_attempts_remaining 0, each clock was the only

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-12/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-12/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
