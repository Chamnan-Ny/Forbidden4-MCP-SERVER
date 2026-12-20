# CTF Reverse - Competition-Specific Patterns (Part 2) - Embedded ZIP + XOR License Decryption (MetaCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-365E8E5E77D60E55`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-2.md#embedded-zip-xor-license-decryption-metactf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(License To Rev): Binary requires a license file as argument. Contains an embedded ZIP archive with the expected license, and an XOR-encrypted flag.

## Concept

Apply the documented Embedded ZIP + XOR License Decryption (MetaCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Embedded ZIP + XOR License Decryption (MetaCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- (License To Rev): Binary requires a license file as argument. Contains an embedded ZIP archive with the expected license, and an XOR-encrypted flag.
- Embedded ZIP + XOR License Decryption (MetaCTF 2026)

## Tools

python, strings, file

## Phases

### analysis: Recognize Embedded ZIP + XOR License Decryption (MetaCTF 2026)

(License To Rev): Binary requires a license file as argument. Contains an embedded ZIP archive with the expected license, and an XOR-encrypted flag.

### exploitation: Embedded ZIP + XOR License Decryption (MetaCTF 2026)

Apply the documented embedded zip + xor license decryption (metactf 2026) technique with challenge-specific parameters and inspect the result.

```bash
readelf -s binary | grep -E "EMBEDDED|ENCRYPTED|LICENSE"
# EMBEDDED_ZIP at offset 0x2220, 384 bytes
# ENCRYPTED_MESSAGE at offset 0x21e0, 35 bytes
```

### analysis: Embedded ZIP + XOR License Decryption (MetaCTF 2026) (implementation 2)

Apply the documented embedded zip + xor license decryption (metactf 2026) technique with challenge-specific parameters and inspect the result.

```python
import struct
with open('binary', 'rb') as f:
    data = f.read()
# Find PK\x03\x04 magic in .rodata
zip_start = data.find(b'PK\x03\x04')
# Extract ZIP (size from symbol table or until next symbol)
open('embedded.zip', 'wb').write(data[zip_start:zip_start+384])
```

### analysis: Embedded ZIP + XOR License Decryption (MetaCTF 2026) (implementation 3)

Apply the documented embedded zip + xor license decryption (metactf 2026) technique with challenge-specific parameters and inspect the result.

```bash
unzip embedded.zip  # Contains license.txt
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-2.md#embedded-zip-xor-license-decryption-metactf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
