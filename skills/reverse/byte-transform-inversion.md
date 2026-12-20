---
id: gap-reverse-byte-transform-inversion
name: Static byte-transform and passphrase-check inversion
description: Reverse single-byte/cyclic XOR, Base64/reversal, and per-index affine/XOR byte checks in scripts or native binaries.
category: reverse
triggers: [xor, passphrase, strcmp, check, affine, base64, reverse, elf]
tools: [python3, objdump, objcopy, readelf, strings, gdb]
artifacts: [.elf, .exe, .bin, .py]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-ouija-776919]
references: [skill:reverse-category-overview, skill:challenge-ouija-776919]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Static byte-transform inversion

Use this for beginner-friendly reverse challenges where the checker transforms the input in a simple invertible way and compares it to stored data.

## Steps

### 1. Read the transformation

For scripts, read the comparison and helper functions directly. For native binaries, disassemble the checker and inspect its data:

```bash
file "{attachment}"
strings -a -n 4 "{attachment}" | head -100
objdump -d -M intel --disassemble=main "{attachment}" 2>/dev/null | head -240
readelf -sW "{attachment}" 2>/dev/null | grep -iE 'main|check|secret|enc|key' | head -40
```

Look for reversible operations: string reversal, Base64, single-byte XOR, cyclic XOR with a key/password, per-index add/subtract/XOR, and simple table lookups.

### 2. Invert operations in reverse order

Apply the inverse of each transformation in the opposite order from the checker.

```python
import base64

# Reversal + Base64: checker did input[::-1] then base64.b64encode(...)
target = "BASE64_PLACEHOLDER"
value = base64.b64decode(target).decode()[::-1]
print(value)

# Single-byte XOR obfuscation
enc_pw = bytes.fromhex("HEX_PLACEHOLDER")
pw = bytes(b ^ 0x37 for b in enc_pw)

# Cyclic XOR: target[i] = flag[i] ^ pw[i % len(pw)]
enc_flag = bytes.fromhex("HEX_PLACEHOLDER")
flag = bytes(enc_flag[i] ^ pw[i % len(pw)] for i in range(len(enc_flag)))
print(flag.decode())

# Per-index affine XOR:
# forward: ((input[i] ^ key[i % k]) + A*i) & 0xff
# inverse: ((stored[i] - A*i) & 0xff) ^ key[i % k]
stored = bytes.fromhex("HEX_PLACEHOLDER")
key = b"KEY_PLACEHOLDER"
out = bytes(((stored[i] - A_PLACEHOLDER * i) & 0xff) ^ key[i % len(key)]
            for i in range(len(stored)))
print(out.decode())
```

Always mask arithmetic to 8 bits and verify the exact order of XOR versus add/subtract in the disassembly.

### 3. Confirm against the original checker

Run the original program with the recovered value and, for native binaries, also confirm a wrong value is rejected:

```bash
printf '%s\n' 'PREFIX{placeholder_body}' | "{attachment}"
```

For a local library function, build a small harness or use `gdb`/`ltrace` to call or trace the checker rather than trusting the inverse calculation alone.

## Expected

A printable passphrase/flag recovered from the stored bytes, confirmed by the original checker's success branch while an incorrect value takes the failure branch.
