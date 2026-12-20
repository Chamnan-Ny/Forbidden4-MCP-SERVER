# Phishing Invoice — Email + PNG

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-42C9592C7BA14C24`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/stego/Phishing Invoice — Email + PNG.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/stego/Phishing%20Invoice%20—%20Email%20+%20PNG.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** —
**Difficulty:** 

## Description

A ZIP archive (steg.zip) contains two files: email.eml and invoice.jpg. The email is a phishing attempt posing as an overdue invoice; the attached "invoice" hides the flag in its Blue channel LSBs. The custom email header X-lock- leaks the hiding location.

## Concept

A ZIP archive (steg.zip) contains two files: email.eml and invoice.jpg. The email is a phishing attempt posing as an overdue invoice; the attached "invoice" hides the flag in its Blue channel LSBs. The custom email header X-lock- leaks the hiding location.

## Objective

Reproduce the documented solution for Phishing Invoice — Email + PNG and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Reconnaissance (command 2)
- Reconnaissance (command 3)
- Solution

## Tools

python, strings, file, zsteg

## Phases

### recon: Reconnaissance

1. Extract and identify the files Key observation: the file is named invoice.jpg but is actually a PNG file — a common obfuscation technique. 2. Analyze the email (email.eml) The email is a phishing attempt posing as an overdue invoice: The email body threatens legal action for a $12,450.00 "overdue invoice." Suspicious headers found at the bottom of the email: The X-lock- header contains a base64-encoded string: This appears to be a password or hint: "blueinvoice2026" — suggesting the data is h

```bash
unzip steg.zip
Files: email.eml, invoice.jpg

file invoice.jpg
invoice.jpg: PNG image data, 784 x 1168, 8-bit/color RGB
```

**Expected:** X-lock-: Ymx1ZWludm9pY2UyMDI2
X-Originating-IP: {target_ip}
...
blueinvoice2026

### recon: Reconnaissance (command 2)

1. Extract and identify the files Key observation: the file is named invoice.jpg but is actually a PNG file — a common obfuscation technique. 2. Analyze the email (email.eml) The email is a phishing attempt posing as an overdue invoice: The email body threatens legal action for a $12,450.00 "overdue invoice." Suspicious headers found at the bottom of the email: The X-lock- header contains a base64-encoded string: This appears to be a password or hint: "blueinvoice2026" — suggesting the data is h

Documented artifact:
From: "TechNova Billing" 
Subject: Urgent: Overdue Invoice #INV-74829 - Immediate Payment Required

**Expected:** X-lock-: Ymx1ZWludm9pY2UyMDI2
X-Originating-IP: {target_ip}
...
blueinvoice2026

### recon: Reconnaissance (command 3)

1. Extract and identify the files Key observation: the file is named invoice.jpg but is actually a PNG file — a common obfuscation technique. 2. Analyze the email (email.eml) The email is a phishing attempt posing as an overdue invoice: The email body threatens legal action for a $12,450.00 "overdue invoice." Suspicious headers found at the bottom of the email: The X-lock- header contains a base64-encoded string: This appears to be a password or hint: "blueinvoice2026" — suggesting the data is h

```bash
echo "Ymx1ZWludm9pY2UyMDI2" | base64 -d
```

**Expected:** X-lock-: Ymx1ZWludm9pY2UyMDI2
X-Originating-IP: {target_ip}
...
blueinvoice2026

### exploitation: Solution

1. Check for obvious data hiding No extra data appended after the PNG IEND marker. No obvious flag text in the strings output. 2. Extract the LSB steganography Since there's no appended data, the flag must be hidden using LSB (least significant bit) steganography. The hint from the email header ("blueinvoice2026") points at the Blue channel. Extract the LSB of each pixel's Blue channel: Output:

```bash
xxd invoice.jpg | head -5     # PNG header confirmed
xxd invoice.jpg | tail -10    # Ends with IEND marker
```

**Expected:** [REDACTED]

### exploitation: Solution (command 2)

1. Check for obvious data hiding No extra data appended after the PNG IEND marker. No obvious flag text in the strings output. 2. Extract the LSB steganography Since there's no appended data, the flag must be hidden using LSB (least significant bit) steganography. The hint from the email header ("blueinvoice2026") points at the Blue channel. Extract the LSB of each pixel's Blue channel: Output:

```bash
strings -n 4 invoice.jpg | tail -30
```

**Expected:** [REDACTED]

### exploitation: Solution (command 3)

1. Check for obvious data hiding No extra data appended after the PNG IEND marker. No obvious flag text in the strings output. 2. Extract the LSB steganography Since there's no appended data, the flag must be hidden using LSB (least significant bit) steganography. The hint from the email header ("blueinvoice2026") points at the Blue channel. Extract the LSB of each pixel's Blue channel: Output:

```python
from PIL import Image

img = Image.open('invoice.jpg')
pixels = img.load()
width, height = img.size

# Extract LSBs from Blue channel only
bits = []
for y in range(height):
    for x in range(width):
        r, g, b = pixels[x, y]
        bits.append(b & 1)

# Convert bits to bytes
result = []
for i in range(0, len(bits) // 8 * 8, 8):
    byte = 0
    for j in range(8):
        byte = (byte = 0:
    end = text.find('===FLAG_END===', idx)
    print(text[idx:end] if end >= 0 else text[idx:idx+50])
```

**Expected:** [REDACTED]

## Lessons Learned

- Email analysis — inspect email headers for suspicious custom headers (X-lock-) that may contain hidden data.
- File type verification — always check the actual file type with the file command, not just the extension.
- LSB steganography — data hidden in the least significant bit of pixel channels is invisible to the naked eye but can be extracted programmatically.
- Hint correlation — the base64 in the email header decoded to "blueinvoice2026", directly hinting at the Blue channel as the hiding location.
- Manual LSB extraction is the fallback when a generic tool doesn't flag anything — compare with the automated zsteg route in [[Danakil Depression — PNG LSB]].

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/stego/Phishing Invoice — Email + PNG.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/stego/Phishing%20Invoice%20—%20Email%20+%20PNG.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
