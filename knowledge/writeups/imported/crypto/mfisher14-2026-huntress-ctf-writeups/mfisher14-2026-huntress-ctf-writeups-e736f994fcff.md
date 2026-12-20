# Swift Justice: Day 8, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-865E97D6AFB6DB2A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-08/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-08/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim (the same in all three modes): Swift binaries speak in protocols and hide their networking in plain sight. Follow the symbols to the URL configuration and see where this one phones home. One file is delivered, evidence.zip (31,454,414 bytes on the base; the base SHA-256 2f6bce1c…5e94f31b is specific to our variant). It is an AES-encrypted zip (every member has flag bit 0x1 set), password infected. The lane is cumulative, so the zip holds one sample per day so far: file calls the d08 sample "ELF 64-bit LSB executable, x86-64, dynamically linked, ... not stripped". It is big because the Swift libraries are inside it: .text is 14.6 MB and .rodata 35.9 MB, and the 143,792-entry .symtab holds Foundation's own functions ($s20FoundationEssentials…, $s30FoundationInternationalization…) beside the program's. The program itself is a module named HuntressDay08 (object HuntressD

## Concept

The prompt, verbatim (the same in all three modes): Swift binaries speak in protocols and hide their networking in plain sight. Follow the symbols to the URL configuration and see where this one phones home. One file is delivered, evidence.zip (31,454,414 bytes on the base; the base SHA-256 2f6bce1c…5e94f31b is specific to our variant). It is an AES-encrypted zip (every member has flag bit 0x1 set), password infected. The lane is cumulative, so the zip holds one sample per day so far: file calls the d08 sample "ELF 64-bit LSB executable, x86-64, dynamically linked, ... not stripped". It is big because the Swift libraries are inside it: .text is 14.6 MB and .rodata 35.9 MB, and the 143,792-entry .symtab holds Foundation's own functions ($s20FoundationEssentials…, $s30FoundationInternationalization…) beside the program's. The program itself is a module named HuntressDay08 (object HuntressD

## Objective

Reproduce the documented solution for Swift Justice: Day 8, Binary lane and recover the flag.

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

What follows was tested on a copy of the base delivery. Values shown are from our variant. Unpack. The standard unzip cannot read AES zips; 7-Zip and pyzipper can. Header fields (format, architecture, ELF class, machine). The first bytes of the file are the ELF identity: 7f 45 4c 46 is \x7fELF (format elf). Byte 4 is EI_CLASS (02 means 64-bit), byte 5 is EI_DATA (01, little-endian), and the 16-bit e_machine at offset 18 is 3e 00, which is 62, EM_X86_64. So d08_analysis_format = elf and d08_analy

```bash
REPO=~/huntress-ctf
mkdir -p /tmp/d08 && cd /tmp/d08
cp "$REPO/challenges/day-08/binary-reverse-engineering-day-08-swift-network-configuration/artifact/evidence.zip" .
7zz x -pinfected evidence.zip            # `7zz l -slt -pinfected evidence.zip` shows "AES-256 Deflate" per member
shasum -a 256 d08--variant-000.elf      # d08_artifact_sha256_1: a700832c…ecb0f8b529 (variant-specific)
```

**Expected:** shown are from our variant.

### exploitation: 3. The solve path by hand (command 2)

What follows was tested on a copy of the base delivery. Values shown are from our variant. Unpack. The standard unzip cannot read AES zips; 7-Zip and pyzipper can. Header fields (format, architecture, ELF class, machine). The first bytes of the file are the ELF identity: 7f 45 4c 46 is \x7fELF (format elf). Byte 4 is EI_CLASS (02 means 64-bit), byte 5 is EI_DATA (01, little-endian), and the 16-bit e_machine at offset 18 is 3e 00, which is 62, EM_X86_64. So d08_analysis_format = elf and d08_analy

```bash
xxd -l 20 d08--variant-000.elf
# 00000000: 7f45 4c46 0201 0100 0000 0000 0000 0000  .ELF............
# 00000010: 0200 3e00                                ..>.
```

**Expected:** shown are from our variant.

### exploitation: 3. The solve path by hand (command 3)

What follows was tested on a copy of the base delivery. Values shown are from our variant. Unpack. The standard unzip cannot read AES zips; 7-Zip and pyzipper can. Header fields (format, architecture, ELF class, machine). The first bytes of the file are the ELF identity: 7f 45 4c 46 is \x7fELF (format elf). Byte 4 is EI_CLASS (02 means 64-bit), byte 5 is EI_DATA (01, little-endian), and the 16-bit e_machine at offset 18 is 3e 00, which is 62, EM_X86_64. So d08_analysis_format = elf and d08_analy

```bash
nm d08--variant-000.elf | grep HuntressDay08 | xcrun swift-demangle
# 0000000000415f00 t HuntressDay08.encodedConfig() -> Swift.String
# 0000000000415f20 t HuntressDay08.decodeConfig() -> Swift.String
# 0000000000415d00 t HuntressDay08.campaign() -> Swift.String
# 00000000004166c0 t ... HuntressDay08.NetworkConfiguration.evaluate(Swift.String) -> (Swift.String, Swift.Int)
# 0000000003816128 b HuntressDay08.engine : HuntressDay08.NetworkConfiguration
# 0000000001584ff0 d protocol descriptor for HuntressDay08.BehaviorEngine
```

**Expected:** shown are from our variant.

### analysis: 8. Reproduce offline

Work on a copy. tools/run.py, even with --offline, rewrites files inside an attempt folder. tools/preflight.py --replay makes no request. It needs --solver when the folder is not under challenges/day-NN/. Expected: 80/80 for the base and the Time Trial and 400/400 for each Mastery attempt, equals_key: True, no missing or unsure ids. The base and Time Trial replay in about 0.8 s each and each Mastery in 3.7 to 4.0 s. For the two failed attempts the key is the 320 and 310 ids the judge accepted. T

```bash
REPO=~/huntress-ctf
SRC=$REPO/challenges/day-08/binary-reverse-engineering-day-08-swift-network-configuration
mkdir -p /tmp/d08-replay && cp -R "$SRC" /tmp/d08-replay/base
cd "$REPO"
for d in base base/time_trial base/mastery \
         base/mastery/history/ \
         base/mastery/history/; do
  .venv/bin/python tools/preflight.py --replay /tmp/d08-replay/$d --solver solvers/binary/evidence.py 2>/dev/null |
    python3 -c "import json,sys; d=json.load(sys.stdin); print({k: d[k] for k in ('questions','answered','missing','unsure','equals_key','seconds')})"
done
```

### analysis: 8. Reproduce offline (command 2)

Work on a copy. tools/run.py, even with --offline, rewrites files inside an attempt folder. tools/preflight.py --replay makes no request. It needs --solver when the folder is not under challenges/day-NN/. Expected: 80/80 for the base and the Time Trial and 400/400 for each Mastery attempt, equals_key: True, no missing or unsure ids. The base and Time Trial replay in about 0.8 s each and each Mastery in 3.7 to 4.0 s. For the two failed attempts the key is the 320 and 310 ids the judge accepted. T

```bash
mkdir -p /tmp/d08-nofast/solvers && cp -R solvers/binary solvers/common /tmp/d08-nofast/solvers/
rm /tmp/d08-nofast/solvers/binary/d08.py
.venv/bin/python tools/preflight.py --replay /tmp/d08-replay/base --solver /tmp/d08-nofast/solvers/binary/evidence.py
```

## Lessons Learned

- The answer format kind matters. generic.py answered d08_analysis_elf_class and d08_analysis_machine
- A 67 MB sample turns a correct solver into a slow one. The general layers() walk found the config but
- The Mastery budget did not grow with the deliveries. The ladder capped the solver at 2.0 s for a whole
- A frozen fields file blocks a new field. fields_d06.py (Day 6) did not know
- API change at the opening. timed_intent_not_available on five Time Trial starts (and
- The prompt's hint was accurate. "Follow the symbols" leads to HuntressDay08.encodedConfig() in an
- Not used: d08_cx_dev.py, the complex racer's wider header reader (integers for e_type, EI_DATA, Mach-O

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-08/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-08/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
