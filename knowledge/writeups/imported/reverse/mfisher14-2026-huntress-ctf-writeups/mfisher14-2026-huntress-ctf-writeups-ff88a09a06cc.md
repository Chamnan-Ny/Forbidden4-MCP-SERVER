# Day 29 Binary — " Fraternal Twins" (variant diffing)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-184BE9CBDF23F889`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-29/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-29/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (verbatim): Two binaries, same source, different compiler moods. Diff the variants, account for every optimization, and prove they're semantically the same program. What is delivered. One evidence.zip (AES, password infected). Like every Binary day it is cumulative: it carries the samples of all 29 days, each namespaced dNN--. The Day-29 contribution is two ELF members of one program at two optimization levels, listed in ZIP central-directory order: 1. d29--sample-O0.elf — the unoptimized build 2. d29--sample-O3.elf — the optimized build Both are ELF 64-bit LSB x86-64 (e_machine 62), both are exactly 43 931 bytes, and on this variant they differ in only 12 bytes (section 2). Each build carries the lane's standard HCFG config record near the end of the file. The questions. The attempt has 406 ids — 29 days × 14 questions. The 14 Day-29 ids (d29_*) fall into five groups: The config

## Concept

Prompt (verbatim): Two binaries, same source, different compiler moods. Diff the variants, account for every optimization, and prove they're semantically the same program. What is delivered. One evidence.zip (AES, password infected). Like every Binary day it is cumulative: it carries the samples of all 29 days, each namespaced dNN--. The Day-29 contribution is two ELF members of one program at two optimization levels, listed in ZIP central-directory order: 1. d29--sample-O0.elf — the unoptimized build 2. d29--sample-O3.elf — the optimized build Both are ELF 64-bit LSB x86-64 (e_machine 62), both are exactly 43 931 bytes, and on this variant they differ in only 12 bytes (section 2). Each build carries the lane's standard HCFG config record near the end of the file. The questions. The attempt has 406 ids — 29 days × 14 questions. The 14 Day-29 ids (d29_*) fall into five groups: The config

## Objective

Reproduce the documented solution for Day 29 Binary — " Fraternal Twins" (variant diffing) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)
- 4. Time Trial and Mastery

## Tools

python, strings, file

## Phases

### exploitation: 2. The solve path by hand

Work from the saved bytes; make no Game Master request. (a) Extract the archive. The members are already extracted under the attempt's members/ directory, but from the delivery you would do: The order z.namelist() returns is the central-directory order the questions mean, so member 1 is d29--sample-O0.elf and member 2 is d29--sample-O3.elf. (b) The two hashes are just SHA-256 over each member's exact bytes: (c) Format and machine. file (or the first four bytes \x7fELF) classifies each build as e

```python
import pyzipper
with pyzipper.AESZipFile("artifact/evidence.zip") as z:
    z.setpassword(b"infected")
    names = [n for n in z.namelist() if "d29--" in n]
    print(names)                       # ['d29--sample-O0.elf', 'd29--sample-O3.elf']
    o0 = z.read("d29--sample-O0.elf")
    o3 = z.read("d29--sample-O3.elf")
```

**Expected:** $ shasum -a 256 d29--sample-O0.elf d29--sample-O3.elf
1a13ecc77afe95575bdd5bd3dbb6d73c0f54815b6cd579f05dc7cf95bee00690  d29--sample-O0.elf   # member 1 (variant-specific)
1b6435084b335ddbca8e93be4f55489bd3fd5ac08cc691e54072bf4c171e95a6  d29--sample-O3.elf   # member 2 (variant-specific)

### exploitation: 2. The solve path by hand (command 2)

Work from the saved bytes; make no Game Master request. (a) Extract the archive. The members are already extracted under the attempt's members/ directory, but from the delivery you would do: The order z.namelist() returns is the central-directory order the questions mean, so member 1 is d29--sample-O0.elf and member 2 is d29--sample-O3.elf. (b) The two hashes are just SHA-256 over each member's exact bytes: (c) Format and machine. file (or the first four bytes \x7fELF) classifies each build as e

```python
import struct
def e_machine(b):            # offset 18, u16 LE for a 64-bit LSB ELF
    return struct.unpack_from("<H", b, 18)[0]
print(e_machine(o0), e_machine(o3))    # 62  62   (x86-64)
```

**Expected:** $ shasum -a 256 d29--sample-O0.elf d29--sample-O3.elf
1a13ecc77afe95575bdd5bd3dbb6d73c0f54815b6cd579f05dc7cf95bee00690  d29--sample-O0.elf   # member 1 (variant-specific)
1b6435084b335ddbca8e93be4f55489bd3fd5ac08cc691e54072bf4c171e95a6  d29--sample-O3.elf   # member 2 (variant-specific)

### exploitation: 2. The solve path by hand (command 3)

Work from the saved bytes; make no Game Master request. (a) Extract the archive. The members are already extracted under the attempt's members/ directory, but from the delivery you would do: The order z.namelist() returns is the central-directory order the questions mean, so member 1 is d29--sample-O0.elf and member 2 is d29--sample-O3.elf. (b) The two hashes are just SHA-256 over each member's exact bytes: (c) Format and machine. file (or the first four bytes \x7fELF) classifies each build as e

```python
import struct, zlib, json
def hcfg(b):
    i = b.rfind(b"HCFG")
    while i != -1:
        ver, key = b[i+4], b[i+5]
        n   = struct.unpack_from("<H", b, i+6)[0]
        crc = struct.unpack_from("<I", b, i+8)[0]
        payload = bytes(c ^ key for c in b[i+12:i+12+n])
        if zlib.crc32(payload) & 0xffffffff == crc:
            return json.loads(payload.decode("utf-8"))
        i = b.rfind(b"HCFG", 0, i)
    return None
cfg = hcfg(o3)
```

**Expected:** $ shasum -a 256 d29--sample-O0.elf d29--sample-O3.elf
1a13ecc77afe95575bdd5bd3dbb6d73c0f54815b6cd579f05dc7cf95bee00690  d29--sample-O0.elf   # member 1 (variant-specific)
1b6435084b335ddbca8e93be4f55489bd3fd5ac08cc691e54072bf4c171e95a6  d29--sample-O3.elf   # member 2 (variant-specific)

### analysis: 4. Time Trial and Mastery

What is the same across variants. tools/qdiff.py compared each timed contract to the base: 406 ids shared, 0 changed text or format, 0 new, 0 gone. The timed variants asked exactly the same questions as the base; nothing new appeared only under a clock. Each variant ships its own evidence.zip, so the two twin builds (and the BR29-xxx config values) are variant-specific, but the structure is identical. How the modes map to deliveries. The base and Time Trial each have one delivery. The Mastery ha

Documented artifact:
at=2.99  ALL (398 confident)                 accepted  remaining 8
at=3.40  d29_analysis_optimized_format        accepted  remaining 7
 …       (one probe per proposer field)
at=7.11  d29_analysis_optimized_config_url     CORRECT

### analysis: 4. Time Trial and Mastery (command 2)

What is the same across variants. tools/qdiff.py compared each timed contract to the base: 406 ids shared, 0 changed text or format, 0 new, 0 gone. The timed variants asked exactly the same questions as the base; nothing new appeared only under a clock. Each variant ships its own evidence.zip, so the two twin builds (and the BR29-xxx config values) are variant-specific, but the structure is identical. How the modes map to deliveries. The base and Time Trial each have one delivery. The Mastery ha

Documented artifact:
at=9.86   ALL (5174 confident)                accepted  remaining 104   # = 8 proposer fields × 13 sets
at=13.05  optimized_format   (1 id)           accepted                  # learn the name on one set…
at=13.94  optimized_format   (12 ids)         accepted                  # …then batch the other 12 sets
 …        (1-then-12 for each of the 8 fields)
at=22.66  optimized_config_url (12 ids)       CORRECT

### analysis: 7. Reproduce offline

Work on a copy — never run tools/run.py (even --offline) in place, because it rewrites files inside the saved attempt. tools/preflight.py --replay makes no Game Master request. The same --replay on "$TMP/base/time_trial" and "$TMP/base/mastery" (copied the same way) reproduces their keys too. To re-extract the members from the delivery instead of using members/, open artifact/evidence.zip with pyzipper and the password infected (snippet in section 2).

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
SRC=challenges/day-29/binary-reverse-engineering-day-29-variant-diffing

# 1. copy the saved attempt tree out of the repo
TMP=/tmp/d29-binary-repro
rm -rf "$TMP" && mkdir -p "$TMP"
cp -R "$SRC" "$TMP/base"

# 2. dump the HCFG config of each twin straight from the solver (no GM request)
$PY -I solvers/binary/d29.py \
    "$TMP/base/members/d29--sample-O0.elf" \
    "$TMP/base/members/d29--sample-O3.elf"

# 3. see the 12-byte diff that is the whole "optimization"
cmp -l "$TMP/base/members/d29--sample-O0.elf" "$TMP/base/members/d29--sample-O3.elf"

# 4. replay the full base and confirm it reproduces the key cold
$PY -I tools/preflight.py --replay "$TMP/base" --solver solvers/binary/evidence.py \
  | $PY -I -c "import sys,json; d=json.load(sys.stdin); print('equals_key:', d['equals_key'])"
# -> equals_key: True
```

## Lessons Learned

- The whole adaptation cost of the day was the eight ids generic left None because the build words
- Do not let a decoy twin set a common field. The four plain config_* ids require the builds to agree
- What to check first next time a day ships two builds of one program with build-word ids: map the build

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-29/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-29/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
