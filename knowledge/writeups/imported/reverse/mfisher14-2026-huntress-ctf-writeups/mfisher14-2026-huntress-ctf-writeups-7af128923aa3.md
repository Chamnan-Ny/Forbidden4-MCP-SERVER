# Day 24 — Binary Reverse Engineering — " Spot the Difference" (patch-diffing)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-935CC7C3FF9D0E3A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-24/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (verbatim): *"Two builds, one fix. Diff the vulnerable function against its corrected twin and pinpoint exactly what changed — then prove the old one was really broken."* The Binary lane is cumulative: each day adds one new component (dNN_*) while every earlier day's questions stay on the board. The Day 24 single-solve attempt carries 288 questions — 24 days × 12 ids — delivered as one AES-encrypted evidence.zip (password infected). tools/qdiff.py against Day 23 confirms what is actually new: 276 shared, 0 changed, 12 new, 0 gone. So only the twelve d24_* ids are real work; the other 276 are answered by the shipped per-day modules exactly as on prior days. The new component delivers two members (the only structural novelty this day — every earlier Binary day shipped one sample per day, or a sample plus a sidecar): d24--sample-vulnerable.jar d24--sample-corrected.jar Both are ordin

## Concept

Prompt (verbatim): *"Two builds, one fix. Diff the vulnerable function against its corrected twin and pinpoint exactly what changed — then prove the old one was really broken."* The Binary lane is cumulative: each day adds one new component (dNN_*) while every earlier day's questions stay on the board. The Day 24 single-solve attempt carries 288 questions — 24 days × 12 ids — delivered as one AES-encrypted evidence.zip (password infected). tools/qdiff.py against Day 23 confirms what is actually new: 276 shared, 0 changed, 12 new, 0 gone. So only the twelve d24_* ids are real work; the other 276 are answered by the shipped per-day modules exactly as on prior days. The new component delivers two members (the only structural novelty this day — every earlier Binary day shipped one sample per day, or a sample plus a sidecar): d24--sample-vulnerable.jar d24--sample-corrected.jar Both are ordin

## Objective

Reproduce the documented solution for Day 24 — Binary Reverse Engineering — " Spot the Difference" (patch-diffing) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — open the delivery and list the d24 members in central-directory order
- Step 3 — pull the HCFG record out of a classfile constant pool
- Step 3 — pull the HCFG record out of a classfile constant pool (command 2)
- 7. Reproduce offline

## Tools

python, strings, file

## Phases

### analysis: Step 1 — open the delivery and list the d24 members in central-directory order

The SHA-256 questions key on ZIP central-directory order, which is what infolist() returns (not necessarily namelist() order; here they happen to agree). Work from a copy: On our base variant this prints (variant-specific values): These are d24_artifact_sha256_1 and _2. Member 1 is the vulnerable build, member 2 the corrected one — but note the question keys on position in the central directory, not on the role word, so you take whatever order the ZIP gives.

```python
import pyzipper, hashlib
zf = pyzipper.AESZipFile('evidence.zip'); zf.setpassword(b'infected')
d24 = [i.filename for i in zf.infolist() if i.filename.startswith('d24--')]
# ['d24--sample-vulnerable.jar', 'd24--sample-corrected.jar']
for i, n in enumerate(d24, 1):
    print(i, n, hashlib.sha256(zf.read(n)).hexdigest())
```

**Expected:** 1 d24--sample-vulnerable.jar  7a4706e92da0de5d159feb649072a725102a82532134a1058e93bfc26fe7d922
2 d24--sample-corrected.jar   38723bc74faafbaba2f81ca201e5dbfb4eaf6b7efcd2e93bc214e074265a7863

### analysis: Step 3 — pull the HCFG record out of a classfile constant pool

Each jar hides one HCFG record as a Base64 string constant (≥ 80 chars) in a classfile's constant pool. Walk the constant pool, collect every CONSTANT_Utf8 (tag 1) entry, keep the ones that are pure Base64 and ≥ 80 chars, Base64-decode, and accept the first whose header checks out: Running hcfg_of on each jar on our base variant gives (variant-specific), both carried in a Scala companion classfile Day24Vulnerable000$.class / Day24Corrected000$.class, both under XOR key 0x91 with the identical CR

```python
import io, zipfile, base64, struct, zlib, json, re
B64 = re.compile(rb'^[A-Za-z0-9+/]+={0,2}$')

def utf8_consts(buf):                      # minimal Java .class constant-pool reader
    if buf[:4] != b'\xca\xfe\xba\xbe': return []
    n = struct.unpack('>H', buf[8:10])[0]; off = 10; i = 1; out = []
    while i H', buf[off:off+2])[0]; off += 2
            out.append(buf[off:off+ln]); off += ln
        elif tag in (5, 6): off += 8; i += 1      # long/double take two slots
        elif tag == 15: off += 3
        elif tag in (3,4,9,10,11,12,17,18): off += 4
        elif tag in (7,8,16,19,20): off += 2
        i += 1
    return out

def hcfg_of(jar_bytes):
    z = zipfile.ZipFile(io.BytesIO(jar_bytes))
    for name in z.namelist():
        if not name.endswith('.class'): continue
        for s in utf8_consts(z.read(name)):
            if len(s) >= 80 and B64.match(s):
                raw = base64.b64decode(s)
                if raw[:4] != b'HCFG': continue
                key = raw[5]
                ln  = struct.unpack('<H', raw[6:8])[0]
                crc = struct.unpack('<I', raw[8:12])[0]
                payload = bytes(b ^ key for b in raw[12:12+ln])
                if zlib.crc32(payload) & 0xffffffff == crc:
                    return json.loads(payload)
```

### analysis: Step 3 — pull the HCFG record out of a classfile constant pool (command 2)

Each jar hides one HCFG record as a Base64 string constant (≥ 80 chars) in a classfile's constant pool. Walk the constant pool, collect every CONSTANT_Utf8 (tag 1) entry, keep the ones that are pure Base64 and ≥ 80 chars, Base64-decode, and accept the first whose header checks out: Running hcfg_of on each jar on our base variant gives (variant-specific), both carried in a Scala companion classfile Day24Vulnerable000$.class / Day24Corrected000$.class, both under XOR key 0x91 with the identical CR

Documented artifact:
campaign = BR24-000
domain   = node-000.day24.example.invalid
mutex    = Global\HuntressBR24_000
url      = https://node-000.day24.example.invalid/api/BR24-000

### analysis: 7. Reproduce offline

All of this runs from the saved attempt with no Game Master request. Use .venv/bin/python and never run a tool in place on a saved attempt (run.py/preflight.py can rewrite files in the attempt folder) — copy to /tmp first. Verified while writing this: the hand decode in step 1–2 reproduces key.json's d24_* answers exactly (both jars share XOR key 0x91, CRC 0x2316c89d, carrier Day24{Vulnerable,Corrected}000$.class), and the replay in step 3 returns all 288 ids equal to the key with nothing unsure

```bash
cd ~/huntress-ctf
B=challenges/day-24/binary-reverse-engineering-day-24-patch-diffing

# 1. Extract the two d24 members and confirm the SHA-256 answers (central-directory order).
mkdir -p /tmp/d24 && cp "$B/artifact/evidence.zip" /tmp/d24/
.venv/bin/python -I -  member 1/2 hashes == key.json d24_artifact_sha256_1 / _2

# 2. Decode the HCFG config of both jars (the Base64-in-classfile carrier).
#    (Paste the hcfg_of() helper from section 2 and call it on each d24 jar;
#     both decode to the same JSON on our variants: campaign/domain/mutex/url.)

# 3. Replay the whole attempt against the shipped solver, on a COPY.
mkdir -p /tmp/d24replay && cp -R "$B" /tmp/d24replay/base
.venv/bin/python -I tools/preflight.py --replay /tmp/d24replay/base \
    --solver solvers/binary/evidence.py
#   -> questions 288, answered 288, missing 0, unsure 0, equals_key True, diffs 0  (~1.2 s)
```

**Expected:** returns all 288 ids equal to the key with nothing unsure.

## Lessons Learned

- The only "cost" was 4 probes on the base, split across two verify.py passes because the untimed submits
- The latent risk to check first next time: the shipped config_* (common) answer comes from whichever
- The ZIP-ordering trap is the other thing to get right by hand: the SHA-256 ids key on central-directory

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-24/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
