# homework picoMini by redpwn Solution - picomini by redpwn homework

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-24C18055FD8E6343`
> Repository: url/picoctfsolutions-com-01c7dcd592
> Original path: https://picoctfsolutions.com/picomini-by-redpwn-homework
> Source: https://picoctfsolutions.com/picomini-by-redpwn-homework
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Not a ROP challenge. 'homework' is a custom Befunge-93 interpreter: you submit a 2D grid of Befunge code that it runs. The flag is loaded into a global buffer that sits just past the board and the rows/cols globals in memory. An off-by-one in the grid get/put bounds check lets your Befunge program read out of the board, bump the rows global, and walk into the flag buffer, printing it one byte at a time.

## Concept

Not a ROP challenge. 'homework' is a custom Befunge-93 interpreter: you submit a 2D grid of Befunge code that it runs. The flag is loaded into a global buffer that sits just past the board and the rows/cols globals in memory. An off-by-one in the grid get/put bounds check lets your Befunge program read out of the board, bump the rows global, and walk into the flag buffer, printing it one byte at a time.

## Objective

Apply the documented picomini by redpwn homework technique when a challenge shows the same pattern.

## Prerequisites

- pwntools Payload BuilderPack integers into little-endian bytes (p32 / p64), unpack bytes back to integers, and build flat ROP payloads with offset-based insertion.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Not a ROP challenge. 'homework' is a custom Befunge-93 interpreter: you submit a 2D grid of Befunge code that it runs. The flag is loaded into a global buffer that sits just past t
- picomini by redpwn homework

## Tools

netcat, checksec, file, ghidra

## Phases

### analysis: Recognize picomini by redpwn homework

Not a ROP challenge. 'homework' is a custom Befunge-93 interpreter: you submit a 2D grid of Befunge code that it runs. The flag is loaded into a global buffer that sits just past the board and the rows/cols globals in memory. An off-by-one in the grid get/put bounds check lets your Befunge program read out of the board, bump the rows global, and walk into the flag buffer, printing it one byte at a time.

### exploitation: picomini by redpwn homework

Apply the documented picomini by redpwn homework technique with challenge-specific parameters and inspect the result.

**Expected:** checksec
 --file=homework

### analysis: picomini by redpwn homework (implementation 2)

Apply the documented picomini by redpwn homework technique with challenge-specific parameters and inspect the result.

```bash
nc
```

## Source

- Repository: `url/picoctfsolutions-com-01c7dcd592`
- Path: `https://picoctfsolutions.com/picomini-by-redpwn-homework`
- Commit: ``
- URL: https://picoctfsolutions.com/picomini-by-redpwn-homework

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
