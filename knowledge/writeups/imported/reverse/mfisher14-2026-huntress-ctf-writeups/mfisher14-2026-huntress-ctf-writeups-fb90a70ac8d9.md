# Binary, Day 16: " Wasm Up" (WebAssembly optimization equivalence)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-98A5FB7D232D48D5`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-16/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-16/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same on all three modes): WebAssembly runs in a sandbox, but the sandbox has doors: imports, memory, indirect calls. Map every door in this module and inventory what passes through. No graded question asks for imports, memory or indirect calls. The ten d16 questions are the lane's usual ones: digests, header labels and embedded config. As on Day 15, the labels are asked once per build. What is delivered. One evidence.zip. The base variant's sha256 is 4db4b6fb… (variant-specific). It is an AES-256 zip with the password infected. It holds 19 members: one sample for each earlier day, d01 to d15 (d03 brings a .dll and a runtimeconfig.json, d15 brings two ELFs, and d08 is a 67 MB ELF). It also holds two new members, which are the first WebAssembly files ever sent to this lane: The ten d16 questions. Every one has the answer format {"kind": "exact_text", "syntax": "exact artifact-d

## Concept

Prompt (the same on all three modes): WebAssembly runs in a sandbox, but the sandbox has doors: imports, memory, indirect calls. Map every door in this module and inventory what passes through. No graded question asks for imports, memory or indirect calls. The ten d16 questions are the lane's usual ones: digests, header labels and embedded config. As on Day 15, the labels are asked once per build. What is delivered. One evidence.zip. The base variant's sha256 is 4db4b6fb… (variant-specific). It is an AES-256 zip with the password infected. It holds 19 members: one sample for each earlier day, d01 to d15 (d03 brings a .dll and a runtimeconfig.json, d15 brings two ELFs, and d08 is a 67 MB ELF). It also holds two new members, which are the first WebAssembly files ever sent to this lane: The ten d16 questions. Every one has the answer format {"kind": "exact_text", "syntax": "exact artifact-d

## Objective

Reproduce the documented solution for Binary, Day 16: " Wasm Up" (WebAssembly optimization equivalence) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.1 Unpack and hash
- 3.3 What "optimization equivalence" means here
- 3.3 What "optimization equivalence" means here (command 2)
- 3.4 Decode the config

## Tools

python, strings, file

## Phases

### analysis: 3.1 Unpack and hash

These are the base variant's hashes, which are variant-specific: _sha256_1 is the direct build and _sha256_2 is the compact build. The order is the order of the zip's central directory, not alphabetical order. Alphabetically, "compact" comes first and would swap the two answers (see section 7). 7zz l -slt evidence.zip shows the order: direct comes before compact.

```bash
mkdir /tmp/d16 && cd /tmp/d16
7zz e -pinfected -y /artifact/evidence.zip 'd16*'
shasum -a 256 d16*
```

**Expected:** 1c68c4062584495311c2f4894c3db30ba37e6372c17d8eede1e96a247751fdee  d16--variant-000-compact.wasm
d7b5f809180c62f5033830a3d53158db6eae315046fa6b50a3caed52155a5269  d16--variant-000-direct.wasm

### analysis: 3.3 What "optimization equivalence" means here

The two builds differ only in the body of evaluate. The direct build is a nested if/else chain (the code section's bytes, decoded): The compact build pushes all four results and reduces them with three select instructions (opcode 0x1b): These listings are decoded by hand from the code bytes the script in section 3.4 prints (...2000 45 047f 4121 05... in the direct build, ...4121 4111 410c 4101 2000 4102 46 1b... in the compact one; 20 is local.get, 41 i32.const, 45 i32.eqz, 46 i32.eq, 04 7f if (

Documented artifact:
local.get 0  i32.eqz      if (result i32) i32.const 33
else local.get 0  i32.const 1  i32.eq  if (result i32) i32.const 17
else local.get 0  i32.const 2  i32.eq  if (result i32) i32.const 12
else i32.const 1  end end end

### analysis: 3.3 What "optimization equivalence" means here (command 2)

The two builds differ only in the body of evaluate. The direct build is a nested if/else chain (the code section's bytes, decoded): The compact build pushes all four results and reduces them with three select instructions (opcode 0x1b): These listings are decoded by hand from the code bytes the script in section 3.4 prints (...2000 45 047f 4121 05... in the direct build, ...4121 4111 410c 4101 2000 4102 46 1b... in the compact one; 20 is local.get, 41 i32.const, 45 i32.eqz, 46 i32.eq, 04 7f if (

Documented artifact:
i32.const 33  i32.const 17  i32.const 12  i32.const 1
local.get 0  i32.const 2  i32.eq  select
local.get 0  i32.const 1  i32.eq  select
local.get 0  i32.eqz              select

### exploitation: 3.4 Decode the config

The first data segment is the lane's HCFG container. Its layout has been the same since Day 2: HCFG magic, 1 byte version, 1 byte XOR key, 16-bit little-endian length, 32-bit little-endian CRC-32, then the XOR-ed JSON. The base variant's values are variant-specific: version 1, key 0xc1, length 367, CRC 0xf6cf27e5. The script below walks the sections and decodes the container (tested on all fourteen d16 files saved today): Running .venv/bin/python -I wasmhcfg.py d16--variant-000-compact.wasm prin

```python
import sys, struct, zlib, json

def uleb(b, i):
    r = s = 0
    while True:
        x = b[i]; i += 1
        r |= (x & 0x7f) << s; s += 7
        if x < 0x80: return r, i

def sections(b):
    assert b[:4] == b'\0asm', 'not wasm'
    i = 8
    while i < len(b):
        sid = b[i]; size, j = uleb(b, i + 1)
        yield sid, j, b[j:j + size]
        i = j + size

for path in sys.argv[1:]:
    b = open(path, 'rb').read()
    print(path, 'version', struct.unpack('<I', b[4:8])[0])
    for sid, off, body in sections(b):
        print('  section id %2d at 0x%03x, %d bytes' % (sid, off, len(body)))
        if sid == 10:
            print('    code:', body.hex())
    k = b.find(b'HCFG')
    ver, key, n, crc = b[k+4], b[k+5], struct.unpack('<H', b[k+6:k+8])[0], struct.unpack('<I', b[k+8:k+12])[0]
    plain = bytes(c ^ key for c in b[k+12:k+12+n])
    print('  HCFG at 0x%x version %d key 0x%02x len %d crc 0x%08x crc_ok %s' % (k, ver, key, n, crc, zlib.crc32(plain) == crc))
    print('  ', json.loads(plain))
```

### analysis: 8. Reproduce offline

Never run the tools inside the saved attempt: tools/run.py --offline writes answers.dry-run.json into the folder it replays. Work on a copy: Both runs end RUN result=offline remaining=- unsure=0 missing=0 infra=false, and the comparison prints 160 of 160 and 800 of 800. The base solve took about 0.7 s and the Mastery about 3.1 to 3.2 s (serial, no pool) on this machine. The d16 lines are in the run's stderr ([generic d16] ... and row 307). With today's ledger rows the four labels come out plain.

```bash
cd ~/huntress-ctf
A=challenges/day-16/binary-reverse-engineering-day-16-webassembly-optimization-equivalence
W=$(mktemp -d)
cp -R "$A" "$W/base"; cp -R "$A/mastery" "$W/mastery"; rm -rf "$W/base/members" "$W/base/.verify.lock"

# base: 160 answers, no Game Master call
.venv/bin/python tools/run.py binary-reverse-engineering-day-16-webassembly-optimization-equivalence \
    solvers/binary/evidence.py --offline "$W/base"

# mastery: 5 deliveries, 800 answers
.venv/bin/python tools/run.py binary-reverse-engineering-day-16-webassembly-optimization-equivalence/mastery \
    solvers/binary/evidence.py --offline "$W/mastery"

# compare with the judged keys
for d in base mastery; do
  .venv/bin/python -I -c "import json,sys; k=json.load(open(sys.argv[1]))['answers']; a=json.load(open(sys.argv[2])); print(sys.argv[1], sum(a.get(i)==v for i,v in k.items()), 'of', len(k))" \
    "$W/$d/key.json" "$W/$d/answers.dry-run.json"
done
```

### analysis: 8. Reproduce offline (command 2)

Never run the tools inside the saved attempt: tools/run.py --offline writes answers.dry-run.json into the folder it replays. Work on a copy: Both runs end RUN result=offline remaining=- unsure=0 missing=0 infra=false, and the comparison prints 160 of 160 and 800 of 800. The base solve took about 0.7 s and the Mastery about 3.1 to 3.2 s (serial, no pool) on this machine. The d16 lines are in the run's stderr ([generic d16] ... and row 307). With today's ledger rows the four labels come out plain.

```bash
T=$(mktemp -d); mkdir -p "$T/_ledger"
grep -v wasm challenges/_ledger/binary.jsonl > "$T/_ledger/binary.jsonl"
HUNTRESS_CHALLENGES="$T" .venv/bin/python tools/run.py \
    binary-reverse-engineering-day-16-webassembly-optimization-equivalence \
    solvers/binary/evidence.py --offline "$W/base" 2>/dev/null | grep -E 'GUESS|RUN result'
```

## Lessons Learned

- The Time Trial gate said NO from load, not from an answer (about 33 s from base CORRECT to the Time Trial
- Base submits waited for another lane's clock. The bank and the first probe were each held about 4 s
- Archive order matters for artifact_sha256_N. Called without the delivery in ctx, the solver orders the
- The prompt is not the questions. "Map every door" points at imports, tables and memory. The graded ids are
- What to check first next time: drift.md (here: 10 new ids, 0 changed, extension wasm new), then

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-16/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-16/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
