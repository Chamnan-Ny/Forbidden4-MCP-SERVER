# Pascal's Wager: Day 12, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-302386A586B6E902`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-12/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-12/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim (the same in all three modes): Pascal is betting you won't read its record layouts. Take the wager: unpack the archive stager's structures and read the configuration straight from memory's own filing cabinet. One file is delivered, evidence.zip (31,930,924 bytes on the base; its SHA-256 261fb7a3…c06582fc is specific to our variant). It is an AES-encrypted zip with the password infected, which the standard unzip cannot read (unzip -P infected skips a member with "need PK compat. v5.1"; 7-Zip and pyzipper can). The lane is cumulative, so the zip holds one sample per day so far, thirteen members in all:

## Concept

The prompt, verbatim (the same in all three modes): Pascal is betting you won't read its record layouts. Take the wager: unpack the archive stager's structures and read the configuration straight from memory's own filing cabinet. One file is delivered, evidence.zip (31,930,924 bytes on the base; its SHA-256 261fb7a3…c06582fc is specific to our variant). It is an AES-encrypted zip with the password infected, which the standard unzip cannot read (unzip -P infected skips a member with "need PK compat. v5.1"; 7-Zip and pyzipper can). The lane is cumulative, so the zip holds one sample per day so far, thirteen members in all:

## Objective

Reproduce the documented solution for Pascal's Wager: Day 12, Binary lane and recover the flag.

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

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at offset 18 is 3e 00 = 62, EM_X86_64. So d12_analysis_format = elf and d12_analysis_architecture = x86-64, the lane's judged labels (section 6). d12_analysis_machine is the same fact, and today's question text t

```bash
REPO=~/huntress-ctf
ID=binary-reverse-engineering-day-12-pascal-archive-stager
W=/tmp/d12-binary
mkdir -p "$W/unz" "$W/day-12"
7zz x -pinfected -o"$W/unz" "$REPO/challenges/day-12/$ID/artifact/evidence.zip" d12--variant-000.elf
cd "$W/unz"
shasum -a 256 d12--variant-000.elf     # d12_artifact_sha256_1: 8d3b4351…a6f5a93b (variant-specific)
```

**Expected:** shown are from our variant unless the text says otherwise.

### exploitation: 3. The solve path by hand (command 2)

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at offset 18 is 3e 00 = 62, EM_X86_64. So d12_analysis_format = elf and d12_analysis_architecture = x86-64, the lane's judged labels (section 6). d12_analysis_machine is the same fact, and today's question text t

```bash
file d12--variant-000.elf
# ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, for GNU/Linux 2.4.0, stripped
xxd -l 20 d12--variant-000.elf
# 00000000: 7f45 4c46 0201 0100 0000 0000 0000 0000  .ELF............
# 00000010: 0200 3e00                                ..>.
```

**Expected:** shown are from our variant unless the text says otherwise.

### exploitation: 3. The solve path by hand (command 3)

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at offset 18 is 3e 00 = 62, EM_X86_64. So d12_analysis_format = elf and d12_analysis_architecture = x86-64, the lane's judged labels (section 6). d12_analysis_machine is the same fact, and today's question text t

```bash
objdump -h d12--variant-000.elf | grep -E '^ +[0-9]'
#   1 .note.ABI-tag 00000020 0000000000400190 DATA
#   2 .text         00010d90 0000000000401000 TEXT
#   3 .rodata       000022b8 0000000000412000 DATA
#   4 .data         00004540 00000000004152c0 DATA
#   5 .fpcdata      00000030 0000000000419800 DATA
#   6 .bss          00001f28 0000000000419830 BSS
strings -a d12--variant-000.elf | grep 'FPC '
# FPC 3.2.2 [2021/05/16] for x86_64 - Linux
```

**Expected:** shown are from our variant unless the text says otherwise.

### analysis: 8. Reproduce offline

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given (--replay itself left the copy byte for byte as it was, checked with rsync -anc). tools/preflight.py --replay needs the copy to sit under a day-NN// path, or a --solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal the key, and the seconds (unp

```bash
REPO=~/huntress-ctf
ID=binary-reverse-engineering-day-12-pascal-archive-stager
W=/tmp/d12-binary
mkdir -p "$W/day-12"
rsync -a --exclude members "$REPO/challenges/day-12/$ID/" "$W/day-12/$ID/"
cd "$REPO"
export PYTHONDONTWRITEBYTECODE=1        # no __pycache__ written into the repo
for d in "" /time_trial /mastery; do
  .venv/bin/python tools/preflight.py --replay "$W/day-12/$ID$d" --solver solvers/binary/evidence.py 2>/dev/null |
    .venv/bin/python -c 'import json,sys; j=json.load(sys.stdin); print(j["questions"], j["answered"], j["unsure"], j["equals_key"], j["seconds"])'
done
# 120 120 [] True 0.591
# 120 120 [] True 0.554
# 360 360 [] True 1.627
```

**Expected:** shows no unsure answer because the ledger (challenges/_ledger/binary.

### analysis: 8. Reproduce offline (command 2)

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given (--replay itself left the copy byte for byte as it was, checked with rsync -anc). tools/preflight.py --replay needs the copy to sit under a day-NN// path, or a --solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal the key, and the seconds (unp

```bash
.venv/bin/python solvers/binary/generic.py "$W/unz/d12--variant-000.elf"
#   header: kind=elf container=elf bits=64 endianness=little cpu=x86-64 machine_id=0x3e elf_type=exec
#   config: HCFG at 0x143f0 version=1 key=0x81 crc32=0xe4fc81f8 crc_ok=True members=campaign,domain,ipv4,url,…
#   facts: none found
.venv/bin/python solvers/binary/field_catalog.py "$W/unz/d12--variant-000.elf" \
  analysis_hcfg_offset hcfg_size hcfg_section_name hcfg_virtual_address
#   analysis_hcfg_offset = '82928'
#   hcfg_size = unsure binary.hcfg_size/raw [('header_and_payload', '380')]
#   hcfg_section_name = unsure binary.hcfg_section_name/elf [('section_name', '.data')]
#   hcfg_virtual_address = unsure binary.hcfg_virtual_address/elf [('container_vaddr:hex', '0x4153f0'), ('container_vaddr', '4281328')]
```

**Expected:** shows no unsure answer because the ledger (challenges/_ledger/binary.

### analysis: 8. Reproduce offline (command 3)

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given (--replay itself left the copy byte for byte as it was, checked with rsync -anc). tools/preflight.py --replay needs the copy to sit under a day-NN// path, or a --solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal the key, and the seconds (unp

```bash
.venv/bin/python -c "
import sys, json, time, io, contextlib
sys.path[:0] = ['solvers/binary', 'solvers/common', 'tools']
import evidence
att = json.load(open(sys.argv[1] + '/attempt.json'))
key = json.load(open(sys.argv[1] + '/key.json'))['answers']
qs = [dict(q, qid=q['id'], answer_id=q['id'], member=None) for q in att['questions'] if q['id'].startswith('d12')]
files = {'d12--variant-000.elf': open(sys.argv[2], 'rb').read()}
for _ in range(2):
    t = time.perf_counter()
    with contextlib.redirect_stderr(io.StringIO()):
        out = evidence.solve_set(qs, files, {'set': 1, 'delivery_name': 'evidence.zip', 'delivery': b'', 'attempt': att})
    print(round((time.perf_counter() - t) * 1000, 1), 'ms', len(out), all(out[q['id']] == key[q['id']] for q in qs))
" "$W/day-12/$ID" "$W/unz/d12--variant-000.elf"
# 14.5 ms 10 True
# 1.8 ms 10 True
```

**Expected:** shows no unsure answer because the ledger (challenges/_ledger/binary.

## Lessons Learned

- There was no dead end in the solve; the time went to one probe and to the wire. The base's batch was
- The look-ahead fix for this did not apply. Package B2 was built so that a Day 12 sample with a base64
- The Time Trial slipped in 0.03 s ahead of the refusal; the Mastery did not. Binary's Time Trial batch was
- The re-wording was a risk that happened to cost this lane nothing. 27 questions differ in kind or text
- The lane's notes.md is wrong about one answer. It says the header facts were answered "elf, x86-64,
- The regular attempts are unexplained, again. See the end of section 5. The lane log's NOTE points at the
- generic.py's key cross-check is noise here. It prints "key 0x81 DIFFERS from 0x11+0x10*12+0=0xd1". The
- Two things a person can trip on by hand. field_catalog.py on the command line takes the field without

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-12/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-12/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
