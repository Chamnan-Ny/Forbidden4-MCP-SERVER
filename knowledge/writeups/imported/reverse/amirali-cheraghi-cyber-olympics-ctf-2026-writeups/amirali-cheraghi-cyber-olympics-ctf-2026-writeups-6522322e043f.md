# ASIS-ARCH

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55CE5601FCA3D984`
> Repository: amirali-cheraghi-cyber/olympics-ctf-2026-writeups
> Original path: challenges/ASIS-ARCH/README.md
> Source: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/ASIS-ARCH/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

ASIS-ARCH is a reverse-engineering challenge built around a custom 16-bit virtual architecture. Instead of directly executing the provided ROM using a standard CPU architecture, the challenge uses a custom instruction set and an encoded instruction format. The main difficulty comes from the fact that instructions cannot simply be read as normal opcodes. The solver has to reconstruct several layers of the virtual machine: 1. ROM loading 2. Entry-point recovery 3. Instruction decoding 4. Byte permutation 5. Per-address decoding parameters 6. Opcode recovery 7. Register decoding 8. Immediate reconstruction 9. Instruction classification 10. Analysis of the generated VM code The provided solver automates this process and produces a disassembly-like representation of the VM instructions.

## Concept

The solver reads the ROM using: The first 0x20 bytes are treated separately from the executable payload: A 64 KiB virtual memory space is then created: Therefore, the VM operates on a: address space.

## Objective

Reproduce the documented solution for ASIS-ARCH and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ASIS-Arch/
└── challenge.rom

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** solve_asis.py

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** asis-arch/
├── README.md
├── challenge.rom
└── solver/
    └── solve_asis.py

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def load_rom(path):
    data = Path(path).read_bytes()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
payload = data[0x20:]
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
mem = bytearray(0x10000)
mem[:len(payload)] = payload
```

## Lessons Learned

- The main lesson from ASIS-ARCH is that custom virtual machines can make reverse engineering significantly harder by separating the physical byte representation from the logical instruction representation.
- Recover the encoded entry point.
- Reverse the address-dependent decoder.
- Decode registers and immediates.
- Reconstruct the custom instruction set.
- Analyze the cryptographic transformations.

## Source

- Repository: `amirali-cheraghi-cyber/olympics-ctf-2026-writeups`
- Path: `challenges/ASIS-ARCH/README.md`
- Commit: `891f27238701e2a460b4b94721129c6266120924`
- URL: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/ASIS-ARCH/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
