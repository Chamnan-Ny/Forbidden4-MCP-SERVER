# PDF-Mess

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5DE740C04337CB63`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Steganography/PDF-Mess/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Steganography/PDF-Mess/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

This file seems to be a simple copy and paste from wikipedia. It would be necessary to dig a little deeper... Good luck! Format : Hero{} Author : Thibz

## Concept

This file seems to be a simple copy and paste from wikipedia. It would be necessary to dig a little deeper... Good luck! Format : Hero{} Author : Thibz

## Objective

Reproduce the documented solution for PDF-Mess and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

file, dig

## Phases

### analysis: Write up

This challenge is an introduction to object-based steganography PDF. A PDF (Portable Document Format) document is composed of various objects that are stored in a tree structure. These objects include text, images, fonts, annotations, and other page elements. Each object in the PDF document is identified and stored as a separate entity. The objects are categorized into two main types: PDF objects and PDF streams. PDF objects are used to store text, fonts, and page descriptions. PDF streams are u

```bash
peepdf -i PDF-Mess.pdf
```

**Expected:** We see that there is a reference to the object 111 with the name "script.

### analysis: Write up (command 2)

This challenge is an introduction to object-based steganography PDF. A PDF (Portable Document Format) document is composed of various objects that are stored in a tree structure. These objects include text, images, fonts, annotations, and other page elements. Each object in the PDF document is identified and stored as a separate entity. The objects are categorized into two main types: PDF objects and PDF streams. PDF objects are used to store text, fonts, and page descriptions. PDF streams are u

Documented artifact:
Suspicious elements:
                /Names (2): [1, 36]
                /EmbeddedFiles: [1]
                /EmbeddedFile: [110]

**Expected:** We see that there is a reference to the object 111 with the name "script.

### analysis: Write up (command 3)

This challenge is an introduction to object-based steganography PDF. A PDF (Portable Document Format) document is composed of various objects that are stored in a tree structure. These objects include text, images, fonts, annotations, and other page elements. Each object in the PDF document is identified and stored as a separate entity. The objects are categorized into two main types: PDF objects and PDF streams. PDF objects are used to store text, fonts, and page descriptions. PDF streams are u

```bash
PPDF> object 1

>
/StructTreeRoot 33 0 R
/Pages 2 0 R
/Type /Catalog
/Lang en
/Names > >> >>
```

**Expected:** We see that there is a reference to the object 111 with the name "script.

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Steganography/PDF-Mess/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Steganography/PDF-Mess/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
