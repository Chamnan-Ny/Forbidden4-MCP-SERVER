# C++ and PE orientation: Day 2, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D129133FC134A33C`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-02/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-02/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt is not recorded. The slug says what the day added: a C++ sample, and the PE container. What is delivered, in the base: one file, evidence.zip (5,481 bytes), a WinZip AES-256 archive with the password infected and the archive comment huntress:day02-single. It holds two members, one per day so far: Names and sizes are specific to our variant. The naming is specific to Day 2 as well: Day 1 members have no day prefix (symbol-orientation.elf), and Days 3 and 4 use d02--variant-000.elf. The variant number is not in a Day 2 member name; it shows only inside the file (a FILE symbol variant-000.cpp, and the config values). The questions as asked on Day 2 are not on disk. What is on disk is how the same two samples are asked about on Days 3 and 4 (attempt.json of those days; the ids did not change between the two): Every question has normalization exact and the same template, which only

## Concept

The prompt is not recorded. The slug says what the day added: a C++ sample, and the PE container. What is delivered, in the base: one file, evidence.zip (5,481 bytes), a WinZip AES-256 archive with the password infected and the archive comment huntress:day02-single. It holds two members, one per day so far: Names and sizes are specific to our variant. The naming is specific to Day 2 as well: Day 1 members have no day prefix (symbol-orientation.elf), and Days 3 and 4 use d02--variant-000.elf. The variant number is not in a Day 2 member name; it shows only inside the file (a FILE symbol variant-000.cpp, and the config values). The questions as asked on Day 2 are not on disk. What is on disk is how the same two samples are asked about on Days 3 and 4 (attempt.json of those days; the ids did not change between the two): Every question has normalization exact and the same template, which only

## Objective

Reproduce the documented solution for C++ and PE orientation: Day 2, Binary lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- Step 1: unpack and hash
- Step 2: what kind of file (`format`)
- Step 2: what kind of file (`format`) (command 2)

## Tools

python, objdump, strings, file

## Phases

### exploitation: 3. The solve path by hand

Work on a copy. The commands were run as shown on this machine (macOS). 7zz is Homebrew's 7-Zip and objdump is Apple's LLVM objdump; two of its flags are LLVM spellings (with GNU objdump use -M intel and --disassemble=).

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
SRC=$REPO/challenges/day-02/binary-reverse-engineering-day-02-cpp-and-pe-orientation
WORK=/tmp/day02-binary
rm -rf "$WORK" && mkdir -p "$WORK" && cp -R "$SRC" "$WORK/att"
```

**Expected:** shown on this machine (macOS).

### analysis: Step 1: unpack and hash

The listing shows Method = AES-256 Deflate for both members. Python's zipfile lists the names and the comment but raises NotImplementedError: That compression method is not supported on read; 7zz and pyzipper can read them. With no attempt.json there is no API-reported SHA-256 to check the zip against (ours is 7c4e11a97d97...). artifact_sha256_1 is the lowercase SHA-256 of the day's member, not of the zip. For our base variant: a0d3aedd...737b9b for d01 and e9ca3054b0689f60a9c41a758781fae1406e12

```bash
shasum -a 256 "$WORK/att/artifact/evidence.zip"
7zz l -slt "$WORK/att/artifact/evidence.zip" | grep -e '^Comment = h' -e '^Path' -e '^Method'
7zz x -pinfected -o"$WORK/base" "$WORK/att/artifact/evidence.zip"
7zz x -pinfected -o"$WORK/m1"   "$WORK/att/mastery/artifact/delivery-01/evidence.zip"
7zz x -pinfected -o"$WORK/m2"   "$WORK/att/mastery/artifact/delivery-02/evidence.zip"
shasum -a 256 "$WORK"/base/* "$WORK"/m1/* "$WORK"/m2/*
```

**Expected:** shows Method = AES-256 Deflate for both members.

### analysis: Step 2: what kind of file (`format`)

7f 45 4c 46 02 01 is an ELF, 64-bit, little-endian; 02 00 at 0x10 is type EXEC and 3e 00 at 0x12 is machine 62, x86-64. The answer to format is the container's short name in lowercase: elf. That spelling is the judge's, not a tool's (section 6). Only the first four bytes matter for this answer; the d02 questions on disk ask for neither the class nor the CPU. The Windows build in Mastery delivery 1 is read the same way, from the first bytes: After PE\0\0 come 64 86 (machine 0x8664, x86-64) and, a

```bash
xxd -l 20 "$WORK/base/day02-cpp.elf"
```

### analysis: Step 2: what kind of file (`format`) (command 2)

7f 45 4c 46 02 01 is an ELF, 64-bit, little-endian; 02 00 at 0x10 is type EXEC and 3e 00 at 0x12 is machine 62, x86-64. The answer to format is the container's short name in lowercase: elf. That spelling is the judge's, not a tool's (section 6). Only the first four bytes matter for this answer; the d02 questions on disk ask for neither the class nor the CPU. The Windows build in Mastery delivery 1 is read the same way, from the first bytes: After PE\0\0 come 64 86 (machine 0x8664, x86-64) and, a

```bash
xxd -l 2 "$WORK/m1/day02-cpp.exe"          # 4d 5a: MZ
xxd -s 0x3c -l 4 "$WORK/m1/day02-cpp.exe"  # e_lfanew = 0x80
xxd -s 0x80 -l 26 "$WORK/m1/day02-cpp.exe" # PE\0\0, 64 86, ..., 0b 02
xxd -s 0x178 -l 8 "$WORK/m1/day02-cpp.exe" # data directory 14: all zero
```

### analysis: Step 3: find the config

Three ways to the same place in the ELF: The offsets and header values in this step are those of our base variant. The section table has a section no compiler emits on its own: .hcfg, 0x17b (379) bytes at address 0x402180. The symbol table names its contents: a local object _ZL11config_blob (a file-static config_blob), 0x17b bytes, in .hcfg. And grep finds the ASCII magic HCFG at file offset 8576 = 0x2180, the start of that section. The bytes there are: The layout, which the same lane reuses for

```bash
objdump -h "$WORK/base/day02-cpp.elf" | grep -e hcfg -e rodata
objdump -t "$WORK/base/day02-cpp.elf" | grep -e hcfg -e ' df '
grep -abo HCFG "$WORK/base/day02-cpp.elf"
xxd -s 8576 -l 28 "$WORK/base/day02-cpp.elf"
```

**Expected:** 48 43 46 47 | 01 | 31 | 6f 01 | 00 aa 49 61 | 4a 13 52 50 5c 41 50 58 56 5f 13 ...
"HCFG"       ver  key  length   crc32         payload
...
"HCFG" | version u8 | xor key u8 | length u16 LE | crc32 u32 LE | payload[length]

### exploitation: Step 4: decode it and read the answers

It prints offset=0x2180 version=1 key=0x31 length=367, then the stored and the computed CRC, both 0x6149aa00, then the JSON. The stored CRC is the zlib CRC-32 of the decoded JSON, so a match confirms both the key and the length. The JSON has nine members: campaign, domain, ipv4, url, mutex, windows_path, linux_path, service, host_model. Each analysis_config_ answer is that member as text. The other two answers come from the header: xor_key_hex is the key byte as 0x plus two lowercase hex digits,

```bash
$PY - "$WORK/base/day02-cpp.elf" <<'EOF'
import struct, sys, zlib
d = open(sys.argv[1], 'rb').read()
o = d.find(b'HCFG')
version, key = d[o + 4], d[o + 5]
length, crc = struct.unpack_from('<HI', d, o + 6)
plain = bytes(b ^ key for b in d[o + 12:o + 12 + length])
print(f'offset=0x{o:x} version={version} key=<REDACTED_FLAG> length={length}')
print(f'stored crc=<REDACTED_FLAG> computed crc=<REDACTED_FLAG>')
print(plain.decode())
EOF
```

### analysis: Step 5: the Day 1 sample rides along

The eight d01 answers are read as on every later day: ELF header fields with readelf.py -h, the section and symbol tables with objdump -h and objdump -t, and the body of the function recover_code. The Day 4 write-up (writeups/day-04/binary.md, section 3, step 2) walks through them, and since day01-c.elf here is the very file it describes, the answers are the same: ELF64, x86-64, ET_EXEC, little, 28 section names, 33 symbols and ["mov eax, 8100","ret"]. This prints mov eax, 0x1fa4 for the base sa

```bash
objdump -d --no-show-raw-insn --x86-asm-syntax=intel \
        --disassemble-symbols=recover_code "$WORK/base/day01-c.elf" "$WORK/m2/day01-c.elf"
```

### analysis: What the C++ sample is (not asked, worth knowing)

Read from the bytes of our base variant, never run: The symbol table carries Itanium-mangled names; c++filt turns them into DiscoveryEngine::score(char const*) const, DiscoveryEngine::family() const, the destructor DiscoveryEngine::~DiscoveryEngine() (three symbols at two addresses), vtable for DiscoveryEngine, and typeinfo for and typeinfo name for both DiscoveryEngine and BehaviorEngine. BehaviorEngine is the base class: the third pointer in typeinfo for DiscoveryEngine (at 0x402128) is 0x4020

```bash
objdump -t "$WORK/base/day02-cpp.elf" | c++filt | grep Engine
strings -n 8 "$WORK/base/day02-cpp.elf" | grep -e campaign -e Engine
objdump -d --no-show-raw-insn --x86-asm-syntax=intel --disassemble-symbols=main "$WORK/base/day02-cpp.elf"
```

**Expected:** shows no operand or resolved target in that range.

### analysis: 8. Reproduce offline

No Game Master call is made, and nothing is written outside $WORK (PYTHONDONTWRITEBYTECODE keeps Python from refreshing solvers/binary/pycache). tools/run.py --offline cannot be used here (no attempt.json), so the replay below builds the question list from the d01_ and d02_ questions of the saved Day 3 attempt, hands each Day 2 delivery to the lane solver in the shape the runner would, and compares the result with the Day 4 Time Trial key wherever the sample is the same file. Expected output, wi

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
ID=binary-reverse-engineering-day-02-cpp-and-pe-orientation
WORK=/tmp/day02-binary
export PYTHONDONTWRITEBYTECODE=1
rm -rf "$WORK" && mkdir -p "$WORK" && cp -R "$REPO/challenges/day-02/$ID" "$WORK/att"
cp "$REPO/challenges/day-03/binary-reverse-engineering-day-03-managed-configuration/attempt.json" \
   "$WORK/day03-attempt.json"
cp "$REPO/challenges/day-04/binary-reverse-engineering-day-04-go-runtime-fingerprints/time_trial/key.json" \
   "$WORK/day04-time-trial-key.json"

env -u ONLY -u D02_PICK -u HUNTRESS_TESTING $PY - "$REPO" "$WORK"  {info.filename}"] = body
        files.setdefault(info.filename, body)
    ctx = {"set": 0, "delivery_name": "evidence.zip", "delivery": blob, "attempt": {}}
    got = evidence.solve_set(questions, files, ctx)
    json.dump(got, open(f"{work}/answers-{label}.json", "w"), indent=2)
    line = f"{label:19} {sum(v is not None for v in got.values())}/{len(questions)} answered"
    for day in ("d01", "d02"):
        ids = [q["qid"] for q in questions if q["qid"].startswith(day)]
        if got[f"{day}_artifact_sha256_1"] == judged[f"{day}_artifact_sha256_1"]:
            line += f"; {day} {sum(got[i] == judged[i] for i in ids)}/{len(ids)} equal to the judged key"
        else:
            line += f"; {day} is a sample with no verdict on disk"
    print(line)
EOF
```

**Expected:** output, with nothing on stderr: The answers of each delivery are left in $WORK/answers-.

### analysis: 8. Reproduce offline (command 2)

No Game Master call is made, and nothing is written outside $WORK (PYTHONDONTWRITEBYTECODE keeps Python from refreshing solvers/binary/pycache). tools/run.py --offline cannot be used here (no attempt.json), so the replay below builds the question list from the d01_ and d02_ questions of the saved Day 3 attempt, hands each Day 2 delivery to the lane solver in the shape the runner would, and compares the result with the Day 4 Time Trial key wherever the sample is the same file. Expected output, wi

Documented artifact:
base                16/16 answered; d01 8/8 equal to the judged key; d02 8/8 equal to the judged key
time_trial          16/16 answered; d01 8/8 equal to the judged key; d02 8/8 equal to the judged key
mastery-delivery-1  16/16 answered; d01 8/8 equal to the judged key; d02 is a sample with no verdict on disk
mastery-delivery-2  16/16 answered; d01 is a sample with no verdict on disk; d02 is a sample with no verdict on disk

**Expected:** output, with nothing on stderr: The answers of each delivery are left in $WORK/answers-.

### analysis: 8. Reproduce offline (command 3)

No Game Master call is made, and nothing is written outside $WORK (PYTHONDONTWRITEBYTECODE keeps Python from refreshing solvers/binary/pycache). tools/run.py --offline cannot be used here (no attempt.json), so the replay below builds the question list from the d01_ and d02_ questions of the saved Day 3 attempt, hands each Day 2 delivery to the lane solver in the shape the runner would, and compares the result with the Day 4 Time Trial key wherever the sample is the same file. Expected output, wi

```bash
7zz x -pinfected -o"$WORK/base" "$WORK/att/artifact/evidence.zip"
7zz x -pinfected -o"$WORK/m1"   "$WORK/att/mastery/artifact/delivery-01/evidence.zip"
7zz x -pinfected -o"$WORK/m2"   "$WORK/att/mastery/artifact/delivery-02/evidence.zip"
$PY $REPO/solvers/binary/d02.py  "$WORK/base/day02-cpp.elf" "$WORK/m1/day02-cpp.exe" "$WORK/m2/day02-cpp.elf"
$PY $REPO/solvers/binary/hcfg.py "$WORK/base/day02-cpp.elf" "$WORK/m1/day02-cpp.exe" "$WORK/m2/day02-cpp.elf"
$PY $REPO/solvers/binary/d01.py  "$WORK/base/day01-c.elf" "$WORK/m2/day01-c.elf"
```

**Expected:** output, with nothing on stderr: The answers of each delivery are left in $WORK/answers-.

## Lessons Learned

- Nothing learned on Day 2 was carried over. Whatever Homebase submitted for this sample did not reach this machine, so on Day 4 its conventions were found again from scratch. The d02 agent sent ELF (09:18:33) and ELF64 (09:22:19) before elf (09:22:25): about four minutes on one spelling. The other se
- The Day 2 Mastery had already shown the Windows build. day02-cpp.exe was on this disk from 09:10:35 on Day 4. d02.py's docstring says it handles "the ELF and the MinGW PE builds", and that file was the only d02 PE under challenges/ when the module was last written at 09:22:59 (the Day 4 Mastery deli
- No attempt.json, so no replay and no key. tools/run.py --offline stops with ERROR stopped: --offline: no attempt.json under on a copy of these folders (it checks for the file before it creates a Game Master session). They are outside the 56 saved attempts that got a key.json or golden.json (build-wa
- Member names drifted twice. No prefix on Day 1, dayNN- on Day 2, dNN--variant-NNN from Day 3. d01.py and d02.py accept both prefixed styles through binlib.day_files. The Day 3 module did not at first: the retrospective's test with Day 2 style names (day03-*.dll) had it answer the literal none for fi
- strings is a trap for one field. The campaign is readable in the trace format string. It is tempting to answer from it and guess the rest. The container is the source.
- stdlib zipfile cannot read the delivery. It lists the two names and then raises on read. Use pyzipper or 7zz.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-02/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-02/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
