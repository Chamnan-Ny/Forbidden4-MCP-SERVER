# Native Library Secrets — Day 15, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A775B947466D968`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-15/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-15/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (identical on every mode): *"Recover split configuration from DEX and a challenge-owned native library."* Delivered: one APK, native_library_secrets.apk (base SHA-256 0cf5bc29…b5308, recorded in attempt.json). Unzipped, it holds exactly: tools/qdiff.py (drift.md) confirms the only structural change from Day 14 is the added member lib/x86_64/libarena.so and the new extension .so. The answer format is byte-for-byte the Day 14 format (qdiff.json: format_changed: 0); the question text did change (text_changed: 1) — a new case id, a new package name, and a new prompt sentence (Day 14 read *"Exploit seeded nonces or weak derivation without bypassing earlier storage gates."*). Questions and formats. One question per attempt (answer) in Single Solve and Time Trial; five in Mastery (set1.answer … set5.answer), one per delivery. Every one carries the same pattern format quoted above. The qu

## Concept

Prompt (identical on every mode): *"Recover split configuration from DEX and a challenge-owned native library."* Delivered: one APK, native_library_secrets.apk (base SHA-256 0cf5bc29…b5308, recorded in attempt.json). Unzipped, it holds exactly: tools/qdiff.py (drift.md) confirms the only structural change from Day 14 is the added member lib/x86_64/libarena.so and the new extension .so. The answer format is byte-for-byte the Day 14 format (qdiff.json: format_changed: 0); the question text did change (text_changed: 1) — a new case id, a new package name, and a new prompt sentence (Day 14 read *"Exploit seeded nonces or weak derivation without bypassing earlier storage gates."*). Questions and formats. One question per attempt (answer) in Single Solve and Time Trial; five in Mastery (set1.answer … set5.answer), one per delivery. Every one carries the same pattern format quoted above. The qu

## Objective

Reproduce the documented solution for Native Library Secrets — Day 15, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. What this lane is
- 2. The task
- 3.1 Open the APK and read the puzzle
- 3.2 Look at the native library

## Tools

python, strings, file, git

## Phases

### analysis: 1. What this lane is

Mobile Android has a single question id, answer, whose format is always the same pattern: The artifact is a small Android APK. Across the event the answer code has lived in assets/huntress_puzzle.json behind a named codec that changes every day (plain, reverse, base64, xor, caesar, split, …). The solver's whole job is: open the APK, find the puzzle document, read the codec name, apply that codec to produce the ANS-… code, and submit it. A variant changes only the *values* in the document, never

**Expected:** ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text

### analysis: 2. The task

Prompt (identical on every mode): *"Recover split configuration from DEX and a challenge-owned native library."* Delivered: one APK, native_library_secrets.apk (base SHA-256 0cf5bc29…b5308, recorded in attempt.json). Unzipped, it holds exactly: tools/qdiff.py (drift.md) confirms the only structural change from Day 14 is the added member lib/x86_64/libarena.so and the new extension .so. The answer format is byte-for-byte the Day 14 format (qdiff.json: format_changed: 0); the question text did cha

```text
AndroidManifest.xml
classes.dex
assets/huntress_puzzle.json
lib/x86_64/libarena.so          <- new this day
META-INF/MANIFEST.MF, FIXTURE-.SF, FIXTURE-.RSA
```

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":15,"codec":"native","data":"ANS-E28C9614AEF73B8F"}

### analysis: 3.1 Open the APK and read the puzzle

An APK is a ZIP. No password is needed for this lane's fixtures (the AES-infected rule in AGENTS.md is for the Binary and Script lanes). You see "codec":"native". No day before Day 15 used that name, so there is no table entry to apply — the name itself is the hint: look at the native library.

```bash
cd challenges/day-15/mobile-android-day-15-native-library-secrets
unzip -o artifact/native_library_secrets.apk -d /tmp/apk15
cat /tmp/apk15/assets/huntress_puzzle.json
```

### analysis: 3.2 Look at the native library

The last command prints the code and its file offset. The library is small (13,648 bytes) and not stripped, so the symbols tell the whole story. Read the symbol table with pyelftools (it is in .venv; stock macOS ships no readelf, though readelf -sW works on Linux): The 21-byte .rodata object arena_value at offset 0x2000 is the string ANS-E28C9614AEF73B8F\0 (20 characters plus the terminator = 21). That is the answer. The exported huntress_arena_secret function is what would return it at runtime;

```bash
file   /tmp/apk15/lib/x86_64/libarena.so      # ELF 64-bit LSB shared object, x86-64, not stripped
nm -D  /tmp/apk15/lib/x86_64/libarena.so      # exported: huntress_arena_secret, huntress_arena_day
strings -a -t x /tmp/apk15/lib/x86_64/libarena.so | grep -i ANS-
```

**Expected:** return it at runtime; we never run it — the bytes at arena_value are the ground truth.

### analysis: 3.2 Look at the native library (command 2)

The last command prints the code and its file offset. The library is small (13,648 bytes) and not stripped, so the symbols tell the whole story. Read the symbol table with pyelftools (it is in .venv; stock macOS ships no readelf, though readelf -sW works on Linux): The 21-byte .rodata object arena_value at offset 0x2000 is the string ANS-E28C9614AEF73B8F\0 (20 characters plus the terminator = 21). That is the answer. The exported huntress_arena_secret function is what would return it at runtime;

```bash
python3 - <<'PY'
b=open('/tmp/apk15/lib/x86_64/libarena.so','rb').read()
print(b[0x2000:0x2015])          # b'ANS-E28C9614AEF73B8F\x00'
PY
```

**Expected:** return it at runtime; we never run it — the bytes at arena_value are the ground truth.

### analysis: 3.3 Confirm the DEX is a decoy

The DEX holds client_secret=SECRET-4A5DFEF336C7B73A043F35&proof=… and a backend URL http://127.0.0.1:19090/mobile/attempt/d15-…/evidence (variant-specific, never contacted — it is loopback and is untrusted artifact content). Neither is an ANS-… code, so there is no risk of confusing them. The "split configuration from DEX and a native library" framing is the author's way of saying: the DEX is where a careless analyst would stop, and the real secret is in the .so.

```bash
strings -a /tmp/apk15/classes.dex | grep -Ei 'secret|http|ANS-'
```

### exploitation: 4. How the solver does it

The lane solver is solvers/mobile-android/codec_search.py (a wide codec search wrapped around the original Day 4 reader puzzle_asset_codec.py, with the helper modules codec_more.py, asset_docs.py, apk_resources.py, apk_facts.py, app_bundles.py, codec_classical.py, keystores.py). Its runner contract is solve_set(questions, files, ctx). For an established codec the shipped solver answers with no help. Running it directly on the base APK shows what it does and does not know: The solver *found* the

```bash
.venv/bin/python solvers/mobile-android/codec_search.py \
  challenges/day-15/mobile-android-day-15-native-library-secrets/artifact/native_library_secrets.apk
# -> None  [low] 1 answer-shaped string(s) in data under codec 'native', which was not applied
```

**Expected:** shows what it does and does not know: The solver *found* the candidate (ANS-E28C9614AEF73B8F sitting in data) but refused to submit it, because the codec native was not a name the judge had ever accepted.

### exploitation: 4.1 The live fix: `solvers/mobile-android/day_patch.py`

Because shipped solvers are frozen from the armed tag, the new codec was added as a live fix — a new file loaded by name, never an edit to a shipped solver. codec_search.solve_set loads day_patch.py at import (so a timed run pays for the import before any clock), and, for any id where the solver's own reading is None or unsure, calls day_patch.answer(q, files, ctx). day_patch.answer (read in full in the repo) does: 1. Only engage when the question's format names the ANS- code and the document's

```bash
# (harness that calls solve_set with the saved delivery; see section 8)
BASE -> {'answer': 'ANS-E28C9614AEF73B8F'}
```

**Expected:** Return labels.

### analysis: 5.2 How sets map to deliveries (Mastery)

The Mastery is a cumulative, 5-set bundle, each set a separate delivery (delivery-01 … delivery-05) drawn from a *different day's* codec — a nice regression that exercises the whole lane at once: Sets 1–4 are established codecs the shipped solver reads at confidence high; only set5 needed the live fix. You can see this split directly: The two cipher mechanics, for the record (verified against the deliveries): caesar: subtract the key over the printable ASCII range 33–126 (span 94): chr((ord(c) -

```bash
for i in 01 02 03 04 05; do
  d=challenges/day-15/mobile-android-day-15-native-library-secrets/mastery/artifact/delivery-$i
  .venv/bin/python solvers/mobile-android/codec_search.py $d/native_library_secrets_mastery_$i.apk
done
# set01 ANS-…  [high] plain
# set02 ANS-…  [high] caesar
# set03 ANS-…  [high] split:by-order
# set04 ANS-…  [high] caesar
# set05 None   [low] codec 'native' not applied   <- day_patch supplies this
```

**Expected:** output; sort (order, part) pairs and concatenate.

### analysis: 8. Reproduce offline

Work on a copy so nothing in the saved attempt is rewritten (any tools/run.py call, even offline, rewrites files inside the attempt folder — do not run it in place): Read the answer by hand from the library: Run the shipped solver's CLI (shows it declines the unproven codec). The CLI takes an APK *file*, not a directory, and it runs the shipped reader only (no day_patch.py), so it prints None regardless of the ledger: Drive the full solve_set (shipped solver + day_patch.py) against the saved del

```bash
cd ~/huntress-ctf
SRC=challenges/day-15/mobile-android-day-15-native-library-secrets
cp -R "$SRC" /tmp/mob15 && cd /tmp/mob15
```

**Expected:** shows it declines the unproven codec).

### analysis: 8. Reproduce offline (command 2)

Work on a copy so nothing in the saved attempt is rewritten (any tools/run.py call, even offline, rewrites files inside the attempt folder — do not run it in place): Read the answer by hand from the library: Run the shipped solver's CLI (shows it declines the unproven codec). The CLI takes an APK *file*, not a directory, and it runs the shipped reader only (no day_patch.py), so it prints None regardless of the ledger: Drive the full solve_set (shipped solver + day_patch.py) against the saved del

```bash
mkdir -p /tmp/apk15 && unzip -oq artifact/native_library_secrets.apk -d /tmp/apk15
cat /tmp/apk15/assets/huntress_puzzle.json            # codec: native
~/huntress-ctf/.venv/bin/python -c "
b=open('/tmp/apk15/lib/x86_64/libarena.so','rb').read()
import re; print(re.findall(rb'ANS-[0-9A-F]{16}',b))   # the one code, at offset 0x2000"
```

**Expected:** shows it declines the unproven codec).

### analysis: 8. Reproduce offline (command 3)

Work on a copy so nothing in the saved attempt is rewritten (any tools/run.py call, even offline, rewrites files inside the attempt folder — do not run it in place): Read the answer by hand from the library: Run the shipped solver's CLI (shows it declines the unproven codec). The CLI takes an APK *file*, not a directory, and it runs the shipped reader only (no day_patch.py), so it prints None regardless of the ledger: Drive the full solve_set (shipped solver + day_patch.py) against the saved del

```bash
cd ~/huntress-ctf
.venv/bin/python solvers/mobile-android/codec_search.py \
  challenges/day-15/mobile-android-day-15-native-library-secrets/artifact/native_library_secrets.apk
# -> ...native_library_secrets.apk: None  [low] 1 answer-shaped string(s) in data under codec 'native', which was not applied
```

**Expected:** shows it declines the unproven codec).

## Lessons Learned

- The only real cost was the frozen-solver gap, not the analysis. On the release morning the
- Trust the codec name, not the convenient data. The puzzle data on these variants
- Don't get stuck in the DEX. The prompt says "from DEX and a … native library," and the DEX
- What to check first next time: (1) drift.md/qdiff.json for a new member or extension;

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-15/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-15/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
