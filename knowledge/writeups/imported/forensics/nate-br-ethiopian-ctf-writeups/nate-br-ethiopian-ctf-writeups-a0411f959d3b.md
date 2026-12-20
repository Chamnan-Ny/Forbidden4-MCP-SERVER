# The Dead Drop — JPEG ZIP Append

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCC6D1B06EEDE2AC`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/forensics/The Dead Drop — JPEG ZIP Append.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Dead%20Drop%20—%20JPEG%20ZIP%20Append.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** EACAS
**Difficulty:** 

## Description

During the physical investigation, security found a USB drive hidden under a desk in the server room. The drive contained a single file — what appears to be a corrupted JPEG image labeled usb_backup.jpg. Our initial analysis shows the image is unusually large for a photo of this resolution. We suspect the attacker hid stolen data inside the image file before attempting to smuggle it out of the building. Extract the hidden data from the image to recover the stolen customer records. Files: artifacts.zip → usb_backup.jpg (821 bytes, JPEG 1×1 pixel)

## Concept

During the physical investigation, security found a USB drive hidden under a desk in the server room. The drive contained a single file — what appears to be a corrupted JPEG image labeled usb_backup.jpg. Our initial analysis shows the image is unusually large for a photo of this resolution. We suspect the attacker hid stolen data inside the image file before attempting to smuggle it out of the building. Extract the hidden data from the image to recover the stolen customer records. Files: artifacts.zip → usb_backup.jpg (821 bytes, JPEG 1×1 pixel)

## Objective

Reproduce the documented solution for The Dead Drop — JPEG ZIP Append and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Identify the Anomaly
- 1. Identify the Anomaly (command 2)
- 2. Extract the Embedded ZIP
- Flag

## Tools

python, file

## Phases

### analysis: 1. Identify the Anomaly

The JPEG is a 1×1 pixel image but 821 bytes — far too large for its resolution. A quick inspection reveals data appended after the JPEG end marker:

```bash
python3 -c "
data = open('usb_backup.jpg','rb').read()
pos = data.rfind(b'\xff\xd9')
print(f'File size: {len(data)} bytes')
print(f'JPEG end (FFD9) at offset: {pos}')
print(f'Extra data after JPEG: {len(data) - pos - 2} bytes')
"
```

### analysis: 1. Identify the Anomaly (command 2)

The JPEG is a 1×1 pixel image but 821 bytes — far too large for its resolution. A quick inspection reveals data appended after the JPEG end marker:

```bash
File size: 821 bytes
JPEG end (FFD9) at offset: 330
Extra data after JPEG: 489 bytes
```

### exfiltration: 2. Extract the Embedded ZIP

The trailing data starts with PK\x03\x04 — a ZIP archive header:

```python
data = open('usb_backup.jpg','rb').read()
pos = data.find(b'PK\x03\x04')       # offset 332
zip_data = data[pos:]
open('extracted.zip','wb').write(zip_data)
```

### flag_recovery: Flag

The attacker concealed a ZIP archive behind the JPEG's FFD9 end-of-image marker — a classic steganographic hiding technique. The archive contained 5M+ exfiltrated customer records from the CBSC-PRIMARY billing database.

**Expected:** [REDACTED]

## Lessons Learned

- Appending a ZIP after the JPEG FFD9 end-of-image marker is a classic steganographic concealment technique — file-size anomalies are the first clue.
- rfind(b'\xff\xd9') locates the true end of the JPEG; find(b'PK\x03\x04') locates the embedded archive.
- Always check apparent corruption or size anomalies before assuming a file is simply broken.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/forensics/The Dead Drop — JPEG ZIP Append.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Dead%20Drop%20—%20JPEG%20ZIP%20Append.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
