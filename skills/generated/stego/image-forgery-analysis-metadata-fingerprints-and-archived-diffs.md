---
id: image-forgery-analysis-metadata-fingerprints-and-archived-diffs
name: Image forgery analysis — metadata fingerprints and archived diffs
description: Image forgery analysis via metadata: verify hashes, inventory files, compare PNG chunks/EXIF/XMP across a set, identify the outlier (software/creator/comment/date), and extract the flag from the suspect file's full XMP.
category: stego
triggers: [image forgery, png metadata, xmp, exiftool, forgery, image, analysis, metadata, fingerprints, archived]
tools: [exiftool, pngcheck, Python]
artifacts: [.zip, .png]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gems52-deadface-ctf-2026-writeups-df0af012e7b9
source_type: technique
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Image forgery analysis — metadata fingerprints and archived diffs

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gems52-deadface-ctf-2026-writeups-df0af012e7b9.json` (`TECH-7ED21B71763798CD`)
**Source validation:** `imported`

## When to use

- image forgery
- PNG metadata
- XMP
- exiftool
- forgery

## Steps

### 1. Verify and inventory

Hash the archive/files, list all images, and record dimensions/format.

```bash
sha256sum archive.zip
file Painting_*.png
```

**Expected:** A verified file inventory.

### 2. Read every metadata channel

Walk PNG chunks and run exiftool; compare Software, Artist/Creator, Comment, XMP, and modification dates across files.

```bash
exiftool -a -G1 Painting_*.png
```

**Expected:** A metadata comparison table.

### 3. Spot the outlier

The forged file usually differs in software, creator, comment, or timestamp even when pixels look identical.

**Expected:** The suspected forgery.

### 4. Extract XMP/custom fields

Print the full XMP block and custom chunks; flags often sit in dc:identifier or a comment.

```bash
exiftool -XMP -b Painting_002.png
```

**Expected:** The hidden flag.

## Placeholders to review

`XMP`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
