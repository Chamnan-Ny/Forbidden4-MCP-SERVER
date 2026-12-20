# lockdown-horses picoMini by redpwn Solution - picomini by redpwn lockdown horses

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2872652F7F211430`
> Repository: url/picoctfsolutions-com-d029469fa0
> Original path: https://picoctfsolutions.com/picomini-by-redpwn-lockdown-horses
> Source: https://picoctfsolutions.com/picomini-by-redpwn-lockdown-horses
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Despite the name, this is not a heap challenge. It is a plain stack buffer overflow guarded by a seccomp filter. main reads 0x80 bytes into a 32-byte buffer, so you control the return address, but execve is blocked, so you cannot pop a shell. The solve is an open/read/write ROP chain that prints the flag file, built with a stack pivot because the inline overflow space is too small.

## Concept

Despite the name, this is not a heap challenge. It is a plain stack buffer overflow guarded by a seccomp filter. main reads 0x80 bytes into a 32-byte buffer, so you control the return address, but execve is blocked, so you cannot pop a shell. The solve is an open/read/write ROP chain that prints the flag file, built with a stack pivot because the inline overflow space is too small.

## Objective

Apply the documented picomini by redpwn lockdown horses technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Despite the name, this is not a heap challenge. It is a plain stack buffer overflow guarded by a seccomp filter. main reads 0x80 bytes into a 32-byte buffer, so you control the ret
- picomini by redpwn lockdown horses

## Tools

netcat, checksec, file

## Phases

### analysis: Recognize picomini by redpwn lockdown horses

Despite the name, this is not a heap challenge. It is a plain stack buffer overflow guarded by a seccomp filter. main reads 0x80 bytes into a 32-byte buffer, so you control the return address, but execve is blocked, so you cannot pop a shell. The solve is an open/read/write ROP chain that prints the flag file, built with a stack pivot because the inline overflow space is too small.

### exploitation: picomini by redpwn lockdown horses

Apply the documented picomini by redpwn lockdown horses technique with challenge-specific parameters and inspect the result.

**Expected:** checksec
 --file=lockdown-horses

### analysis: picomini by redpwn lockdown horses (implementation 2)

Apply the documented picomini by redpwn lockdown horses technique with challenge-specific parameters and inspect the result.

**Expected:** seccomp-tools
 dump
 ./lockdown-horses

### analysis: picomini by redpwn lockdown horses (implementation 3)

Apply the documented picomini by redpwn lockdown horses technique with challenge-specific parameters and inspect the result.

```bash
nc
```

## Source

- Repository: `url/picoctfsolutions-com-d029469fa0`
- Path: `https://picoctfsolutions.com/picomini-by-redpwn-lockdown-horses`
- Commit: ``
- URL: https://picoctfsolutions.com/picomini-by-redpwn-lockdown-horses

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
