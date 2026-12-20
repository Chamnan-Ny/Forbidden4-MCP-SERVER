# filtered-shellcode picoCTF 2021 Solution - picoctf 2021 filtered shellcode

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EDD9CA3109C9FB0`
> Repository: url/picoctfsolutions-com-930b1c6f17
> Original path: https://picoctfsolutions.com/picoctf-2021-filtered-shellcode
> Source: https://picoctfsolutions.com/picoctf-2021-filtered-shellcode
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A program that reads shellcode and runs it - but before executing, it rewrites your input by inserting NOP (0x90) bytes between your instruction bytes. In effect only some of your bytes survive intact, so you must lay out your shellcode in short instructions (with the inserted NOPs falling on instruction boundaries) so it still executes correctly and spawns a shell.

## Concept

A program that reads shellcode and runs it - but before executing, it rewrites your input by inserting NOP (0x90) bytes between your instruction bytes. In effect only some of your bytes survive intact, so you must lay out your shellcode in short instructions (with the inserted NOPs falling on instruction boundaries) so it still executes correctly and spawns a shell.

## Objective

Apply the documented picoctf 2021 filtered shellcode technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A program that reads shellcode and runs it - but before executing, it rewrites your input by inserting NOP (0x90) bytes between your instruction bytes. In effect only some of your
- picoctf 2021 filtered shellcode

## Tools

wget, netcat

## Phases

### analysis: Recognize picoctf 2021 filtered shellcode

A program that reads shellcode and runs it - but before executing, it rewrites your input by inserting NOP (0x90) bytes between your instruction bytes. In effect only some of your bytes survive intact, so you must lay out your shellcode in short instructions (with the inserted NOPs falling on instruction boundaries) so it still executes correctly and spawns a shell.

### exploitation: picoctf 2021 filtered shellcode

Apply the documented picoctf 2021 filtered shellcode technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/fun
```

### analysis: picoctf 2021 filtered shellcode (implementation 2)

Apply the documented picoctf 2021 filtered shellcode technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 fun

### analysis: picoctf 2021 filtered shellcode (implementation 3)

Apply the documented picoctf 2021 filtered shellcode technique with challenge-specific parameters and inspect the result.

```bash
nc
 mercury.picoctf.net
```

## Source

- Repository: `url/picoctfsolutions-com-930b1c6f17`
- Path: `https://picoctfsolutions.com/picoctf-2021-filtered-shellcode`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-filtered-shellcode

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
