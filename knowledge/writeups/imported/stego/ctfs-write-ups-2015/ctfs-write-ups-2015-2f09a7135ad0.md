# VolgaCTF Quals CTF 2015: poem

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9852C545AAA9C3E2`
> Repository: ctfs/write-ups-2015
> Original path: volgactf-quals-2015/stego/poem/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/stego/poem/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Volgactf Quals 2015
**Difficulty:** 

## Description

by polym This writeup is based on two writeups: A writeup by whitehatters and a Japanese writeup We are given a PDF with a poem verbatim copied from an original poem. The first thing that stands out is the varying spaces between each line. We decompress the PDF (content) streams using qpdf --qdf --object-streams=disable poem.pdf out.pdf and see the decompressed streams by opening out.pdf in vim: The highlighted (yellow) parts are text-positioning operators that move a text line. See the Adobe PDF reference page 330 for more details. In this case, a Td text line operator has two operands. The first operand in our case almost always 0, the second is most of the time -14.xxx or -17.xxx. - Corre

## Concept

by polym This writeup is based on two writeups: A writeup by whitehatters and a Japanese writeup We are given a PDF with a poem verbatim copied from an original poem. The first thing that stands out is the varying spaces between each line. We decompress the PDF (content) streams using qpdf --qdf --object-streams=disable poem.pdf out.pdf and see the decompressed streams by opening out.pdf in vim: The highlighted (yellow) parts are text-positioning operators that move a text line. See the Adobe PDF reference page 330 for more details. In this case, a Td text line operator has two operands. The first operand in our case almost always 0, the second is most of the time -14.xxx or -17.xxx. - Corre

## Objective

Reproduce the documented solution for VolgaCTF Quals CTF 2015: poem and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

qpdf

## Phases

### analysis: Write-up

by polym This writeup is based on two writeups: A writeup by whitehatters and a Japanese writeup We are given a PDF with a poem verbatim copied from an original poem. The first thing that stands out is the varying spaces between each line. We decompress the PDF (content) streams using qpdf --qdf --object-streams=disable poem.pdf out.pdf and see the decompressed streams by opening out.pdf in vim: The highlighted (yellow) parts are text-positioning operators that move a text line. See the Adobe PD

Documented artifact:
+bash-4.3$ python2.7 parsepdf.py out.pdf
FLAG: {size_does_mattej_afxer_dll}

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `volgactf-quals-2015/stego/poem/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/stego/poem/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
