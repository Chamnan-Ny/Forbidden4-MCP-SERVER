# Paper Trail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D1BDFD5D6B12391`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: steg/Paper Trail/Paper Trail.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/Paper%20Trail/Paper%20Trail.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The XMP metadata claims 13 pages but the PDF has 6. There's one /ActualText entry and a font with a custom /Differences encoding that includes braceleft. Neither led anywhere.

## Concept

The XMP metadata claims 13 pages but the PDF has 6. There's one /ActualText entry and a font with a custom /Differences encoding that includes braceleft. Neither led anywhere.

## Objective

Reproduce the documented solution for Paper Trail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. What those streams contain
- 4. Decrypting

## Tools

file

## Phases

### analysis: 3. What those streams contain

Each added stream draws text in render mode 3 Tr (invisible), and every string it draws is empty (()). So nothing appears on the page, and all the data sits in the kerning numbers of the TJ arrays: The flag's own text, "data named TJ", points at exactly this. In 3 of the streams, one TJ row is much longer than the others and holds only values 0–255. Dropping the first two numbers of each long row leaves 21 + 21 + 22 = 64 bytes, which is four AES blocks. The short rows, and the whole 4th stream,

**Expected:** 3 Tr ... [ 24 () 24 () 174 () 4 () 89 () 136 () ... ] TJ

### exploitation: 4. Decrypting

The key and IV come from the PDF's own history, its trailer /ID array: I found the key by trying the /ID values from both PDFs with ECB on blocks 2–4 and looking for readable text. The IV was the other /ID entry. The plaintext is:

Documented artifact:
'CTF1' 00 28 | <REDACTED_FLAG> | 8-byte tag | padding
 magic    len=40

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `steg/Paper Trail/Paper Trail.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/Paper%20Trail/Paper%20Trail.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
