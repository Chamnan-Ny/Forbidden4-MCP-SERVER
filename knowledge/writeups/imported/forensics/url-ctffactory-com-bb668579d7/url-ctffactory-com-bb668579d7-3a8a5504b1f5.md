# File Artefacts: Metadata, File Carving & Archive Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C97C3D15F51038AC`
> Repository: url/ctffactory-com-bb668579d7
> Original path: https://ctffactory.com/learn/FND/card/FND-K007
> Source: https://ctffactory.com/learn/FND/card/FND-K007
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** Ctffactory Com Bb 668579 D 7
**Difficulty:** 

## Description

Identify a file's true format by reading its magic bytes using xxd and the file command, independent of the file extension Use exiftool to extract all metadata from a JPEG file, identify non-standard fields, and decode a base64 or hex-encoded value found in a metadata field Use binwalk to detect and extract a hidden ZIP archive appended to a PNG image file Inspect a ZIP archive for hidden content in archive comments, file comments, and extra fields using Python's zipfile module

## Concept

forensic_file_artifacts Difficulty 1–2 70 min certifiable

## Objective

Identify a file's true format by reading its magic bytes using xxd and the file command, independent of the file extension Use exiftool to extract all metadata from a JPEG file, identify non-standard fields, and decode a base64 or hex-encoded value found in a metadata field Use binwalk to detect and extract a hidden ZIP archive appended to a PNG image file Inspect a ZIP archive for hidden content in archive comments, file comments, and extra fields using Python's zipfile module

## Prerequisites

- FND-K001: CIA Triad, Security Goals & the Modern Threat Landscape FND-K004: Operating Systems Fundamentals (recommended)

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. File Magic Bytes and Format Identification
- 2.2 Extracting EXIF with exiftool
- 2.3 PNG Chunk Metadata
- 3.1 Polyglot Files

## Tools

python, strings, file, binwalk, exiftool, responder, pngcheck

## Phases

### analysis: 1. File Magic Bytes and Format Identification

Every file format has a characteristic signature at the start of the file (and sometimes at the end). These "magic bytes" allow tools to identify a file by content rather than by extension. Why this matters: An attacker who renames shell.php to shell.jpg has changed the extension but not the magic bytes. A server that validates file type by reading magic bytes (not by trusting the extension or Content-Type header) will catch this. Common magic bytes:

```bash
# Identify a file by magic bytes
file mystery_file.bin
# or inspect directly:
xxd mystery_file.bin | head -4
```

### exfiltration: 2.2 Extracting EXIF with exiftool

exiftool is the universal metadata extraction tool. It supports 200+ file formats.

```bash
# Show all metadata
exiftool photo.jpg

# Show only GPS data
exiftool -gps:all photo.jpg

# Show field values in short form (tag name only, no description)
exiftool -s photo.jpg

# Show a specific field
exiftool -Comment photo.jpg
exiftool -Artist photo.jpg

# Extract metadata from all files in a directory
exiftool /path/to/images/

# Write metadata (to understand what attackers can do)
exiftool -Comment="<REDACTED_FLAG>" photo.jpg

# Remove all metadata (privacy protection)
exiftool -all= photo.jpg
```

### analysis: 2.3 PNG Chunk Metadata

PNG files store metadata in named "chunks" inside the file structure. Unlike EXIF (which is a specific structured format), PNG chunks can hold arbitrary text: tEXt chunk: keyword and ISO-8859 encoded text value iTXt chunk: keyword and UTF-8 encoded text (supports compression and language tagging) zTXt chunk: compressed text

```bash
# exiftool reads PNG chunks automatically
exiftool image.png

# Python PIL inspection
python3 << 'PYEOF'
from PIL import Image
img = Image.open("image.png")
print(img.info)   # dict of tEXt/iTXt fields
# Example output: {'Title': 'Test image', 'secret': '<REDACTED_FLAG>'}
PYEOF

# pngcheck - validates PNG structure and lists chunks
pngcheck -v image.png
```

### analysis: 3.1 Polyglot Files

A polyglot file is valid as two or more different formats simultaneously. The most common CTF pattern: a JPEG or PNG with a ZIP archive appended after the legitimate image data.

```bash
# Step 1: Check for appended data
xxd image.png | grep -i "PK"
# or
xxd image.png | tail -20    # look for PK after IEND

# Step 2: Use binwalk to automatically detect and extract
binwalk image.png              # detection only
binwalk -e image.png           # extract to _image.png.extracted/

# Step 3: Manual extraction with dd
# If binwalk says ZIP starts at offset 0x1F40 (8000 decimal):
dd if=image.png bs=1 skip=8000 of=hidden.zip
unzip hidden.zip
```

**Expected:** [PNG data........IEND chunk][ZIP archive PK header and entries]
                 ↑                     ↑
             PNG ends here        ZIP starts here
Image viewers stop at IEND.
ZIP tools read from the PK signature.
The file is valid both as a PNG and as a ZIP.

### analysis: 3.2 Detecting Appended Data with Binwalk

Reading binwalk output: The ZIP starts at decimal offset 8000. Everything before that is the PNG.

```bash
# Basic scan
binwalk archive.zip

# Entropy analysis (high entropy = compressed or encrypted data)
binwalk -E image.png

# Extract all found artefacts
binwalk --extract --carve image.png

# Scan a directory of files
binwalk /path/to/files/*
```

**Expected:** DECIMAL     HEXADECIMAL   DESCRIPTION
-------------------------------------------
0           0x0           PNG image, 512 x 384, 8-bit/color RGB, non-interlaced
4096        0x1000        Zlib compressed data, default compression
8000        0x1F40        Zip archive data, at least v2.0 to extract, name: flag.txt

### analysis: 4.1 ZIP File Structure

A ZIP file has three main structures: Local file headers + file data: one per archived file, at start of archive Central directory: at end of archive, indexes all files End of central directory record (EOCD): tells ZIP tools where the central directory is

```bash
# List contents without extracting
unzip -l archive.zip
zipinfo archive.zip

# Test archive integrity
unzip -t archive.zip

# Extract verbosely
unzip -v archive.zip

# Extract to specific directory
unzip archive.zip -d /tmp/extracted/

# Extract with password
unzip -P "password" protected.zip

# Inspect raw structure
python3 -c "import zipfile, sys; z=zipfile.ZipFile(sys.argv[1]); [print(i.filename, i.comment, i.create_system) for i in z.infolist()]" archive.zip
```

**Expected:** [Local header + data for file1]
[Local header + data for file2]
...
[Central directory entry for file1]
[Central directory entry for file2]
...
[End of central directory record]

### analysis: 4.2 ZIP Hidden Data Locations

ZIP archives can hide data in several non-obvious places:

```bash
# Show archive comment
python3 -c "
import zipfile
z = zipfile.ZipFile('archive.zip')
print('Archive comment:', z.comment)
for info in z.infolist():
    print(f'  {info.filename}: comment={info.comment}, extra={info.extra.hex()}')
"
```

### analysis: 4.3 Corrupted Archive Repair

ZIP files are remarkably resilient because they store file data at the beginning and the index at the end. If only the central directory is damaged, tools can still extract files by reading local headers directly.

```bash
# Try extracting despite errors
unzip -F archive.zip       # fix archive
unzip -FF archive.zip      # more aggressive fix

# Use zip -F to recover
zip -F corrupted.zip --out fixed.zip

# Python - read despite errors
python3 -c "
import zipfile
try:
    z = zipfile.ZipFile('corrupted.zip', 'r')
    z.extractall('/tmp/recovered/')
except zipfile.BadZipFile as e:
    print(f'Error: {e}')
    # Try reading local headers directly
"

# Hex editor approach: look for PKx03x04 (local file header signature)
# and PKx01x02 (central directory signature)
grep -boa $'PKx03x04' corrupted.zip    # offset of local headers
```

### analysis: 5. Document Metadata (Office Files)

DOCX, XLSX, and PPTX files are ZIP archives containing XML. This means all the techniques above apply, plus specific document metadata structures.

```bash
# DOCX = ZIP; unzip and inspect XML
unzip -o document.docx -d /tmp/docx_extracted/
cat /tmp/docx_extracted/docProps/core.xml    # Author, title, subject, keywords
cat /tmp/docx_extracted/docProps/app.xml     # Company, Manager

# exiftool also reads DOCX metadata
exiftool document.docx

# Search all XML for hidden text
grep -r "FLAG|CTF|secret" /tmp/docx_extracted/
```

### analysis: 7. Guided Example — Multi-Layer Artefact Investigation

Scenario: You receive a challenge_image.png. The challenge text says "the flag is hiding where you least expect it." Step 1: Initial triage Step 2: Check metadata Step 3: Run binwalk Found a ZIP at offset 0x5400! Step 4: Extract the ZIP Step 5: Check the ZIP comment anyway

```bash
file challenge_image.png
# challenge_image.png: PNG image data, 800 x 600, 8-bit/color RGBA, non-interlaced

sha256sum challenge_image.png
# (record the hash for chain of custody)
```

### analysis: 7. Guided Example — Multi-Layer Artefact Investigation (command 2)

Scenario: You receive a challenge_image.png. The challenge text says "the flag is hiding where you least expect it." Step 1: Initial triage Step 2: Check metadata Step 3: Run binwalk Found a ZIP at offset 0x5400! Step 4: Extract the ZIP Step 5: Check the ZIP comment anyway

```bash
exiftool challenge_image.png
# Look for non-standard fields, long Comment values, base64-looking strings
# → Comment: "Nothing here. Really."   ← suspicious reassurance
```

### analysis: 7. Guided Example — Multi-Layer Artefact Investigation (command 3)

Scenario: You receive a challenge_image.png. The challenge text says "the flag is hiding where you least expect it." Step 1: Initial triage Step 2: Check metadata Step 3: Run binwalk Found a ZIP at offset 0x5400! Step 4: Extract the ZIP Step 5: Check the ZIP comment anyway

```bash
binwalk challenge_image.png
# DECIMAL    HEX     DESCRIPTION
# 0          0x0     PNG image data
# 21504      0x5400  Zip archive data, name: secret.txt
```

## Source

- Repository: `url/ctffactory-com-bb668579d7`
- Path: `https://ctffactory.com/learn/FND/card/FND-K007`
- Commit: ``
- URL: https://ctffactory.com/learn/FND/card/FND-K007

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
