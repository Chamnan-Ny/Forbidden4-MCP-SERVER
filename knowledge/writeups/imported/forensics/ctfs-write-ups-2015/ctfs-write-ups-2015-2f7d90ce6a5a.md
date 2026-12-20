# PlaidCTF CTF 2015: PNG Uncorrupt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-325A0CD97C85EEEF`
> Repository: ctfs/write-ups-2015
> Original path: plaidctf-2015/forensics/png-uncorrupt/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/plaidctf-2015/forensics/png-uncorrupt/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** PlaidCTF 2015
**Difficulty:** 

## Description

by polym We are given a corrupted PNG and check it's state using pngcheck: Comparing the first 8 bytes of the corrupted PNG with the PNG signature in the PNG specification, we see a difference: The correct signature should be 8950 4e47 0d0a 1a0a: After fixing the signature, we still have a corrupt PNG: After the PNG signature, chunks containing specific meta information or pixel data follow. Each chunk follows this format: An example is the IHDR chunk, which comes right after the PNG signature: First, we see the length of the IHDR chunk _data_, 0000000D = 13, then comes the chunk type IHDR, then 13 bytes of IHDR chunk data and finally 22F61856 - the 32 bit CRC, which is essentially the same

## Concept

by polym We are given a corrupted PNG and check it's state using pngcheck: Comparing the first 8 bytes of the corrupted PNG with the PNG signature in the PNG specification, we see a difference: The correct signature should be 8950 4e47 0d0a 1a0a: After fixing the signature, we still have a corrupt PNG: After the PNG signature, chunks containing specific meta information or pixel data follow. Each chunk follows this format: An example is the IHDR chunk, which comes right after the PNG signature: First, we see the length of the IHDR chunk _data_, 0000000D = 13, then comes the chunk type IHDR, then 13 bytes of IHDR chunk data and finally 22F61856 - the 32 bit CRC, which is essentially the same

## Objective

Reproduce the documented solution for PlaidCTF CTF 2015: PNG Uncorrupt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, pngcheck

## Phases

### analysis: Write-up

by polym We are given a corrupted PNG and check it's state using pngcheck: Comparing the first 8 bytes of the corrupted PNG with the PNG signature in the PNG specification, we see a difference: The correct signature should be 8950 4e47 0d0a 1a0a: After fixing the signature, we still have a corrupt PNG: After the PNG signature, chunks containing specific meta information or pixel data follow. Each chunk follows this format: An example is the IHDR chunk, which comes right after the PNG signature:

```bash
pngcheck -v corrupt_735acee15fa4f3be8ecd0c6bcf294fd4.png
File: corrupt_735acee15fa4f3be8ecd0c6bcf294fd4.png (1188435 bytes)
  File is CORRUPTED.  It seems to have suffered DOS->Unix conversion.
ERRORS DETECTED in corrupt_735acee15fa4f3be8ecd0c6bcf294fd4.png
```

**Expected:** we see a difference: The correct signature should be 8950 4e47 0d0a 1a0a: After fixing the signature, we still have a corrupt PNG: After the PNG signature, chunks containing specific meta information or pixel data follow.

### analysis: Write-up (command 2)

by polym We are given a corrupted PNG and check it's state using pngcheck: Comparing the first 8 bytes of the corrupted PNG with the PNG signature in the PNG specification, we see a difference: The correct signature should be 8950 4e47 0d0a 1a0a: After fixing the signature, we still have a corrupt PNG: After the PNG signature, chunks containing specific meta information or pixel data follow. Each chunk follows this format: An example is the IHDR chunk, which comes right after the PNG signature:

```bash
xxd -l8 corrupt_735acee15fa4f3be8ecd0c6bcf294fd4.png
0000000: 8950 4e47 0a1a 0a00                      .PNG....
```

**Expected:** we see a difference: The correct signature should be 8950 4e47 0d0a 1a0a: After fixing the signature, we still have a corrupt PNG: After the PNG signature, chunks containing specific meta information or pixel data follow.

### analysis: Write-up (command 3)

by polym We are given a corrupted PNG and check it's state using pngcheck: Comparing the first 8 bytes of the corrupted PNG with the PNG signature in the PNG specification, we see a difference: The correct signature should be 8950 4e47 0d0a 1a0a: After fixing the signature, we still have a corrupt PNG: After the PNG signature, chunks containing specific meta information or pixel data follow. Each chunk follows this format: An example is the IHDR chunk, which comes right after the PNG signature:

```bash
xxd -l8 fixed.png
0000000: 8950 4e47 0d0a 1a0a                      .PNG....
```

**Expected:** we see a difference: The correct signature should be 8950 4e47 0d0a 1a0a: After fixing the signature, we still have a corrupt PNG: After the PNG signature, chunks containing specific meta information or pixel data follow.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `plaidctf-2015/forensics/png-uncorrupt/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/plaidctf-2015/forensics/png-uncorrupt/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
