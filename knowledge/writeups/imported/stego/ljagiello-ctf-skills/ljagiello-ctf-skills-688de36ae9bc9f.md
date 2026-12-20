# CTF Forensics - Image Steganography - F5 JPEG DCT Coefficient Ratio Detection (ApoorvCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8EC7350BADF2A403`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#f5-jpeg-dct-coefficient-ratio-detection-apoorvctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Engraver's Fault): Detect F5 steganography in JPEG images by analyzing DCT coefficient distributions. F5 decrements ±1 AC coefficients toward 0, creating a measurable ratio shift.

## Concept

Apply the documented F5 JPEG DCT Coefficient Ratio Detection (ApoorvCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented F5 JPEG DCT Coefficient Ratio Detection (ApoorvCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (Engraver's Fault): Detect F5 steganography in JPEG images by analyzing DCT coefficient distributions. F5 decrements ±1 AC coefficients toward 0, creating a measurable ratio shift.
- F5 JPEG DCT Coefficient Ratio Detection (ApoorvCTF 2026)

## Tools

python, numpy

## Phases

### analysis: Recognize F5 JPEG DCT Coefficient Ratio Detection (ApoorvCTF 2026)

(Engraver's Fault): Detect F5 steganography in JPEG images by analyzing DCT coefficient distributions. F5 decrements ±1 AC coefficients toward 0, creating a measurable ratio shift.

### exploitation: F5 JPEG DCT Coefficient Ratio Detection (ApoorvCTF 2026)

Apply the documented f5 jpeg dct coefficient ratio detection (apoorvctf 2026) technique with challenge-specific parameters and inspect the result.

```python
import numpy as np
from PIL import Image
import jpegio  # or use jpeg_toolbox

def f5_ratio(jpeg_path):
    """Ratio below 0.15 indicates F5 modification; above 0.20 indicates clean."""
    jpg = jpegio.read(jpeg_path)
    coeffs = jpg.coef_arrays[0].flatten()  # Luminance Y channel
    coeffs = coeffs[coeffs != 0]  # Remove DC/zeros
    count_1 = np.sum(np.abs(coeffs) == 1)
    count_2 = np.sum(np.abs(coeffs) == 2)
    return count_1 / max(count_2, 1)
```

### analysis: F5 JPEG DCT Coefficient Ratio Detection (ApoorvCTF 2026) (implementation 2)

Apply the documented f5 jpeg dct coefficient ratio detection (apoorvctf 2026) technique with challenge-specific parameters and inspect the result.

```python
def f5_sparse_check(jpeg_path):
    """For sparse images, ±2/±3 ratio below 2.5 indicates modification."""
    jpg = jpegio.read(jpeg_path)
    coeffs = jpg.coef_arrays[0].flatten()
    count_2 = np.sum(np.abs(coeffs) == 2)
    count_3 = np.sum(np.abs(coeffs) == 3)
    return count_2 / max(count_3, 1)

# Combined classifier:
r12 = f5_ratio(path)
r23 = f5_sparse_check(path)
is_modified = r12 < 0.15 or (r12 < 0.25 and r23 < 2.5)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#f5-jpeg-dct-coefficient-ratio-detection-apoorvctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
