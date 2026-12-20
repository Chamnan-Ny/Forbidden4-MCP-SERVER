# Integrity Signals — Day 25, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FC443793CBDB9E0C`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-25/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-25/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Delivered. A single small Android APK per attempt (integrity_signals.apk, ..._time_trial.apk, or nine ..._mastery_NN.apk). Each APK is a fixture: AndroidManifest.xml, classes.dex, a three-file META-INF/ signature block, and assets/huntress_puzzle.json. One Mastery delivery (set 6) additionally shipped lib/x86_64/libarena.so. The question. One question per attempt, id answer, with the lane's standard answer format: The question text is a single narrative sentence that names a *case id* and a *package* and repeats the prompt, e.g. (base, variant-specific) *"For case MOB-25-EBF6E537E5 in package com.huntress.mobile.d25.vebf6e537e531: Forge or replay a bounded challenge-owned integrity statement and explain the missing binding. Submit only the exact backend answer code returned for this case."* The sentence is flavour; it names no member and states no decoding step. Everything needed is in t

## Concept

The puzzle names no payload, so the code has to be assembled by code. In classes.dex, find the "ANS-" string literal, then find every method that loads it (const-string/const-string/jumbo) — those are the chain entry points. Running each such method (with a null argument frame) through a Dalvik interpreter produces the code. Concretely, the chain reads Release.code() → a token() step → a per-day "maze" routine that mixes a running accumulator and renders it as ANS- plus 16 uppercase hex digits. By hand you would load the APK into jadx/baksmali, read Release.code, and trace the arithmetic. In practice the lane runs a pure-Python Dalvik VM (below). For the Time Trial and for Mastery sets 1–5,

## Objective

Reproduce the documented solution for Integrity Signals — Day 25, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 2. How the puzzle documents work
- 3c. Set 6 (d16) — the branching native boundary
- 3d. Set 7 (d19) — the reflection chain

## Tools

python, strings, file, jadx

## Phases

### analysis: 1. The task

Delivered. A single small Android APK per attempt (integrity_signals.apk, ..._time_trial.apk, or nine ..._mastery_NN.apk). Each APK is a fixture: AndroidManifest.xml, classes.dex, a three-file META-INF/ signature block, and assets/huntress_puzzle.json. One Mastery delivery (set 6) additionally shipped lib/x86_64/libarena.so. The question. One question per attempt, id answer, with the lane's standard answer format: The question text is a single narrative sentence that names a *case id* and a *pac

**Expected:** kind: pattern
syntax: ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text

### analysis: 2. How the puzzle documents work

assets/huntress_puzzle.json is the lane's usual carrier. Two shapes appeared on Day 25. Base — schema v1, codec hex. The whole code is right there, hex-encoded: Decode the hex to ASCII and you have the answer (variant-specific ANS-1333EAAB62D23DAB). This is the simplest codec in the lane and the shipped codec_search.py handles it with no help. Time Trial and Mastery — schema v2, codec analysis, no payload: There is no data, parts, or order. The document only *declares* that the code is produced

Documented artifact:
{"schema":"huntress.mobile.puzzle.v1","day":25,"codec":"hex",
 "data":"414e532d31333333454141423632443233444142"}

**Expected:** {"schema":"huntress.mobile.puzzle.v2","day":16,"codec":"analysis","build":"b9ca96e98fa2"}

### analysis: 3c. Set 6 (d16) — the branching native boundary

Set 6's chain hands part of the computation to a native JNI function. The package ships lib/x86_64/libarena.so, and the dex string table holds the theme: Disassemble the exported symbol and the gate is explicit (x86-64, from our delivery-06; the constants are variant-specific): So nativeShare(long a, int len) returns hash(a) only when len > 0xFFFF && (len & 0xFFFF) == 0x97DE; otherwise it returns 0. The same package even ships a readable C reference, huntress_arena_length_accepts(edi=len, si=nar

Documented artifact:
Java_com_huntress_mobile_d16_..._JNIBoundary_nativeShare:
  cmp   ecx, 0xffff        ; ecx = the Java int `len`
  jle   .return_zero       ; len must be > 0xFFFF
  movzx esi, cx            ; narrow to the low 16 bits
  cmp   esi, 0x97de
  jne   .return_zero       ; the narrowed value must equal 0x97DE
  mov   rax, rdx           ; rdx = the long `a`
  movabs rcx, 0x...; xor; shr; xor; rol; add; imul; imul; imul   ; hash(a)
  ret
.return_zero:
  xor   eax, eax
  ret

**Expected:** "Java int length narrows to an unsigned native 16-bit boundary before authorization"

**Fallback:** if you emulate nativeShare as straight-line code, or you fail to pass len into the native function at all, the gate is never taken, nativeShare returns 0, and the chain finalizes to the denied code (variant-specific ANS-F103392C53DDD810).

### analysis: 3d. Set 7 (d19) — the reflection chain

Set 7 is pure dex but resolves its next step through Java reflection. The dex strings make it plain: Ljava/lang/Class;, forName, getDeclaredMethod, Ljava/lang/reflect/Method;, invoke, the fully-qualified com.huntress.mobile.d19.….Maze, and routeMazee3. The chain computes a decimal method index, builds a name "m" + idx, resolves Class.forName(...).getDeclaredMethod(name, long.class), and invokes it: Two things defeat a naive interpreter here. First, it needs a reflection framework (forName/getDec

Documented artifact:
idx    = ReflectionMaze.dispatch(acc)
name   = "m" + idx                                   # StringBuilder "m" + append(int)
method = Class.forName("…Maze").getDeclaredMethod(name, long.class)
acc    = ((Long) method.invoke(null, Long.valueOf(acc))).longValue()

### analysis: 8. Reproduce offline

Work on a copy; never run a tool in place on a saved attempt (tools/run.py rewrites the folder). Use .venv/bin/python. To confirm the two live-fix readers directly, load each hard delivery and call the shipped reader and the patch: All ANS-… codes above are variant-specific to our saved deliveries; a fresh variant recomputes different codes from its own bytes, which is why every reader derives the code and never hardcodes it. The 32-hex Game Master flag values and the token are deliberately omit

```bash
cd ~/huntress-ctf
ROOT=challenges/day-25/mobile-android-day-25-integrity-signals

# 1) The base, by hand (codec hex)
.venv/bin/python -I -c '
import zipfile, json
d = json.loads(zipfile.ZipFile("'"$ROOT"'/artifact/integrity_signals.apk").read("assets/huntress_puzzle.json"))
print(d["codec"], "->", bytes.fromhex(d["data"]).decode())'      # ANS-1333EAAB62D23DAB

# 2) Replay the whole Mastery on a /tmp copy (shipped solver + day_patch)
rm -rf /tmp/d25 && mkdir -p /tmp/d25
cp -R "$ROOT/mastery" /tmp/d25/mastery
.venv/bin/python -I tools/preflight.py --replay /tmp/d25/mastery \
    --solver solvers/mobile-android/codec_search.py
# -> answered 9, missing [], unsure [], equals_key true, repeats_rejected [], ~0.9 s

# 3) Disassemble the set-6 native boundary (gate: len>0xFFFF && (len&0xFFFF)==0x97DE)
.venv/bin/python -I - <<'PY'
import sys, zipfile
sys.path[:0] = ["solvers/mobile-android", "solvers/common"]
import dex_chain_codec as dcc
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
apk = "challenges/day-25/mobile-android-day-25-integrity-signals/mastery/artifact/delivery-06/integrity_signals_mastery_06.apk"
so = zipfile.ZipFile(apk).read("lib/x86_64/libarena.so")
md = Cs(CS_ARCH_X86, CS_MODE_64)
for sym, (mach, code) in dcc._parse_so(so).items():
    if "nativeShare" in sym:
        for ins in md.disasm(bytes(code), 0):
            print("%04x %-7s %s" % (ins.address, ins.mnemonic, ins.op_str))
PY
```

### analysis: 8. Reproduce offline (command 2)

Work on a copy; never run a tool in place on a saved attempt (tools/run.py rewrites the folder). Use .venv/bin/python. To confirm the two live-fix readers directly, load each hard delivery and call the shipped reader and the patch: All ANS-… codes above are variant-specific to our saved deliveries; a fresh variant recomputes different codes from its own bytes, which is why every reader derives the code and never hardcodes it. The 32-hex Game Master flag values and the token are deliberately omit

```bash
.venv/bin/python -I - <<'PY'
import sys, zipfile
sys.path[:0] = ["solvers/mobile-android", "solvers/common"]
import dex_chain_codec as dcc, day_patch
base = "challenges/day-25/mobile-android-day-25-integrity-signals/mastery/artifact"
q = {"id": "answer", "answer_format": {"kind": "pattern", "syntax": "ANS- ... 16 uppercase hex"}}
for n in (6, 7):
    apk = f"{base}/delivery-0{n}/integrity_signals_mastery_0{n}.apk"
    files = {m: zipfile.ZipFile(apk).read(m) for m in zipfile.ZipFile(apk).namelist()}
    ctx = {"set": n, "delivery": open(apk, "rb").read()}
    print(f"set{n}: shipped={dcc.answer(q, files, ctx)!r}  day_patch={day_patch.answer(q, files, ctx)!r}")
# set6: shipped=None  day_patch='ANS-033F4824BA0FDC95'   (gate PASS, forged/authorized)
# set7: shipped=None  day_patch='ANS-4C20113E77DD978C'   (reflection chain)
PY
```

## Lessons Learned

- The base is a decoy for the difficulty. A trivial hex base (solved in ~1.8 s) sat in front of a Mastery that needed a branch-capable x86-64 emulator and a reflection framework. Don't read the base codec as the day's difficulty.
- Multi-argument native calls. The single biggest time sink was set 6: the shipped _invoke only passed arg0 (rdx), so the native len argument (the 2nd Java param, which must land in ecx) was simply absent, and the gate could never pass. The fix was a shorty-aware SysV register mapping (a wide type con
- Emulate branches faithfully or decline. The first set-6 reader produced a confident-looking code that was wrong — it cost a rejected submission and a second resume. The design rule held: the shipped reader *declined* rather than emit the gate-0 code, which is why only two sets were ever open, not se
- What to check first next time: (1) is the codec analysis/payload-less? then it's a dex chain; (2) does any delivery ship a .so or name forName/getDeclaredMethod/invoke in its dex strings? those are the sets that will decline; (3) read the dex theme string — here it named the exact boundary mechanism

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-25/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-25/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
