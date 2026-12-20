# Horsetrack picoCTF 2023 Solution - picoctf 2023 horsetrack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1F4F8893C772C417`
> Repository: url/picoctfsolutions-com-310f148258
> Original path: https://picoctfsolutions.com/picoctf-2023-horsetrack
> Source: https://picoctfsolutions.com/picoctf-2023-horsetrack
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A heap challenge that manages horse objects with malloc and free. The remove path frees a horse's name buffer but never clears the pointer, giving a use-after-free. The binary ships with glibc 2.33, so tcache safe-linking is active. The intended path is tcache poisoning to overwrite the free GOT entry with system, then freeing a horse whose name is /bin/sh.

## Concept

A heap challenge that manages horse objects with malloc and free. The remove path frees a horse's name buffer but never clears the pointer, giving a use-after-free. The binary ships with glibc 2.33, so tcache safe-linking is active. The intended path is tcache poisoning to overwrite the free GOT entry with system, then freeing a horse whose name is /bin/sh.

## Objective

Apply the documented picoctf 2023 horsetrack technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A heap challenge that manages horse objects with malloc and free. The remove path frees a horse's name buffer but never clears the pointer, giving a use-after-free. The binary ship
- picoctf 2023 horsetrack

## Tools

pwntools, checksec, file

## Phases

### analysis: Recognize picoctf 2023 horsetrack

A heap challenge that manages horse objects with malloc and free. The remove path frees a horse's name buffer but never clears the pointer, giving a use-after-free. The binary ships with glibc 2.33, so tcache safe-linking is active. The intended path is tcache poisoning to overwrite the free GOT entry with system, then freeing a horse whose name is /bin/sh.

### exploitation: picoctf 2023 horsetrack

Apply the documented picoctf 2023 horsetrack technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 horsetrack

### analysis: picoctf 2023 horsetrack (implementation 2)

Apply the documented picoctf 2023 horsetrack technique with challenge-specific parameters and inspect the result.

**Expected:** checksec
 --file=horsetrack

### analysis: picoctf 2023 horsetrack (implementation 3)

Apply the documented picoctf 2023 horsetrack technique with challenge-specific parameters and inspect the result.

```bash
pip3
 install
 pwntools
```

## Source

- Repository: `url/picoctfsolutions-com-310f148258`
- Path: `https://picoctfsolutions.com/picoctf-2023-horsetrack`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-horsetrack

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
