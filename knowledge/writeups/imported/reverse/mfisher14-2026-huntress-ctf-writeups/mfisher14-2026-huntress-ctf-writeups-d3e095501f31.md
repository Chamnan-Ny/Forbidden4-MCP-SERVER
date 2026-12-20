# Binary — Day 15: " Stripped" (assembly and symbol loss)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BEE166DEBB7D815`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-15/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-15/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (base): No symbols. No names. Just raw assembly and the calling conventions it can't hide. Reconstruct the stripped functions from the instructions alone — the stack never lies. That prompt frames a disassembly/reversing exercise. In practice none of the graded questions ask you to reconstruct a function. The dramatic framing is a red herring relative to what is scored: the ten d15 questions are the binary lane's usual *header-identification and embedded-config* fields, now asked once per build of the sample. What is delivered. One evidence.zip (base variant sha256 a297e832…). Unzipped it holds 17 members — one sample per earlier day (ELF, a .NET dll+runtimeconfig.json, Go/Rust ELFs, two Java jars, …) — plus the two new Day 15 members, listed in this archive order: Both are ELF 64-bit LSB executables for x86-64. They are the same program built twice: one with its symbol table kept

## Concept

Prompt (base): No symbols. No names. Just raw assembly and the calling conventions it can't hide. Reconstruct the stripped functions from the instructions alone — the stack never lies. That prompt frames a disassembly/reversing exercise. In practice none of the graded questions ask you to reconstruct a function. The dramatic framing is a red herring relative to what is scored: the ten d15 questions are the binary lane's usual *header-identification and embedded-config* fields, now asked once per build of the sample. What is delivered. One evidence.zip (base variant sha256 a297e832…). Unzipped it holds 17 members — one sample per earlier day (ELF, a .NET dll+runtimeconfig.json, Go/Rust ELFs, two Java jars, …) — plus the two new Day 15 members, listed in this archive order: Both are ELF 64-bit LSB executables for x86-64. They are the same program built twice: one with its symbol table kept

## Objective

Reproduce the documented solution for Binary — Day 15: " Stripped" (assembly and symbol loss) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 2a. The two artifact hashes
- 2b. Architecture, format, machine — from the ELF header
- 2c. The embedded config — `campaign` and `domain

## Tools

python, file

## Phases

### analysis: 1. The task

Prompt (base): No symbols. No names. Just raw assembly and the calling conventions it can't hide. Reconstruct the stripped functions from the instructions alone — the stack never lies. That prompt frames a disassembly/reversing exercise. In practice none of the graded questions ask you to reconstruct a function. The dramatic framing is a red herring relative to what is scored: the ten d15 questions are the binary lane's usual *header-identification and embedded-config* fields, now asked once per

**Expected:** d15--variant-000-symbolized.elf     (16160 bytes, "not stripped")
d15--variant-000-stripped.elf       (14360 bytes, "stripped")

### analysis: 2a. The two artifact hashes

d15_artifact_sha256_1 and _2 are the SHA-256 of the Day 15 members in archive order. The zip lists …-symbolized.elf first, so _1 is the symbolized build and _2 is the stripped one: (Full hashes are variant-specific and in key.json; both appear verbatim in the delivered zip's member bytes.) Watch the order: naming them by filename instead of by archive index is the easy way to swap _1 and _2.

Documented artifact:
$ shasum -a 256 members/d15--variant-000-symbolized.elf members/d15--variant-000-stripped.elf
83a58b2e…  d15--variant-000-symbolized.elf     # -> d15_artifact_sha256_1
b97e0d28…  d15--variant-000-stripped.elf       # -> d15_artifact_sha256_2

### analysis: 2b. Architecture, format, machine — from the ELF header

The identification bytes the answers read — class, data-encoding, e_type, e_machine (bytes 0–19) — are untouched by stripping, so both builds answer these identically. (Stripping *does* rewrite the section-table pointers further into the 64-byte header — e_shoff, e_shnum, e_shstrndx all change because the stripped build has two fewer sections — but those bytes are not read for any answer here.) Read bytes 0–19: format → elf (the magic \x7fELF). architecture → x86-64 (the name for e_machine == 62

```bash
python3 - <<'PY'
import struct
for role in ("stripped","symbolized"):
    d=open(f"members/d15--variant-000-{role}.elf","rb").read()
    assert d[:4]==b"\x7fELF"
    ei_class={1:"ELF32",2:"ELF64"}[d[4]]            # byte 4
    ei_data ={1:"little",2:"big"}[d[5]]             # byte 5
    e_type,e_machine=struct.unpack_from("<HH",d,16) # bytes 16-19
    print(role, ei_class, ei_data, "e_type",e_type, "e_machine",e_machine)
PY
stripped    ELF64 little e_type 2 e_machine 62
symbolized  ELF64 little e_type 2 e_machine 62
```

### analysis: 2c. The embedded config — `campaign` and `domain`

Every binary-lane sample since the C++ day carries an HCFG container in its data: a 12-byte header then a single-byte-XOR-encrypted UTF-8 JSON blob, CRC-32 checked. Both Day 15 builds hold the same container at the same offset. Decode it: So (variant-000 values, variant-specific): config_campaign → BR15-000 config_domain → node-000.day15.example.invalid Two sanity checks the lane always applies, both pass here: CRC: the stored crc32 equals the CRC-32 of the decoded JSON (crc_ok=True), so the dec

Documented artifact:
HCFG | version u8 | xor_key u8 | length u16(LE) | crc32 u32(LE) | payload[length]
payload XOR xor_key  ->  UTF-8 JSON;  crc32 == zlib.crc32(decoded JSON)

### analysis: 2c. The embedded config — `campaign` and `domain` (command 2)

Every binary-lane sample since the C++ day carries an HCFG container in its data: a 12-byte header then a single-byte-XOR-encrypted UTF-8 JSON blob, CRC-32 checked. Both Day 15 builds hold the same container at the same offset. Decode it: So (variant-000 values, variant-specific): config_campaign → BR15-000 config_domain → node-000.day15.example.invalid Two sanity checks the lane always applies, both pass here: CRC: the stored crc32 equals the CRC-32 of the decoded JSON (crc_ok=True), so the dec

Documented artifact:
$ ~/huntress-ctf/.venv/bin/python -I \
      solvers/binary/hcfg.py members/d15--variant-000-stripped.elf
…stripped.elf: offset=0x210d version=1 key=0xb1 crc32=0xc348914e crc_ok=True
  campaign = BR15-000
  domain = node-000.day15.example.invalid
  ipv4 = {target_ip}
  url = https://node-000.day15.example.invalid/api/BR15-000
  mutex = Global\HuntressBR15_000
  windows_path = C:\ProgramData\HuntressLab\day15\BR15-000.dat
  linux_path = /var/tmp/huntress-lab/day15/BR15-000.dat
  service = HuntressLab-Day15-000
  host_model = workstation

### analysis: 7. Reproduce offline

Never run tools/run.py (even --offline) against the saved attempt — it rewrites files inside the folder. Copy first, then work on the copy. Use the repo venv. The --replay run reproduces key.json offline (the gate did it in 0.43 s). To see just the d15 decode without the whole dispatcher, hcfg.py and the header snippet above are enough.

```bash
cd ~/huntress-ctf
SRC=challenges/day-15/binary-reverse-engineering-day-15-assembly-and-symbol-loss
cp -r "$SRC" /tmp/d15b && cd /tmp/d15b

# the members are already extracted in the copied members/ dir; the commands below use it.
# to extract evidence.zip yourself: it is AES-encrypted (password "infected"), so use pyzipper,
# not system unzip:
~/huntress-ctf/.venv/bin/python -I -  campaign, domain (and the rest)
~/huntress-ctf/.venv/bin/python -I \
    ~/huntress-ctf/solvers/binary/hcfg.py \
    members/d15--variant-000-stripped.elf

# full replay of all 150 ids against the saved key, no Game Master call:
~/huntress-ctf/.venv/bin/python -I \
    ~/huntress-ctf/tools/preflight.py \
    --replay /tmp/d15b --solver ~/huntress-ctf/solvers/binary/evidence.py
```

## Lessons Learned

- The prompt is a decoy. "Reconstruct the stripped functions from the instructions alone — the
- The one real gap: the build word. The armed opener's generic.py did not know the
- Don't swap the two hashes. _1/_2 follow *archive order* (symbolized then stripped), which is
- Stripped vs symbolized is a non-issue for what's graded. Both builds share the ELF header and
- First thing to check next time: the handoff qdiff (new, members_new, format_changed). Here

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-15/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-15/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
