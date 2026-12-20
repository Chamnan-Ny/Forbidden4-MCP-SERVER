# CTF Forensics - Image Steganography - Corrupted PNG Magic and Lowercase Chunk Repair (Pragyan CTF 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C3434609D938605`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#corrupted-png-magic-and-lowercase-chunk-repair-pragyan-ctf-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

PNG is unreadable because the 8-byte magic is tampered (e.g. 89 50 4E 47 2E 0A 2E 0A instead of the correct 89 50 4E 47 0D 0A 1A 0A) and critical chunk names are lowercased (idat instead of IDAT). PNG decoders treat lowercase chunk names as "ancillary" and skip them, so the image looks empty until the case is fixed. Metadata (e.g. exiftool Artist field) then yields the next step.

## Concept

Apply the documented Corrupted PNG Magic and Lowercase Chunk Repair (Pragyan CTF 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented Corrupted PNG Magic and Lowercase Chunk Repair (Pragyan CTF 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- PNG is unreadable because the 8-byte magic is tampered (e.g. 89 50 4E 47 2E 0A 2E 0A instead of the correct 89 50 4E 47 0D 0A 1A 0A) and critical chunk names are lowercased (idat i
- Corrupted PNG Magic and Lowercase Chunk Repair (Pragyan CTF 2019)

## Tools

python, file, exiftool, pngcheck

## Phases

### analysis: Recognize Corrupted PNG Magic and Lowercase Chunk Repair (Pragyan CTF 2019)

PNG is unreadable because the 8-byte magic is tampered (e.g. 89 50 4E 47 2E 0A 2E 0A instead of the correct 89 50 4E 47 0D 0A 1A 0A) and critical chunk names are lowercased (idat instead of IDAT). PNG decoders treat lowercase chunk names as "ancillary" and skip them, so the image looks empty until the case is fixed. Metadata (e.g. exiftool Artist field) then yields the next step.

### exploitation: Corrupted PNG Magic and Lowercase Chunk Repair (Pragyan CTF 2019)

Apply the documented corrupted png magic and lowercase chunk repair (pragyan ctf 2019) technique with challenge-specific parameters and inspect the result.

```bash
# Step 1: patch magic bytes
printf '\x89PNG\r\n\x1a\n' | dd of=broken.png conv=notrunc bs=1 count=8

# Step 2: re-capitalise critical chunk names (IHDR, IDAT, IEND, PLTE)
python3 -c "
d = open('broken.png','rb').read()
d = d.replace(b'idat', b'IDAT').replace(b'iend', b'IEND')
open('fixed.png','wb').write(d)
"

# Step 3: pull hidden metadata
exiftool fixed.png | grep -Ei 'artist|comment|desc'
# Artist : md5_MEf89jf4h9   -> use md5(...) as zip password
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#corrupted-png-magic-and-lowercase-chunk-repair-pragyan-ctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
