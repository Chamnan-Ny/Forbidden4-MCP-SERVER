# Loginator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A6B4F5A50AAD7D52`
> Repository: kossiitkgp/ctf-writeups
> Original path: BITSCTF/rev/loginator/README.md
> Source: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/rev/loginator/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** BITSCTF
**Difficulty:** 

## Description

Public bitsctf write-up for Loginator.

## Concept

Reproduce the documented solution for Loginator and recover the flag.

## Objective

Reproduce the documented solution for Loginator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, pwntools

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ❯ ./loginator.out BITSCTF
02 92 a8 06 77 a8 32

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
from pwn import process
import string

for i in string.printable:
    payload = f"BITSCTF\x7bC4ND4C3_L0G1C_W0RK{i}"
    proc = process(["./loginator.out"] + [payload])
    res = proc.recvline().decode().strip()
    print(f"[{i}] trying string {payload}")
    if res == "02 92 a8 06 77 a8 32 3f 15 68 c9 77 de 86 99 7d 08 60 8e 64 77 be ba 74 26 96 e7":
        break
    proc.close()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `kossiitkgp/ctf-writeups`
- Path: `BITSCTF/rev/loginator/README.md`
- Commit: `6bf2baabd59a04a140692ba724ae05ba08198d00`
- URL: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/rev/loginator/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
