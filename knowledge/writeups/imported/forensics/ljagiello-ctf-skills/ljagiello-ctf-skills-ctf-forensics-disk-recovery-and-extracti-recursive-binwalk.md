# CTF Forensics - Disk Recovery and Extraction Patterns - Recursive Binwalk Chain PNG->PDF->DOCX->PNG->Base64 (TAMUctf 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C6CC444DE5FFB96A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#recursive-binwalk-chain-png-pdf-docx-png-base64-tamuctf-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

One carrier file hides a chain of embedded documents — PNG with a PDF appended, the PDF embeds a DOCX (which is a ZIP), the DOCX embeds another PNG, and that PNG has Base64 appended after the IEND/EOF. Each layer changes container format to evade naive string searches.

## Concept

Apply the documented Recursive Binwalk Chain PNG->PDF->DOCX->PNG->Base64 (TAMUctf 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented Recursive Binwalk Chain PNG->PDF->DOCX->PNG->Base64 (TAMUctf 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- One carrier file hides a chain of embedded documents — PNG with a PDF appended, the PDF embeds a DOCX (which is a ZIP), the DOCX embeds another PNG, and that PNG has Base64 appende
- Recursive Binwalk Chain PNG->PDF->DOCX->PNG->Base64 (TAMUctf 2019)

## Tools

strings, file, binwalk

## Phases

### analysis: Recognize Recursive Binwalk Chain PNG->PDF->DOCX->PNG->Base64 (TAMUctf 2019)

One carrier file hides a chain of embedded documents — PNG with a PDF appended, the PDF embeds a DOCX (which is a ZIP), the DOCX embeds another PNG, and that PNG has Base64 appended after the IEND/EOF. Each layer changes container format to evade naive string searches.

### exploitation: Recursive Binwalk Chain PNG->PDF->DOCX->PNG->Base64 (TAMUctf 2019)

Apply the documented recursive binwalk chain png->pdf->docx->png->base64 (tamuctf 2019) technique with challenge-specific parameters and inspect the result.

```bash
# Layer 1-2: carve everything out of the outer PNG (pulls PDF, ZIP streams, etc.)
binwalk --dd=".*" art.png
cd _art.png.extracted
file *                      # identify the Microsoft Word 2007+ blob

# Layer 3: DOCX is a ZIP archive
unzip 34591D -d docx/        # hex offset from binwalk becomes the filename
ls docx/word/media/          # image1.png is the next-layer carrier

# Layer 4: recurse binwalk into the inner PNG to pull an embedded PDF
binwalk --dd=".*" docx/word/media/image1.png

# Layer 5: check for data appended after %%EOF of the inner PDF
strings _image1.png.extracted/*.pdf | tail -n 10
# -> ZmxhZ3tQMGxZdEByX0QwX3kwdV9HM3RfSXRfTjB3P30K
echo 'ZmxhZ3tQMGxZdEByX0QwX3kwdV9HM3RfSXRfTjB3P30K' | base64 -d
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#recursive-binwalk-chain-png-pdf-docx-png-base64-tamuctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
