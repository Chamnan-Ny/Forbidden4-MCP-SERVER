---
id: pdf-and-office-document-steganography
name: PDF and Office document steganography
description: PDF objects/streams, XMP, hidden text, DOCX XML whitespace, OLE parts, and macros.
category: stego
triggers: [pdf stego, docx stego, xmp, hidden text, pdf, office, document, steganography]
tools: [pdfid, exiftool, unzip]
artifacts: [.pdf]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-pdf-and-office-document-steganography
source_type: technique
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [qpdf]
---
# PDF and Office document steganography

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-pdf-and-office-document-steganography.json` (`TECH-41871EBE037F13B0`)
**Source validation:** `imported`

## When to use

- PDF stego
- DOCX stego
- XMP
- hidden text

## Steps

### 1. Unpack/inspect

Use pdfid/qpdf and unzip DOCX/OLE parts; list objects/streams.

```bash
pdfid file.pdf
qpdf --qdf file.pdf out.pdf
unzip -o file.docx -d doc
```

**Expected:** Document internals.

### 2. Search hidden channels

Check whitespace-only runs, hidden text, comments, XMP, and unused objects.

**Expected:** Hidden text candidates.

### 3. Decode/extract

Decompress streams, Base64-decode metadata, and carve embedded files.

**Expected:** Payload bytes.

### 4. Validate

Check the flag format and document the channel.

**Expected:** Flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
