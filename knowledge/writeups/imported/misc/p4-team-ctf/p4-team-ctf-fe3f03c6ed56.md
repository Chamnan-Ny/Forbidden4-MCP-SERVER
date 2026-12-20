# Xor-as-a-Service (misc)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A13755880E7272B`
> Repository: p4-team/ctf
> Original path: 2020-09-05-confidence-finals/xaas/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-09-05-confidence-finals/xaas/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2020 09 05 Confidence Finals
**Difficulty:** 

## Description

After solving proof of work, you are given a shell session on a Linux machine. The /app directory contains files of interest that are owned by another user: flag.txt with permissions "-r--------", and xaas with permissions -r-sr-xr-x The task is clearly to leak content of the text file by abusing the executable. The binary reads the secret from flag.txt file at startup and starts a simple service implementing the following commands: ResizeCommand to resize an internal buffer, ReadSecretCommand to copy an arbitrary slice of the secret into an arbitrary location within the buffer, ScrambleCommand to xor an arbitrary slice of the buffer with provided key and store the result into a new location

## Concept

After solving proof of work, you are given a shell session on a Linux machine. The /app directory contains files of interest that are owned by another user: flag.txt with permissions "-r--------", and xaas with permissions -r-sr-xr-x The task is clearly to leak content of the text file by abusing the executable. The binary reads the secret from flag.txt file at startup and starts a simple service implementing the following commands: ResizeCommand to resize an internal buffer, ReadSecretCommand to copy an arbitrary slice of the secret into an arbitrary location within the buffer, ScrambleCommand to xor an arbitrary slice of the buffer with provided key and store the result into a new location

## Objective

Reproduce the documented solution for Xor-as-a-Service (misc) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

file

## Phases

### exploitation: Exploitation

Our solver checks the secret byte-by-byte. For each position in the secret, all possible 256 xor keys are tested. The xor result is replicated multiple times within the buffer, such that we end-up with a large block of zeros once the xor key matches the secret byte. This is sufficient to affect the service performance, such that effect can be observed from another process. And so we can successfully reveal the content of flag.txt:

Documented artifact:
<REDACTED_FLAG>

**Expected:** reveal the content of flag.

## Source

- Repository: `p4-team/ctf`
- Path: `2020-09-05-confidence-finals/xaas/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-09-05-confidence-finals/xaas/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
