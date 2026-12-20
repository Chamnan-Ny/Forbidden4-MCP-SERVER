# Binary, Day 17: " Decoder Ring" (encoded configuration recovery)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37359B0F27EAF7C2`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-17/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-17/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same on all three modes): The configuration is encoded, but the decoder ships with the binary — a ring waiting for its secret. Recover the reversible decoder and read what it was hiding. What is delivered. One evidence.zip, an AES-256 zip with the password infected. The base copy's sha256 is cdbe7f08… and its size is 32,831,470 bytes (both variant-specific). Its zip comment is huntress:day17-single. It has 20 members, one sample for each day d01 to d17. d03 adds a .runtimeconfig.json beside its .dll, d15 has a stripped and a symbolized ELF, and d16 has a direct and a compact .wasm. The new member is d17--variant-000.elf (1,393,288 bytes), an x86-64 ELF built with GNAT 14.2.0 (Ada). tools/qdiff.py found 1 member new, 19 kept, and no new extension or magic (drift.md). The questions. The lane is cumulative, with 204 questions, twelve for each of d01 to d17. drift.md: "160 ids sh

## Concept

Prompt (the same on all three modes): The configuration is encoded, but the decoder ships with the binary — a ring waiting for its secret. Recover the reversible decoder and read what it was hiding. What is delivered. One evidence.zip, an AES-256 zip with the password infected. The base copy's sha256 is cdbe7f08… and its size is 32,831,470 bytes (both variant-specific). Its zip comment is huntress:day17-single. It has 20 members, one sample for each day d01 to d17. d03 adds a .runtimeconfig.json beside its .dll, d15 has a stripped and a symbolized ELF, and d16 has a direct and a compact .wasm. The new member is d17--variant-000.elf (1,393,288 bytes), an x86-64 ELF built with GNAT 14.2.0 (Ada). tools/qdiff.py found 1 member new, 19 kept, and no new extension or magic (drift.md). The questions. The lane is cumulative, with 204 questions, twelve for each of d01 to d17. drift.md: "160 ids sh

## Objective

Reproduce the documented solution for Binary, Day 17: " Decoder Ring" (encoded configuration recovery) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3.1 The HCFG container (d17, and every config field of earlier days)
- 3.1 The HCFG container (d17, and every config field of earlier days) (command 2)
- 3.2 `hcfg_storage`: where and how the container is stored

## Tools

python, strings, file

## Phases

### exploitation: 3. The solve path by hand

Work on a copy. The zip is AES-encrypted (WinZip AES, compression method 99), so the macOS unzip cannot open it; use pyzipper from the venv. Every command in this section runs from the repository root, and the scripts need the venv (pyelftools, capstone, pefile): the system has no python, only python3 without those modules.

```bash
cd ~/huntress-ctf
mkdir -p /tmp/bx17/x
.venv/bin/python -I -c "import pyzipper,sys; z=pyzipper.AESZipFile(sys.argv[1]); z.setpassword(b'infected'); z.extractall(sys.argv[2])" \
  challenges/day-17/binary-reverse-engineering-day-17-encoded-configuration-recovery/artifact/evidence.zip /tmp/bx17/x
```

### analysis: 3.1 The HCFG container (d17, and every config field of earlier days)

Every native sample since d02 carries its config in the same container. The bytes are HCFG, then a version byte, a one-byte XOR key, a little-endian u16 payload length and a little-endian u32 CRC-32 of the decoded payload. The payload starts at byte 12: XOR every byte with the key and the result is UTF-8 JSON. The script below finds every literal container, checks its CRC and names the ELF section that holds it. It also decodes a base64 carrier, whose text starts SENGR (the base64 of HCFG). The

```python
# hcfg_find.py: .venv/bin/python -I hcfg_find.py FILE   (keep the script outside the extracted folder)
import io, json, struct, sys, zlib, base64, re
data = open(sys.argv[1], "rb").read()

def section_of(off):
    from elftools.elf.elffile import ELFFile
    if data[:4] != b"\x7fELF":
        return None
    for s in ELFFile(io.BytesIO(data)).iter_sections():
        if s["sh_type"] != "SHT_NOBITS" and s["sh_offset"]  0 and zlib.crc32(payload) == crc
    print(f"offset={pos} section={section_of(pos)} version={ver} key=<REDACTED_FLAG> len={ln} crc=<REDACTED_FLAG> crc_ok={ok}")
    if ok:
        print("  ", json.dumps(json.loads(payload), separators=(",", ":")))
    pos = data.find(b"HCFG", pos + 1)

for m in re.finditer(rb"SENGR[A-Za-z0-9+/]+=*", data):
    raw = base64.b64decode(m.group())
    key = raw[5]; ln, crc = struct.unpack_from(" 0 and zlib.crc32(payload) == crc}")
```

**Expected:** the result is UTF-8 JSON.

### analysis: 3.1 The HCFG container (d17, and every config field of earlier days) (command 2)

Every native sample since d02 carries its config in the same container. The bytes are HCFG, then a version byte, a one-byte XOR key, a little-endian u16 payload length and a little-endian u32 CRC-32 of the decoded payload. The payload starts at byte 12: XOR every byte with the key and the result is UTF-8 JSON. The script below finds every literal container, checks its CRC and names the ELF section that holds it. It also decodes a base64 carrier, whose text starts SENGR (the base64 of HCFG). The

Documented artifact:
offset=207432 section=.rodata version=1 key=0x73 len=367 crc=0x265cc435 crc_ok=True
   {"campaign":"BR17-000","domain":"node-000.day17.example.invalid","ipv4":"{target_ip}",
    "url":"https://node-000.day17.example.invalid/api/BR17-000","mutex":"Global\\HuntressBR17_000", ...}

**Expected:** the result is UTF-8 JSON.

### analysis: 3.2 `hcfg_storage`: where and how the container is stored

Run the script above on the six asked samples: With the enum's rules from section 2, the reading is mechanical. For d12 the rule's extra condition (a decoder reference to the record start) is met. File offset 82928 lies in .data (address 0x4152c0, file offset 0x142c0), so the record starts at address 0x4153f0. The function at 0x401150 loads the key byte from [0x4153f5], loads the record start with movabs rax, 0x4153f0, reads the length from bytes +6 and +7, and in its loop XORs byte [0x4153fc +

```bash
.venv/bin/python -I -c "
import io; from elftools.elf.elffile import ELFFile; from capstone import Cs, CS_ARCH_X86, CS_MODE_64
t = ELFFile(io.BytesIO(open('/tmp/bx17/x/d12--variant-000.elf','rb').read())).get_section_by_name('.text')
for i in Cs(CS_ARCH_X86, CS_MODE_64).disasm(t.data()[0x401150 - t['sh_addr']:][:0x7c], 0x401150):
    print(hex(i.address), i.mnemonic, i.op_str)"
```

**Expected:** shows it (addresses are those of our variant): Under the base's original wording ("exact artifact-derived value", no list) only base64 could be read off the bytes.

### exploitation: 3.3 `d01`: marker, symbol table and `recover_code`

Base (d01--variant-000.elf): has .symtab: True, marker BR01-CATALOG-000, and the function is mov eax, 0x1fa4; ret. So recover_code is 8100 and the disassembly is ["mov eax, 8100","ret"], with the immediate in decimal, the form the base's key.json holds and AGENTS.md lists as judged. Time Trial (d01--variant-014.elf, from time_trial/artifact/evidence.zip): has .symtab: False, marker BR01-CATALOG-014, and no recover_code symbol. Every symbol-derived field is then absent: has_symtab is false, symbo

```python
# d01_recover.py: .venv/bin/python -I d01_recover.py FILE
import io, sys
from capstone import CS_ARCH_X86, CS_MODE_64, Cs
from elftools.elf.elffile import ELFFile
elf = ELFFile(io.BytesIO(open(sys.argv[1], "rb").read()))
symtab = elf.get_section_by_name(".symtab")
print("has .symtab:", symtab is not None)
marker = elf.get_section_by_name(".huntress")
print("marker:", marker.data().split(b"\0")[0].decode() if marker else None)
syms = [s for s in (symtab.iter_symbols() if symtab else []) if s.name == "recover_code"]
if not syms:
    print("recover_code symbol: absent -> recover_code = none, disassembly = []")
for s in syms:
    sec = elf.get_section(s["st_shndx"])
    start = s["st_value"] - sec["sh_addr"]
    for i in Cs(CS_ARCH_X86, CS_MODE_64).disasm(sec.data()[start:start + s["st_size"]], s["st_value"]):
        print(f"  <REDACTED_FLAG>  {i.mnemonic} {i.op_str}")
```

### analysis: 8. Reproduce offline

Make a copy (never replay in place: the tools write into the attempt folder). Then replay each mode with the lane solver. No request is made. The ledger supplies the accepted names, so the day's picks come out plain. Expected: "answered": 204 (base and Time Trial) and 1020 (Mastery), "missing": [], "unsure": [], "equals_key": true, "repeats_rejected": []. These replays took about 0.88, 0.86 and 4.26 s on this machine (the JSON's seconds). The hand scripts of section 3 (hcfg_find.py, d01_recover.

```bash
cd ~/huntress-ctf
B=challenges/day-17/binary-reverse-engineering-day-17-encoded-configuration-recovery
R=/tmp/bx17/day-17/binary-reverse-engineering-day-17-encoded-configuration-recovery
mkdir -p $R/time_trial $R/mastery
cp -R $B/{attempt.json,artifact,key.json,verdicts.jsonl} $R/
cp -R $B/time_trial/{attempt.json,artifact,key.json,verdicts.jsonl} $R/time_trial/
cp -R $B/mastery/{attempt.json,artifact,key.json,verdicts.jsonl} $R/mastery/
.venv/bin/python tools/preflight.py --replay $R            --solver solvers/binary/evidence.py
.venv/bin/python tools/preflight.py --replay $R/time_trial --solver solvers/binary/evidence.py
.venv/bin/python tools/preflight.py --replay $R/mastery    --solver solvers/binary/evidence.py
```

**Expected:** shown there.

## Lessons Learned

- _storage_token answers base64 whenever there is no CRC-valid literal container. It never checks that a
- It answers raw_const_array for any non-.hcfg ELF section without checking the enum's decoder-reference
- the stderr of evidence.py for a none it withheld;
- drift.md's new fields against the timed attempt.json (nine ids changed format between the base and the
- the magic of each Mastery member (PE builds appear only in timed variants);
- for any field whose value no byte states, whether the asked set matches any property of the files before

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-17/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-17/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
