# Go Fish: Day 4, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B781A64FEDCA32F`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-04/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-04/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim: Go binaries are chatty: they ship with build info, function names, and file paths baked right in. Fish them out and map what this one was built to do. One file is delivered, evidence.zip (852,723 bytes). It is a WinZip AES-256 archive with the password infected. The lane is cumulative, so the zip holds one sample for each day so far, not only the Go binary. In our base variant: Member names and sizes are specific to our variant. There are 32 questions, eight per sample. Every question has normalization exact and is built from one template that only repeats its id, for example: "What is the exact analysis elf class value for field d01_analysis_elf_class in the delivered evidence set?" The id is the only description of what is wanted. The exact-text format says: "exact artifact-derived value only, without quotes or explanatory text unless quotes are part of the value;

## Concept

The prompt, verbatim: Go binaries are chatty: they ship with build info, function names, and file paths baked right in. Fish them out and map what this one was built to do. One file is delivered, evidence.zip (852,723 bytes). It is a WinZip AES-256 archive with the password infected. The lane is cumulative, so the zip holds one sample for each day so far, not only the Go binary. In our base variant: Member names and sizes are specific to our variant. There are 32 questions, eight per sample. Every question has normalization exact and is built from one template that only repeats its id, for example: "What is the exact analysis elf class value for field d01_analysis_elf_class in the delivered evidence set?" The id is the only description of what is wanted. The exact-text format says: "exact artifact-derived value only, without quotes or explanatory text unless quotes are part of the value;

## Objective

Reproduce the documented solution for Go Fish: Day 4, Binary lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- Step 1: unpack and hash
- Step 1: unpack and hash (command 2)
- Step 2: d01, the plain C ELF

## Tools

python, objdump, strings, file

## Phases

### exploitation: 3. The solve path by hand

Work on a copy. The commands below were run exactly as shown on this machine (macOS). 7zz is Homebrew's 7-Zip. objdump is Apple's LLVM objdump, and two of its flags are LLVM spellings: with GNU objdump use -M intel and --disassemble=recover_code.

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
SRC=$REPO/challenges/day-04/binary-reverse-engineering-day-04-go-runtime-fingerprints
mkdir -p /tmp/gofish && cp -R "$SRC" /tmp/gofish/att && cd /tmp/gofish
```

**Expected:** shown on this machine (macOS).

### analysis: Step 1: unpack and hash

Python's zipfile lists the names but cannot read the members: they use compression method 99 (AES), and read() raises NotImplementedError. 7zz can, and so can pyzipper: The five artifact_sha256_N answers are the lowercase SHA-256 of the day's Nth member in archive order. d03 has two members, so d03_artifact_sha256_1 is the DLL and d03_artifact_sha256_2 is the runtimeconfig.json.

```bash
shasum -a 256 att/artifact/evidence.zip      # must equal artifacts[0].sha256 in attempt.json
7zz x -pinfected -obase att/artifact/evidence.zip
shasum -a 256 base/*
```

### analysis: Step 1: unpack and hash (command 2)

Python's zipfile lists the names but cannot read the members: they use compression method 99 (AES), and read() raises NotImplementedError. 7zz can, and so can pyzipper: The five artifact_sha256_N answers are the lowercase SHA-256 of the day's Nth member in archive order. d03 has two members, so d03_artifact_sha256_1 is the DLL and d03_artifact_sha256_2 is the runtimeconfig.json.

```bash
$PY -c "import pyzipper,sys; pyzipper.AESZipFile(sys.argv[1]).extractall(sys.argv[2], pwd=b'infected')" att/artifact/evidence.zip base2
```

### analysis: Step 2: d01, the plain C ELF

The header shows class ELF64, data "little endian", type EXEC, machine "Advanced Micro Devices X86-64". The answers are ELF64, little, ET_EXEC and x86-64 (the spellings are covered in section 6). section_names is every section name in header order, starting with the empty name of the null section at index 0. symbols is every non-empty name in .symtab, in table order, with FILE symbols and versioned names such as libc_start_main@GLIBC_2.34 kept and .dynsym left out. In our variant that is 28 sect

```bash
$PY $REPO/.venv/bin/readelf.py -h base/d01--variant-000.elf
objdump -h base/d01--variant-000.elf          # section table, full names
objdump -t base/d01--variant-000.elf          # .symtab
objdump -d --no-show-raw-insn --x86-asm-syntax=intel \
        --disassemble-symbols=recover_code base/d01--variant-000.elf
```

**Expected:** shows class ELF64, data "little endian", type EXEC, machine "Advanced Micro Devices X86-64".

### analysis: Step 2: d01, the plain C ELF (command 2)

The header shows class ELF64, data "little endian", type EXEC, machine "Advanced Micro Devices X86-64". The answers are ELF64, little, ET_EXEC and x86-64 (the spellings are covered in section 6). section_names is every section name in header order, starting with the empty name of the null section at index 0. symbols is every non-empty name in .symtab, in table order, with FILE symbols and versioned names such as libc_start_main@GLIBC_2.34 kept and .dynsym left out. In our variant that is 28 sect

```bash
$PY - <<'EOF'
import json
from elftools.elf.elffile import ELFFile
e = ELFFile(open('base/d01--variant-000.elf', 'rb'))
dump = lambda names: json.dumps(names, separators=(',', ':'))
print(dump([s.name for s in e.iter_sections()]))
print(dump([s.name for s in e.get_section_by_name('.symtab').iter_symbols() if s.name]))
EOF
```

**Expected:** shows class ELF64, data "little endian", type EXEC, machine "Advanced Micro Devices X86-64".

### analysis: Step 3: the config container in d02, d03 and d04

All three samples carry their config in the same container, which we called HCFG: The payload XORed with the key byte is a UTF-8 JSON object. The stored CRC is the zlib CRC-32 of the decoded JSON, which is how a hit is confirmed. In our variant the magic is at 0x2180 in d02 (its .hcfg section), 0x1898 in d03 (the static array initializer behind Program.Config) and 0x1baa60 in d04 (inside .noptrdata). The d04 header bytes are 48 43 46 47 | 01 | 51 | 6f 01 | 00 76 74 2b: version 1, key 0x51, lengt

```bash
grep -abo HCFG base/d02--variant-000.elf base/d03--variant-000.dll base/d04--variant-000.elf
xxd -s 1813088 -l 32 base/d04--variant-000.elf
```

**Expected:** "HCFG" | version u8 | xor key u8 | length u16 LE | crc32 u32 LE | payload[length]

### analysis: Step 3: the config container in d02, d03 and d04 (command 2)

All three samples carry their config in the same container, which we called HCFG: The payload XORed with the key byte is a UTF-8 JSON object. The stored CRC is the zlib CRC-32 of the decoded JSON, which is how a hit is confirmed. In our variant the magic is at 0x2180 in d02 (its .hcfg section), 0x1898 in d03 (the static array initializer behind Program.Config) and 0x1baa60 in d04 (inside .noptrdata). The d04 header bytes are 48 43 46 47 | 01 | 51 | 6f 01 | 00 76 74 2b: version 1, key 0x51, lengt

```bash
$PY - base/d04--variant-000.elf <<'EOF'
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

**Expected:** "HCFG" | version u8 | xor key u8 | length u16 LE | crc32 u32 LE | payload[length]

### analysis: Step 4: d03, the .NET assembly

After PE\0\0 the first two bytes are 4c 01: machine 0x014c, which the judge calls i386. The optional header starts at 0x98 with the magic 0b 01 (0x10b), which makes it PE32. A PE32 optional header keeps its data directories 96 bytes in, so directory 14 is at 0x98 + 96 + 14 * 8 = 0x168. It reads RVA 0x2008, size 0x48: not empty, so the image has a CLI header and is a .NET assembly. The metadata root starts with BSJB and carries its version string 16 bytes in: v4.0.30319. That string, verbatim wit

```bash
xxd -s 0x3c -l 4 base/d03--variant-000.dll     # e_lfanew = 0x80
xxd -s 0x80 -l 32 base/d03--variant-000.dll    # PE\0\0, then the COFF header
xxd -s 0x168 -l 8 base/d03--variant-000.dll    # data directory 14, the CLI header
grep -abo BSJB base/d03--variant-000.dll       # metadata root, at 1672
xxd -s 1672 -l 32 base/d03--variant-000.dll
```

### analysis: Step 5: d04, the Go binary

7f 45 4c 46 02 01 is an ELF, 64-bit, little-endian. Offset 0x12 holds 3e 00: machine 62, x86-64. So format is elf and architecture is x86-64. Together with the hash and the HCFG fields from step 3, that is all eight d04 answers. The material the prompt describes is there too, and worth knowing how to read even though no question used it: The build info block starts with the 14-byte magic \xff Go buildinf: (grep finds the text after the two leading bytes ff 20), then a pointer-size byte (8) and a

```bash
xxd -l 20 base/d04--variant-000.elf
```

### analysis: Step 5: d04, the Go binary (command 2)

7f 45 4c 46 02 01 is an ELF, 64-bit, little-endian. Offset 0x12 holds 3e 00: machine 62, x86-64. So format is elf and architecture is x86-64. Together with the hash and the HCFG fields from step 3, that is all eight d04 answers. The material the prompt describes is there too, and worth knowing how to read even though no question used it: The build info block starts with the 14-byte magic \xff Go buildinf: (grep finds the text after the two leading bytes ff 20), then a pointer-size byte (8) and a

```bash
grep -abo 'Go buildinf:' base/d04--variant-000.elf     # 1806338; the magic starts 2 bytes earlier, at 0x1b9000
xxd -s $((0x1b9000)) -l 48 base/d04--variant-000.elf
dd if=base/d04--variant-000.elf bs=1 skip=$((0x1b9020)) count=760 2>/dev/null | strings -n 4
$PY $REPO/solvers/binary/d04.py base/d04--variant-000.elf
```

### analysis: 8. Reproduce offline

No Game Master call is made. tools/run.py --offline DIR writes answers.json and answers.dry-run.json into DIR, so it must point at a copy, never at the saved attempt. Each run should print questions=32 answered=32 format_problems=0 (64 for the Mastery) and end with offline replay: no Game Master call was made. Then compare the replayed answers with what is saved. For the two timed modes that is answers.submitted.json, the batch the judge answered CORRECT. The base has no such file, so this compa

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
ID=binary-reverse-engineering-day-04-go-runtime-fingerprints
SRC=$REPO/challenges/day-04/$ID
rm -rf /tmp/gofish && mkdir -p /tmp/gofish && cp -R "$SRC" /tmp/gofish/att
cd "$REPO"

$PY tools/run.py $ID            solvers/binary/evidence.py --offline /tmp/gofish/att            --quiet
$PY tools/run.py $ID/time_trial solvers/binary/evidence.py --offline /tmp/gofish/att/time_trial --quiet
$PY tools/run.py $ID/mastery    solvers/binary/evidence.py --offline /tmp/gofish/att/mastery    --quiet
```

**Expected:** base       32/32 answers, mismatches: none
time_trial 32/32 answers, mismatches: none
mastery    64/64 answers, mismatches: none

### analysis: 8. Reproduce offline (command 2)

No Game Master call is made. tools/run.py --offline DIR writes answers.json and answers.dry-run.json into DIR, so it must point at a copy, never at the saved attempt. Each run should print questions=32 answered=32 format_problems=0 (64 for the Mastery) and end with offline replay: no Game Master call was made. Then compare the replayed answers with what is saved. For the two timed modes that is answers.submitted.json, the batch the judge answered CORRECT. The base has no such file, so this compa

```bash
$PY - "$SRC" /tmp/gofish/att <<'EOF'
import json, sys
src, copy = sys.argv[1:3]
for sub, key in (("", "answers.json"), ("time_trial", "answers.submitted.json"), ("mastery", "answers.submitted.json")):
    want = json.load(open(f"{src}/{sub}/{key}"))
    got = json.load(open(f"{copy}/{sub}/answers.json"))
    diff = [k for k in want if got.get(k) != want[k]]
    print(f"{sub or 'base':10} {len(got)}/{len(want)} answers, mismatches: {diff or 'none'}")
EOF
```

**Expected:** base       32/32 answers, mismatches: none
time_trial 32/32 answers, mismatches: none
mastery    64/64 answers, mismatches: none

## Lessons Learned

- pe_cli: 27 minutes and 217 rejections. The first probe was PE32 at 09:16:50; the accepted one was send 219 at 09:44:03 (217 rejected, one unanswered because of the rate limit). pe-cli had been tried at 09:26:05, as send 16, and pe/cli, pe+cli and PE/CLI by 09:32:42. Only 15 of the 219 contained an u
- Disassembly: 11 minutes and 30 rejections. The very first probe, at 09:17:28, was right except for the number base (0x1fa4 instead of 8100). Later probes moved further away (other functions, AT&T syntax, GNU objdump output saved under objdump/) before the main thread tried decimal at 09:28:47.
- ELF and ELF64 before elf: about 3 to 4 minutes each on d02 and d04. d04's ELF64 was rejected at 09:18:37 and its elf accepted at 09:21:51. The d02 agent, whose ELF had been rejected at 09:18:33, still sent ELF64 at 09:22:19 before elf at 09:22:25, half a minute after the d04 agent had the answer. Th
- Two probers on one field. The d03 agent and the main thread both probed d03_analysis_format: 219 sends for 184 distinct values, 35 duplicates, and the rate-limit trip. The d01 agent sent eight more disassembly probes at 09:29 after the main thread's answer had been accepted at 09:28:47.
- The main thread held the last label. No probe is logged between 09:32:42 and 09:43:56 while the lane sat one answer short. The retrospective attributes that gap to the main thread working on Script Analysis; that is its inference from file times, not an observation.
- Eight minutes before the first start. Release was 09:00:00; the base attempt started at 09:08:03, and solvers/binary/ was created at 09:07:55 (retrospective timeline). Every module, including those for the Day 1 to 3 samples, was written during the solve.
- The prompt pointed at the wrong work. d04.py parses the Go build info and pclntab, as the prompt suggests. No question needed either.
- stdlib zipfile fails on this zip. It lists the names and then raises on read. Use pyzipper or 7zz.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-04/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-04/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
