# C ELF Orientation: Day 1, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6FBFAEB549826711`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-01/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-01/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt is not recorded. What is delivered. One evidence.zip per delivery, holding one small ELF. Unlike every later day, the Day 1 zips are plain deflate archives: no encryption, no archive comment, member time stamp 1980-01-01, and a member name with no day prefix. From Day 2 on the zips are AES-encrypted with the password infected, carry a comment such as huntress:day02-single, and name the Day 1 sample day01-c.elf (Day 2) or d01--variant-000.elf (Days 3 and 4). All four are builds of one tiny C program (the three unstripped ones name their source file challenge.c): ELF64, x86-64, little-endian, type EXEC, dynamically linked, entry point 0x401030. Each has a custom section .huntress holding a marker string, and one six-byte function of its own that returns a constant. The questions are not recorded. Two traces of them survive: 1. solvers/binary/d01.py still computes five fields und

## Concept

The prompt is not recorded. What is delivered. One evidence.zip per delivery, holding one small ELF. Unlike every later day, the Day 1 zips are plain deflate archives: no encryption, no archive comment, member time stamp 1980-01-01, and a member name with no day prefix. From Day 2 on the zips are AES-encrypted with the password infected, carry a comment such as huntress:day02-single, and name the Day 1 sample day01-c.elf (Day 2) or d01--variant-000.elf (Days 3 and 4). All four are builds of one tiny C program (the three unstripped ones name their source file challenge.c): ELF64, x86-64, little-endian, type EXEC, dynamically linked, entry point 0x401030. Each has a custom section .huntress holding a marker string, and one six-byte function of its own that returns a constant. The questions are not recorded. Two traces of them survive: 1. solvers/binary/d01.py still computes five fields und

## Objective

Reproduce the documented solution for C ELF Orientation: Day 1, Binary lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- Step 1: unpack and hash
- Step 2: the ELF header
- Step 3: the section table and the marker

## Tools

python, objdump, strings, file, git

## Phases

### exploitation: 3. The solve path by hand

Work on a copy. The commands were run as shown on this machine (macOS) and gave the output described. objdump is Apple's LLVM objdump (version 21.0.0). GNU objdump takes -M intel for --x86-asm-syntax=intel and --disassemble=NAME for --disassemble-symbols=NAME; those two were not run here, because no GNU objdump was found on this machine. Its output looks different in any case: the Day 4 folder keeps a GNU objdump 2.45.1 listing of the catalog build (objdump/intel-noraw.txt), which prints the fun

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
SRC=$REPO/challenges/day-01/binary-reverse-engineering-day-01-c-elf-orientation
W=/tmp/d01elf
rm -rf "$W" && mkdir -p "$W" && cp -R "$SRC" "$W/att"
```

**Expected:** shown on this machine (macOS) and gave the output described.

### analysis: Step 1: unpack and hash

No password is needed. Normally the zip's own SHA-256 is checked against the value in the start response; here there is no saved response to check against. For the record, the four zips hash locally to 90bb41ce9d55... (base), 419b677ca569... (time trial), 0f1b9afeaef7... (mastery delivery 1) and 7151db62bad2... (mastery delivery 2). artifact_sha256_1 is the lowercase SHA-256 of the ELF itself (the first and only file of the day in the archive), not of the zip; the member hashes are in the table

```bash
unzip -l "$W/att/artifact/evidence.zip"
unzip -o -q "$W/att/artifact/evidence.zip"                     -d "$W/base"
unzip -o -q "$W/att/time_trial/artifact/evidence.zip"          -d "$W/tt"
unzip -o -q "$W/att/mastery/artifact/delivery-01/evidence.zip" -d "$W/m1"
unzip -o -q "$W/att/mastery/artifact/delivery-02/evidence.zip" -d "$W/m2"
shasum -a 256 "$W"/base/* "$W"/tt/* "$W"/m1/* "$W"/m2/*
```

### analysis: Step 2: the ELF header

readelf prints class ELF64, data "2's complement, little endian", type EXEC (Executable file), machine "Advanced Micro Devices X86-64", entry point 0x401030, 27 section headers. The same facts in the raw bytes: The spellings on the right are the judge's for the first four rows (section 6): readelf prints EXEC, and the accepted answer is the constant's name, ET_EXEC. The entry_point spelling is only what d01.py prints; no entry point has been judged on this machine.

```bash
file "$W/base/symbol-orientation.elf"
$PY $REPO/.venv/bin/readelf.py -h "$W/base/symbol-orientation.elf"
xxd -l 64 "$W/base/symbol-orientation.elf"
```

### analysis: Step 3: the section table and the marker

section_names is every section name in header order, starting with the empty name of the null section at index 0. For our base variant that is 27 names: .huntress is not a section a compiler emits by itself: it is the author's. In our base variant it is 0x18 bytes at 0x402010 and holds the NUL-terminated text BR01-SYMBOL-ORIENTATION. The marker is that text without the NUL. The other three variants read BR01-SECTION-BEACON, BR01-STRIPPED-PROFILE and BR01-IMMEDIATE-RECOVERY: the marker is the mem

```bash
objdump -h "$W/base/symbol-orientation.elf"
objdump -s -j .huntress "$W/base/symbol-orientation.elf"
strings -a "$W/base/symbol-orientation.elf" | grep BR01
```

**Expected:** ["",".interp",".note.gnu.property",".note.ABI-tag",".gnu.hash",".dynsym",".dynstr",".gnu.version",".gnu.version_r",".rela.dyn",".init",".text",".fini",".rodata",".huntress",".eh_frame_hdr",".eh_frame",".init_array",".fini_array",".dynamic",".got",".got.plt",".data",".bss",".symtab",".strtab",".shstrtab"]

### analysis: Step 3: the section table and the marker (command 2)

section_names is every section name in header order, starting with the empty name of the null section at index 0. For our base variant that is 27 names: .huntress is not a section a compiler emits by itself: it is the author's. In our base variant it is 0x18 bytes at 0x402010 and holds the NUL-terminated text BR01-SYMBOL-ORIENTATION. The marker is that text without the NUL. The other three variants read BR01-SECTION-BEACON, BR01-STRIPPED-PROFILE and BR01-IMMEDIATE-RECOVERY: the marker is the mem

```bash
objdump -h "$W/base/symbol-orientation.elf" | grep -E '\.symtab|\.strtab'   # two lines
objdump -h "$W/m1/stripped-profile.elf"     | grep -E '\.symtab|\.strtab'   # nothing
```

**Expected:** ["",".interp",".note.gnu.property",".note.ABI-tag",".gnu.hash",".dynsym",".dynstr",".gnu.version",".gnu.version_r",".rela.dyn",".init",".text",".fini",".rodata",".huntress",".eh_frame_hdr",".eh_frame",".init_array",".fini_array",".dynamic",".got",".got.plt",".data",".bss",".symtab",".strtab",".shstrtab"]

### analysis: Step 4: the symbol table and the sample's own function

symbols is every non-empty name in .symtab, in table order. FILE symbols (crt1.o, challenge.c, crtstuff.c twice) and versioned names (libc_start_main@GLIBC_2.34) stay in; .dynsym is not used. In our base variant the table has 35 entries, two of them nameless, so the answer has 33 names. This prints both JSON answers in the compact form the format asks for: To find the function the sample is about, drop everything the C runtime contributes (_start, _init, _fini, frame_dummy, register_tm_clones an

```bash
objdump -t "$W/base/symbol-orientation.elf"
```

### analysis: Step 4: the symbol table and the sample's own function (command 2)

symbols is every non-empty name in .symtab, in table order. FILE symbols (crt1.o, challenge.c, crtstuff.c twice) and versioned names (libc_start_main@GLIBC_2.34) stay in; .dynsym is not used. In our base variant the table has 35 entries, two of them nameless, so the answer has 33 names. This prints both JSON answers in the compact form the format asks for: To find the function the sample is about, drop everything the C runtime contributes (_start, _init, _fini, frame_dummy, register_tm_clones an

```bash
$PY - "$W/base/symbol-orientation.elf" <<'EOF'
import json, sys
from elftools.elf.elffile import ELFFile
e = ELFFile(open(sys.argv[1], 'rb'))
dump = lambda names: json.dumps(names, separators=(',', ':'))
print(dump([s.name for s in e.iter_sections()]))
symtab = e.get_section_by_name('.symtab')
print(dump([s.name for s in symtab.iter_symbols() if s.name] if symtab else []))
EOF
```

### analysis: Step 4: the symbol table and the sample's own function (command 3)

symbols is every non-empty name in .symtab, in table order. FILE symbols (crt1.o, challenge.c, crtstuff.c twice) and versioned names (libc_start_main@GLIBC_2.34) stay in; .dynsym is not used. In our base variant the table has 35 entries, two of them nameless, so the answer has 33 names. This prints both JSON answers in the compact form the format asks for: To find the function the sample is about, drop everything the C runtime contributes (_start, _init, _fini, frame_dummy, register_tm_clones an

```bash
objdump -t "$W/base/symbol-orientation.elf" | grep -E ' g +F \.text'
```

### analysis: Step 5: the disassembly and the constant

objdump prints two instructions, mov eax, 0x539 and ret, with a tab between mnemonic and operands. The judged form of the disassembly answer is one string per instruction, Intel syntax, one space after the mnemonic, , between operands, and the immediate in decimal. Applied to our base variant that gives ["mov eax, 1337","ret"]. The constant the function returns is 1337. The conventions used in steps 2 to 5 (the header spellings, the leading empty section name, the symbol list, the decimal disass

```bash
objdump -d --no-show-raw-insn --x86-asm-syntax=intel \
        --disassemble-symbols=recover_code "$W/base/symbol-orientation.elf"
printf '%d\n' 0x539
```

**Expected:** returns is 1337.

### analysis: Step 6: the stripped variant

stripped-profile.elf has 25 sections: .symtab and .strtab are gone, and objdump -t prints an empty table. .dynsym holds only the two imports (libc_start_main, gmon_start), so the function's name cannot be recovered. Two things survive stripping: .huntress is a loaded section, so the marker is read exactly as in step 3. The code. .text has the same address and size (0x401020, 0x106 bytes) as in the three unstripped files, where the function sits at 0x401120, so look at the same address: The first

```bash
objdump -d --no-show-raw-insn --x86-asm-syntax=intel \
        --start-address=0x401120 --stop-address=0x401126 "$W/m1/stripped-profile.elf"
objdump -d --no-show-raw-insn --x86-asm-syntax=intel -j .text "$W/m1/stripped-profile.elf" | head -24
```

**Expected:** shows mov eax, 0x1003 and ret.

### analysis: 8. Reproduce offline

No Game Master call is made. There is no saved attempt to replay for Day 1, so the reproduction has two parts: the analyzer on copies of the four Day 1 files, and the judged d01_* answers through a replay of the Day 4 attempts. Part 1: the four Day 1 files. d01.py prints the hash and the twelve fields per file. This checks the variant-specific values quoted in this writeup: Expected output (the stripped file is the one with the empty disassembly): These values are the solver's output, not judged

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
SRC=$REPO/challenges/day-01/binary-reverse-engineering-day-01-c-elf-orientation
W=/tmp/d01elf
rm -rf "$W" && mkdir -p "$W" && cp -R "$SRC" "$W/att"
unzip -o -q "$W/att/artifact/evidence.zip"                     -d "$W/base"
unzip -o -q "$W/att/time_trial/artifact/evidence.zip"          -d "$W/tt"
unzip -o -q "$W/att/mastery/artifact/delivery-01/evidence.zip" -d "$W/m1"
unzip -o -q "$W/att/mastery/artifact/delivery-02/evidence.zip" -d "$W/m2"

$PY $REPO/solvers/binary/d01.py "$W/base/symbol-orientation.elf" "$W/tt/section-beacon.elf" \
    "$W/m1/stripped-profile.elf" "$W/m2/immediate-recovery.elf"
```

**Expected:** time_trial d01 answers 8, mismatches against the judged key: none
mastery    d01 answers 16, mismatches against the judged key: none

### analysis: 8. Reproduce offline (command 2)

No Game Master call is made. There is no saved attempt to replay for Day 1, so the reproduction has two parts: the analyzer on copies of the four Day 1 files, and the judged d01_* answers through a replay of the Day 4 attempts. Part 1: the four Day 1 files. d01.py prints the hash and the twelve fields per file. This checks the variant-specific values quoted in this writeup: Expected output (the stripped file is the one with the empty disassembly): These values are the solver's output, not judged

```bash
$PY - "$REPO" "$W" <<'EOF'
import json, sys
repo, w = sys.argv[1:3]
sys.path.insert(0, f"{repo}/solvers/binary")
import d01
expect = {   # marker, function, constant, number of sections, number of symbols
    "base/symbol-orientation.elf": ("BR01-SYMBOL-ORIENTATION", "recover_code", "1337", 27, 33),
    "tt/section-beacon.elf":       ("BR01-SECTION-BEACON", "inspect_section", "2049", 27, 33),
    "m1/stripped-profile.elf":     ("BR01-STRIPPED-PROFILE", "none", "none", 25, 0),
    "m2/immediate-recovery.elf":   ("BR01-IMMEDIATE-RECOVERY", "recover_code", "7331", 27, 33),
}
for rel, want in expect.items():
    a = d01.analyze(open(f"{w}/{rel}", "rb").read())
    got = (a["analysis_marker"], a["analysis_exported_symbol"], a["analysis_recover_code"],
           len(json.loads(a["analysis_section_names"])), len(json.loads(a["analysis_symbols"])))
    print(f"{rel:28} {'ok' if got == want else 'DIFFERENT'}  {a['analysis_disassembly']}")
EOF
```

**Expected:** time_trial d01 answers 8, mismatches against the judged key: none
mastery    d01 answers 16, mismatches against the judged key: none

## Lessons Learned

- The Day 1 solve left nothing behind. No solver, notes or answers from Day 1 reached this machine, so on Day 4 the Day 1 analyzer was written again in the middle of that day's solve: solvers/binary/ was created at 09:07:55, the Day 4 base started at 09:08:03, and the eighth d01_* answer was accepted
- The artifacts were re-downloaded without the attempt. The four zips were saved on Day 4 with no attempt.json, so the question contract of Day 1 is lost, tools/run.py --offline refuses the folder ("no attempt.json"), and freeze_keys.py wrote neither a key nor a golden snapshot for it. The other four
- The disassembly format cost 11 minutes on Day 4 (09:17:28 to 09:28:47). The first probe was right except for the number base (0x1fa4 for 8100). The next 21 moved further away (other functions, AT&T, addresses, bytes) before decimal was tried. Eight more rejections are logged at 09:29:07 to 09:29:09,
- Two one-probe corrections: EXEC to ET_EXEC and the missing empty section name, both rejected at 09:17:27 and accepted at 09:18:00.
- Member names came in three schemes (bare names on Day 1, day01- on Day 2, d01--variant- from Day 3). d01.py survives that because it falls back to recognising the sample by its .huntress section.
- The stripped variant is a known gap. The solver has no answer for the constant or the function on it and answers [] for the two lists. The constant can be read by hand at the same address and in main. Nothing on disk says whether a later day will deliver a stripped Day 1 sample.
- Zip handling differs by day. Day 1 zips are plain; from Day 2 they are AES. pyzipper and 7zz read both; Python's zipfile reads only the Day 1 kind.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-01/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-01/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
