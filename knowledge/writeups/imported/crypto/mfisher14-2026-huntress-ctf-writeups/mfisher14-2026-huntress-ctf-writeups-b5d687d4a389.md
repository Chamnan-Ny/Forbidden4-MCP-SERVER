# Rust Belt: Day 5, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4CE22B97EC50318E`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-05/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-05/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim: Rust leaves its own fingerprints: mangled symbols with a distinct accent, panic strings that confess, trait objects hiding in plain sight. Learn the accent. One file is delivered, evidence.zip (1,916,070 bytes, zip comment huntress:day05-single). It is an AES-encrypted archive (compression method 99) with the password infected. The lane is cumulative, so the zip holds one sample for each day so far. In our base variant: Member names and sizes are specific to our variant. There are 40 questions, eight per sample, all with normalization exact. Every question is one template that only repeats its id, for example: "What is the exact analysis architecture value for field d05_analysis_architecture in the delivered evidence set?" The id is the only description of what is wanted. The exact-text format says: "exact artifact-derived value only, without quotes or explanatory t

## Concept

The prompt, verbatim: Rust leaves its own fingerprints: mangled symbols with a distinct accent, panic strings that confess, trait objects hiding in plain sight. Learn the accent. One file is delivered, evidence.zip (1,916,070 bytes, zip comment huntress:day05-single). It is an AES-encrypted archive (compression method 99) with the password infected. The lane is cumulative, so the zip holds one sample for each day so far. In our base variant: Member names and sizes are specific to our variant. There are 40 questions, eight per sample, all with normalization exact. Every question is one template that only repeats its id, for example: "What is the exact analysis architecture value for field d05_analysis_architecture in the delivered evidence set?" The id is the only description of what is wanted. The exact-text format says: "exact artifact-derived value only, without quotes or explanatory t

## Objective

Reproduce the documented solution for Rust Belt: Day 5, Binary lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- Step 1: unpack and hash
- Step 2: the new sample's container and CPU
- Step 3: the config container

## Tools

python, objdump, strings, file, git

## Phases

### exploitation: 3. The solve path by hand

Work on a copy. The commands below were run exactly as shown on this machine (macOS). 7zz is Homebrew's 7-Zip; objdump, nm and c++filt are Apple's LLVM tools.

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
SRC=$REPO/challenges/day-05/binary-reverse-engineering-day-05-rust-runtime-shapes
rm -rf /tmp/rustbelt && mkdir -p /tmp/rustbelt && cp -R "$SRC" /tmp/rustbelt/att && cd /tmp/rustbelt
```

**Expected:** shown on this machine (macOS).

### analysis: Step 1: unpack and hash

Python's zipfile lists the names but cannot read the members: with the password it raises NotImplementedError: That compression method is not supported. pyzipper (in .venv) reads them, and so does 7zz. The six artifact_sha256_N answers are the lowercase SHA-256 of the day's Nth member in archive order. d03 has two members (the DLL, then the runtimeconfig.json); every other day has one. For our d05 the hash begins 4ac8f95b (variant-specific; the full value is in key.json).

```bash
shasum -a 256 att/artifact/evidence.zip      # must equal "sha256" in attempt.json
7zz x -pinfected -obase att/artifact/evidence.zip
shasum -a 256 base/*
```

### analysis: Step 2: the new sample's container and CPU

file says "ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, with debug_info, not stripped". The first bytes are 7f 45 4c 46 02 01: the ELF magic, 64-bit, little-endian. Offset 0x10 holds 02 00 (type 2, an executable) and offset 0x12 holds 3e 00 (machine 62, EM_X86_64). The facts are "an ELF" and "x86-64". The answers are the judge's names for those facts, learned on Day 4 (section 6): d05_analysis_format is elf and d05_analysis_architecture is x86-64.

```bash
file base/d05--variant-000.elf
xxd -l 20 base/d05--variant-000.elf
```

### analysis: Step 3: the config container

The samples of Days 2 to 5 carry their config in the same container, which we call HCFG: The payload XORed with the key byte is a UTF-8 JSON object, and the stored CRC is the zlib CRC-32 of the decoded JSON. That check is what tells a real container from a stray magic, and the Rust sample needs it: This prints three offsets: 27634 (0x6bf2), 355263 (0x56bbf) and 355376 (0x56c30). Only the last is the container. The first is inside the code: xxd -s $((0x6bf2-2)) -l 6 shows 81 3b 48 43 46 47, the i

```bash
grep -abo HCFG base/d05--variant-000.elf
```

**Expected:** "HCFG" | version u8 | xor key u8 | length u16 LE | crc32 u32 LE | payload[length]

### analysis: Step 3: the config container (command 2)

The samples of Days 2 to 5 carry their config in the same container, which we call HCFG: The payload XORed with the key byte is a UTF-8 JSON object, and the stored CRC is the zlib CRC-32 of the decoded JSON. That check is what tells a real container from a stray magic, and the Rust sample needs it: This prints three offsets: 27634 (0x6bf2), 355263 (0x56bbf) and 355376 (0x56c30). Only the last is the container. The first is inside the code: xxd -s $((0x6bf2-2)) -l 6 shows 81 3b 48 43 46 47, the i

```bash
$PY - base/d05--variant-000.elf <<'EOF'
import json, re, struct, sys, zlib
for path in sys.argv[1:]:
    d = open(path, 'rb').read()
    for m in re.finditer(b'HCFG', d):
        o = m.start()
        version, key = d[o + 4], d[o + 5]
        length, crc = struct.unpack_from('<HI', d, o + 6)
        plain = bytes(b ^ key for b in d[o + 12:o + 12 + length])
        try:
            obj = json.loads(plain)
        except ValueError:
            print(f'{path} 0x{o:x}: magic only, no JSON behind it')
            continue
        ok = zlib.crc32(plain) == crc
        print(f'{path} 0x{o:x}: version={version} key=<REDACTED_FLAG> length={length} crc=<REDACTED_FLAG> crc_ok={ok}')
        for name, value in obj.items():
            print(f'    {name} = {value}')
EOF
```

**Expected:** "HCFG" | version u8 | xor key u8 | length u16 LE | crc32 u32 LE | payload[length]

### analysis: Step 3: the config container (command 3)

The samples of Days 2 to 5 carry their config in the same container, which we call HCFG: The payload XORed with the key byte is a UTF-8 JSON object, and the stored CRC is the zlib CRC-32 of the decoded JSON. That check is what tells a real container from a stray magic, and the Rust sample needs it: This prints three offsets: 27634 (0x6bf2), 355263 (0x56bbf) and 355376 (0x56c30). Only the last is the container. The first is inside the code: xxd -s $((0x6bf2-2)) -l 6 shows 81 3b 48 43 46 47, the i

Documented artifact:
base/d05--variant-000.elf 0x56c30: version=1 key=0x61 length=368 crc=0x8f37c323 crc_ok=True
    campaign = BR05-000
    domain = node-000.day05.example.invalid
    ipv4 = {target_ip}
    url = https://node-000.day05.example.invalid/api/BR05-000
    mutex = Global\HuntressBR05_000
    windows_path = C:\ProgramData\HuntressLab\day05\BR05-000.dat
    linux_path = /var/tmp/huntress-lab/day05/BR05-000.dat
    service = HuntressLab-Day05-000
    host_model = workstation

**Expected:** "HCFG" | version u8 | xor key u8 | length u16 LE | crc32 u32 LE | payload[length]

### analysis: Step 4: the Rust fingerprints (not asked, but what the prompt describes)

What they show for our variant: Toolchain. rustc version 1.90.0 (1159e78c4 2025-09-14), and 31 strings that begin /rustc/1159e78c4747b02ef996e55082b704c09b970588/, the full commit: 18 are standard-library source files (library/core/src/str/pattern.rs and the like, the file names a panic message reports) and 13 are directory names from the debug information. Mangled symbols. 619 names start _ZN (Rust's legacy mangling: length-prefixed path parts ending in 17h plus a 16-hex hash and E) and 17 star

```bash
F=base/d05--variant-000.elf
strings -a $F | grep -m1 'rustc version'
grep -aoE '/rustc/[0-9a-f]{40}/' $F | sort | uniq -c
nm $F | grep -c ' _ZN'; nm $F | grep -c ' _R'
nm $F | grep variant_000 | awk '{print $3}' | c++filt
strings -a $F | grep -n 'variant-000.rs\|campaign\|synthetic\|HUNTRESS'
```

**Expected:** show for our variant: Toolchain.

### analysis: Step 4: the Rust fingerprints (not asked, but what the prompt describes) (command 2)

What they show for our variant: Toolchain. rustc version 1.90.0 (1159e78c4 2025-09-14), and 31 strings that begin /rustc/1159e78c4747b02ef996e55082b704c09b970588/, the full commit: 18 are standard-library source files (library/core/src/str/pattern.rs and the like, the file names a panic message reports) and 13 are directory names from the debug information. Mangled symbols. 619 names start _ZN (Rust's legacy mangling: length-prefixed path parts ending in 17h plus a 16-hex hash and E) and 17 star

```bash
objdump -d --no-show-raw-insn --x86-asm-syntax=intel \
  --disassemble-symbols='_ZN11variant_0008campaign17hafa32f8cc34c336fE' $F | head -80
```

**Expected:** show for our variant: Toolchain.

### analysis: Step 4: the Rust fingerprints (not asked, but what the prompt describes) (command 3)

What they show for our variant: Toolchain. rustc version 1.90.0 (1159e78c4 2025-09-14), and 31 strings that begin /rustc/1159e78c4747b02ef996e55082b704c09b970588/, the full commit: 18 are standard-library source files (library/core/src/str/pattern.rs and the like, the file names a panic message reports) and 13 are directory names from the debug information. Mangled symbols. 619 names start _ZN (Rust's legacy mangling: length-prefixed path parts ending in 17h plus a 16-hex hash and E) and 17 star

```bash
$PY -c "
import sys
d = open(sys.argv[1], 'rb').read()
for name, v in (('polynomial', 0xEDB88320), ('table entry 1', 0x77073096)):
    print(name, d.count(v.to_bytes(4, 'little')), d.count(v.to_bytes(4, 'big')))
" $F
```

**Expected:** show for our variant: Toolchain.

### analysis: Step 5: the four earlier samples

These are Day 4's questions on Day 4's files (section 5), so writeups/day-04/binary.md has the full derivation. In short, with the commands that give each kind of answer: d01. The header gives the four facts; the answers are the judge's names for them (section 6): ELF64 (readelf's Class), little (readelf prints 2's complement, little endian), ET_EXEC (readelf prints EXEC (Executable file)) and x86-64 (readelf prints Advanced Micro Devices X86-64). section_names is every section name in header or

```bash
$PY $REPO/.venv/bin/readelf.py -h base/d01--variant-000.elf
objdump -d --no-show-raw-insn --x86-asm-syntax=intel --disassemble-symbols=recover_code base/d01--variant-000.elf
$PY - <<'EOF'
import json
from elftools.elf.elffile import ELFFile
e = ELFFile(open('base/d01--variant-000.elf', 'rb'))
dump = lambda names: json.dumps(names, separators=(',', ':'))
print(dump([s.name for s in e.iter_sections()]))
print(dump([s.name for s in e.get_section_by_name('.symtab').iter_symbols() if s.name]))
EOF
xxd -s 0x80 -l 26 base/d03--variant-000.dll     # PE\0\0, machine 4c 01, optional header magic 0b 01
xxd -s 0x168 -l 8 base/d03--variant-000.dll     # data directory 14: the CLI header is present
xxd -s 1672 -l 32 base/d03--variant-000.dll     # BSJB metadata root and its version string
```

### analysis: 8. Reproduce offline

No Game Master call is made. tools/preflight.py --replay reads an attempt folder, runs the solver and compares with key.json; it writes nothing. It is still pointed at a copy here, never at the saved attempt. Expected output, one line per mode: That replays with the repo's solver as it is now, d05.py included. To replay with the solver that actually played (no d05.py, so generic.py answers d05), export the armed commit to the scratch folder and point --solver at it: Each mode prints its counts a

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
ID=binary-reverse-engineering-day-05-rust-runtime-shapes
SRC=$REPO/challenges/day-05/$ID
rm -rf /tmp/rustbelt && mkdir -p /tmp/rustbelt && cp -R "$SRC" /tmp/rustbelt/att
cd "$REPO"

for d in att att/time_trial att/mastery; do
  $PY tools/preflight.py --replay /tmp/rustbelt/$d --solver solvers/binary/evidence.py |
    $PY -c 'import json,sys; r=json.load(sys.stdin); print(r["questions"], r["answered"], r["missing"], r["unsure"], r["equals_key"], r["key"], r["diffs"])'
done
```

**Expected:** output, one line per mode: That replays with the repo's solver as it is now, d05.

### analysis: 8. Reproduce offline (command 2)

No Game Master call is made. tools/preflight.py --replay reads an attempt folder, runs the solver and compares with key.json; it writes nothing. It is still pointed at a copy here, never at the saved attempt. Expected output, one line per mode: That replays with the repo's solver as it is now, d05.py included. To replay with the solver that actually played (no d05.py, so generic.py answers d05), export the armed commit to the scratch folder and point --solver at it: Each mode prints its counts a

Documented artifact:
40 40 [] [] True key.json [A] {}
40 40 [] [] True key.json [A] {}
80 80 [] [] True key.json [A] {}

**Expected:** output, one line per mode: That replays with the repo's solver as it is now, d05.

## Lessons Learned

- The fixed lane order cost 14 seconds. The base was CORRECT at 09:00:07 and the Time Trial gate ran at 09:00:21, because the opener plays Warmups, Mobile and Metadata in between. The retrospective chose this on purpose ("Being sequential costs 10 to 15 s"), to keep the opening burst inside the rate l
- The prompt pointed at work no question needed, as on Day 4. Mangled symbols, panic strings and trait objects are all in the file (step 4) and none was asked. The complex racer read them anyway and built d05.py between 09:00 and 09:26, after the lane was already done. That work scored nothing today;
- Three HCFG hits in one file. The Rust program compares its data with the magic, so the magic is also an immediate in the code and a string literal. A reader that takes the first hit fails on this sample (the Day 4 write-up's hand script did exactly that, with d.find(b'HCFG')). hcfg.find() was alread
- The lane notes disagree about the solver. notes.md, written at 09:04, says there is no d05.py and none was needed. notes-complex.md, written later, says d05.py has been live since about 09:23. Both are true for their time. What scored is generic.py at commit ; what the repo runs now for d05 is d05.p
- A statement in the notes that was not checked. notes.md says the 31 /rustc// prefixes were "counted, not compared with each other". They were compared for this write-up: all 31 are the same commit.
- stdlib zipfile still cannot read these archives. Use pyzipper or 7zz.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-05/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-05/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
