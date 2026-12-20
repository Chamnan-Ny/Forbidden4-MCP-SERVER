# rev/imagination

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-265C504766D167E4`
> Repository: CloudTronUSA/codegate2026-writeups
> Original path: rev/imagination.md
> Source: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/rev/imagination.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

This is a small reversing challenge built around an x86-64 loader and a MIPS payload. The host binary prob reads a 78-byte input, loads code.bin into Unicorn as big-endian MIPS32, runs it, and then compares the mutated input buffer against a 78-byte target blob stored in .rodata.

## Concept

This is a small reversing challenge built around an x86-64 loader and a MIPS payload. The host binary prob reads a 78-byte input, loads code.bin into Unicorn as big-endian MIPS32, runs it, and then compares the mutated input buffer against a 78-byte target blob stored in .rodata.

## Objective

Reproduce the documented solution for rev/imagination and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit Chain
- Final Solve
- Final Solve (command 2)

## Tools

python

## Phases

### exploitation: Exploit Chain

1. Inspect prob and notice the Unicorn setup. The program writes the user input to 0x01000000, writes code.bin to 0x01001000, emulates the payload, and then compares 78 bytes from the input buffer against a constant blob in .rodata. 2. Disassemble code.bin as big-endian MIPS32. The full logic is a nested in-place transform: 3. The key property is that buf[i] is never modified during outer-loop iteration i, so the transform is directly reversible. Start from the final 78-byte target blob embedded

```c
for (int i = 0; i < 0x4e; i++) {
    for (int j = i + 1; j < 0x4e; j++) {
        buf[j] ^= (buf[i] + j) & 0xff;
    }
}
```

### exploitation: Final Solve

Run:

```python
#!/usr/bin/env python3

TARGET = bytes.fromhex(
    "630b0c0219111e1a681b330b5a1e2e71ac1348430f6fe652ac694f2a6b294329"
    "312970e1a90ea0522669fcd98e3e4c0c15b32b2493166d9addc57a22415bd919"
    "305f4ef3ad09193fe7dacbf4fd96"
)

def reverse_transform(target: bytes) -> bytes:
    data = bytearray(target)
    size = len(data)

    for i in range(size - 2, -1, -1):
        base = data[i]
        for j in range(size - 1, i, -1):
            data[j] ^= (base + j) & 0xFF

    return bytes(data)

def main() -> None:
    flag = reverse_transform(TARGET).decode()
    print(flag)

if __name__ == "__main__":
    main()
```

### exploitation: Final Solve (command 2)

Run:

```bash
python3 ./solve.py
```

## Source

- Repository: `CloudTronUSA/codegate2026-writeups`
- Path: `rev/imagination.md`
- Commit: `03a808133c21b217d4b56d02616ff70ae5d966ab`
- URL: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/rev/imagination.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
