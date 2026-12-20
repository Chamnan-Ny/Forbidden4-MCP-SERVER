# TJCTF 2026: Invisible Ink

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-883F6BEC2F522633`
> Repository: url/yuri08-qa210-github-io-edefc15238
> Original path: https://yuri08-qa210.github.io/tjctf-2026/forensics/invisible-ink/
> Source: https://yuri08-qa210.github.io/tjctf-2026/forensics/invisible-ink/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Invisible Ink is a multi-layered forensics challenge that tests the competitor’s ability to recognize and exploit polyglot files — files that are simultaneously valid in two different formats. The provided artifact, invisible_ink.pdf, is neither a normal PDF nor a standard ZIP archive. It is both at the same time, a chimera constructed by concatenating a complete PDF document with a complete ZIP archive, exploiting the fact that PDF parsers read from the beginning while ZIP parsers read from the end. The challenge unfolds in three distinct phases, each building on the previous. First, you must recognize the dual nature of the file and open it both as a PDF and as a ZIP. Second, the PDF contains a hidden password embedded as white-colored text on a white background — invisible to the eye but trivially extracted by text-layer tools. Third, the ZIP contains an encrypted image with a mathema

## Concept

The first step in any forensics challenge is to examine the raw bytes of the file. Running hexdump -C invisible_ink.pdf | head reveals the classic PDF magic number %PDF- at offset 0, confirming that the file begins as a valid PDF document. The file command corroborates this, reporting PDF document, version 1.4. However, this is only half the story. Examining the tail of the file with hexdump -C invisible_ink.pdf | tail reveals the bytes 50 4B 05 06 — the End of Central Directory (EOCD) signature of a ZIP archive. This is the smoking gun: the file contains a complete ZIP structure at its end, meaning it can be opened by any ZIP-compatible tool. bash

## Objective

Reproduce the documented solution for TJCTF 2026: Invisible Ink and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Header and Trailer Analysis
- Opening Both Layers
- Extraction with PyMuPDF
- Decrypting the ZIP Layer

## Tools

python, file, binwalk

## Phases

### analysis: Header and Trailer Analysis

The first step in any forensics challenge is to examine the raw bytes of the file. Running hexdump -C invisible_ink.pdf | head reveals the classic PDF magic number %PDF- at offset 0, confirming that the file begins as a valid PDF document. The file command corroborates this, reporting PDF document, version 1.4. However, this is only half the story. Examining the tail of the file with hexdump -C invisible_ink.pdf | tail reveals the bytes 50 4B 05 06 — the End of Central Directory (EOCD) signature

```bash
file invisible_ink.pdf
invisible_ink.pdf: PDF document, version 1.4

hexdump -C invisible_ink.pdf | head -2
00000000  25 50 44 46 2d 31 2e 34  0a ...  |%PDF-1.4.......|

hexdump -C invisible_ink.pdf | tail -2
0000f2a0  50 4b 05 06 00 00 00 00  01 00 01 00 ...  |PK..............|
```

**Expected:** reveals the classic PDF magic number %PDF- at offset 0, confirming that the file begins as a valid PDF document.

### analysis: Opening Both Layers

Once you recognize the polyglot nature, the exploitation is straightforward. Open the file as a PDF with any viewer or library to examine the document content. Open the same file as a ZIP with any archive tool to list and extract the embedded files. On the command line, unzip -l invisible_ink.pdf will list the ZIP contents despite the .pdf extension, because unzip locates data via the EOCD, not the file extension: bash The ZIP layer contains a single file: original_distorted.png, which is encryp

```bash
unzip -l invisible_ink.pdf
Archive:  invisible_ink.pdf
  Length      Date    Time    Name
---------  ---------- -----   ----
   284726  2026-05-10 14:22   original_distorted.png
---------                     -------
   284726                     1 file
```

### exfiltration: Extraction with PyMuPDF

Text extraction tools like PyMuPDF (the fitz library) operate on the text layer, not the rendering layer. When you call page.get_text(), the library reads the character codes and glyph positions from the PDF content stream and returns the raw Unicode text. It does not evaluate the rendering state — font color, background color, or clipping paths — because those are concerns of the display engine, not the data extraction engine. This means that white-on-white text is just as extractable as any ot

```python
import fitz  # PyMuPDF

doc = fitz.open("invisible_ink.pdf")
for idx, page in enumerate(doc):
    txt = page.get_text().strip()
    if txt:
        print(f"Page {idx}: {repr(txt)}")
```

**Expected:** returns the raw Unicode text.

### exploitation: Decrypting the ZIP Layer

With the password DBf8nEBgwRhZ in hand, extracting the ZIP layer is straightforward. The ZIP contains a single file — original_distorted.png — which is a PNG image of handwriting that has been warped by a swirl distortion. The flag is written in the original, undistorted handwriting, so recovering it requires reversing the mathematical transformation. bash

```bash
unzip -P DBf8nEBgwRhZ invisible_ink.pdf
Archive:  invisible_ink.pdf
  inflating: original_distorted.png
file original_distorted.png
original_distorted.png: PNG image data, 1080 x 1080, 8-bit/color RGBA
```

### analysis: Identifying the Parameters

The challenge does not explicitly provide the swirl parameters. However, the distortion is clearly centered on the image (the center is the most warped region), and by examining the extent of the warping, we can estimate that the radius covers most of the image. For a 1080×1080 image, a radius of approximately 540 pixels (half the width) is a natural choice that covers the entire image area. The strength parameter requires more careful estimation. Too weak a reversal leaves residual swirling; to

```python
from skimage.transform import swirl
import numpy as np
from PIL import Image

# Load the distorted image
warped = np.array(Image.open("original_distorted.png"))

# Reverse the swirl: negate the strength to cancel the original +8.5
recovered = swirl(
    warped,
    center=(warped.shape[1] // 2, warped.shape[0] // 2),
    strength=-8.5,   # Invert the sign to undo the distortion
    radius=540
)

Image.fromarray((recovered * 255).astype(np.uint8)).save("flag_recovered.png")
print("[+] Saved flag_recovered.png")
```

**Expected:** reveals the flag written in handwriting across the image.

### exploitation: Exploit Code

The following script automates the entire three-phase solve: polyglot identification, invisible text extraction, ZIP decryption, and swirl reversal. It uses PyMuPDF for PDF text extraction, Python’s built-in zipfile for ZIP handling, and scikit-image’s swirl function for the distortion reversal. python

```python
#!/usr/bin/env python3
"""
TJCTF 2026 - Invisible Ink
Polyglot PDF-ZIP forensics + white-on-white extraction + swirl reversal
Author: QA210
"""

import fitz                    # PyMuPDF
import zipfile
import io
import numpy as np
from PIL import Image
from skimage.transform import swirl

def harvest_concealed_passphrase(document_path):
    """
    Extract invisible white-on-white text from the PDF text layer.
    PDF rendering engines apply color/font context, but text extraction
    libraries return raw Unicode regardless of visual appearance.
    """
    pdf_handle = fitz.open(document_path)

    # Scan all pages for any text content (visible or invisible)
    for page_index in range(len(pdf_handle)):
        page_obj = pdf_handle[page_index]
        page_content = page_obj.get_text().strip()
        if page_content:
            print(f"[+] Page {page_index} text layer: {page_content}")

    # The hidden passphrase is specifically on page 2 (index 1)
    target_page = pdf_handle[1]
    concealed_text = target_page.get_text().strip()
    pdf_handle.close()

    print(f"[*] Extracted concealed passphrase: {concealed_text}")
    return concealed_text

def unlock_embedded_archive(chimera_path, passphrase):
    """
    Open the ZIP layer hidden inside the polyglot file.
    ZIP parsers locate data via EOCD from the file's tail,
    so they naturally skip the PDF content at the head.
    """
    with zipfile.ZipFile(chimera_path, 'r') as archive:
        catalog = archive.namelist()
        print(f"[*] ZIP catalog: {catalog}")

        # Identify the distorted image file
        image_entry = [entry for entry in catalog if entry.endswith('.png')][0]

        # Decrypt and read the image bytes
        with archive.open(image_entry, pwd=<REDACTED_SECRET> as encrypted_stream:
            image_blob = encrypted_stream.read()

    return Image.open(io.BytesIO(image_blob))

def undo_vortex_warping(pil_frame, twist_magnitude=8.5, warp_extent=540):
    """
    Reverse swirl distortion by negating the twist strength.
    The forward transform rotates pixels by +magnitude;
    the inverse applies -magnitude to cancel it exactly.
    """
    pixel_array = np.array(pil_frame)
    frame_h, frame_w = pixel_array.shape[:2]

    # Apply inverse swirl: strength is negated
    restored_array = swirl(
        pixel_array,
        center=(frame_w // 2, frame_h // 2),
        strength=-twist_magnitude,    # Critical: negate to invert
        radius=warp_extent
    )

    return Image.fromarray((restored_array * 255).astype(np.uint8))

def main():
    chimera_file = "invisible_ink.pdf"

    # Phase 1: Extract the invisible password from the PDF text layer
    archive_key = harvest_concealed_passphrase(chimera_file)

    # Phase 2: Decrypt the ZIP layer and retrieve the distorted image
    warped_frame = unlock_embedded_archive(chimera_file, archive_key)

    # Phase 3: Reverse the mathematical swirl distortion
    print("[*] Reversing swirl distortion (strength -> -8.5, radius -> 540)...")
    recovered_frame = undo_vortex_warping(warped_frame, twist_magnitude=8.5, warp_extent=540)

    recovered_frame.save("flag_recovered.png")
    print("[+] Saved recovered image to flag_recovered.png")
    print("[+] Read the flag from the image!")

if __name__ == "__main__":
    main()
```

### exploitation: Running the Exploit

bash ═══════════════════════════════════════════════════════════════════

```bash
python3 invisible_ink_solve.py
[+] Page 0 text layer: 'Invisible Ink Challenge'
[+] Page 1 text layer: 'DBf8nEBgwRhZ'
[*] Extracted concealed passphrase: DBf8nEBgwRhZ
[*] ZIP catalog: ['original_distorted.png']
[*] Reversing swirl distortion (strength -> -8.5, radius -> 540)...
[+] Saved recovered image to flag_recovered.png
[+] Read the flag from the image!
```

## Source

- Repository: `url/yuri08-qa210-github-io-edefc15238`
- Path: `https://yuri08-qa210.github.io/tjctf-2026/forensics/invisible-ink/`
- Commit: ``
- URL: https://yuri08-qa210.github.io/tjctf-2026/forensics/invisible-ink/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
