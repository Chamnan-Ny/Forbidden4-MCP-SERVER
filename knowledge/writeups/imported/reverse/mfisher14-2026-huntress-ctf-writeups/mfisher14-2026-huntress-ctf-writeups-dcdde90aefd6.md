# Day 22 — Binary Reverse Engineering: " Bridge Troll" (managed-native-bridge)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F37A713ADE3CD9D`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-22/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-22/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This is the cumulative Binary lane. The attempt carries 264 answer ids, twelve for each of the 22 days released so far (d01_* … d22_*). Twenty-one of those day-blocks (d01–d21) are old components whose readers were already shipped and judged on earlier days. Only d22 (12 ids) is the morning's new component. The Mastery re-asks the same 264 ids across 6 sets (set1. … set6.) = 1584 ids, each set drawn from its own delivery with its own variant values. Every day-block follows the lane's long-running shape: a few *_artifact_sha256_N hashes over the day's ZIP members, a container format/machine/architecture classification, and an embedded HCFG config record whose fields (campaign, domain, mutex, url, crc32_hex, version, xor_key) are read out. The answer formats across the 264 ids break down as: 95 pattern, 95 exact_text, 35 integer, 31 enum, 8 json.

## Concept

This is the cumulative Binary lane. The attempt carries 264 answer ids, twelve for each of the 22 days released so far (d01_* … d22_*). Twenty-one of those day-blocks (d01–d21) are old components whose readers were already shipped and judged on earlier days. Only d22 (12 ids) is the morning's new component. The Mastery re-asks the same 264 ids across 6 sets (set1. … set6.) = 1584 ids, each set drawn from its own delivery with its own variant values. Every day-block follows the lane's long-running shape: a few *_artifact_sha256_N hashes over the day's ZIP members, a container format/machine/architecture classification, and an embedded HCFG config record whose fields (campaign, domain, mutex, url, crc32_hex, version, xor_key) are read out. The answer formats across the 264 ids break down as: 95 pattern, 95 exact_text, 35 integer, 31 enum, 8 json.

## Objective

Reproduce the documented solution for Day 22 — Binary Reverse Engineering: " Bridge Troll" (managed-native-bridge) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The HCFG record format (used by many day-blocks, including d22)
- 2. The HCFG record format (used by many day-blocks, including d22) (command 2)
- 3b. SHA-256 answers
- 3c. Container classification

## Tools

python, strings, file

## Phases

### analysis: 2. The HCFG record format (used by many day-blocks, including d22)

Several day-blocks embed a HCFG ("Huntress config") record in the sample's bytes. Its layout, from the question text and confirmed against the bytes: By hand on the d22 primary assembly: On our base variant this prints 1 0x71 0x1704bcdf and a JSON object whose scored fields are campaign BR22-000, domain node-000.day22.example.invalid, mutex Global\HuntressBR22_000, and url https://node-000.day22.example.invalid/api/BR22-000 (the decoded object also carries unscored fields — an ipv4, a service na

Documented artifact:
offset  size  meaning
0       4     ASCII "HCFG"
4       1     version
5       1     XOR key (one byte)
6       2     payload length  (little-endian uint16)
8       4     CRC-32 of the *decoded* payload (little-endian uint32)
12      n     payload: each byte XORed with the key; decodes to UTF-8 JSON

### analysis: 2. The HCFG record format (used by many day-blocks, including d22) (command 2)

Several day-blocks embed a HCFG ("Huntress config") record in the sample's bytes. Its layout, from the question text and confirmed against the bytes: By hand on the d22 primary assembly: On our base variant this prints 1 0x71 0x1704bcdf and a JSON object whose scored fields are campaign BR22-000, domain node-000.day22.example.invalid, mutex Global\HuntressBR22_000, and url https://node-000.day22.example.invalid/api/BR22-000 (the decoded object also carries unscored fields — an ipv4, a service na

```python
import struct, zlib, json, pyzipper
z = pyzipper.AESZipFile("artifact/evidence.zip"); z.setpassword(b"infected")
b = z.read("d22--sample.dll")
i = b.find(b"HCFG")
ver, key = b[i+4], b[i+5]
n   = struct.unpack_from("<H", b, i+6)[0]
crc = struct.unpack_from("<I", b, i+8)[0]
body = bytes(x ^ key for x in b[i+12:i+12+n])
assert zlib.crc32(body) == crc          # the record self-validates
print(ver, hex(key), hex(crc), json.loads(body))
```

### analysis: 3b. SHA-256 answers

For dNN_artifact_sha256_K, take the dNN-- members in ZIP central-directory order and SHA-256 the exact bytes of member K (1-based): On our base that gives member 1 = d22--sample.dll (1ebccc99…), member 2 = d22--sample.runtimeconfig.json (d61094…), member 3 = d22--FSharp.Core.dll (65b2ce…). (Hashes are variant-specific; member 2, the tiny runtimeconfig, happens to be byte-identical across several variants, hence the repeated d61094….)

```python
import hashlib
d22 = [n for n in z.namelist() if "d22--" in n]      # central-directory order
for k, name in enumerate(d22, 1):
    print(k, name, hashlib.sha256(z.read(name)).hexdigest())
```

### analysis: 3c. Container classification

format (enum elf|pe|pe_cli|jar|wasm|neko_bytecode): by magic + parsed container. \x7fELF → elf; \x00asm → wasm; MZ/PE\0\0 with a CLI data-directory (index 14) populated → pe_cli, else pe. architecture (enum x86-64|wasm32): ELF/PE AMD64 machine → x86-64; WebAssembly → wasm32. machine: For ELF questions it is the raw e_machine integer, read as the little-endian uint16 at offset +18. For these builds that is 62 (= EM_X86_64, 0x3E). The question is explicit: "Read the ELF e_machine field and submit

```python
# ELF e_machine
struct.unpack_from(" 62
# PE COFF machine
b = z.read("d22--sample.dll"); off = struct.unpack_from(" 0x14c
```

### exploitation: The live fix: `solvers/binary/day_patch.py`

27 ids came back missing from generic.py, not because of d22 but because the organizer renamed the per-build members. See section 7 for the root cause. The fix is a new file the shipped runner loads by name, solvers/binary/day_patch.py, implementing the lane's live-fix hook: override() runs last, after the guard and the kind check, and only ever supplies a value for an id the shipped solver left None/unsure. For each open field word it: resolves the target member with members.day_members(files,

```python
def override(q, answer, files, ctx):
    if _plain(answer):          # never second-guess a shipped plain answer
        return None
    return _value(q["qid"], files, ctx)
```

### analysis: 7. Dead ends and lessons — the real break was not `d22`

The new d22 component was almost free: the generic reader answered 11 of its 12 ids, and d22_analysis_machine was a known shape (COFF label of the primary assembly). The morning's cost came from an old-component regression. The organizer renamed every per-build evidence member from dNN--variant-000-. to dNN--sample-. (the qdiff/drift.md shows the d03 config texts changed from d03--variant- to d03--; the per-build question texts for d15/d16/d21 were unchanged). The shipped generic.builds() keys o

```python
BUILD = re.compile(r"variant[-_]?\d+[-_]+(?P[A-Za-z][A-Za-z0-9_-]*?)(?:\.[A-Za-z0-9]+)*$", re.I)
```

**Expected:** shows the d03 config texts changed from d03--variant- to d03--; the per-build question texts for d15/d16/d21 were unchanged).

### analysis: 8. Reproduce offline

Never run a tool in place on a saved attempt (tools/run.py, even --offline, rewrites files inside the attempt folder). Work on a copy. All commands use the repo venv and read only saved bytes — no Game Master request. Expected: the base and both timed copies replay to their key.json with no None, no unsure, and no rejected value; the day_patch.py readers supply the 27 per-build / d22-machine ids in every mode.

```bash
cd ~/huntress-ctf
VENV=.venv/bin/python
ATT=challenges/day-22/binary-reverse-engineering-day-22-managed-native-bridge

# 1. Copy the saved base attempt to a scratch dir and replay it with the shipped solver + live fix.
cp -R "$ATT" /tmp/d22bin
$VENV tools/preflight.py --replay /tmp/d22bin --solver solvers/binary/evidence.py

#    The replay reports equals_key true, missing [], unsure []. day_patch.py is loaded by name and
#    supplies all 27 gap ids; the full list of "replaced by day_patch.py" NOTE lines is in the saved
#    base solver.stderr.txt (preflight's JSON solver_stderr is tail-truncated, so it shows only a few).

# 2. Inspect the d22 members and the HCFG record directly (no solver needed).
$VENV -I -  i386
i = b.find(b"HCFG"); key = b[i+5]; n = struct.unpack_from("<H", b, i+6)[0]
crc = struct.unpack_from("<I", b, i+8)[0]
body = bytes(x ^ key for x in b[i+12:i+12+n])
print("crc ok", zlib.crc32(body) == crc, hex(crc))
print(json.loads(body))
PY

# 3. (Optional) replay the Time Trial and Mastery copies the same way.
cp -R "$ATT/time_trial" /tmp/d22tt && $VENV tools/preflight.py --replay /tmp/d22tt --solver solvers/binary/evidence.py
cp -R "$ATT/mastery"    /tmp/d22ms && $VENV tools/preflight.py --replay /tmp/d22ms --solver solvers/binary/evidence.py
```

## Lessons Learned

- The new d22 component was almost free: the generic reader answered 11 of its 12 ids, and d22_analysis_machine was a known shape (COFF label of the primary assembly).
- The morning's cost came from an old-component regression.
- The organizer renamed every per-build evidence member from dNN--variant-000-.
- (the qdiff/drift.md shows the d03 config texts changed from d03--variant- to d03--; the per-build question texts for d15/d16/d21 were unchanged).
- The shipped generic.builds() keys off this regex (generic.py:3745): It requires a variant\d+ segment before the build word.
- With sample-, build_word() returns None, builds() returns {}, and the row-307 per-build dispatch (generic.role_answers) produced nothing.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-22/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-22/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
