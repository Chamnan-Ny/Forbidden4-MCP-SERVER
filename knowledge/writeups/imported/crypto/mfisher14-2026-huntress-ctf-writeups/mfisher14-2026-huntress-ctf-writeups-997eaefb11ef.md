# Encrypted Strings — Day 18, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86F1F147BF1492D9`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-18/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-18/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same in every mode): *"Recover only the strings that reach security-sensitive Android and backend APIs."* Question. Each APK has exactly one question. In the base and the Time Trial its id is answer. In the Mastery the ids are set1.answer to set5.answer, one per delivery. Only the case id and the package change from one question to the next: For case MOB-18-E2C0B7B304 in package com.huntress.mobile.d18.ve2c0b7b304f8: Recover only the strings that reach security-sensitive Android and backend APIs. Submit only the exact backend answer code returned for this case. Answer format (attempt.json): kind pattern, syntax ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text, normalization exact. This is the same format as Day 17's. The lane's drift.md (written by tools/qdiff.py) says that only the question text changed (case, package and prompt), t

## Concept

Prompt (the same in every mode): *"Recover only the strings that reach security-sensitive Android and backend APIs."* Question. Each APK has exactly one question. In the base and the Time Trial its id is answer. In the Mastery the ids are set1.answer to set5.answer, one per delivery. Only the case id and the package change from one question to the next: For case MOB-18-E2C0B7B304 in package com.huntress.mobile.d18.ve2c0b7b304f8: Recover only the strings that reach security-sensitive Android and backend APIs. Submit only the exact backend answer code returned for this case. Answer format (attempt.json): kind pattern, syntax ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text, normalization exact. This is the same format as Day 17's. The lane's drift.md (written by tools/qdiff.py) says that only the question text changed (case, package and prompt), t

## Objective

Reproduce the documented solution for Encrypted Strings — Day 18, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The task
- 3. The solve path by hand
- 8. Reproduce offline
- 8. Reproduce offline (command 2)

## Tools

python, strings, file

## Phases

### analysis: 2. The task

Prompt (the same in every mode): *"Recover only the strings that reach security-sensitive Android and backend APIs."* Question. Each APK has exactly one question. In the base and the Time Trial its id is answer. In the Mastery the ids are set1.answer to set5.answer, one per delivery. Only the case id and the package change from one question to the next: For case MOB-18-E2C0B7B304 in package com.huntress.mobile.d18.ve2c0b7b304f8: Recover only the strings that reach security-sensitive Android and

```text
AndroidManifest.xml             3492   binary XML
assets/huntress_puzzle.json      108   the puzzle document (the answer is here)
classes.dex                     2588
META-INF/FIXTURE-.SF / .RSA / MANIFEST.MF   the signature files
```

**Expected:** returned for this case.

### exploitation: 3. The solve path by hand

1. Open the puzzle document. An APK is a zip file, so the asset can be read straight out of it: unzip -p encrypted_strings.apk assets/huntress_puzzle.json Our base variant prints (variant-specific): {"schema":"huntress.mobile.puzzle.v1","day":18,"codec":"xor","data":"VVpHOSZVJyAjIldRJSwjIyJXJ1c=","key":20} 2. Read the codec. xor with an integer key is the Day 4 codec: data is base64, and every decoded byte is XOR-ed with the one key byte. The 28-character base64 text decodes to 20 bytes, the len

```text
.venv/bin/python -I -c '
import sys, zipfile
from loguru import logger; logger.remove()
from androguard.core.dex import DEX
d = DEX(zipfile.ZipFile(sys.argv[1]).read("classes.dex"))
for c in d.get_classes():
    if c.get_name().endswith("/EncryptedStrings;"):
        for f in c.get_fields():
            v = f.get_init_value()
            print("field ", f.get_name(), v.get_value() if v else None)
        for m in c.get_methods():
            print("method", m.get_name(), m.get_descriptor())
            for i in m.get_instructions():
                print("   ", i.get_name(), i.get_output())
' "$APK"
```

**Expected:** return v0, a one-byte XOR.

### analysis: 8. Reproduce offline

Work on a copy, never on the saved attempt (tools/run.py, even with --offline, rewrites files in the folder). preflight.py --replay needs the copy to sit under a day-NN/ folder so that it can find the lane's solver: The three replays print answered 1, 1 and 5, unsure: [], missing: [] and equals_key: true. A diff -r of the copy against the original afterwards showed no change. The solver can also be run directly on the APKs: A by-hand decoder for all seven APKs, with only the system python3. Save

Documented artifact:
REPO=~/huntress-ctf
W=$(mktemp -d)/day-18; mkdir -p "$W"
cp -R "$REPO/challenges/day-18/mobile-android-day-18-encrypted-strings" "$W/"
cd "$REPO"
for d in "" /time_trial /mastery; do
  .venv/bin/python tools/preflight.py --replay "$W/mobile-android-day-18-encrypted-strings$d" \
    | grep -E '"(answered|unsure|missing|equals_key)"'
done

**Expected:** showed no change.

### analysis: 8. Reproduce offline (command 2)

Work on a copy, never on the saved attempt (tools/run.py, even with --offline, rewrites files in the folder). preflight.py --replay needs the copy to sit under a day-NN/ folder so that it can find the lane's solver: The three replays print answered 1, 1 and 5, unsure: [], missing: [] and equals_key: true. A diff -r of the copy against the original afterwards showed no change. The solver can also be run directly on the APKs: A by-hand decoder for all seven APKs, with only the system python3. Save

Documented artifact:
.venv/bin/python solvers/mobile-android/codec_search.py \
  "$W"/mobile-android-day-18-encrypted-strings/artifact/*.apk \
  "$W"/mobile-android-day-18-encrypted-strings/time_trial/artifact/*.apk \
  "$W"/mobile-android-day-18-encrypted-strings/mastery/artifact/*/*.apk
# …/encrypted_strings.apk: ANS-2A3476CE18776C3C  [high] xor
# …/encrypted_strings_time_trial.apk: ANS-8889E945197A9A9E  [high] xor
# …/encrypted_strings_mastery_01.apk: ANS-6F267D6D5FA87E84  [high] base64
# … (sets 2 to 5: caesar, hex, base64, xor)

**Expected:** showed no change.

### analysis: 8. Reproduce offline (command 3)

Work on a copy, never on the saved attempt (tools/run.py, even with --offline, rewrites files in the folder). preflight.py --replay needs the copy to sit under a day-NN/ folder so that it can find the lane's solver: The three replays print answered 1, 1 and 5, unsure: [], missing: [] and equals_key: true. A diff -r of the copy against the original afterwards showed no change. The solver can also be run directly on the APKs: A by-hand decoder for all seven APKs, with only the system python3. Save

```python
import base64, json, sys, zipfile
for apk in sys.argv[1:]:
    p = json.loads(zipfile.ZipFile(apk).read("assets/huntress_puzzle.json"))
    c, d = p["codec"], p["data"]
    if c == "base64":
        out = base64.b64decode(d)
    elif c == "hex":
        out = bytes.fromhex(d)
    elif c == "xor":
        out = bytes(b ^ p["key"] for b in base64.b64decode(d))
    elif c == "caesar":
        out = bytes((ord(ch) - p["key"]) % 256 for ch in d)
    else:
        out = b"(codec not handled here: %s)" % c.encode()
    print(apk.rsplit("/", 1)[-1], p["day"], c, p.get("key"), out.decode())
```

**Expected:** showed no change.

## Lessons Learned

- Nothing cost time on this lane. Three submissions, all CORRECT on the first try, and no rejected
- The look-ahead's top row came true. docs/retro/day-18/predictions-mobile.md ranked "a judged codec
- The prompt's words were not the mechanism. "Strings that reach security-sensitive ... APIs" points at
- What to check first next time. (1) the document's codec and its other fields; (2) whether the codec is
- Regular attempts. With start=regular no Hall of Fame time was posted for either timed mode. That was

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-18/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-18/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
