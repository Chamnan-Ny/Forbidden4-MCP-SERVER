# CSAW CTF 2014: Obscurity

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44185BA3EC683015`
> Repository: ctfs/write-ups-2014
> Original path: csaw-ctf-2014/obscurity/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/obscurity/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CSAW CTF 2014
**Difficulty:** 

## Description

The provided PDF file contains some hidden text. One way to get to it is by opening the PDF in your viewer of choice, selecting all of its contents (using Ctrl + A or ⌘ + A), copying it, and then pasting it into your text editor of choice. Another possible solution is to use the pdftotext command-line utility: The flag is security_through_obscurity.

## Concept

The provided PDF file contains some hidden text. One way to get to it is by opening the PDF in your viewer of choice, selecting all of its contents (using Ctrl + A or ⌘ + A), copying it, and then pasting it into your text editor of choice. Another possible solution is to use the pdftotext command-line utility: The flag is security_through_obscurity.

## Objective

Reproduce the documented solution for CSAW CTF 2014: Obscurity and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

strings, file

## Phases

### analysis: Write-up

The provided PDF file contains some hidden text. One way to get to it is by opening the PDF in your viewer of choice, selecting all of its contents (using Ctrl + A or ⌘ + A), copying it, and then pasting it into your text editor of choice. Another possible solution is to use the pdftotext command-line utility: The flag is security_through_obscurity.

```bash
pdftotext pdf.pdf

strings pdf.txt
<REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `csaw-ctf-2014/obscurity/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/obscurity/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
