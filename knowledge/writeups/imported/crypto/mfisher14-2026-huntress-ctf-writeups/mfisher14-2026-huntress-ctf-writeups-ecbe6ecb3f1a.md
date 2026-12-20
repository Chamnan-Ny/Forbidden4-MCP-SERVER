# Day 23 — "Hook, Line, and Signal" (Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DADB0893420DB3F0`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-23/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-23/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The lane always asks one thing: submit the backend answer code, formatted as ANS- followed by exactly 16 uppercase hex characters, no spaces. The delivery is a small Android APK. Every mode's question is the same sentence with a different case id and package name, e.g.: For case MOB-23-40D151C015 in package com.huntress.mobile.d23.v40d151c0156f: Separate real instrumentation signals from generated false positives. Submit only the exact backend answer code returned for this case. Base — one question, id answer, artifact hook_line_and_signal.apk. Time Trial — same single answer id, new variant (new case id / package / APK). Mastery — 7 deliveries, ids set1.answer … set7.answer, each APK tagged as a different earlier day (days 2, 6, 10, 14, 15, 22, 23). Same answer format on every one. On Days 1–22 this lane's answer lived in assets/huntress_puzzle.json behind a named codec (plain, reverse,

## Concept

The Time Trial and every Mastery delivery carry a different document: There is no data field — only schema, day, codec, and an opaque build tag. The ANS- code appears nowhere in clear in any member (not ASCII, not UTF-16). It is computed at runtime* by code in classes.dex. Pull the dex's string table to see the shape of the program: (The leading 9/0/+/-/, byte on each Lcom/...; line is the dex string's length prefix, which strings renders as a character; the package segment v5f05fa1392ee is variant-specific. The embedded description line — "cross the hook and instrumentation detection boundary" — restates the prompt and is data, not a step.) The prompt is literal. Release.code() builds "ANS-

## Objective

Reproduce the documented solution for Day 23 — "Hook, Line, and Signal" (Mobile Android) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2a. The base — a decoy-easy XOR (schema v1)
- 2a. The base — a decoy-easy XOR (schema v1) (command 2)
- 2b. The timed variants — schema v2, codec `analysis` (the real twist)
- 2b. The timed variants — schema v2, codec `analysis` (the real twist) (command 2)

## Tools

python, objdump, strings, file, ghidra

## Phases

### analysis: 2a. The base — a decoy-easy XOR (schema v1)

Unzip the APK and read the puzzle document: codec:"xor" with a base64 data and an integer key is the format Day 4 established. Base64-decode data, XOR every byte with 81: That is the base answer. It is a deliberate decoy: the easy, already-judged shape, so the base banks instantly while the real work hides in the timed modes.

```bash
unzip -p hook_line_and_signal.apk assets/huntress_puzzle.json
{"schema":"huntress.mobile.puzzle.v1","day":23,"codec":"xor","data":"EB8CfGZkEmVmE2UTF2kTZBNgEmA=","key":81}
```

### analysis: 2a. The base — a decoy-easy XOR (schema v1) (command 2)

Unzip the APK and read the puzzle document: codec:"xor" with a base64 data and an integer key is the format Day 4 established. Base64-decode data, XOR every byte with 81: That is the base answer. It is a deliberate decoy: the easy, already-judged shape, so the base banks instantly while the real work hides in the timed modes.

```bash
python3 -c 'import base64;d=base64.b64decode("EB8CfGZkEmVmE2UTF2kTZBNgEmA=");print("".join(chr(b^81) for b in d))'
ANS-75C47B4BF8B5B1C1   # variant-specific
```

### analysis: 2b. The timed variants — schema v2, codec `analysis` (the real twist)

The Time Trial and every Mastery delivery carry a different document: There is no data field — only schema, day, codec, and an opaque build tag. The ANS- code appears nowhere in clear in any member (not ASCII, not UTF-16). It is computed at runtime* by code in classes.dex. Pull the dex's string table to see the shape of the program: (The leading 9/0/+/-/, byte on each Lcom/...; line is the dex string's length prefix, which strings renders as a character; the package segment v5f05fa1392ee is vari

```bash
unzip -p hook_line_and_signal_time_trial.apk assets/huntress_puzzle.json
{"schema":"huntress.mobile.puzzle.v2","day":23,"codec":"analysis","build":"71b640f31705"}
```

**Expected:** ANS-E4F679E90A7D1CAE   # variant-specific; matches the judge's key

### analysis: 2b. The timed variants — schema v2, codec `analysis` (the real twist) (command 2)

The Time Trial and every Mastery delivery carry a different document: There is no data field — only schema, day, codec, and an opaque build tag. The ANS- code appears nowhere in clear in any member (not ASCII, not UTF-16). It is computed at runtime* by code in classes.dex. Pull the dex's string table to see the shape of the program: (The leading 9/0/+/-/, byte on each Lcom/...; line is the dex string's length prefix, which strings renders as a character; the package segment v5f05fa1392ee is vari

```bash
unzip -p hook_line_and_signal_time_trial.apk classes.dex \
    | strings | egrep 'Release;|token|Signal|Patch|Mix;|Util;|Probe;|HookScan;|Trampoline|seal|KHook|ANS-|0123456789ABCDEF'
0123456789ABCDEF
ANS-
 Day 23\nHook Line and Signal\n\nCase reference: MOB-23-5F05FA1392\n\nAnalyze the public APK and cross the hook and instrumentation detection boundary.
KHook59
KPatche4
KPatchea
9Lcom/huntress/mobile/d23/v5f05fa1392ee/HookLineAndSignal;
0Lcom/huntress/mobile/d23/v5f05fa1392ee/HookScan;
+Lcom/huntress/mobile/d23/v5f05fa1392ee/Mix;
-Lcom/huntress/mobile/d23/v5f05fa1392ee/Probe;
/Lcom/huntress/mobile/d23/v5f05fa1392ee/Release;
5Lcom/huntress/mobile/d23/v5f05fa1392ee/TrampolineMap;
,Lcom/huntress/mobile/d23/v5f05fa1392ee/Util;
finTrampoline2d
instrumentationSignals
mixPatcheb
mixTrampoline79
scanSignal61
sealHook1e
sealHook30
sealTrampolinec7
token
```

**Expected:** ANS-E4F679E90A7D1CAE   # variant-specific; matches the judge's key

### analysis: 2b. The timed variants — schema v2, codec `analysis` (the real twist) (command 3)

The Time Trial and every Mastery delivery carry a different document: There is no data field — only schema, day, codec, and an opaque build tag. The ANS- code appears nowhere in clear in any member (not ASCII, not UTF-16). It is computed at runtime* by code in classes.dex. Pull the dex's string table to see the shape of the program: (The leading 9/0/+/-/, byte on each Lcom/...; line is the dex string's length prefix, which strings renders as a character; the package segment v5f05fa1392ee is vari

Documented artifact:
Release.code()
  └─ token()
       ├─ Util.mixTrampoline79()
       ├─ Util.scanSignal61()        ─┬─ Probe.s2/s3 (small brute-force loops)
       │                               └─ HookLineAndSignal.instrumentationSignals()
       └─ HookScan.mixPatcheb()
  └─ Util.finTrampoline2d()
  └─ xor with a constant
  └─ format the 64-bit result as 16 uppercase hex nibbles (MSB first), prefix "ANS-"

**Expected:** ANS-E4F679E90A7D1CAE   # variant-specific; matches the judge's key

### analysis: 2c. The day-15 (native) set

One Mastery delivery (set 5, tagged day 15) moves the final transform out of dex and into a native library: Its chain calls a JNI method (J)J (long in, long out) whose body is straight-line x86-64 arithmetic inside libarena.so. By hand you would find the JNI export by name suffix in the ELF symbol table and read its instructions (objdump -d, or Ghidra), then apply the same mixing to the input long. The input arrives in rdx, the result leaves in rax.

```bash
unzip -l hook_line_and_signal_mastery_05.apk | grep lib
  lib/x86_64/libarena.so
```

### exploitation: 3. How the solver does it

Base. The shipped generic solver solvers/mobile-android/codec_search.py reads the v1 document and applies the judged xor codec. Offline replay of the saved base attempt: No live fix was needed; Layer 1 banked the base at ~09:00:03. Analysis codec (timed modes) — the morning live fix. The armed codec_search.py had no reader for a v2 document with no data, so for the timed variants it returned None (or the package-look's wrong made-up code — see §6). The fix was a new file the shipped solver loads

**Expected:** answered 1, missing [], unsure [], equals_key true, route "xor", 0.001 s

### analysis: 7. Reproduce offline

Work on a copy — never run the lane tools in place on a saved attempt, because the runner rewrites files inside the attempt folder. Decode the base puzzle by hand (no tools): Inspect the analysis dex to see the real-vs-decoy method names: Note: the morning live fix at solvers/mobile-android/day_patch.py has since been reset to the empty template, and its logic folded into solvers/mobile-android/dex_chain_codec.py (loaded by codec_search.py). The replays above therefore use the current shipped so

```bash
cd ~/huntress-ctf
SP=$(mktemp -d)
cp -R challenges/day-23/mobile-android-day-23-hook-line-and-signal/time_trial  "$SP/tt"
cp -R challenges/day-23/mobile-android-day-23-hook-line-and-signal/mastery     "$SP/m"

# Base: the shipped xor codec, no live fix needed
cp -R challenges/day-23/mobile-android-day-23-hook-line-and-signal "$SP/base"
.venv/bin/python -I tools/preflight.py --replay "$SP/base" \
    --solver solvers/mobile-android/codec_search.py
#  -> answered 1, equals_key true, route "xor" (~0.001 s)

# Time Trial: the analysis dex-chain reader (folded into the shipped module post-day)
.venv/bin/python -I tools/preflight.py --replay "$SP/tt" \
    --solver solvers/mobile-android/codec_search.py
#  -> answered 1, missing [], unsure [], equals_key true   (ANS-E4F679E90A7D1CAE)

# Mastery: all 7 sets, incl. the native (day-15) set
.venv/bin/python -I tools/preflight.py --replay "$SP/m" \
    --solver solvers/mobile-android/codec_search.py
#  -> answered 7, missing [], unsure [], equals_key true
```

### analysis: 7. Reproduce offline (command 2)

Work on a copy — never run the lane tools in place on a saved attempt, because the runner rewrites files inside the attempt folder. Decode the base puzzle by hand (no tools): Inspect the analysis dex to see the real-vs-decoy method names: Note: the morning live fix at solvers/mobile-android/day_patch.py has since been reset to the empty template, and its logic folded into solvers/mobile-android/dex_chain_codec.py (loaded by codec_search.py). The replays above therefore use the current shipped so

```bash
.venv/bin/python -I -c 'import base64;d=base64.b64decode("EB8CfGZkEmVmE2UTF2kTZBNgEmA=");print("".join(chr(b^81) for b in d))'
# ANS-75C47B4BF8B5B1C1
```

### analysis: 7. Reproduce offline (command 3)

Work on a copy — never run the lane tools in place on a saved attempt, because the runner rewrites files inside the attempt folder. Decode the base puzzle by hand (no tools): Inspect the analysis dex to see the real-vs-decoy method names: Note: the morning live fix at solvers/mobile-android/day_patch.py has since been reset to the empty template, and its logic folded into solvers/mobile-android/dex_chain_codec.py (loaded by codec_search.py). The replays above therefore use the current shipped so

```bash
D=challenges/day-23/mobile-android-day-23-hook-line-and-signal/time_trial/members/classes.dex
.venv/bin/python -I -c 'import re,sys
b=open(sys.argv[1],"rb").read()
hits={s.decode() for s in re.findall(rb"[ -~]{4,}",b)
      if any(w in s for w in [b"Release",b"token",b"seal",b"KHook",b"Probe",b"ANS-"])}
print("\n".join(sorted(hits)))' "$D"
#  Release;/token  = real chain ;  sealHook*/KHook* = decoys ;  ANS- = the prefix literal
```

## Lessons Learned

- The base is a decoy. v1 xor banks in a second and teaches you nothing about the real
- No stored answer ⇒ no proposer help. The whole adaptability machinery (fix packet,
- Cover the pure-dex case first, then widen. The first reader handled only the day-22/23
- Independent emulations can disagree — trust the one that matches the judge. A second
- Where the time went. Base +3 s, Time Trial +18m19s, Mastery +27m44s. All of the lateness

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-23/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-23/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
