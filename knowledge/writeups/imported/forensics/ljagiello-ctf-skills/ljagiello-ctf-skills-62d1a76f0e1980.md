# CTF Forensics - Steganography - Progressive PNG Layered XOR Decryption (OpenCTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A03C75CAA7D9B3E6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/steganography.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#binary-border-steganography
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(roar): Flag text is interleaved between ANSI color escape codes and Unicode braille characters in terminal art. When rendered in a terminal, the art displays normally while the flag characters are invisible (zero-width or same-color-as-background). However, the flag is extractable by stripping all escape sequences and non-ASCII characters.

## Concept

(roar): Flag text is interleaved between ANSI color escape codes and Unicode braille characters in terminal art. When rendered in a terminal, the art displays normally while the flag characters are invisible (zero-width or same-color-as-background). However, the flag is extractable by stripping all escape sequences and non-ASCII characters.

## Objective

Apply the documented ANSI Escape Sequence Steganography in Terminal Art (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- (Framer, PascalCTF 2026): Message encoded as black/white pixels in 1-pixel border around image.
- Binary Border Steganography
- (epstein files): Flag hidden across multiple layers in a PDF.
- Multi-Layer PDF Steganography (Pragyan 2026)
- Six distinct hiding techniques in a single PDF:
- Advanced PDF Steganography (Nullcon 2026 rdctd series)
- APNG files contain multiple frames within a standard PNG container. Tools like tweakpng or apngdis extract individual frames that may contain hidden data.
- APNG (Animated PNG) Frame Extraction (IceCTF 2016)
- PNG images with incorrect IHDR dimensions hide content below the visible area. Brute-force the correct height by matching the IHDR CRC.
- PNG Height/CRC Manipulation for Hidden Content (H4ckIT CTF 2016)
- (Spectrum): Invalid PNG has chunks out of order.
- PNG Chunk Reordering (0xFun 2026)
- (Pixel Rehab): Archive appended after PNG IEND, but magic bytes overwritten with PNG signature.
- File Format Overlays (0xFun 2026)
- Animated GIF contains hidden dots visible only when comparing frames against originals. Dots encode Morse code.
- GIF Frame Differential + Morse Code (BaltCTF 2013)
- When spreadsheet cells contain numbers with varying frequencies, the frequency rank may encode binary data:
- Spreadsheet Frequency Analysis Binary Recovery (Sharif CTF 2016)
- (kitty): A file contains Kitty terminal graphics protocol escape sequences (ESC_G) that embed zlib-compressed RGB image data in base64-encoded chunks.
- Kitty Terminal Graphics Protocol Decoding (BSidesSF 2026)
- (roar): Flag text is interleaved between ANSI color escape codes and Unicode braille characters in terminal art. When rendered in a terminal, the art displays normally while the fl
- ANSI Escape Sequence Steganography in Terminal Art (BSidesSF 2026)
- (Progressive Encryption): PNG contains standard IDAT chunk (coarse first scan) plus custom scRT chunks. Each scRT chunk is XOR-encrypted with a multi-byte key. Decrypting reveals a
- Progressive PNG Layered XOR Decryption (OpenCTF 2016)

## Tools

python, strings, file, exiftool, zsteg, pdfinfo, numpy

## Phases

### analysis: Recognize Progressive PNG Layered XOR Decryption (OpenCTF 2016)

(Progressive Encryption): PNG contains standard IDAT chunk (coarse first scan) plus custom scRT chunks. Each scRT chunk is XOR-encrypted with a multi-byte key. Decrypting reveals another IDAT chunk plus another scRT, forming nested layers.

### exploitation: Progressive PNG Layered XOR Decryption (OpenCTF 2016)

Apply the documented progressive png layered xor decryption (openctf 2016) technique with challenge-specific parameters and inspect the result.

```bash
# Extract scRT chunk contents
python3 -c "
import struct
with open('image.png', 'rb') as f:
    data = f.read()
# Parse PNG chunks, find scRT
pos = 8  # skip PNG signature
while pos I', data[pos:pos+4])[0]
    chunk_type = data[pos+4:pos+8]
    if chunk_type == b'scRT':
        with open('layer.bin', 'wb') as out:
            out.write(data[pos+8:pos+8+length])
    pos += 12 + length
"

# Guess XOR key
xortool -c ff layer.bin
# Output: key = 'nacho'
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/steganography.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#binary-border-steganography
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#multi-layer-pdf-steganography-pragyan-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#advanced-pdf-steganography-nullcon-2026-rdctd-series
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#apng-animated-png-frame-extraction-icectf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#png-heightcrc-manipulation-for-hidden-content-h4ckit-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#png-chunk-reordering-0xfun-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#file-format-overlays-0xfun-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#gif-frame-differential-morse-code-baltctf-2013
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#spreadsheet-frequency-analysis-binary-recovery-sharif-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#kitty-terminal-graphics-protocol-decoding-bsidessf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#ansi-escape-sequence-steganography-in-terminal-art-bsidessf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/steganography.md#progressive-png-layered-xor-decryption-openctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
