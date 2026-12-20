# CTF Reverse - Competition-Specific Patterns (Part 2) - ROP Chain Obfuscation in Modified Binary (PlaidCTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD5F1C833A7F8430`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-2.md#rop-chain-obfuscation-in-modified-binary-plaidctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(quite quixotic quest): Modified curl binary with a custom --pctfkey KEY option. Key validation replaces esp with a buffer address and returns into a ~250KB ROP chain stored in a magic_buf symbol. The ROP chain validates the key through XOR, MD5, and constant comparisons.

## Concept

Apply the documented ROP Chain Obfuscation in Modified Binary (PlaidCTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented ROP Chain Obfuscation in Modified Binary (PlaidCTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (quite quixotic quest): Modified curl binary with a custom --pctfkey KEY option. Key validation replaces esp with a buffer address and returns into a ~250KB ROP chain stored in a m
- ROP Chain Obfuscation in Modified Binary (PlaidCTF 2016)

## Tools

curl, python, gdb, z3

## Phases

### analysis: Recognize ROP Chain Obfuscation in Modified Binary (PlaidCTF 2016)

(quite quixotic quest): Modified curl binary with a custom --pctfkey KEY option. Key validation replaces esp with a buffer address and returns into a ~250KB ROP chain stored in a magic_buf symbol. The ROP chain validates the key through XOR, MD5, and constant comparisons.

### exploitation: ROP Chain Obfuscation in Modified Binary (PlaidCTF 2016)

Apply the documented rop chain obfuscation in modified binary (plaidctf 2016) technique with challenge-specific parameters and inspect the result.

```python
# GDB script to trace ROP gadgets
import gdb

magic_buf = 0x080b0000  # symbol address
buf_size = 0x40000       # quarter megabyte
offset = 0

while offset < buf_size:
    addr = int.from_bytes(gdb.selected_inferior().read_memory(magic_buf + offset, 4), 'little')
    gdb.execute(f'x/3i {addr}')
    # Advance past the gadget (typically 4 bytes per return address)
    offset += 4
```

### analysis: ROP Chain Obfuscation in Modified Binary (PlaidCTF 2016) (implementation 2)

Apply the documented rop chain obfuscation in modified binary (plaidctf 2016) technique with challenge-specific parameters and inspect the result.

```python
import hashlib

# Brute-force the sum that produces correct MD5 prefix
target_prefix = 0xc0050bdd  # extracted from ROP chain
for s in range(128 * 0x35):  # max sum of printable chars * key_length
    h = hashlib.md5(str(s ^ xor_constant).encode()).hexdigest()
    if int(h[:8], 16) == target_prefix:
        md5_key = bytes.fromhex(h)
        break

# XOR embedded values with MD5 keystream to get flag
flag = bytes(v ^ md5_key[i % 16] for i, v in enumerate(embedded_values))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-2.md#rop-chain-obfuscation-in-modified-binary-plaidctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
