# Ghost Frame

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-20282AC269C83736`
> Repository: hax1ng/kBxAc-CTF-2026
> Original path: forensics/ghost-frame/README.md
> Source: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/forensics/ghost-frame/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** KBxAc CTF 2026
**Difficulty:** 

## Description

The MP4 has one suspicious independently encoded interval: frames 3075–3682 (about 123.0–147.3 seconds). Static frames from this interval do not contain readable text, but they show a faint field of regularly spaced dots that is not present immediately before or after it. The important property is motion rather than pixel LSBs or container metadata. In most of the image the dots move downward by about four pixels per frame. In the hidden letter shapes, an otherwise identical population moves upward. A single frame consequently has nearly the same dot statistics inside and outside the letters. To recover the mask: 1. Take a short 25-frame window from the anomalous interval. A short window avo

## Concept

Reproduce the documented solution for Ghost Frame and recover the flag.

## Objective

Reproduce the documented solution for Ghost Frame and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Analysis

## Tools

python, file

## Phases

### analysis: Analysis

The MP4 has one suspicious independently encoded interval: frames 3075–3682 (about 123.0–147.3 seconds). Static frames from this interval do not contain readable text, but they show a faint field of regularly spaced dots that is not present immediately before or after it. The important property is motion rather than pixel LSBs or container metadata. In most of the image the dots move downward by about four pixels per frame. In the hidden letter shapes, an otherwise identical population moves upw

```bash
python3 solve.py recording.mp4
```

**Expected:** R3DUCE4
I5L0PAN
DR34DI7
M4NU47

## Source

- Repository: `hax1ng/kBxAc-CTF-2026`
- Path: `forensics/ghost-frame/README.md`
- Commit: `264f7206f9b5b6270bed2cb8b0ce64cc647984f5`
- URL: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/forensics/ghost-frame/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
