# hash-only-2 picoCTF 2025 Solution - picoctf 2025 hash only 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-446D2D15B6F5BDF6`
> Repository: url/picoctfsolutions-com-d9c7ffcf64
> Original path: https://picoctfsolutions.com/picoctf-2025-hash-only-2
> Source: https://picoctfsolutions.com/picoctf-2025-hash-only-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The second flaghasher binary lives in /usr/local/bin and still shells out to md5sum. Escape the restricted shell, drop a fake md5sum earlier in PATH, and cat the flag.

## Concept

The second flaghasher binary lives in /usr/local/bin and still shells out to md5sum. Escape the restricted shell, drop a fake md5sum earlier in PATH, and cat the flag.

## Objective

Apply the documented picoctf 2025 hash only 2 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The second flaghasher binary lives in /usr/local/bin and still shells out to md5sum. Escape the restricted shell, drop a fake md5sum earlier in PATH, and cat the flag.
- picoctf 2025 hash only 2

## Tools

strings

## Phases

### analysis: Recognize picoctf 2025 hash only 2

The second flaghasher binary lives in /usr/local/bin and still shells out to md5sum. Escape the restricted shell, drop a fake md5sum earlier in PATH, and cat the flag.

### exploitation: picoctf 2025 hash only 2

Apply the documented picoctf 2025 hash only 2 technique with challenge-specific parameters and inspect the result.

```bash
ssh
 -p
 49568
 ctf-player@rescued-float.picoctf.net
```

### analysis: picoctf 2025 hash only 2 (implementation 2)

Apply the documented picoctf 2025 hash only 2 technique with challenge-specific parameters and inspect the result.

```bash
echo
 $SHELL
```

### analysis: picoctf 2025 hash only 2 (implementation 3)

Apply the documented picoctf 2025 hash only 2 technique with challenge-specific parameters and inspect the result.

```bash
ls
 -la
 /usr/local/bin/flaghasher
   # check the obvious location first
```

## Source

- Repository: `url/picoctfsolutions-com-d9c7ffcf64`
- Path: `https://picoctfsolutions.com/picoctf-2025-hash-only-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-hash-only-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
