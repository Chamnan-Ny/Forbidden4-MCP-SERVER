# ProSoft v1.0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F4AE8F1E6CB82BC1`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: rev/prosoft/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/rev/prosoft/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

You have the binary of "ProSoft v1.0." It ships in two editions: Free and Paid. The paid version includes a secret "vault" with important data. Your goal: access the paid vault and retrieve the flag. Files: src/crackme

## Concept

You have the binary of "ProSoft v1.0." It ships in two editions: Free and Paid. The paid version includes a secret "vault" with important data. Your goal: access the paid vault and retrieve the flag. Files: src/crackme

## Objective

Reproduce the documented solution for ProSoft v1.0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Find the license check
- Step 2 — Find the license check (command 2)
- Step 3 — Calculate file offset
- Step 4 — Patch the binary

## Tools

python, objdump, file

## Phases

### analysis: Step 2 — Find the license check

Disassemble and search for the edition gate: Key instructions: 0xCC = FREE TRIAL mode 0xCD = PAID mode

```bash
objdump -d crackme | less
# search: /0xcd
```

### analysis: Step 2 — Find the license check (command 2)

Disassemble and search for the edition gate: Key instructions: 0xCC = FREE TRIAL mode 0xCD = PAID mode

```asm
401159:  movzbl  0x13e2(%rip), %ebx    # reads byte at 0x4024e2
40116a:  cmp     $0xcd, %bl
40116d:  jne     40124e                 # jump to FREE path if not 0xcd
```

### analysis: Step 3 — Calculate file offset

.rodata section starts at VA 0x402000, file offset 0x2000:

Documented artifact:
file_offset = 0x2000 + (0x4024e2 - 0x402000) = 0x24e2

### analysis: Step 4 — Patch the binary

The binary switches to PAID mode → Secret Vault opens → flag is printed.

```python
data = bytearray(open('crackme', 'rb').read())
print(f'Before: <REDACTED_FLAG>')  # 0xcc
data[0x24e2] = 0xcd
open('crackme_patched', 'wb').write(data)
```

### analysis: Step 4 — Patch the binary (command 2)

The binary switches to PAID mode → Secret Vault opens → flag is printed.

```bash
chmod +x crackme_patched && ./crackme_patched
```

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `rev/prosoft/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/rev/prosoft/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
