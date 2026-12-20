# Cold Circuit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-27CBE84D2F4EFA8D`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Reverse Engineering/Cold Circuit/Cold Circuit.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Cold%20Circuit/Cold%20Circuit.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The hex payload decodes to n0_jtag_needed!!. The checker accepted the flag after its anti-debug environment branch was disabled in a temporary copy. This is the verification recorded during the CTF, not a fresh execution.

## Concept

The hex payload decodes to n0_jtag_needed!!. The checker accepted the flag after its anti-debug environment branch was disabled in a temporary copy. This is the verification recorded during the CTF, not a fresh execution.

## Objective

Reproduce the documented solution for Cold Circuit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Result
- Explain the initial failed check

## Tools

python, strings, file

## Phases

### analysis: Result

The hex payload decodes to n0_jtag_needed!!. The checker accepted the flag after its anti-debug environment branch was disabled in a temporary copy. This is the verification recorded during the CTF, not a fresh execution.

**Expected:** <REDACTED_FLAG>

### analysis: Explain the initial failed check

The first attempt with the recovered flag printed Incorrect.. Inspection showed that the executable altered its calculation when ptrace was denied. The restricted analysis environment took that branch, so the failure did not necessarily indicate a bad reversal. For this exact binary, the historical solve changed bytes at file offsets 0x154c:0x154e to eb 16 in a separate check-normal copy. This bypassed the ptrace-result branch while retaining the normal round constants and comparison logic. Runn

```python
from pathlib import Path
data = bytearray(Path('check').read_bytes())
data[0x154c:0x154e] = bytes.fromhex('eb16')
Path('check-normal').write_bytes(data)
```

**Expected:** Access granted.

## Failed Approaches / Negative Results

- The first attempt with the recovered flag printed Incorrect.. Inspection showed that the executable altered its calculation when ptrace was denied. The restricted analysis environment took that branch, so the failure did not necessarily indicate a bad reversal. For this exact binary, the historical solve changed bytes at file offsets 0x154c:0x154e to eb 16 in a separate check-normal copy. This bypassed the ptrace-result branch while retaining the normal round constants and comparison logic. Running the temporary copy with the flag as an argument returned: This patch is specific to the supplied

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Reverse Engineering/Cold Circuit/Cold Circuit.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Cold%20Circuit/Cold%20Circuit.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
