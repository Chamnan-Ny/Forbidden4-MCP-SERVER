# Mobile Arena Gauntlet: Day 31, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF271AABC4BF599C`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-31/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, identical in all three modes: Complete a mass-generated multi-app campaign that composes every released mobile primitive under one aggregate clock. Each set has exactly one question. Its id is answer on the base and Time Trial, and set1.answer ... set15.answer on the Mastery (one id per delivery, with a set number on each question). The question text has a fixed shape; only the case number and package name change per variant: For case MOB-31-3480CA08CF in package com.huntress.mobile.d31.v3480ca08cf24: Complete a mass-generated multi-app campaign that composes every released mobile primitive under one aggregate clock. Submit only the exact backend answer code returned for this case. The answer format is the same on every question: with normalization: "exact". So each answer is a 20-character token ANS- + 16 uppercase hex digits. (The case numbers and package names shown in thi

## Concept

Open the base APK and read the puzzle document first: There is no encoded answer to decode. The code comes out of classes.dex. Dump the dex string table (with strings, or a dex tool, or baksmali/jadx) and you see both the shape of the computation and the fact that the answer is not stored as a literal: So there is one method that references the "ANS-" prefix and then assembles 16 hex digits onto it with StringBuilder.append, Long.toHexString and the 0123456789ABCDEF table, pulling intermediate values through a chain of small helper methods (Core, Guard, Mix, Probe, Release, Util) whose names (gateLane00, sealArena31, mixFinal40, peelArena94, scanTrial4d, finFinalcc, ...) are the "mobile prim

## Objective

Reproduce the documented solution for Mobile Arena Gauntlet: Day 31, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The task
- What "analysis" means
- What "analysis" means (command 2)
- What "analysis" means (command 3)

## Tools

python, strings, file, jadx

## Phases

### analysis: 2. The task

The prompt, identical in all three modes: Complete a mass-generated multi-app campaign that composes every released mobile primitive under one aggregate clock. Each set has exactly one question. Its id is answer on the base and Time Trial, and set1.answer ... set15.answer on the Mastery (one id per delivery, with a set number on each question). The question text has a fixed shape; only the case number and package name change per variant: For case MOB-31-3480CA08CF in package com.huntress.mobile.

**Expected:** {"kind": "pattern", "syntax": "ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text"}
...
{"schema":"huntress.mobile.puzzle.v2","day":31,"codec":"analysis","build":"cb29756b5715"}

### analysis: What "analysis" means

Open the base APK and read the puzzle document first: There is no encoded answer to decode. The code comes out of classes.dex. Dump the dex string table (with strings, or a dex tool, or baksmali/jadx) and you see both the shape of the computation and the fact that the answer is not stored as a literal: So there is one method that references the "ANS-" prefix and then assembles 16 hex digits onto it with StringBuilder.append, Long.toHexString and the 0123456789ABCDEF table, pulling intermediate v

```bash
cd /tmp && mkdir g && cd g
unzip -o /path/to/mobile_arena_gauntlet.apk >/dev/null
cat assets/huntress_puzzle.json
# {"schema":"huntress.mobile.puzzle.v2","day":31,"codec":"analysis","build":"cb29756b5715"}
```

**Expected:** returns.

### analysis: What "analysis" means (command 2)

Open the base APK and read the puzzle document first: There is no encoded answer to decode. The code comes out of classes.dex. Dump the dex string table (with strings, or a dex tool, or baksmali/jadx) and you see both the shape of the computation and the fact that the answer is not stored as a literal: So there is one method that references the "ANS-" prefix and then assembles 16 hex digits onto it with StringBuilder.append, Long.toHexString and the 0123456789ABCDEF table, pulling intermediate v

Documented artifact:
ANS-                       # just the 4-char prefix, never a full ANS-XXXXXXXXXXXXXXXX literal
0123456789ABCDEF           # a hex alphabet
toHexString  append  charAt  StringBuilder  encode
CODEC  CONTROL  STRUCTURAL
Lcom/huntress/mobile/d31/v3480ca08cf24/Core;   Guard;   Mix;   Probe;   Release;   Util;   MobileArenaGauntlet;
gateLane00  sealArena31  sealArena62  sealLane40  mixFinal40  mixGauntletdc  peelArena94  scanTrial4d
sessionGauntlet4b  finFinalcc

**Expected:** returns.

### analysis: What "analysis" means (command 3)

Open the base APK and read the puzzle document first: There is no encoded answer to decode. The code comes out of classes.dex. Dump the dex string table (with strings, or a dex tool, or baksmali/jadx) and you see both the shape of the computation and the fact that the answer is not stored as a literal: So there is one method that references the "ANS-" prefix and then assembles 16 hex digits onto it with StringBuilder.append, Long.toHexString and the 0123456789ABCDEF table, pulling intermediate v

```bash
PY=~/huntress-ctf/.venv/bin/python
$PY -I -  one code, zero declines
EOF
```

**Expected:** returns.

### analysis: 8. Reproduce offline

Work on a copy so no tool rewrites the saved attempt. --offline still writes inside the attempt folder, so copy first. Expected: step 2 and step 3 reproduce the base code with zero declines; step 4 prints ok for all 15 sets, with set 10 resolved only through day_patch.chain_code (the InMemoryDexClassLoader model). All ANS-... values shown are from our variants and will differ on a fresh rotation.

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
SRC=$REPO/challenges/day-31/mobile-android-day-31-mobile-arena-gauntlet

# 1. Copy the whole attempt tree (base + time_trial + mastery) to /tmp
rm -rf /tmp/mob31 && cp -R "$SRC" /tmp/mob31

# 2. Base: emulate classes.dex directly (no Game Master, no tool that writes the folder)
$PY -I - <<'EOF'
import sys, zipfile
sys.path.insert(0, "~/huntress-ctf/solvers/mobile-android")
sys.path.insert(0, "~/huntress-ctf/solvers/common")
import dex_chain_codec as D
with zipfile.ZipFile("/tmp/mob31/artifact/mobile_arena_gauntlet.apk") as z:
    m = {n: z.read(n) for n in z.namelist() if not n.endswith("/")}
print("base:", D.analysis_codes_ex(m))        # (['ANS-271111025BA7746E'], 0)
EOF

# 3. Replay the saved base attempt against its key (makes no request)
$PY -I "$REPO/tools/preflight.py" --replay /tmp/mob31 \
      --solver "$REPO/solvers/mobile-android/codec_search.py"

# 4. The 15 Mastery sets: shipped solver gives 14 plain; set 10 needs the live fix
$PY -I - <<'EOF'
import sys, os, json
sys.path.insert(0, "~/huntress-ctf/solvers/mobile-android")
sys.path.insert(0, "~/huntress-ctf/solvers/common")
import dex_chain_codec as D, day_patch
root = "/tmp/mob31/mastery/members"
key = json.load(open("/tmp/mob31/mastery/key.json"))["answers"]
for i in range(1, 16):
    d = os.path.join(root, "delivery-%02d" % i)
    members = {}
    for rt, _, fs in os.walk(d):
        for f in fs:
            p = os.path.join(rt, f)
            members[os.path.relpath(p, d)] = open(p, "rb").read()
    codes, decl = D.analysis_codes_ex(members)
    got = codes[0] if (len(codes) == 1 and not decl) else day_patch.chain_code(members)
    print("set%2d" % i, "ok" if got == key["set%d.answer" % i] else "MISMATCH", got)
EOF
```

**Expected:** shown are from our variants and will differ on a fresh rotation.

## Lessons Learned

- What cost time: only set 10, and only ~3m45s — all of it offline, writing and promoting the InMemoryDexClassLoader
- What was "wrong" at first: the shipped VM did not model loading a dex from assets, so set 10 emulated to a
- What to check first next time a Mobile set declines under analysis:

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-31/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
