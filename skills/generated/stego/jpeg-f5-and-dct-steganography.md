---
id: jpeg-f5-and-dct-steganography
name: JPEG/F5 and DCT steganography
description: JPEG DCT coefficients, F5 matrix encoding, steghide/outguess/jsteg, and quantization-table anomalies.
category: stego
triggers: [jpeg, dct, steghide, steganography]
tools: [steghide]
artifacts: [.jpg, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-jpeg-f5-and-dct-steganography
source_type: technique
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [outguess, jsteg, f5-steganography]
---
# JPEG/F5 and DCT steganography

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-jpeg-f5-and-dct-steganography.json` (`TECH-F272855F12FA005F`)
**Source validation:** `imported`

## When to use

- JPEG
- F5
- DCT
- steghide

## Steps

### 1. Fingerprint the JPEG

Check quantization tables, comments, EXIF, and DCT histogram anomalies.

```bash
jpeginfo -c image.jpg
exiftool image.jpg
```

**Expected:** A suspected JPEG stego carrier.

### 2. Try standard tools

Run steghide/outguess/jsteg with candidate passwords.

```bash
steghide extract -sf image.jpg
outguess -r image.jpg out
```

**Expected:** Extracted payload.

### 3. F5 extraction

Use an F5 implementation with the recovered password; try empty/known keys.

```bash
java -jar f5.jar e image.jpg out.txt password
```

**Expected:** F5 payload.

### 4. Validate

Decode the payload and check the flag format.

**Expected:** Flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
