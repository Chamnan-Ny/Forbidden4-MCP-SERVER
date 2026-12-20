# Nimble: Day 9, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45B931E4FC0B5AA0`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-09/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-09/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim (the same in all three modes): Nim compiles down to C, but the generated names give it away. Learn to spot Nim's runtime fingerprints hiding inside C-shaped clothing. One file is delivered, evidence.zip (31,479,856 bytes on the base; its SHA-256 a2b66b96…d2f3cc22 is specific to our variant). It is an AES-encrypted zip (7zz l -slt shows AES-256 Deflate per member), password infected. The lane is cumulative, so the zip holds one sample per day so far: file calls the d09 sample "ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, ... not stripped". It is small: 30 section headers, and a .rodata of 0xb18 bytes (file offset 0x7000) that holds every string literal the solve needs.

## Concept

The prompt, verbatim (the same in all three modes): Nim compiles down to C, but the generated names give it away. Learn to spot Nim's runtime fingerprints hiding inside C-shaped clothing. One file is delivered, evidence.zip (31,479,856 bytes on the base; its SHA-256 a2b66b96…d2f3cc22 is specific to our variant). It is an AES-encrypted zip (7zz l -slt shows AES-256 Deflate per member), password infected. The lane is cumulative, so the zip holds one sample per day so far: file calls the d09 sample "ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, ... not stripped". It is small: 30 section headers, and a .rodata of 0xb18 bytes (file offset 0x7000) that holds every string literal the solve needs.

## Objective

Reproduce the documented solution for Nimble: Day 9, Binary lane and recover the flag.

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

Everything below was run on a copy of the base delivery. Values shown are from our variant. Unpack. The standard unzip cannot read AES zips; 7-Zip and pyzipper can. Header fields (format, architecture, machine). The first bytes are the ELF identity: 7f 45 4c 46 is \x7fELF, byte 4 is EI_CLASS (02, 64-bit), byte 5 is EI_DATA (01, little-endian), and the 16-bit e_machine at offset 18 is 3e 00, which is 62, EM_X86_64. So d09_analysis_format = elf and d09_analysis_architecture = x86-64, the lane's te

```bash
REPO=~/huntress-ctf
mkdir -p /tmp/d09 && cd /tmp/d09
cp "$REPO/challenges/day-09/binary-reverse-engineering-day-09-nim-generated-runtime/artifact/evidence.zip" .
7zz x -pinfected evidence.zip
shasum -a 256 d09--variant-000.elf      # d09_artifact_sha256_1: 5c453697…0102b536ad (variant-specific)
```

**Expected:** shown are from our variant.

### exploitation: 3. The solve path by hand (command 2)

Everything below was run on a copy of the base delivery. Values shown are from our variant. Unpack. The standard unzip cannot read AES zips; 7-Zip and pyzipper can. Header fields (format, architecture, machine). The first bytes are the ELF identity: 7f 45 4c 46 is \x7fELF, byte 4 is EI_CLASS (02, 64-bit), byte 5 is EI_DATA (01, little-endian), and the 16-bit e_machine at offset 18 is 3e 00, which is 62, EM_X86_64. So d09_analysis_format = elf and d09_analysis_architecture = x86-64, the lane's te

```bash
xxd -l 20 d09--variant-000.elf
# 00000000: 7f45 4c46 0201 0100 0000 0000 0000 0000  .ELF............
# 00000010: 0200 3e00                                ..>.
```

**Expected:** shown are from our variant.

### exploitation: 3. The solve path by hand (command 3)

Everything below was run on a copy of the base delivery. Values shown are from our variant. Unpack. The standard unzip cannot read AES zips; 7-Zip and pyzipper can. Header fields (format, architecture, machine). The first bytes are the ELF identity: 7f 45 4c 46 is \x7fELF, byte 4 is EI_CLASS (02, 64-bit), byte 5 is EI_DATA (01, little-endian), and the 16-bit e_machine at offset 18 is 3e 00, which is 62, EM_X86_64. So d09_analysis_format = elf and d09_analysis_architecture = x86-64, the lane's te

```bash
nm d09--variant-000.elf | grep -E 'NimMain|__v000_'
# 0000000000406924 T NimMain
# 000000000040691b T NimMainInner
# 000000000040670c T NimMainModule
# 0000000000406621 T campaign__v000_u82
# 0000000000406441 T decodeConfig__v000_u33
# 0000000000406430 T encodedConfig__v000_u31
# 0000000000406417 T eqdestroy___v000_u13
# 0000000000406366 T evaluate__v000_u7
# 000000000040e570 B r__v000_u112
strings -a d09--variant-000.elf | grep -E '\.nim(\.c)?$'
# fatal.nim
# base64.nim
# @mv000.nim.c
# @m..@snim@slib@ssystem@sexceptions.nim.c
# ...                                       (three lines left out)
# @m..@snim@slib@ssystem.nim.c
# @m..@snim@slib@spure@sbase64.nim.c
# ...                                       (five more; fourteen lines in all)
```

**Expected:** shown are from our variant.

### analysis: 8. Reproduce offline

No Game Master request is made by any of this. Work on a copy: tools/preflight.py --replay wrote nothing into the copy in our runs (diff -rq against the original afterwards printed nothing), but tools/run.py --offline rewrites files in the attempt folder. The copy must sit under day-09// so that the replay finds the lane's solver; on a copy anywhere else it stops with "is not under day-NN//: name the solver with --solver PATH". The copy is about 226 MB. Start with $W empty (a second cp -R into a

```bash
REPO=~/huntress-ctf
ID=binary-reverse-engineering-day-09-nim-generated-runtime
W=/tmp/d09-binary
mkdir -p $W/day-09 $W/x $W/empty && cp -R "$REPO/challenges/day-09/$ID" $W/day-09/
cd "$REPO"
shasum -a 256 "$W/day-09/$ID/artifact/evidence.zip"      # a2b66b96…d2f3cc22, the sha256 in attempt.json

# Replay the base, the Time Trial and the Mastery against their keys
for m in . time_trial mastery; do
  .venv/bin/python tools/preflight.py --replay "$W/day-09/$ID/$m" 2>/dev/null |
    .venv/bin/python -c "import json,sys; r=json.load(sys.stdin); print(r['questions'], r['answered'], r['missing'], r['unsure'], r['equals_key'], r['seconds'])"
done
# 90 90 [] [] True 0.591
# 90 90 [] [] True 0.568
# 450 450 [] [] True 2.865
```

**Expected:** returns the value of the accepted name.

### analysis: 8. Reproduce offline (command 2)

No Game Master request is made by any of this. Work on a copy: tools/preflight.py --replay wrote nothing into the copy in our runs (diff -rq against the original afterwards printed nothing), but tools/run.py --offline rewrites files in the attempt folder. The copy must sit under day-09// so that the replay finds the lane's solver; on a copy anywhere else it stops with "is not under day-NN//: name the solver with --solver PATH". The copy is about 226 MB. Start with $W empty (a second cp -R into a

```bash
(cd $W/x && 7zz x -y -pinfected "$W/day-09/$ID/artifact/evidence.zip" 'd09--*' >/dev/null)
.venv/bin/python solvers/binary/generic.py $W/x/d09--variant-000.elf
# (excerpt: three of the seven lines it prints after the path, the config line cut short)
#   header: kind=elf container=elf bits=64 endianness=little cpu=x86-64 machine_id=0x3e elf_type=exec
#   config: HCFG at 0x0 version=1 key=0x51 crc32=0x9614e1a8 crc_ok=True members=campaign,domain,ipv4,url,mutex,...
#   facts: toolchain_markers={"nim":["NimMain","NimMainModule","fatal.nim"]}
.venv/bin/python solvers/binary/hcfg.py $W/x/d09--variant-000.elf
# .../d09--variant-000.elf: no config container     (true of the raw bytes: the container is base64 text)

cat > $W/hook.py <<'EOF'
import sys
sys.path[:0] = ["solvers/binary", "solvers/common"]
import fields_d09
data = open(sys.argv[1], "rb").read()
print(fields_d09.fields("d09--variant-000.elf", data, [{"qid": "d09_analysis_hcfg_offset"}]))
EOF
.venv/bin/python $W/hook.py $W/x/d09--variant-000.elf
# {'d09_analysis_hcfg_offset': '30696'}
```

**Expected:** returns the value of the accepted name.

### analysis: 8. Reproduce offline (command 3)

No Game Master request is made by any of this. Work on a copy: tools/preflight.py --replay wrote nothing into the copy in our runs (diff -rq against the original afterwards printed nothing), but tools/run.py --offline rewrites files in the attempt folder. The copy must sit under day-09// so that the replay finds the lane's solver; on a copy anywhere else it stops with "is not under day-NN//: name the solver with --solver PATH". The copy is about 226 MB. Start with $W empty (a second cp -R into a

```bash
HUNTRESS_CHALLENGES=$W/empty .venv/bin/python $W/hook.py $W/x/d09--variant-000.elf
# {'d09_analysis_hcfg_offset': '??{"k":"binary.hcfg_offset/base64","o":[["b64_file_offset","30696"],
#   ["magic_first_file_offset","30633"],["b64_vaddr","4225000"],["b64_segment_offset","2024"],
#   ["magic_first_vaddr","4224937"],["magic_last_file_offset","30664"],["decoded_offset","0"]]}'}
```

**Expected:** returns the value of the accepted name.

## Lessons Learned

- One unknown field held three challenges for a minute. Neither generic.py (knows('analysis_hcfg_offset')
- The fix cost the gate a full regression. The Time Trial gate took 14.55 s, and challenges/_logs/
- The handoff file's counts went stale. _open/binary-reverse-engineering.json ends the day with state
- "Where is HCFG" has an obvious wrong answer. The magic stands in the file twice as plain text, at 30633
- hcfg.py on the raw sample says "no config container". That is true of the raw bytes and misleading as a
- strings -t d is off by one here, for the reason given in section 3. Take offsets from grep -a -b -o or
- The XOR key does not follow the old pattern. generic.py's cross-check prints "key 0x51 DIFFERS from
- The Mastery gate projected with yesterday's window. Its line says "window 27s", the shape of Day 8's

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-09/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-09/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
