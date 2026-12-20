---
id: qr-barcode-and-aztec-steganography
name: QR, barcode, and Aztec steganography
description: Detect/decode QR/Aztec/barcodes, nested/multi-color codes, damaged reconstruction, and numeric encodings.
category: stego
triggers: [aztec, barcode, reed-solomon, steganography]
tools: [zbarimg]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-qr-barcode-and-aztec-steganography
source_type: technique
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ZXing, QRazyBox]
---
# QR, barcode, and Aztec steganography

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-qr-barcode-and-aztec-steganography.json` (`TECH-5F94F133B4B31537`)
**Source validation:** `imported`

## When to use

- QR
- Aztec
- barcode
- Reed-Solomon

## Steps

### 1. Locate and decode

Crop/rotate/threshold codes and decode with zbar/ZXing.

```bash
zbarimg image.png
```

**Expected:** Decoded text.

### 2. Handle nested codes

Decode outer code, then use its output to find/decode the next layer.

**Expected:** Next-layer payload.

### 3. Repair damaged codes

Use QRazyBox/Reed-Solomon recovery for obscured modules.

**Expected:** Recovered QR payload.

### 4. Decode output

Interpret octal/hex/Base64/ROT13 as needed.

**Expected:** Flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
