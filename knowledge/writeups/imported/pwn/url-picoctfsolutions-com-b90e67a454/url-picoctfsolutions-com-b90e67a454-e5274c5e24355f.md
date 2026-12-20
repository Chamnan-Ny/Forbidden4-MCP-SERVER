# The Office picoCTF 2021 Solution - picoctf 2021 the office

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F8F80AEB14DACB5`
> Repository: url/picoctfsolutions-com-b90e67a454
> Original path: https://picoctfsolutions.com/picoctf-2021-the-office
> Source: https://picoctfsolutions.com/picoctf-2021-the-office
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A custom employee management binary uses its own malloc with canaries. Exploit a heap overflow to rename an employee to 'admin' and get the flag.

## Concept

A custom employee management binary uses its own malloc with canaries. Exploit a heap overflow to rename an employee to 'admin' and get the flag.

## Objective

Apply the documented picoctf 2021 the office technique when a challenge shows the same pattern.

## Prerequisites

- Cyclic Pattern GeneratorGenerate de Bruijn cyclic patterns and find buffer overflow offsets. The browser equivalent of pwntools cyclic and cyclic_find. pwntools Payload BuilderPack integers into little-endian bytes (p32 / p64), unpack bytes back to integers, and build flat ROP payloads with offset-based insertion.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A custom employee management binary uses its own malloc with canaries. Exploit a heap overflow to rename an employee to 'admin' and get the flag.
- picoctf 2021 the office

## Tools

wget

## Phases

### analysis: Recognize picoctf 2021 the office

A custom employee management binary uses its own malloc with canaries. Exploit a heap overflow to rename an employee to 'admin' and get the flag.

### exploitation: picoctf 2021 the office

Apply the documented picoctf 2021 the office technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/office
```

### analysis: picoctf 2021 the office (implementation 2)

Apply the documented picoctf 2021 the office technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 office

## Source

- Repository: `url/picoctfsolutions-com-b90e67a454`
- Path: `https://picoctfsolutions.com/picoctf-2021-the-office`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-the-office

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
