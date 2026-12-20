# Table Manners: Day 3, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C728CF277079A9B1`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-03/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-03/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim: A .NET binary is a database wearing a trench coat. Read the CLI metadata tables — methods, strings, signatures — and find where the configuration is stashed. ilspycmd and strings are your friends. One file is delivered, evidence.zip (10,238 bytes in our base), a WinZip AES-256 archive with the password infected and the archive comment huntress:day03-single. The lane is cumulative, so it holds one sample per day so far: Names and sizes are specific to our variant. The first two members are byte for byte the day01-c.elf and day02-cpp.elf of the Day 2 base saved on this machine. Among the saved deliveries, Day 3 is the first to use the dNN--variant-NNN naming. There are 24 questions, eight per sample, all with normalization exact. Every question is the same template around its id, for example "What is the exact analysis format value for field d03_analysis_format in the

## Concept

The prompt, verbatim: A .NET binary is a database wearing a trench coat. Read the CLI metadata tables — methods, strings, signatures — and find where the configuration is stashed. ilspycmd and strings are your friends. One file is delivered, evidence.zip (10,238 bytes in our base), a WinZip AES-256 archive with the password infected and the archive comment huntress:day03-single. The lane is cumulative, so it holds one sample per day so far: Names and sizes are specific to our variant. The first two members are byte for byte the day01-c.elf and day02-cpp.elf of the Day 2 base saved on this machine. Among the saved deliveries, Day 3 is the first to use the dNN--variant-NNN naming. There are 24 questions, eight per sample, all with normalization exact. Every question is the same template around its id, for example "What is the exact analysis format value for field d03_analysis_format in the

## Objective

Reproduce the documented solution for Table Manners: Day 3, Binary lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- Step 1: unpack and hash
- Step 2: the .NET assembly's headers
- Step 3: where the configuration is stashed

## Tools

python, objdump, strings, file, git

## Phases

### exploitation: 3. The solve path by hand

Work on a copy. Every command below was run as shown on this machine (macOS) for this write-up. 7zz is Homebrew's 7-Zip and objdump is Apple's LLVM objdump. ilspycmd, which the prompt recommends, is not installed here and is not needed.

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
W=/tmp/tablemanners
rm -rf $W && mkdir -p $W
cp -R $REPO/challenges/day-03/binary-reverse-engineering-day-03-managed-configuration $W/att
```

**Expected:** shown on this machine (macOS) for this write-up.

### analysis: Step 1: unpack and hash

Python's zipfile lists the names but cannot read the members. Without a password it raises RuntimeError ("is encrypted, password required"), and with one NotImplementedError ("That compression method is not supported"): the members use method 99, AES. 7zz and pyzipper (in .venv) both read them. The four artifact_sha256_N answers are the lowercase SHA-256 of the day's Nth member in archive order. d03 has two members, so d03_artifact_sha256_1 is the DLL and d03_artifact_sha256_2 is the runtimeconf

```bash
shasum -a 256 $W/att/artifact/evidence.zip     # must equal artifacts[0].sha256 in attempt.json
unzip -z $W/att/artifact/evidence.zip          # prints the comment: huntress:day03-single
7zz x -pinfected -o$W/base $W/att/artifact/evidence.zip
shasum -a 256 $W/base/*
file $W/base/*
```

### analysis: Step 2: the .NET assembly's headers

What to read from each line: After PE\0\0 come 4c 01: COFF machine 0x014c, the 32-bit x86 value. The judge's name for it is i386. The optional header starts at 0x98 with the magic 0b 01 (0x10b), which makes the file PE32. A PE32 optional header keeps its data directories 96 bytes in, so directory 14 (the "COM descriptor", that is the CLI header) is at 0x98 + 96 + 14 * 8 = 0x168. It reads RVA 0x2008, size 0x48. A directory that is not empty is what makes this PE a managed assembly. The .text sect

```bash
D=$W/base/d03--variant-000.dll
xxd -s 0x3c  -l 4  $D      # 80 00 00 00: the PE header is at 0x80
xxd -s 0x80  -l 32 $D      # 50 45 00 00 | 4c 01 | 03 00 ... | 0b 01
xxd -s 0x168 -l 8  $D      # 08 20 00 00 48 00 00 00: data directory 14
xxd -s 0x178 -l 40 $D      # first section header: .text
xxd -s 0x208 -l 16 $D      # the CLI header
xxd -s 0x688 -l 32 $D      # BSJB ... v4.0.30319
```

### analysis: Step 3: where the configuration is stashed

This is the prompt's own route. strings shows the type and field names from the metadata: Those three compiler-made names are the signature of a C# byte array with a constant initializer. The compiler stores the bytes raw in the image, declares a field for them in named after the SHA-256 of the data, gives the field a 379-byte value type, and records where the bytes are in the FieldRVA metadata table. Reading that table (here with dnfile from .venv, which only parses and does not run anything):

```bash
strings -a -n 8 $D | grep -E 'Huntress|PrivateImpl|StaticArrayInit|^[0-9A-F]{64}$'
```

**Expected:** shows the type and field names from the metadata: Those three compiler-made names are the signature of a C# byte array with a constant initializer.

### analysis: Step 3: where the configuration is stashed (command 2)

This is the prompt's own route. strings shows the type and field names from the metadata: Those three compiler-made names are the signature of a C# byte array with a constant initializer. The compiler stores the bytes raw in the image, declares a field for them in named after the SHA-256 of the data, gives the field a 379-byte value type, and records where the bytes are in the FieldRVA metadata table. Reading that table (here with dnfile from .venv, which only parses and does not run anything):

Documented artifact:
Huntress.Binary.Day03
5871FAA661936A4BA2C7BE10230A8DD5C2B9744BF6B9FC0EF6E0BE707E087636
__StaticArrayInitTypeSize=379

**Expected:** shows the type and field names from the metadata: Those three compiler-made names are the signature of a C# byte array with a constant initializer.

### analysis: Step 3: where the configuration is stashed (command 3)

This is the prompt's own route. strings shows the type and field names from the metadata: Those three compiler-made names are the signature of a C# byte array with a constant initializer. The compiler stores the bytes raw in the image, declares a field for them in named after the SHA-256 of the data, gives the field a 379-byte value type, and records where the bytes are in the FieldRVA metadata table. Reading that table (here with dnfile from .venv, which only parses and does not run anything):

```bash
$PY - $D <<'EOF'
import sys, dnfile
pe = dnfile.dnPE(sys.argv[1])
t = pe.net.mdtables
print([str(x.TypeName) for x in t.TypeDef])
print([str(f.Name) for f in t.Field])
for row in t.FieldRva:
    off = pe.get_offset_from_rva(row.Rva)
    print(f'field {row.Field.row.Name}: RVA <REDACTED_FLAG>, file <REDACTED_FLAG>, starts {pe.__data__[off:off+4]!r}')
for row in t.ClassLayout:
    print(f'{row.Parent.row.TypeName}: {row.ClassSize} bytes')
EOF
```

**Expected:** shows the type and field names from the metadata: Those three compiler-made names are the signature of a C# byte array with a constant initializer.

### exploitation: Step 4: decode the container

Both samples carry their config in the same container, which we called HCFG: The payload XORed with the key byte is a UTF-8 JSON object, and the stored CRC is the zlib CRC-32 of the decoded JSON, which is how a hit is confirmed. For our d03 the header reads version 1, key 0x41, length 367 (12 + 367 = 379, the size from step 3), CRC 0xcb6cf23f. The JSON has nine members: campaign, domain, ipv4, url, mutex, windows_path, linux_path, service, host_model. Each analysis_config_ answer is that member

```bash
$PY - $D <<'EOF'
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

### analysis: Step 5: d02, the C++ ELF

Point the script of step 4 at $W/base/d02--variant-000.elf. It prints key 0x31, CRC 0x6149aa00 and the same nine members with day02 values (variant-specific). From that: format is elf, from the magic bytes. config_campaign, _domain, _mutex, _url are the JSON members. config_crc32_hex is the CRC field as 0x plus eight lowercase hex digits (0x6149aa00). xor_key_hex is the key byte as 0x plus two digits (0x31).

```bash
xxd -l 20 $W/base/d02--variant-000.elf                  # 7f 45 4c 46: an ELF
objdump -h $W/base/d02--variant-000.elf | grep hcfg     # section .hcfg, 0x17b bytes, at 0x402180
```

### analysis: Step 6: d01, the plain C ELF

The header shows class ELF64, data "little endian", type EXEC, machine "Advanced Micro Devices X86-64". The answers are ELF64, little, ET_EXEC and x86-64. section_names is every section name in header order, starting with the empty name of the null section (28 names in our variant). symbols is every non-empty name in .symtab in table order, with FILE symbols and versioned names kept (33 names). disassembly is the body of the sample's own function recover_code, one string per instruction. objdump

```bash
E=$W/base/d01--variant-000.elf
$PY $REPO/.venv/bin/readelf.py -h $E
$PY - $E <<'EOF'
import json, sys
from elftools.elf.elffile import ELFFile
e = ELFFile(open(sys.argv[1], 'rb'))
dump = lambda names: json.dumps(names, separators=(',', ':'))
print(dump([s.name for s in e.iter_sections()]))
print(dump([s.name for s in e.get_section_by_name('.symtab').iter_symbols() if s.name]))
EOF
objdump -d --no-show-raw-insn --x86-asm-syntax=intel --disassemble-symbols=recover_code $E
```

**Expected:** shows class ELF64, data "little endian", type EXEC, machine "Advanced Micro Devices X86-64".

### analysis: 8. Reproduce offline

No Game Master request is made by any of this. The copy matters: tools/run.py --offline DIR writes answers.json and answers.dry-run.json into DIR. The four hashes equal the four sha256 values in the attempts (shasum lists base, Time Trial, Mastery 1, Mastery 2; on this machine grep listed the Mastery pair before the Time Trial). Each run prints questions=24 answered=24 format_problems=0 (48 for the Mastery) and ends with offline replay: no Game Master call was made. Then compare the replayed ans

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
ID=binary-reverse-engineering-day-03-managed-configuration
SRC=$REPO/challenges/day-03/$ID
D4=$REPO/challenges/day-04/binary-reverse-engineering-day-04-go-runtime-fingerprints
W=/tmp/tablemanners
rm -rf $W && mkdir -p $W && cp -R "$SRC" $W/att

# the bytes are the ones the attempts name
shasum -a 256 $W/att/artifact/evidence.zip $W/att/time_trial/artifact/evidence.zip \
  $W/att/mastery/artifact/delivery-0?/evidence.zip
grep -h -o '"sha256": "[0-9a-f]*"' $W/att/attempt.json $W/att/time_trial/attempt.json \
  $W/att/mastery/attempt.json

# replay the three attempts
$PY $REPO/tools/run.py $ID            $REPO/solvers/binary/evidence.py --offline $W/att            --quiet
$PY $REPO/tools/run.py $ID/time_trial $REPO/solvers/binary/evidence.py --offline $W/att/time_trial --quiet
$PY $REPO/tools/run.py $ID/mastery    $REPO/solvers/binary/evidence.py --offline $W/att/mastery    --quiet
```

**Expected:** output: The "differ from golden.

### analysis: 8. Reproduce offline (command 2)

No Game Master request is made by any of this. The copy matters: tools/run.py --offline DIR writes answers.json and answers.dry-run.json into DIR. The four hashes equal the four sha256 values in the attempts (shasum lists base, Time Trial, Mastery 1, Mastery 2; on this machine grep listed the Mastery pair before the Time Trial). Each run prints questions=24 answered=24 format_problems=0 (48 for the Mastery) and ends with offline replay: no Game Master call was made. Then compare the replayed ans

```bash
$PY - "$SRC" $W/att "$D4" <<'EOF'
import json, sys
src, copy, d4 = sys.argv[1:4]

def sets(answers):                      # {"set1": {...}, "set2": {...}} or {"": {...}}
    out = {}
    for qid, value in answers.items():
        name, _, bare = qid.rpartition(".")
        out.setdefault(name, {})[bare] = value
    return out

judged = []                             # one dict per set the judge answered CORRECT on Day 4
for sub in ("time_trial", "mastery"):
    key = json.load(open(f"{d4}/{sub}/key.json"))
    assert key["grade"] == "A"
    judged += sets(key["answers"]).values()

for sub in ("", "time_trial", "mastery"):
    got = json.load(open(f"{copy}/{sub}/answers.json"))
    want = json.load(open(f"{src}/{sub}/golden.json"))["answers"]
    diff = [k for k in want if got.get(k) != want[k]]
    print(f"{sub or 'base':10} {len(got)}/{len(want)} answers, differ from golden.json: {diff or 'none'}")
    for name, mine in sets(got).items():
        for day in ("d01", "d02", "d03"):
            part = {k: v for k, v in mine.items() if k.startswith(day)}
            sha = f"{day}_artifact_sha256_1"
            same = [j for j in judged if j.get(sha) == part[sha]]
            if not same:
                verdict = "these bytes are in no Day 4 key"
            elif all(same[0].get(k) == v for k, v in part.items()):
                verdict = f"{len(part)}/{len(part)} equal a Day 4 judged key for the same bytes"
            else:
                verdict = "DIFFERS from the Day 4 judged key"
            print(f"    {name or '-':4} {day} {part[sha][:8]}: {verdict}")
EOF
```

**Expected:** output: The "differ from golden.

### analysis: 8. Reproduce offline (command 3)

No Game Master request is made by any of this. The copy matters: tools/run.py --offline DIR writes answers.json and answers.dry-run.json into DIR. The four hashes equal the four sha256 values in the attempts (shasum lists base, Time Trial, Mastery 1, Mastery 2; on this machine grep listed the Mastery pair before the Time Trial). Each run prints questions=24 answered=24 format_problems=0 (48 for the Mastery) and ends with offline replay: no Game Master call was made. Then compare the replayed ans

Documented artifact:
base       24/24 answers, differ from golden.json: none
    -    d01 a0d3aedd: 8/8 equal a Day 4 judged key for the same bytes
    -    d02 e9ca3054: 8/8 equal a Day 4 judged key for the same bytes
    -    d03 a98b993f: 8/8 equal a Day 4 judged key for the same bytes
time_trial 24/24 answers, differ from golden.json: none
    -    d01 a0d3aedd: 8/8 equal a Day 4 judged key for the same bytes
    -    d02 018d4f5f: these bytes are in no Day 4 key
    -    d03 14b20985: these bytes are in no Day 4 key
mastery    48/48 answers, differ from golden.json: none
    set1 d01 a0d3aedd: 8/8 equal a Day 4 judged key for the same bytes
    set1 d02 e9ca3054: 8/8 equal a Day 4 judged key for the same bytes
    set1 d03 74077ecc: 8/8 equal a Day 4 judged key for the same bytes
    set2 d01 a0d3aedd: 8/8 equal a Day 4 judged key for the same bytes
    set2 d02 a133311c: these bytes are in no Day 4 key
    set2 d03 14b20985: these bytes are in no Day 4 key

**Expected:** output: The "differ from golden.

## Lessons Learned

- Thirty-eight minutes between the base start and the timed modes. From base start to Mastery start was 38 min 17 s. For comparison, the saved Warmups attempts of the same day go from base start to Mastery start in 98 s. What Binary spent the time on is not recorded. On Day 4 the same sample's format
- A label learned on Day 3 was lost with the machine. The Day 3 base was CORRECT, so its format label had been found (pe_cli, by the argument in section 6). Nothing carried it to this machine, and on Day 4 it was found again: first probe (PE32) at 09:16:50, accepted at 09:44:03, 217 rejections, and a
- The prompt points at slower work than the questions need. It recommends a decompiler and names methods, strings and signatures. Seven of the eight d03 answers come from two hashes, three header reads and one magic search, and the eighth is a label. ilspycmd boots a .NET runtime and has no place insi
- The saved answers are not a key. answers.json in the Day 3 folders was last written at 09:34 on Day 4 by a run that answered only d01 (the retrospective calls it a dry run), which is why it holds 8 of 24 ids. Whether an earlier file was replaced is not recorded. tools/run.py, with --dry-run or --off
- No judged key for three samples. d02 variants 005 and 001 and d03 variant 007 appear only in the Day 3 timed deliveries. Their answers here are solver output. The attempts read CORRECT, and the solver's answers for the neighbouring variants match judged keys, but that is not the same as a verdict on
- The first d03.py on this machine was right only for the shape it had seen. The retrospective's deep dive and its reviewer found, on synthetic and rebuilt samples, that it called any PE pe_cli, answered the literal none for a config it failed to find, lost all eight answers (hashes included) when a h
- stdlib zipfile fails on this zip. Use pyzipper or 7zz.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-03/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-03/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
