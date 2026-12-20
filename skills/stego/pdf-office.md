---
id: gap-stego-pdf-office
name: PDF and Office stego
description: Extract embedded images, objects, macros, and hidden parts from PDF/OOXML files.
category: stego
triggers: [pdf, office, docx, ooxml, macro, hidden]
tools: [pdfimages, binwalk, exiftool, strings, unzip]
artifacts: [.pdf, .docx, .xlsx, .pptx, .doc]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-syncopated-beat-stego-e6b013]
references: [skill:stego-category-overview, skill:challenge-syncopated-beat-stego-e6b013]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# PDF / Office

## Steps

### 1. Extract embedded objects

```bash
file "{attachment}"
pdfimages -all "{attachment}" "{workspace}/pdfimg" 2>/dev/null || true
binwalk -e --run-as=root "{attachment}" -C "{workspace}" 2>/dev/null || true
strings -a "{attachment}" | grep -aE 'flag|macro|vba|hidden|password' | head -80
```

### 2. Inspect OOXML parts

```bash
mkdir -p "{workspace}/ooxml"
unzip -o -q "{attachment}" -d "{workspace}/ooxml" 2>/dev/null || true
find "{workspace}/ooxml" -type f -maxdepth 4 -printf '%p %s\n' 2>/dev/null | head -60
grep -RaoE 'flag\{[^}]+\}' "{workspace}/ooxml" 2>/dev/null | head -20
```

## Expected

An embedded image, macro, hidden worksheet, or raw flag in a PDF/OOXML part.
