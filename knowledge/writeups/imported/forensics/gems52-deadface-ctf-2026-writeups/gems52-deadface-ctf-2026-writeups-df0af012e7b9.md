# Art Heist: The Forgery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7ED21B71763798CD`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/forensics/art-heist-the-forgery.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/forensics/art-heist-the-forgery.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The Turla Museum received back five paintings from its collection after a loan to another gallery. Investigators suspect DEADFACE secretly swapped one of the five original paintings for a forgery before they were scanned back into the museum's digital archive. The task: figure out which of the five image files is the fake, and recover the flag the forger left behind.

## Concept

Reproduce the documented solution for Art Heist: The Forgery and recover the flag.

## Objective

Reproduce the documented solution for Art Heist: The Forgery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/3 snippets parsed; none executed.

## Indicators

- Step 1: Download and verify the files
- Step 3: Read every PNG chunk with a small Python script
- Step 5: Extract the flag
- Flag

## Tools

python, file, exiftool

## Phases

### analysis: Step 1: Download and verify the files

Every challenge file on DEADFACE CTF is provided with a SHA-256 checksum. Always verify it before analysing a file, this guarantees working with the exact bytes the challenge author published, with nothing corrupted or tampered with in transit.

```bash
unzip CTF_Forgery_Paintings.zip
sha256sum CTF_Forgery_Paintings.zip
f4d4d1185b94639bfbcfadb81abbea667977760dd31834dfc52d4d65a846cb12

ls
Painting_001.png Painting_002.png Painting_003.png
Painting_004.png Painting_005.png
```

### analysis: Step 3: Read every PNG chunk with a small Python script

PNG files are built from a sequence of "chunks": a 4-byte length, a 4-byte type (e.g. IHDR, iTXt, IDAT), the chunk data, and a checksum. A short script walks through every chunk of all five files and prints anything that is not raw pixel data (IDAT):

```python
import struct, glob

for f in sorted(glob.glob('Painting_*.png')):
    d = open(f, 'rb').read()
    p = 8
    print('==', f)
    while p I', d[p:p+4])
        t = d[p+4:p+8]
        body = d[p+8:p+8+l]
        if t != b'IDAT':
            print(' ', t, l, body[:600])
        p += 12 + l
        if t == b'IEND':
            break
```

### flag_recovery: Step 5: Extract the flag

Once the suspicious file was identified, printing its full XMP metadata block revealed a dc:identifier field containing the flag outright:

```bash
exiftool -XMP:Identifier Painting_002.png
```

### flag_recovery: Flag

Lesson: metadata tells a story the pixels never will. Always check it first. ← Back to index

Documented artifact:

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/forensics/art-heist-the-forgery.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/forensics/art-heist-the-forgery.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
