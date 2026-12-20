# Layered Protections: Day 30, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5AFE57C4F999872`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-30/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, the same in all three modes: *"Unwind obfuscation, native indirection, runtime decryption, and integrity checks while proving the same backend effect."* Each set has one question, id answer (in the Mastery set1.answer ... set14.answer). Its form: For case MOB-30-FFC25D0C0D in package com.huntress.mobile.d30.vffc25d0c0db7: Unwind obfuscation, native indirection, runtime decryption, and integrity checks while proving the same backend effect. Submit only the exact backend answer code returned for this case. The answer format is {"kind": "pattern", "syntax": "ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text"} with normalization exact. The case number and package change with every variant. The case numbers shown here are from our variants. What each mode delivered: Each APK holds six members: AndroidManifest.xml, assets/huntress_puzzle.js

## Concept

These documents carry no payload: {"schema":"huntress.mobile.puzzle.v2","day":30,"codec":"analysis","build":"a287ea412be9"} (Time Trial). The code comes from running the app's code. Disassemble classes.dex with androguard, which is installed in the repository's .venv. Save the script below as dis.py in a directory of its own (not inside an extracted artifact) and run it as ~/huntress-ctf/.venv/bin/python -I dis.py : What to look for in the Time Trial dex (the class and method names are variant-specific): 1. The anchor. Find the method that loads the string literal "ANS-". That is Release.code(Context). It calls Release.token(), passes the result through Mix.f1 and then Util.finPeelcb, XORs w

## Objective

Reproduce the documented solution for Layered Protections: Day 30, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Base: the `layered` codec
- Time Trial and Mastery: the `analysis` codec
- Time Trial and Mastery: the `analysis` codec (command 2)
- 8. Reproduce offline

## Tools

python, objdump, file

## Phases

### analysis: Base: the `layered` codec

The base dex holds no code that builds an answer: it has no "ANS-" string at all. The app classes (ChallengeActivity, LayeredProtections, MainActivity) carry the case reference, the static fields CODEC = "layered" and CONTROL = "layered_protections", and a describe() string. The answer is in the puzzle document. In our variant (these values are variant-specific): The "layers" are base64, then a rolling Xor keyed by key, then a byte reversal. Base64-decoding data gives 20 bytes, which is the leng

```bash
mkdir -p /tmp/wu-mobile-d30/hand && cd /tmp/wu-mobile-d30/hand
cp ~/huntress-ctf/challenges/day-30/mobile-android-day-30-layered-protections/artifact/layered_protections.apk .
unzip -o -q layered_protections.apk -d base
~/huntress-ctf/.venv/bin/python -I -c '
import base64, json
doc = json.load(open("base/assets/huntress_puzzle.json"))
d = base64.b64decode(doc["data"])
x = bytes(c ^ ((doc["key"] + i) & 0xFF) for i, c in enumerate(d))
print(x[::-1].decode())'
# -> ANS-3F023201F46243CA   (our base variant; equals key.json)
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":30,"codec":"layered","data":"TU49OyInJlUlJSQkKilcKDFOUF4=","key":12}

### analysis: Time Trial and Mastery: the `analysis` codec

These documents carry no payload: {"schema":"huntress.mobile.puzzle.v2","day":30,"codec":"analysis","build":"a287ea412be9"} (Time Trial). The code comes from running the app's code. Disassemble classes.dex with androguard, which is installed in the repository's .venv. Save the script below as dis.py in a directory of its own (not inside an extracted artifact) and run it as ~/huntress-ctf/.venv/bin/python -I dis.py : What to look for in the Time Trial dex (the class and method names are variant-s

```python
# dis.py: print every app method's Dalvik instructions and the static field values
import sys, zipfile
from loguru import logger; logger.remove()
from androguard.core.dex import DEX
d = DEX(zipfile.ZipFile(sys.argv[1]).read("classes.dex"))
for c in d.get_classes():
    if "huntress" not in c.get_name(): continue
    for f in c.get_fields():
        print("field", c.get_name(), f.get_name(), f.get_init_value().get_value() if f.get_init_value() else "")
    for m in c.get_methods():
        print("==", c.get_name(), m.get_name(), m.get_descriptor())
        if m.get_code():
            for ins in m.get_instructions(): print("   ", ins.get_name(), ins.get_output())
```

### analysis: Time Trial and Mastery: the `analysis` codec (command 2)

These documents carry no payload: {"schema":"huntress.mobile.puzzle.v2","day":30,"codec":"analysis","build":"a287ea412be9"} (Time Trial). The code comes from running the app's code. Disassemble classes.dex with androguard, which is installed in the repository's .venv. Save the script below as dis.py in a directory of its own (not inside an extracted artifact) and run it as ~/huntress-ctf/.venv/bin/python -I dis.py : What to look for in the Time Trial dex (the class and method names are variant-s

```python
M = (1 > (64 - n))) & M
def mixLayer64(x):
    x = (x + 5815351720327509031) & M; x = (x * 4650533673348281233) & M
    x = rotl(x, 5) ^ 5502430947777448911; return x ^ (x >> 10)
def peelStack67(x):
    y = 0
    for i in range(8): y |= (((x >> 8*i) & 255) ^ (4 + i)) > 8*i) & 255)) & M
    g = ((z & 255) ^ ((z >> 8) & 255)) + ((z >> 16) & 255)
    return (z + (g % 31) * 4225323071727454139) & M
def mixStack0d(x):
    x ^= -4005669329108898906 & M; x = (x * (-5331508655071329335 & M)) & M
    x ^= -9066911443427311897 & M; return rotl(rotl(x, 47), 50)
def f1(x):
    x ^= x >> 27; x ^= -1658035572676510392 & M; x = rotl(x, 42)
    x = (x * (-2022055998700016049 & M)) & M; x = (x + 7735372352877875925) & M
    return rotl(rotl(x, 11), 61)
def finPeelcb(x):
    x ^= -4451391240684418338 & M; x = rotl(rotl(x, 6), 41)
    x = (x + (-8370247859523084148 & M)) & M; x ^= x >> 28; x ^= -4780434040759614759 & M
    x ^= x >> 17; x ^= x >> 41; x = (x * (-6142756028026967099 & M)) & M; x ^= x >> 39
    return rotl(x, 13)
token = <REDACTED_SECRET>
print("ANS-%016X" % (finPeelcb(f1(token)) ^ (-8602376142503676710 & M)))
# -> ANS-F1945C6835299137   (our Time Trial variant; equals time_trial/key.json)
```

### analysis: 8. Reproduce offline

Never run a tool inside challenges/. Work on a copy. preflight.py --replay needs the copy to sit under a day-NN// path (elsewhere it exits 2 with "is not under day-NN//: name the solver with --solver PATH"). It makes no Game Master request, and it left the copy byte-identical (every file's SHA-1 compared before and after) when this write-up was checked. The base now replays plain, not unsure: the ledger has accepted mobile.codec/layered since 09:00:06, so the replay's stderr NOTE carries the cod

```bash
cd ~/huntress-ctf
mkdir -p /tmp/wu-mobile-d30/day-30
cp -R challenges/day-30/mobile-android-day-30-layered-protections /tmp/wu-mobile-d30/day-30/
for d in "" /time_trial /mastery; do
  .venv/bin/python tools/preflight.py --replay /tmp/wu-mobile-d30/day-30/mobile-android-day-30-layered-protections$d
done
# each prints JSON with "answered": 1 / 1 / 14, "missing": [], "unsure": [], "equals_key": true
```

### analysis: 8. Reproduce offline (command 2)

Never run a tool inside challenges/. Work on a copy. preflight.py --replay needs the copy to sit under a day-NN// path (elsewhere it exits 2 with "is not under day-NN//: name the solver with --solver PATH"). It makes no Game Master request, and it left the copy byte-identical (every file's SHA-1 compared before and after) when this write-up was checked. The base now replays plain, not unsure: the ledger has accepted mobile.codec/layered since 09:00:06, so the replay's stderr NOTE carries the cod

```bash
cd ~/huntress-ctf/solvers/mobile-android
../../.venv/bin/python codec_search.py \
  /tmp/wu-mobile-d30/day-30/mobile-android-day-30-layered-protections/artifact/layered_protections.apk
# -> ANS-3F023201F46243CA  [medium] search:base64>reverse>prefix-roll-xor
```

### analysis: 8. Reproduce offline (command 3)

Never run a tool inside challenges/. Work on a copy. preflight.py --replay needs the copy to sit under a day-NN// path (elsewhere it exits 2 with "is not under day-NN//: name the solver with --solver PATH"). It makes no Game Master request, and it left the copy byte-identical (every file's SHA-1 compared before and after) when this write-up was checked. The base now replays plain, not unsure: the ledger has accepted mobile.codec/layered since 09:00:06, so the replay's stderr NOTE carries the cod

```bash
cd /tmp/wu-mobile-d30
~/huntress-ctf/.venv/bin/python -c '
import sys, zipfile, glob
sys.path[:0] = ["~/huntress-ctf/solvers/mobile-android",
                "~/huntress-ctf/solvers/common"]
import dex_chain_codec as dcc
for p in sorted(glob.glob("day-30/mobile-android-day-30-layered-protections/*/artifact/**/*.apk*", recursive=True)):
    z = zipfile.ZipFile(p)
    print(p.split("/")[-1], dcc.recover({n: z.read(n) for n in z.namelist()}))'
# 15 lines in about 0.35 s; every code except set 12's (None) matches the mode's key.json
```

## Lessons Learned

- The list answered late. The list polls sent from +0.008 s to +1.757 s after the release were all answered at
- The base was a probe, not a plain bank, because layered was a new codec key. The base submit also waited
- codec_search.py from the command line (solve_apk) answers only document codecs. For an analysis APK
- The Mastery gate projected 3 sets and got 14. That was harmless on a regular attempt. On a ranked attempt with a

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-30/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
