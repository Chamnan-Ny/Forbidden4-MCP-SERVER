# CTF Forensics - Disk and Memory Analysis - corkami/pocs MD5 PDF Collision Generation (35C3 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-98DD811EBFEE0C3F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-and-memory.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#corkamipocs-md5-pdf-collision-generation-35c3-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Challenge demands two valid PDFs with the same MD5 but different content. Use corkami/pocs pdf.py combined with enscript | ps2pdf to produce a PDF header with collision-friendly padding, then drive the collision via fastcoll (or hashclash for chosen-prefix). Works because the PDF format tolerates garbage in the %PDF trailer region that the MD5 collision block can overwrite.

## Concept

Apply the documented corkami/pocs MD5 PDF Collision Generation (35C3 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented corkami/pocs MD5 PDF Collision Generation (35C3 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Challenge demands two valid PDFs with the same MD5 but different content. Use corkami/pocs pdf.py combined with enscript | ps2pdf to produce a PDF header with collision-friendly pa
- corkami/pocs MD5 PDF Collision Generation (35C3 2018)

## Tools

python, file

## Phases

### analysis: Recognize corkami/pocs MD5 PDF Collision Generation (35C3 2018)

Challenge demands two valid PDFs with the same MD5 but different content. Use corkami/pocs pdf.py combined with enscript | ps2pdf to produce a PDF header with collision-friendly padding, then drive the collision via fastcoll (or hashclash for chosen-prefix). Works because the PDF format tolerates garbage in the %PDF trailer region that the MD5 collision block can overwrite.

### exploitation: corkami/pocs MD5 PDF Collision Generation (35C3 2018)

Apply the documented corkami/pocs md5 pdf collision generation (35c3 2018) technique with challenge-specific parameters and inspect the result.

```bash
enscript -p out.ps content.txt
ps2pdf out.ps base.pdf
python pdf.py base.pdf target1.pdf target2.pdf
fastcoll -p base.pdf -o target1.pdf target2.pdf
md5sum target1.pdf target2.pdf    # identical
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-and-memory.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#corkamipocs-md5-pdf-collision-generation-35c3-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
