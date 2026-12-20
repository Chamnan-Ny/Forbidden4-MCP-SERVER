# CTF Forensics - Advanced Steganography (Part 2) - Multi-Color QR Code Binary Mapping Brute Force (STEM CTF 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47C44A766D67E371`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#video-frame-accumulation-for-hidden-image-asis-ctf-finals-2013
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `video_steganography`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(PDF-Mess): The payload sits in active or embedded content, not page text. Look for /OpenAction or /AA (page/field event actions) leading to /S /JavaScript /JS (a literal, a hex string or a stream), /Launch, /URI//SubmitForm, or an attachment chain /Names /EmbeddedFiles → /Filespec → /EmbeddedFile stream. Analyse statically; never open the sample in a scriptable viewer on the host.

## Concept

(PDF-Mess): The payload sits in active or embedded content, not page text. Look for /OpenAction or /AA (page/field event actions) leading to /S /JavaScript /JS (a literal, a hex string or a stream), /Launch, /URI//SubmitForm, or an attachment chain /Names /EmbeddedFiles → /Filespec → /EmbeddedFile stream. Analyse statically; never open the sample in a scriptable viewer on the host.

## Objective

Apply the documented Malicious PDF Triage: JavaScript, OpenAction, Embedded Files (HeroCTF v5 2023) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Video shows small images (icons, shapes) flashing briefly at different screen positions. Individual frames appear random, but the positions trace out a hidden pattern (QR code, tex
- Video Frame Accumulation for Hidden Image (ASIS CTF Finals 2013)
- Audio track (standalone or extracted from video) sounds garbled or unintelligible. Playing it in reverse reveals speech, numbers, or other meaningful content.
- Reversed Audio Hidden Message (ASIS CTF Finals 2013)
- Extract content hidden across multiple video frames by temporal averaging:
- Video Frame Averaging for Hidden Content (SECCON 2015)
- (image-progress): JPEG XL's Table of Contents (TOC) supports a permutation field that reorders how AC groups (progressive scan tiles) are stored in the file. The convergence order
- JPEG XL TOC Permutation Steganography (BSidesSF 2026)
- but retains the correct dimensions and color histogram, suspect a Cat Map scramble.
- Arnold's Cat Map Image Descrambling (Nuit du Hack 2017)
- When a WAV file contains an SSTV signal at higher-than-standard sample rate (e.g., 96kHz vs standard 2.3kHz bandwidth), standard SSTV decoders fail on the high-frequency content. U
- High-Resolution SSTV Custom FM Demodulation (PlaidCTF 2017)
- MJPEG video frames that contain extra bytes after the JPEG end-of-image marker (FFD9) hide data in the padding.
- MJPEG Extra Bytes After FFD9 Steganography (PoliCTF 2017)
- s. The Stegano library supports custom generators; always check EXIF metadata for hints about which generator to use. The \x78\x9C bytes are the deflate magic — a reliable indicato
- EXIF Zlib Data with Non-Default LSB Pixel Pattern (ASIS CTF Finals 2017)
- (CCCTF 2026 "Good hacker lizard", decoy): The PNG carried a caBX chunk (a C2PA "Content Credentials" manifest) and the hint mentioned a certificate, but it was a decoy: the flag wa
- C2PA JUMBF Manifests and Hidden APPn Segments
- PDF xref table entries normally use generation number 0 (live objects) or 65535 (free/deleted). Non-standard generation numbers encode data: read each non-zero, non-65535 generatio
- PDF Cross-Reference Table Covert Channel (SEC-T CTF 2017)
- (lorem-ipsum): Saving an edit *appends* changed objects, a new xref section and a trailer whose /Prev points at the previous xref. Deleted pages and overwritten or "redacted" text
- PDF Incremental Update Revision Recovery (squ1rrel CTF 2026)
- (PDF-Mess): The payload sits in active or embedded content, not page text. Look for /OpenAction or /AA (page/field event actions) leading to /S /JavaScript /JS (a literal, a hex st
- Malicious PDF Triage: JavaScript, OpenAction, Embedded Files (HeroCTF v5 2023)
- s to recognize: \x1b[m — color/attribute codes \x1b[;H — cursor position \x1b[A/B/C/D — cursor movement (up/down/right/left)
- ANSI Escape Code Steganography in Network Capture (Square CTF 2017)
- An image is encrypted by replacing each pixel's value with a hash (ECB-mode pixel encryption). Since the pixel value space is small (256 for grayscale, or limited palette), precomp
- Pixel-Wise ECB Deduplication for Image Recovery (BackdoorCTF 2017)
- A QR-like image uses N colors instead of black/white. A valid QR code requires only two states (black=1, white=0), so each color must map to one of those. With N non-trivial colors
- Multi-Color QR Code Binary Mapping Brute Force (STEM CTF 2019)

## Tools

python, numpy, audacity, file, binwalk, exiftool, zsteg, qpdf, pdfinfo, strings, tshark

## Phases

### analysis: Recognize Multi-Color QR Code Binary Mapping Brute Force (STEM CTF 2019)

A QR-like image uses N colors instead of black/white. A valid QR code requires only two states (black=1, white=0), so each color must map to one of those. With N non-trivial colors, iterate all 2^N binary partitions and try to decode each candidate. Typical N=6 produces 64 candidates; 3 of the 64 often decode (redundancy baked into QR error correction).

### exploitation: Multi-Color QR Code Binary Mapping Brute Force (STEM CTF 2019)

Apply the documented multi-color qr code binary mapping brute force (stem ctf 2019) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
from itertools import product
import subprocess, os

img = Image.open('QvR.png').convert('RGB')
px = img.load()
w, h = img.size

# Collect distinct non-pure colors (ignore black/white which are unambiguous)
palette = set()
for y in range(h):
    for x in range(w):
        c = px[x, y]
        if c not in ((0, 0, 0), (255, 255, 255)):
            palette.add(c)
palette = sorted(palette)                       # deterministic order
print(f'{len(palette)} variable colors -> {2**len(palette)} attempts')

for bits in product([0, 1], repeat=len(palette)):
    mapping = dict(zip(palette, bits))
    out = Image.new('1', (w, h), 1)
    op = out.load()
    for y in range(h):
        for x in range(w):
            c = px[x, y]
            if c == (0, 0, 0):       v = 0
            elif c == (255, 255, 255): v = 1
            else:                     v = mapping[c]
            op[x, y] = v
    fn = f'try_{"".join(map(str, bits))}.png'
    out.save(fn)
    r = subprocess.run(['zbarimg', '-q', fn], capture_output=True, text=True)
    if r.stdout.strip():
        print(fn, '->', r.stdout.strip())
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#video-frame-accumulation-for-hidden-image-asis-ctf-finals-2013
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#video-frame-accumulation-for-hidden-image-asis-ctf-finals-2013
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#reversed-audio-hidden-message-asis-ctf-finals-2013
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#video-frame-averaging-for-hidden-content-seccon-2015
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#jpeg-xl-toc-permutation-steganography-bsidessf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#arnolds-cat-map-image-descrambling-nuit-du-hack-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#high-resolution-sstv-custom-fm-demodulation-plaidctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#mjpeg-extra-bytes-after-ffd9-steganography-polictf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#exif-zlib-data-with-non-default-lsb-pixel-pattern-asis-ctf-finals-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#c2pa-jumbf-manifests-and-hidden-appn-segments
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#pdf-cross-reference-table-covert-channel-sec-t-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#pdf-incremental-update-revision-recovery-squ1rrel-ctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#malicious-pdf-triage-javascript-openaction-embedded-files-heroctf-v5-2023
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#ansi-escape-code-steganography-in-network-capture-square-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#pixel-wise-ecb-deduplication-for-image-recovery-backdoorctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/stego-advanced-2.md#multi-color-qr-code-binary-mapping-brute-force-stem-ctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
