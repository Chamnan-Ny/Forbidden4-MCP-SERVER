---
id: gap-stego-qr-barcode
name: QR and barcode extraction
description: Decode QR/Aztec/barcodes from images or PDFs.
category: stego
triggers: [qr, barcode, aztec, zbar]
tools: [zbarimg, pdfimages, exiftool]
artifacts: [.png, .jpg, .jpeg, .pdf, .gif]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-ecb-08f02c]
references: [skill:stego-category-overview, skill:challenge-ecb-08f02c]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# QR / barcode

## Steps

### 1. Decode directly

```bash
zbarimg -q "{attachment}" 2>/dev/null | head -40
```

### 2. Extract images from PDFs and retry

```bash
mkdir -p "{workspace}/qr"
pdfimages -all "{attachment}" "{workspace}/qr/img" 2>/dev/null || true
for f in "{workspace}/qr"/*; do
  [ -f "$f" ] && zbarimg -q "$f" 2>/dev/null
done | head -60
exiftool "{attachment}" 2>/dev/null | head -40
```

## Expected

QR/barcode payload text or a URL containing the flag.
