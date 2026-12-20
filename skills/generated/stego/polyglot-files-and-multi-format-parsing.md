---
id: polyglot-files-and-multi-format-parsing
name: Polyglot files and multi-format parsing
description: Files valid in multiple formats (PNG/PDF/ZIP/JS), parser differentials, and appended archives.
category: stego
triggers: [polyglot, file format, appended data, polyglot file, multi-format file, files, multi-format, parsing]
tools: [binwalk, file, pngcheck]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-polyglot-files-and-multi-format-parsing
source_type: technique
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Polyglot files and multi-format parsing

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-polyglot-files-and-multi-format-parsing.json` (`TECH-E7127C530B2C7DFC`)
**Source validation:** `imported`

## When to use

- polyglot
- file format
- appended data
- polyglot file
- multi-format file

## Steps

### 1. Fingerprint all formats

Run file/binwalk and try multiple parsers on the same bytes.

```bash
file suspicious
binwalk suspicious
```

**Expected:** All valid interpretations.

### 2. Inspect structure

Check magic bytes, trailers, appended data, and overlapping structures.

**Expected:** A polyglot structure.

### 3. Extract each view

Open as image/PDF/ZIP and extract the hidden payload from the non-obvious view.

**Expected:** Hidden content.

### 4. Validate

Check the flag format and document both interpretations.

**Expected:** Flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
