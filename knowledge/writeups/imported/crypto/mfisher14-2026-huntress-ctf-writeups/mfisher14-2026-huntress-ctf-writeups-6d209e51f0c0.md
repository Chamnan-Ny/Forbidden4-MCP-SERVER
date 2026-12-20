# JNI Boundary — Day 16, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C65D283B0449AFFC`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-16/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-16/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same in every mode): *"Identify a Java-to-native type or length assumption that changes backend authorization."* Question. Each APK has exactly one question. In the base and the Time Trial its id is answer; in the Mastery the ids are set1.answer to set5.answer. The text varies only in the case id and package: For case MOB-16-6B50835383 in package com.huntress.mobile.d16.v6b5083538392: Identify a Java-to-native type or length assumption that changes backend authorization. Submit only the exact backend answer code returned for this case. Answer format (attempt.json): kind pattern, syntax ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text, normalization exact. Delivered (base). One APK, jni_boundary.apk, SHA-256 f5de03f0…7164 (variant-specific). It has seven members, the same layout as Day 15: tools/qdiff.py (drift.md) compared it with Da

## Concept

Prompt (the same in every mode): *"Identify a Java-to-native type or length assumption that changes backend authorization."* Question. Each APK has exactly one question. In the base and the Time Trial its id is answer; in the Mastery the ids are set1.answer to set5.answer. The text varies only in the case id and package: For case MOB-16-6B50835383 in package com.huntress.mobile.d16.v6b5083538392: Identify a Java-to-native type or length assumption that changes backend authorization. Submit only the exact backend answer code returned for this case. Answer format (attempt.json): kind pattern, syntax ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text, normalization exact. Delivered (base). One APK, jni_boundary.apk, SHA-256 f5de03f0…7164 (variant-specific). It has seven members, the same layout as Day 15: tools/qdiff.py (drift.md) compared it with Da

## Objective

Reproduce the documented solution for JNI Boundary — Day 16, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The task
- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)

## Tools

python, strings, file

## Phases

### analysis: 2. The task

Prompt (the same in every mode): *"Identify a Java-to-native type or length assumption that changes backend authorization."* Question. Each APK has exactly one question. In the base and the Time Trial its id is answer; in the Mastery the ids are set1.answer to set5.answer. The text varies only in the case id and package: For case MOB-16-6B50835383 in package com.huntress.mobile.d16.v6b5083538392: Identify a Java-to-native type or length assumption that changes backend authorization. Submit only

```text
AndroidManifest.xml            3492
assets/huntress_puzzle.json      94
classes.dex                    2584
lib/x86_64/libarena.so        13648
META-INF/FIXTURE-.SF, FIXTURE-.RSA, MANIFEST.MF
```

**Expected:** returned for this case.

### exploitation: 3. The solve path by hand

The lane has kept one convention all event: the answer is in assets/huntress_puzzle.json, behind a codec the document names. Work on a copy: The base document (variant-specific values): Step 1: the codec is native, Day 15's codec again. It means the answer is the code the APK's native library holds. The document's data has a copy of that code in clear. The judge accepted the route on Day 15 (section 6), so the next step is to check the library: There is exactly one code in the library, and it ma

```bash
mkdir -p /tmp/m16w/day-16
cp -R challenges/day-16/mobile-android-day-16-jni-boundary /tmp/m16w/day-16/
A=/tmp/m16w/day-16/mobile-android-day-16-jni-boundary
mkdir /tmp/m16w/base && cd /tmp/m16w/base && unzip -q $A/artifact/jni_boundary.apk
python3 -m json.tool assets/huntress_puzzle.json
```

**Expected:** {"schema": "huntress.mobile.puzzle.v1", "day": 16, "codec": "native", "data": "ANS-901682D7DCA93404"}

### exploitation: 3. The solve path by hand (command 2)

The lane has kept one convention all event: the answer is in assets/huntress_puzzle.json, behind a codec the document names. Work on a copy: The base document (variant-specific values): Step 1: the codec is native, Day 15's codec again. It means the answer is the code the APK's native library holds. The document's data has a copy of that code in clear. The judge accepted the route on Day 15 (section 6), so the next step is to check the library: There is exactly one code in the library, and it ma

```bash
strings -n 6 lib/x86_64/libarena.so | grep -E '^ANS-[0-9A-F]{16}$'
# ANS-901682D7DCA93404
```

**Expected:** {"schema": "huntress.mobile.puzzle.v1", "day": 16, "codec": "native", "data": "ANS-901682D7DCA93404"}

### exploitation: 3. The solve path by hand (command 3)

The lane has kept one convention all event: the answer is in assets/huntress_puzzle.json, behind a codec the document names. Work on a copy: The base document (variant-specific values): Step 1: the codec is native, Day 15's codec again. It means the answer is the code the APK's native library holds. The document's data has a copy of that code in clear. The judge accepted the route on Day 15 (section 6), so the next step is to check the library: There is exactly one code in the library, and it ma

```bash
mkdir /tmp/m16w/tt && cd /tmp/m16w/tt && unzip -q $A/time_trial/artifact/jni_boundary_time_trial.apk
~/huntress-ctf/.venv/bin/python -I - lib/x86_64/libarena.so <<'EOF'
import sys, capstone
from elftools.elf.elffile import ELFFile
elf = ELFFile(open(sys.argv[1], "rb"))
for s in elf.get_section_by_name(".dynsym").iter_symbols():
    if s.name:
        print(hex(s["st_value"]), s["st_size"], s.name)
ro = elf.get_section_by_name(".rodata")
print(".rodata at", hex(ro["sh_addr"]), ro.data())
text = elf.get_section_by_name(".text")
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
for i in md.disasm(text.data(), text["sh_addr"]):
    print(hex(i.address), i.mnemonic, i.op_str)
EOF
```

**Expected:** {"schema": "huntress.mobile.puzzle.v1", "day": 16, "codec": "native", "data": "ANS-901682D7DCA93404"}

### analysis: 8. Reproduce offline

Work only on a copy. tools/run.py --offline writes into the attempt folder it is given. The copy must sit under a day-NN// path. Otherwise preflight.py --replay asks for solver PATH. All of these were run on a copy for this write-up. Each replay matched its key.json, and run.py --offline printed offline replay: no Game Master call was made.

```bash
cd ~/huntress-ctf
mkdir -p /tmp/m16w/day-16
cp -R challenges/day-16/mobile-android-day-16-jni-boundary /tmp/m16w/day-16/
A=/tmp/m16w/day-16/mobile-android-day-16-jni-boundary

# Replay each saved attempt against its key.json (no Game Master request)
.venv/bin/python tools/preflight.py --replay $A              # base: equals_key true, 1 answered
.venv/bin/python tools/preflight.py --replay $A/time_trial   # equals_key true
.venv/bin/python tools/preflight.py --replay $A/mastery      # equals_key true, 5 answered, ~0.003 s

# The runner's own offline replay of the Mastery (writes answers.dry-run.json in the copy)
.venv/bin/python tools/run.py mobile-android-day-16-jni-boundary/mastery \
    solvers/mobile-android/codec_search.py --offline $A/mastery

# The native reader by itself
cd solvers/mobile-android && ../../.venv/bin/python -c "
import zipfile, apk_resources
z = zipfile.ZipFile('$A/artifact/jni_boundary.apk')
print(apk_resources.native_secret([z.read(n) for n in z.namelist() if n.endswith('.so')]))"
```

## Lessons Learned

- No time was lost on this lane. No day_patch.py was written (notes.md), the handoff's owner stayed
- The forecast was wrong, and that cost nothing. The Day 15 retro (docs/retro/day-15/retro.md) and the Day 16
- Base and timed variants can differ in shape. The Day 16 base library had no JNI export. Only the timed
- Check first next time: the document's codec. If it is native, run strings on lib/*/*.so for

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-16/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-16/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
