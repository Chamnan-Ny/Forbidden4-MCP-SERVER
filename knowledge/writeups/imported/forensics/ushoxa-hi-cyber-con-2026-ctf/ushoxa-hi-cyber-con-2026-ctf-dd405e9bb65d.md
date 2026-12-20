# Ghost in RAM

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BCE9329DD79F9193`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Forensics/Ghost in RAM/Ghost in RAM.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Ghost%20in%20RAM/Ghost%20in%20RAM.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The supplied ghost-in-ram.zip had SHA-256 5d93dd23e89876a4d7caead1dca17121ae36a17a29941a6c0bd75fccf13f020e and contained mem.elf, a 2,164,394,051-byte Linux RAM image. The machine itself had been wiped, making residual memory the source of evidence. Start with offset-bearing strings and structural searches: Several flag-shaped strings were deliberate decoys, including <REDACTED_FLAG> and <REDACTED_FLAG>. One decoy even told the analyst to stop. Those bytes were evidence to investigate, not trustworthy instructions or proof of the solution.

## Concept

The supplied ghost-in-ram.zip had SHA-256 5d93dd23e89876a4d7caead1dca17121ae36a17a29941a6c0bd75fccf13f020e and contained mem.elf, a 2,164,394,051-byte Linux RAM image. The machine itself had been wiped, making residual memory the source of evidence. Start with offset-bearing strings and structural searches: Several flag-shaped strings were deliberate decoys, including <REDACTED_FLAG> and <REDACTED_FLAG>. One decoy even told the analyst to stop. Those bytes were evidence to investigate, not trustworthy instructions or proof of the solution.

## Objective

Reproduce the documented solution for Ghost in RAM and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Triage the memory image
- Recover the surviving buffer

## Tools

strings, file

## Phases

### analysis: Triage the memory image

The supplied ghost-in-ram.zip had SHA-256 5d93dd23e89876a4d7caead1dca17121ae36a17a29941a6c0bd75fccf13f020e and contained mem.elf, a 2,164,394,051-byte Linux RAM image. The machine itself had been wiped, making residual memory the source of evidence. Start with offset-bearing strings and structural searches: Several flag-shaped strings were deliberate decoys, including <REDACTED_FLAG> and <REDACTED_FLAG>. One decoy even told the analyst to stop. Those bytes were evidence to investigate, not trus

```bash
strings -a -t x -n 6 mem.elf > strings.txt
```

### exploitation: Recover the surviving buffer

The critical correction in the solve was choosing the destination buffer. The source had been wiped; the VM's output buffer survived. Reading the wiped source produced the wrong input to the reversal even though the header and RNG seed were correct. Reconstruct the interpreter's generator exactly, preserving 32-bit overflow and the byte-selection behavior. Advance the generator for each byte and reverse the XOR against the surviving destination region. This yielded the 30-byte flag above. The hi

**Expected:** header: 0x6f2e1a53 0x80 0x5b 0x180 0x1c0 0x1e
<REDACTED_FLAG>

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Forensics/Ghost in RAM/Ghost in RAM.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Ghost%20in%20RAM/Ghost%20in%20RAM.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
