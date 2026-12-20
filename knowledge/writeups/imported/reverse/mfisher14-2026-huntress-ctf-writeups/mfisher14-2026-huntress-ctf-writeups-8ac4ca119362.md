# Day 26 — Binary Reverse Engineering: "Crash Course" (crash-triage)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-19F49CEBB06EB299`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-26/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-26/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Unknown
**Difficulty:** 

## Description

Every question text opens with *"In evidence.zip, Use all d26-- members in ZIP central-directory order."* The 12 d26 ids, grouped by what they ask: Container identity (2) d26_artifact_sha256_1 — pattern, 64 lowercase hex: SHA-256 of d26-- member 1 in central-directory order. d26_analysis_format — enum {elf, pe, pe_cli, jar, wasm, neko_bytecode}: classify the final bytes → jar. HCFG config (6) — all share the same long recipe: *"Parse the primary JAR classfile constant pool; for Base64-alphabet UTF-8 constants of at least 80 characters, Base64-decode and accept the first CRC32-valid HCFG JSON record. … bytes 0..3 ASCII HCFG, byte 4 version, byte 5 XOR key, bytes 6..7 LE payload length, bytes 8..11 LE CRC32 of the decoded payload, payload at byte 12. XOR every payload byte with the key, verify CRC32, parse UTF-8 JSON."* Then one field each: d26_analysis_config_campaign, _config_domain, _co

## Concept

Every question text opens with *"In evidence.zip, Use all d26-- members in ZIP central-directory order."* The 12 d26 ids, grouped by what they ask: Container identity (2) d26_artifact_sha256_1 — pattern, 64 lowercase hex: SHA-256 of d26-- member 1 in central-directory order. d26_analysis_format — enum {elf, pe, pe_cli, jar, wasm, neko_bytecode}: classify the final bytes → jar. HCFG config (6) — all share the same long recipe: *"Parse the primary JAR classfile constant pool; for Base64-alphabet UTF-8 constants of at least 80 characters, Base64-decode and accept the first CRC32-valid HCFG JSON record. … bytes 0..3 ASCII HCFG, byte 4 version, byte 5 XOR key, bytes 6..7 LE payload length, bytes 8..11 LE CRC32 of the decoded payload, payload at byte 12. XOR every payload byte with the key, verify CRC32, parse UTF-8 JSON."* Then one field each: d26_analysis_config_campaign, _config_domain, _co

## Objective

Reproduce the documented solution for Day 26 — Binary Reverse Engineering: "Crash Course" (crash-triage) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. What the lane is and what changed on Day 26
- 2. The task: questions and formats
- 3. The solve path by hand
- 3. The solve path by hand (command 2)

## Tools

python, strings, file

## Phases

### analysis: 1. What the lane is and what changed on Day 26

The Binary lane is cumulative: every day the one delivery, evidence.zip, carries one sample per day so far, and the base attempt asks the same 12 questions of each day's sample. On Day 26 that is 26 samples × 12 questions = 312 questions (ids d01_* … d26_*), delivered as an AES-encrypted ZIP (evidence.zip, password infected; 35 MB because it also holds the 67 MB-ish older samples). Our tooling reads the members through pyzipper; the per-member bytes are what each question is scored against. Ever

**Expected:** META-INF/  META-INF/MANIFEST.MF  Day26Variant000$_main_closure1.class  Day26Variant000.class  crash/trace.json

### analysis: 2. The task: questions and formats

Every question text opens with *"In evidence.zip, Use all d26-- members in ZIP central-directory order."* The 12 d26 ids, grouped by what they ask: Container identity (2) d26_artifact_sha256_1 — pattern, 64 lowercase hex: SHA-256 of d26-- member 1 in central-directory order. d26_analysis_format — enum {elf, pe, pe_cli, jar, wasm, neko_bytecode}: classify the final bytes → jar. HCFG config (6) — all share the same long recipe: *"Parse the primary JAR classfile constant pool; for Base64-alphabet U

**Expected:** {"schema":"huntress.synthetic_crash.v1","kind":"IllegalStateException","frames":["stageThree","stageTwo","stageOne"]}

### exploitation: 3. The solve path by hand

Work from the saved bytes. The d26 jar is already extracted at challenges/day-26/…-crash-triage/members/d26--sample.jar (if you only have evidence.zip, open it with pyzipper using the password infected and pull the d26--sample.jar entry). (a) Member 1 SHA-256 and format. "d26-- members in ZIP central-directory order" means the entries of evidence.zip whose names begin with d26--; there is exactly one, the jar, so member 1 is the jar. (b) The HCFG config. The config is not a loose file; it is a l

```bash
sha256sum d26--sample.jar          # -> cb614301…f42d05 (d26_artifact_sha256_1)
unzip -l d26--sample.jar           # classfiles + META-INF -> a ZIP/JAR with classfiles => format = jar
```

**Expected:** shows the key equals the low byte of 0x11 + 0x10*26 (which is 0x1b1), i.

### exploitation: 3. The solve path by hand (command 2)

Work from the saved bytes. The d26 jar is already extracted at challenges/day-26/…-crash-triage/members/d26--sample.jar (if you only have evidence.zip, open it with pyzipper using the password infected and pull the d26--sample.jar entry). (a) Member 1 SHA-256 and format. "d26-- members in ZIP central-directory order" means the entries of evidence.zip whose names begin with d26--; there is exactly one, the jar, so member 1 is the jar. (b) The HCFG config. The config is not a loose file; it is a l

```python
import zipfile, struct, base64, zlib, json, re
zf = zipfile.ZipFile("d26--sample.jar")
cb = zf.read("Day26Variant000.class")              # primary classfile = manifest Main-Class
off = 10                                            # past magic(4) minor(2) major(2) cp_count(2)
cpc = struct.unpack_from(">H", cb, 8)[0]; utf = []; i = 1
while i H", cb, off)[0]; off += 2
        utf.append(cb[off:off+n].decode("utf-8","replace")); off += n
    elif tag in (7,8,16,19,20): off += 2
    elif tag == 15: off += 3
    elif tag in (3,4,9,10,11,12,17,18): off += 4
    elif tag in (5,6): off += 8; i += 1              # Long/Double take two slots
    i += 1
for s in utf:
    if len(s) >= 80 and re.fullmatch(r"[A-Za-z0-9+/]+={0,2}", s):
        raw = base64.b64decode(s)
        if raw[:4] == b"HCFG":
            ver, key = raw[4], raw[5]
            plen = struct.unpack_from("<H", raw, 6)[0]
            crc  = struct.unpack_from("<I", raw, 8)[0]
            pay  = bytes(b ^ key for b in raw[12:12+plen])
            assert zlib.crc32(pay) & 0xffffffff == crc
            cfg = json.loads(pay.decode("utf-8"))
            print(ver, hex(key), hex(crc), cfg)
```

**Expected:** shows the key equals the low byte of 0x11 + 0x10*26 (which is 0x1b1), i.

### exploitation: 3. The solve path by hand (command 3)

Work from the saved bytes. The d26 jar is already extracted at challenges/day-26/…-crash-triage/members/d26--sample.jar (if you only have evidence.zip, open it with pyzipper using the password infected and pull the d26--sample.jar entry). (a) Member 1 SHA-256 and format. "d26-- members in ZIP central-directory order" means the entries of evidence.zip whose names begin with d26--; there is exactly one, the jar, so member 1 is the jar. (b) The HCFG config. The config is not a loose file; it is a l

```bash
python3 -c "import json;print(json.load(open('crash/trace.json'))['frames'][0])"   # -> stageThree
```

**Expected:** shows the key equals the low byte of 0x11 + 0x10*26 (which is 0x1b1), i.

### analysis: 8. Reproduce offline

Work on a copy — tools/preflight.py/run.py rewrite files inside the attempt folder. Use ~/huntress-ctf/.venv/bin/python. To decode the HCFG config from the jar by hand, run the Python in §3(b) against $SRC/members/d26--sample.jar. crash/trace.json is also extracted at $SRC/members/crash/trace.json.

```bash
cd ~/huntress-ctf
SRC=challenges/day-26/binary-reverse-engineering-day-26-crash-triage

# 1) Sanity-check the crash reader directly on the saved jar bytes:
.venv/bin/python -I solvers/binary/fields_d26.py "$SRC/members/d26--sample.jar"
#   frames: ['stageThree', 'stageTwo', 'stageOne']
#   main-class entry: Day26Variant000.class
#   methods: ['$getLookup', '$getStaticMetaClass', '', 'getEncodedConfig',
#             'getMetaClass', 'main', 'setMetaClass', 'stageOne', 'stageThree', 'stageTwo']
#   match: True

# 2) Replay the whole saved base (all 312 ids) on a copy, no Game Master call.
#    preflight needs a day-NN// path, so copy under one:
ROOT=$(mktemp -d)/day-26
mkdir -p "$ROOT"
cp -R "$SRC" "$ROOT/"
.venv/bin/python -I tools/preflight.py --replay "$ROOT/binary-reverse-engineering-day-26-crash-triage"
#   -> "equals_key": true, "answered": 312, "missing": [], "unsure": []
#      solver_stderr ends: [generic d26] answers: 12 plain, 0 unsure, 0 unanswered of 12

# 3) Replay the timed variants the same way. Step 2's `cp -R` already placed the
#    time_trial/ and mastery/ sub-attempts under the copy, so just replay each:
.venv/bin/python -I tools/preflight.py --replay \
  "$ROOT/binary-reverse-engineering-day-26-crash-triage/time_trial"   # -> equals_key true, 312 answered
.venv/bin/python -I tools/preflight.py --replay \
  "$ROOT/binary-reverse-engineering-day-26-crash-triage/mastery"      # -> equals_key true, 3120 answered (10 sets)
```

## Lessons Learned

- The opener cannot answer a brand-new field word. At 09:00:09 the opener banked 310 of 312 as one accepted
- Don't trust the proposer's "whole value" guess for a "first element" question. The proposer ranked the
- Check the primary-classfile definition first. With two classfiles in a Groovy jar (the main class and a
- Gate timeouts are load, not logic. The 75 s gate timeout was CPU contention from concurrent regression and

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-26/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-26/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
