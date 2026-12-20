# D-Day: Day 11, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2120F1B724C35118`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-11/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-11/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim (the same in all three modes): D templates generate code the way a printing press generates pages — fast, and everywhere. Trace the runtime's template expansions back to the collection config they built. One file is delivered, evidence.zip (31,889,786 bytes on the base; its SHA-256 4dd58e76…b2d744ad is specific to our variant). It is an AES-encrypted zip with the password infected, which the standard unzip cannot read (7-Zip and pyzipper can). The lane is cumulative, so the zip holds one sample per day so far:

## Concept

The prompt, verbatim (the same in all three modes): D templates generate code the way a printing press generates pages — fast, and everywhere. Trace the runtime's template expansions back to the collection config they built. One file is delivered, evidence.zip (31,889,786 bytes on the base; its SHA-256 4dd58e76…b2d744ad is specific to our variant). It is an AES-encrypted zip with the password infected, which the standard unzip cannot read (7-Zip and pyzipper can). The lane is cumulative, so the zip holds one sample per day so far:

## Objective

Reproduce the documented solution for D-Day: Day 11, Binary lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, objdump, strings, file

## Phases

### exploitation: 3. The solve path by hand

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at offset 18 is 3e 00 = 62, EM_X86_64. So d11_analysis_format = elf, d11_analysis_architecture = x86-64 (the lane's judged labels, section 6) and d11_analysis_machine = 62 (the raw e_machine, the integer reading

```bash
REPO=~/huntress-ctf
ID=binary-reverse-engineering-day-11-d-collection-planner
W=/tmp/d11-binary
mkdir -p "$W/unz"
7zz x -pinfected -o"$W/unz" "$REPO/challenges/day-11/$ID/artifact/evidence.zip" d11--variant-000.elf
cd "$W/unz"
shasum -a 256 d11--variant-000.elf     # d11_artifact_sha256_1: a29a3f1d…2b518675 (variant-specific)
```

**Expected:** shown are from our variant unless the text says otherwise.

### exploitation: 3. The solve path by hand (command 2)

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at offset 18 is 3e 00 = 62, EM_X86_64. So d11_analysis_format = elf, d11_analysis_architecture = x86-64 (the lane's judged labels, section 6) and d11_analysis_machine = 62 (the raw e_machine, the integer reading

```bash
file d11--variant-000.elf
# ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked,
#   interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, with debug_info, not stripped
xxd -l 20 d11--variant-000.elf
# 00000000: 7f45 4c46 0201 0100 0000 0000 0000 0000  .ELF............
# 00000010: 0200 3e00                                ..>.
```

**Expected:** shown are from our variant unless the text says otherwise.

### exploitation: 3. The solve path by hand (command 3)

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at offset 18 is 3e 00 = 62, EM_X86_64. So d11_analysis_format = elf, d11_analysis_architecture = x86-64 (the lane's judged labels, section 6) and d11_analysis_machine = 62 (the raw e_machine, the integer reading

```bash
objdump -t d11--variant-000.elf | grep -E ' _Dmain$| _d_run_main$'
# 0000000000404520 g     F .text  0000000000000148 _Dmain
# 0000000000435c70 g     F .text  000000000000009d _d_run_main
strings -a d11--variant-000.elf | grep -E 'ldc-1\.[0-9.]+/bin'
# /dlang/ldc-1.26.0/bin/../import/std/base64.d      (and std/stdio.d, std/utf.d)
objdump -t d11--variant-000.elf | grep -E ' F .*_D4v000'
# 0000000000404190 g     F .text  000000000000021f _D4v00012decodeConfigFZAya
# 0000000000404400 g     F .text  0000000000000114 _D4v0008campaignFZAya
# 00000000004040c0 g     F .text  00000000000000c4 _D4v0008evaluateFAyaZSQu14BehaviorResult
```

**Expected:** shown are from our variant unless the text says otherwise.

### analysis: 8. Reproduce offline

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given (--replay itself left the copy byte for byte as it was). tools/preflight.py --replay needs the copy to sit under a day-NN// path, or a --solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal the key, and the seconds, which differ by a few hundre

```bash
REPO=~/huntress-ctf
ID=binary-reverse-engineering-day-11-d-collection-planner
W=/tmp/d11-binary
mkdir -p "$W/day-11"
rsync -a --exclude members "$REPO/challenges/day-11/$ID/" "$W/day-11/$ID/"
cd "$REPO"
export PYTHONDONTWRITEBYTECODE=1        # no __pycache__ written into the repo
for d in "" /time_trial /mastery; do
  .venv/bin/python tools/preflight.py --replay "$W/day-11/$ID$d" --solver solvers/binary/evidence.py 2>/dev/null |
    .venv/bin/python -c 'import json,sys; j=json.load(sys.stdin); print(j["questions"], j["answered"], j["unsure"], j["equals_key"], j["seconds"])'
done
# 110 110 [] True 0.565
# 110 110 [] True 0.564
# 330 330 [] True 1.622
```

**Expected:** shows no unsure answer because the ledger (challenges/_ledger/binary.

### analysis: 8. Reproduce offline (command 2)

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given (--replay itself left the copy byte for byte as it was). tools/preflight.py --replay needs the copy to sit under a day-NN// path, or a --solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal the key, and the seconds, which differ by a few hundre

```bash
.venv/bin/python solvers/binary/generic.py "$W/unz/d11--variant-000.elf"
#   header: kind=elf container=elf bits=64 endianness=little cpu=x86-64 machine_id=0x3e elf_type=exec
#   config: HCFG at 0x0 version=1 key=0x71 crc32=0x03663005 crc_ok=True members=campaign,domain,ipv4,url,…
.venv/bin/python solvers/binary/field_catalog.py "$W/unz/d11--variant-000.elf" analysis_hcfg_offset hcfg_size hcfg_section_name
#   analysis_hcfg_offset = '368272'
#   hcfg_size = unsure binary.hcfg_size/base64 [('header_and_payload', '380')]
#   hcfg_section_name = unsure binary.hcfg_section_name/elf [('section_name', '.rodata')]
```

**Expected:** shows no unsure answer because the ledger (challenges/_ledger/binary.

### analysis: 8. Reproduce offline (command 3)

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given (--replay itself left the copy byte for byte as it was). tools/preflight.py --replay needs the copy to sit under a day-NN// path, or a --solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal the key, and the seconds, which differ by a few hundre

```bash
(cd  &&
  "$REPO/.venv/bin/python" -B solvers/binary/field_catalog.py "$W/unz/d11--variant-000.elf" analysis_hcfg_offset)
#   analysis_hcfg_offset = unsure binary.hcfg_offset/base64+d11 [('b64_file_offset', '368272')]
```

**Expected:** shows no unsure answer because the ledger (challenges/_ledger/binary.

## Lessons Learned

- There was no dead end in the solve; the minute went to the wire. The base was CORRECT 9.3 s after its
- The 429 came at the 63rd request of the minute. The journal has 62 requests between 09:00:00 and
- The one probe was cheap in requests and dear in order. Row 188's day suffix did what it was built for (a
- The regular attempts are unexplained. See the end of section 5. The alert's wording points at the start
- The start body cost two requests again. routes.json is kept per day, so the Time Trial's first start
- The gate's Mastery projection used yesterday's shape. It took three sets and a 28 s window from Day 10's
- generic.py's key cross-check is noise here. It prints "key 0x71 DIFFERS from 0x11+0x10*11+0=0xc1". The
- Two things a person can trip on by hand. solvers/binary/hcfg.py prints "no config container"

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-11/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-11/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
