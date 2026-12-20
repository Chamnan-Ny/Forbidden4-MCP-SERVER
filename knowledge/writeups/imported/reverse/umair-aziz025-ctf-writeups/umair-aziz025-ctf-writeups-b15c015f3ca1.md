# writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4265E428EF2D1B52`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: Ramadan CTF 2026/writeups/encryption101_writeup.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/encryption101_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Ramadan CTF 2026
**Difficulty:** easy

## Description

We are given a challenge.jar file. Running it prints:

## Concept

We are given a challenge.jar file. Running it prints:

## Objective

Reproduce the documented solution for writeups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. JAR Contents
- 2. Extracting Hints
- 2. Extracting Hints (command 2)
- 2. Extracting Hints (command 3)

## Tools

python, file, jadx

## Phases

### analysis: 1. JAR Contents

Perform the documented 1. JAR Contents step.

```bash
unzip -l challenge.jar
```

### exfiltration: 2. Extracting Hints

MANIFEST.MF â€” Hidden Base64 value: build-config.properties â€” Hex-encoded vendor ID: PassHash file: (MD5 hash â€” red herring / validator)

Documented artifact:
X-Build-Config: U3VwM3JTM2N1cjNfUjRtNGQ0bjIwMjY=

**Expected:** eff263f8cc440753acf1c01d02b3756b

### exfiltration: 2. Extracting Hints (command 2)

MANIFEST.MF â€” Hidden Base64 value: build-config.properties â€” Hex-encoded vendor ID: PassHash file: (MD5 hash â€” red herring / validator)

```bash
echo "U3VwM3JTM2N1cjNfUjRtNGQ0bjIwMjY=" | base64 -d
# Sup3rS3cur3_R4m4d4n2026
```

**Expected:** eff263f8cc440753acf1c01d02b3756b

### exfiltration: 2. Extracting Hints (command 3)

MANIFEST.MF â€” Hidden Base64 value: build-config.properties â€” Hex-encoded vendor ID: PassHash file: (MD5 hash â€” red herring / validator)

Documented artifact:
vendor.id=56756e427944656661756c74

**Expected:** eff263f8cc440753acf1c01d02b3756b

### analysis: 3. Bytecode Analysis

Using javap -c -p FlagKeeper.class, we find the encrypted flag array: All methods (k(), assembleFlag(), verify(), getFlag()) are obfuscated with NOP sleds and infinite goto loops, making jadx and other decompilers fail with "unreachable blocks." The constant pool references Math.pow(2.0, 6.0) = 64, which equals 0x40.

```java
private static final int[] ENC = {
    4, 3, 9, 90, 107, 121, 125, 24, 48, 117,
    117, 20, 54, 115, 44, 66, 48, 118, 126, 24,
    100, 35, 126, 19, 106, 34, 121, 16, 51, 113,
    47, 16, 107, 32, 44, 25, 47
};
```

### exploitation: 4. Key Derivation (The Solve)

Since the flag format starts with <REDACTED_FLAG>, we can derive the XOR key by XORing the known plaintext against the ciphertext: XOR key: RAM! (4 bytes, repeating)

```python
enc = [4, 3, 9, 90, 107, 121, 125, 24, ...]

# XOR first 4 encrypted bytes with known prefix "VBD{"
key[0] = 4  ^ ord('V') = 4  ^ 86 = 82  = 'R'
key[1] = 3  ^ ord('B') = 3  ^ 66 = 65  = 'A'
key[2] = 9  ^ ord('D') = 9  ^ 68 = 77  = 'M'
key[3] = 90 ^ ord('{') = 90 ^ 123 = 33 = '!'

# Verify with last byte (must be '}'):
enc[36] ^ key[36 % 4] = 47 ^ 82 = 125 = '}'  âœ“
```

### exploitation: Solve Script

Perform the documented Solve Script step.

```python
enc = [4, 3, 9, 90, 107, 121, 125, 24, 48, 117,
       117, 20, 54, 115, 44, 66, 48, 118, 126, 24,
       100, 35, 126, 19, 106, 34, 121, 16, 51, 113,
       47, 16, 107, 32, 44, 25, 47]

key = [ord(c) for c in "RAM!"]

flag = "".join(chr(enc[i] ^ key[i % 4]) for i in range(len(enc)))
print(flag)
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- The .class files were obfuscated with NOP sleds + goto loops (anti-decompilation)
- The actual crypto was a simple repeating-key XOR with a 4-byte key
- Known-plaintext attack using the flag format VBD{...} instantly reveals the key
- The hidden files in META-INF/.classes/ and Base64/hex hints were distractions.

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `Ramadan CTF 2026/writeups/encryption101_writeup.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/encryption101_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
