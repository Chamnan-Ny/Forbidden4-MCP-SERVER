# Pacman - L3akCTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-977382975A2756E8`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: rev/pacman/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/pacman/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

Players are given the pac binary, which is a packed version of the original challenge. The packer has encrypted the .text section and injected a custom loader that decrypts the code at runtime.

## Concept

Players are given the pac binary, which is a packed version of the original challenge. The packer has encrypted the .text section and injected a custom loader that decrypts the code at runtime.

## Objective

Reproduce the documented solution for Pacman - L3akCTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Analyze the Packed Binary
- Step 3: Extract the Loader Code
- Step 6: Decrypt the Original Binary
- Step 7: Solve the Feistel Challenge

## Tools

python, gdb, objdump, file

## Phases

### analysis: Step 1: Analyze the Packed Binary

First, examine the packed binary structure: The entry point will point to the injected .pac section, not the original .text section.

```bash
# Check file type and entry point
file pac
readelf -h pac | grep Entry
readelf -S pac
```

### exfiltration: Step 3: Extract the Loader Code

Disassemble the .pac section to understand the decryption algorithm:

```bash
# Extract the .pac section
objdump -d pac -j .pac

# Or use gdb to examine the entry point
gdb pac
(gdb) x/50i $entry_point
```

### exploitation: Step 6: Decrypt the Original Binary

Implement the decryption algorithm to recover the original challenge:

```python
#!/usr/bin/env python3

def rot_xor_decrypt(data):
    """Reverse ROT_XOR: subtract 0x37, then XOR with 0xAA"""
    result = bytearray()
    for byte in data:
        byte = (byte - 0x37) & 0xFF
        byte ^= 0xAA
        result.append(byte)
    return bytes(result)

def rot_bits_decrypt(data):
    """Rotate right by 3 bits"""
    result = bytearray()
    for byte in data:
        result.append(((byte >> 3) | (byte << 5)) & 0xFF)
    return bytes(result)

def xxtea_decrypt(data, key):
    """XXTEA decryption (reverse of the assembly implementation)"""
    # Implementation based on the assembly code analysis
    # This requires understanding the XXTEA algorithm and reversing it
    pass

def decrypt_text_section(encrypted_data, key):
    """Decrypt the text section using the 3-layer algorithm"""
    # Apply decryption in reverse order
    data = xxtea_decrypt(encrypted_data, key)
    data = rot_bits_decrypt(data)
    data = rot_xor_decrypt(data)
    return data
```

### exploitation: Step 7: Solve the Feistel Challenge

Once the original binary is decrypted, it reveals a 4-round Feistel network challenge:

```c
// From the decrypted chall.c
static const uint64_t round_keys[ROUNDS] = { 
    0x1337DEADBEEF, 0xC0DE12345678, 0xABCDEF012345, 0x9876543210AB 
};

static const uint8_t target_cipher[BLOCK_SIZE * 2] = {
    0x91, 0xBC, 0x04, 0x8F, 0x7A, 0x48, 0x83, 0xFD,
    0x31, 0x63, 0x41, 0x16, 0x93, 0xB2, 0xA9, 0x1E,
    0x4F, 0x94, 0x08, 0x6B, 0x54, 0xA4, 0xBE, 0x2F,
    0xAF, 0xDC, 0x54, 0x98, 0x7E, 0x9E, 0x2E, 0x92
};
```

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `rev/pacman/solution/README.md`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/pacman/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
