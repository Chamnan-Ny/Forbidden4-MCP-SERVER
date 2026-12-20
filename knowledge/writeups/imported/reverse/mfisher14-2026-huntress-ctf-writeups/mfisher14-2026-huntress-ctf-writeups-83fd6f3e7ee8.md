# Zig Zag: Day 10, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EF16C68A942ABC26`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-10/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-10/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim (the same in all three modes): Zig promises one binary for every platform. Compare the ELF and PE service descriptors side by side and prove they're the same program wearing different uniforms. One file is delivered, evidence.zip (31,546,122 bytes on the base; its SHA-256 9c31fb3a…2b11fc4 is specific to our variant). It is an AES-encrypted zip with the password infected, which the standard unzip cannot read (7-Zip and pyzipper can). The lane is cumulative, so the zip holds one sample per day so far: The prompt talks about an ELF and a PE side by side, but the base delivers only the ELF build of the d10 sample. A PE build of it showed up once, in Mastery set 2 (section 5). No question asks for a comparison.

## Concept

The prompt, verbatim (the same in all three modes): Zig promises one binary for every platform. Compare the ELF and PE service descriptors side by side and prove they're the same program wearing different uniforms. One file is delivered, evidence.zip (31,546,122 bytes on the base; its SHA-256 9c31fb3a…2b11fc4 is specific to our variant). It is an AES-encrypted zip with the password infected, which the standard unzip cannot read (7-Zip and pyzipper can). The lane is cumulative, so the zip holds one sample per day so far: The prompt talks about an ELF and a PE side by side, but the base delivers only the ELF build of the d10 sample. A PE build of it showed up once, in Mastery set 2 (section 5). No question asks for a comparison.

## Objective

Reproduce the documented solution for Zig Zag: Day 10, Binary lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, objdump, strings, file, git

## Phases

### exploitation: 3. The solve path by hand

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at offset 18 is 3e 00 = 62, EM_X86_64. So d10_analysis_format = elf, d10_analysis_architecture = x86-64 (the lane's judged labels) and d10_analysis_machine = 62 (the raw e_machine, the integer reading the judge a

```bash
REPO=~/huntress-ctf
ID=binary-reverse-engineering-day-10-zig-cross-platform-services
mkdir -p /tmp/d10-binary/unz && cd /tmp/d10-binary/unz
7zz x -pinfected "$REPO/challenges/day-10/$ID/artifact/evidence.zip" d10--variant-000.elf
shasum -a 256 d10--variant-000.elf     # d10_artifact_sha256_1: 9b0a03a2…2448e68c7 (variant-specific)
```

**Expected:** shown are from our variant unless the text says otherwise.

### exploitation: 3. The solve path by hand (command 2)

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at offset 18 is 3e 00 = 62, EM_X86_64. So d10_analysis_format = elf, d10_analysis_architecture = x86-64 (the lane's judged labels) and d10_analysis_machine = 62 (the raw e_machine, the integer reading the judge a

```bash
file d10--variant-000.elf
# ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked,
#   interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.0.0, stripped
xxd -l 20 d10--variant-000.elf
# 00000000: 7f45 4c46 0201 0100 0000 0000 0000 0000  .ELF............
# 00000010: 0200 3e00                                ..>.
```

**Expected:** shown are from our variant unless the text says otherwise.

### exploitation: 3. The solve path by hand (command 3)

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at offset 18 is 3e 00 = 62, EM_X86_64. So d10_analysis_format = elf, d10_analysis_architecture = x86-64 (the lane's judged labels) and d10_analysis_machine = 62 (the raw e_machine, the integer reading the judge a

```bash
objdump -s -j .comment d10--variant-000.elf | head -6
#  0000 636c616e 67207665 7273696f 6e203139  clang version 19
#  0010 2e312e37 20286874 7470733a 2f2f6769  .1.7 (https://gi
#  0020 74687562 2e636f6d 2f7a6967 6c616e67  thub.com/ziglang
strings -a d10--variant-000.elf | grep -E 'zig-bootstrap|reached unreachable code'
# reached unreachable code
# clang version 19.1.7 (https://github.com/ziglang/zig-bootstrap de1b01a8…)
# Linker: LLD 19.1.7 (https://github.com/ziglang/zig-bootstrap de1b01a8…)
```

**Expected:** shown are from our variant unless the text says otherwise.

### analysis: 8. Reproduce offline

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given. tools/preflight.py --replay needs the copy to sit under a day-NN// path, or a solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. All three equal their key.json. The Mastery now shows no unsure answer because the ledger and the working tree's conventions.json hold coff_machine; on the morning, before the probe, set 2's

```bash
REPO=~/huntress-ctf
ID=binary-reverse-engineering-day-10-zig-cross-platform-services
W=/tmp/d10-binary
rm -rf "$W" && mkdir -p "$W/day-10"
rsync -a --exclude members "$REPO/challenges/day-10/$ID/" "$W/day-10/$ID/"
cd "$REPO"
for d in "" /time_trial /mastery; do
  .venv/bin/python tools/preflight.py --replay "$W/day-10/$ID$d" --solver solvers/binary/evidence.py 2>/dev/null |
    .venv/bin/python -c 'import json,sys; j=json.load(sys.stdin); print(j["questions"], j["answered"], j["unsure"], j["equals_key"], j["seconds"])'
done
# 100 100 [] True 0.516
# 100 100 [] True 0.545
# 300 300 [] True 1.504
```

**Expected:** shows no unsure answer because the ledger and the working tree's conventions.

### analysis: 8. Reproduce offline (command 2)

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given. tools/preflight.py --replay needs the copy to sit under a day-NN// path, or a solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. All three equal their key.json. The Mastery now shows no unsure answer because the ledger and the working tree's conventions.json hold coff_machine; on the morning, before the probe, set 2's

```bash
mkdir -p "$W/unz" "$W/m2"
(cd "$W/unz" && 7zz x -pinfected "$W/day-10/$ID/artifact/evidence.zip" d10--variant-000.elf)
(cd "$W/m2" && 7zz x -pinfected "$W/day-10/$ID/mastery/artifact/delivery-02/evidence.zip" d10--variant-001.exe)
.venv/bin/python -I solvers/binary/fields_d10.py "$W/unz/d10--variant-000.elf" "$W/m2/d10--variant-001.exe"
# ... ['', '.interp', ..., '.data', '.hcfg', '.bss', '.comment', '.shstrtab']
# ... ['.text', '.rdata', '.buildid', '.data', '.pdata', '.hcfg', '.tls', '.rsrc', '.reloc']
.venv/bin/python solvers/binary/generic.py "$W/unz/d10--variant-000.elf" 2>&1 | grep -E 'header|config:'
# header: kind=elf container=elf bits=64 endianness=little cpu=x86-64 machine_id=0x3e elf_type=exec
# config: HCFG at 0x20440 version=1 key=0x61 crc32=0xceda03ad crc_ok=True members=...
```

**Expected:** shows no unsure answer because the ledger and the working tree's conventions.

## Lessons Learned

- One unknown field held three challenges for a minute, again. Neither generic.py nor field_catalog.py
- The fix probably waited on a rate-limit pause. fields_d10.py existed at 09:00:39 and a solver run with
- The PE build was the only surprise in the timed modes, and only the ladder could absorb it. The base and
- The start body changed under us. The Game Master stopped offering run_for_time today; the Time Trial's
- The gate's Mastery projection used yesterday's shape. It projected five sets in a 20 s window from Day 9's
- The handoff file's counts went stale, as on Day 9. _open/binary-reverse-engineering.json ends the day
- generic.py's key cross-check is noise here. It prints "key 0x61 DIFFERS from 0x11+0x10*10+0=0xb1". The
- Two things a person can trip on by hand. The LLVM objdump -h on macOS shows section names and addresses

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-10/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-10/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
