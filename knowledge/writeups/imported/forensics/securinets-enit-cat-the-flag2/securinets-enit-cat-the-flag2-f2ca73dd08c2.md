# Challenge 5: Whispers in the Medina — Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4AF1FA5BC1A64230`
> Repository: securinets-enit/cat-the-flag2
> Original path: Forensics/challenge5_whispers_in_the_medina/WRITEUP.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge5_whispers_in_the_medina/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A lone silhouette crossing the alleys of Tunis. The Zodiac was seen again, and this time he left a message where the eye cannot help but look—but must also learn to see. This challenge blends a highly visible stego cue with a deeper, multi-layer extraction, rewarding players who check both planes and bits. File: whispers_in_the_medina.png Category: Digital Forensics (Medium) Techniques: Visible bit-plane stego, multi-layer LSB stego Final Flag: <REDACTED_FLAG>

## Concept

A lone silhouette crossing the alleys of Tunis. The Zodiac was seen again, and this time he left a message where the eye cannot help but look—but must also learn to see. This challenge blends a highly visible stego cue with a deeper, multi-layer extraction, rewarding players who check both planes and bits. File: whispers_in_the_medina.png Category: Digital Forensics (Medium) Techniques: Visible bit-plane stego, multi-layer LSB stego Final Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Challenge 5: Whispers in the Medina — Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Visible Plane Recon (StegSolve)
- Extraction Approach (Reference Python)
- Extraction Approach (Reference Python) (command 2)
- Step 3 — Reassemble the Flag

## Tools

python, file

## Phases

### exploitation: Step 1 — Visible Plane Recon (StegSolve)

Open the image in StegSolve and inspect the color bit-planes. Navigate to Blue channel bit-plane 0 (B-0). A large, crisp message is visible: This is the second chunk of the flag. Its presence in a single plane is intentional—players who know to check planes are immediately rewarded.

Documented artifact:
TH3_EY3_C4N_B3_D3C31V3D!}

### exfiltration: Extraction Approach (Reference Python)

Expected output:

```python
from PIL import Image

def extract_bits_from_red(img_path, planes=(0,1,2)):
    img = Image.open(img_path).convert('RGB')
    r, g, b = img.split()
    rp = r.load()
    w, h = img.size
    bits = []
    for plane in planes:
        mask = 1 << plane
        for y in range(h):
            for x in range(w):
                bits.append(1 if (rp[x,y] & mask) else 0)
    return bits

def bits_to_bytes(bits):
    out = bytearray()
    for i in range(0, len(bits), 8):
        byte = 0
        for b in bits[i:i+8]:
            byte = (byte << 1) | b
        out.append(byte)
    return bytes(out)

bits = extract_bits_from_red('whispers_in_the_medina.png')
raw = bits_to_bytes(bits)
L = int.from_bytes(raw[:4], 'big')
chunk = raw[4:4+L].decode('utf-8')
print(chunk)
```

### exfiltration: Extraction Approach (Reference Python) (command 2)

Expected output:

Documented artifact:
SecurinetsENIT{D4MN_R1GHT!_

### flag_recovery: Step 3 — Reassemble the Flag

Concatenate both chunks in order: Final Flag:

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: Step 3 — Reassemble the Flag (command 2)

Concatenate both chunks in order: Final Flag:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `Forensics/challenge5_whispers_in_the_medina/WRITEUP.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge5_whispers_in_the_medina/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
