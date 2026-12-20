# CTF Misc - Bash Jails & Restricted Shells - Identifying the Jail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B493433F01F6CC47`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/bashjails.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/bashjails.md#identifying-the-jail
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Methodology: Send test inputs and observe error messages to determine: 1. What characters are allowed (whitelist vs blacklist) 2. Whether input is eval'd, passed to bash -c, or something else 3. Whether input is wrapped in quotes (double-quoted eval context)

## Concept

Apply the documented Identifying the Jail technique when a challenge shows the same pattern.

## Objective

Apply the documented Identifying the Jail technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Methodology: Send test inputs and observe error messages to determine: 1. What characters are allowed (whitelist vs blacklist) 2. Whether input is eval'd, passed to bash -c, or som
- Identifying the Jail

## Tools

python, pwntools

## Phases

### analysis: Recognize Identifying the Jail

Methodology: Send test inputs and observe error messages to determine: 1. What characters are allowed (whitelist vs blacklist) 2. Whether input is eval'd, passed to bash -c, or something else 3. Whether input is wrapped in quotes (double-quoted eval context)

### exploitation: Identifying the Jail

Apply the documented identifying the jail technique with challenge-specific parameters and inspect the result.

```python
from pwn import *
import time

# Send each char combined with a known-good payload
for c in range(32, 127):
    r = remote(host, port, level='error')
    r.sendline(b'$#' + bytes([c]) + b'$#')
    time.sleep(0.3)
    try:
        data = r.recv(timeout=1)
        if data:
            print(f'{chr(c)!r}: {data.decode().strip()[:60]}')
    except:
        pass
    r.close()
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/bashjails.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/bashjails.md#identifying-the-jail

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
