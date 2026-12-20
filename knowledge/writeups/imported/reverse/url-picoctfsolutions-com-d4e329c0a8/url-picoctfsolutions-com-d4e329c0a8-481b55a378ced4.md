# vault-door-4 picoCTF 2019 Solution - picoctf 2019 vault door 4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B351DE3304BCBA8`
> Repository: url/picoctfsolutions-com-d4e329c0a8
> Original path: https://picoctfsolutions.com/picoctf-2019-vault-door-4
> Source: https://picoctfsolutions.com/picoctf-2019-vault-door-4
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

This vault hides its password as an array of bytes in Java source code. The twist: each byte is written in a different number base. Some entries are plain decimal integers, some use the 0x hex prefix, some use the 0 octal prefix, and the rest are raw Java char literals. All of them encode ASCII characters. Can you decode all four formats and recover the password?

## Concept

This vault hides its password as an array of bytes in Java source code. The twist: each byte is written in a different number base. Some entries are plain decimal integers, some use the 0x hex prefix, some use the 0 octal prefix, and the rest are raw Java char literals. All of them encode ASCII characters. Can you decode all four formats and recover the password?

## Objective

Apply the documented picoctf 2019 vault door 4 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- This vault hides its password as an array of bytes in Java source code. The twist: each byte is written in a different number base. Some entries are plain decimal integers, some us
- picoctf 2019 vault door 4

## Tools

wget, file

## Phases

### analysis: Recognize picoctf 2019 vault door 4

This vault hides its password as an array of bytes in Java source code. The twist: each byte is written in a different number base. Some entries are plain decimal integers, some use the 0x hex prefix, some use the 0 octal prefix, and the rest are raw Java char literals. All of them encode ASCII characters. Can you decode all four formats and recover the password?

### exploitation: picoctf 2019 vault door 4

Apply the documented picoctf 2019 vault door 4 technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/VaultDoor4.java
```

## Source

- Repository: `url/picoctfsolutions-com-d4e329c0a8`
- Path: `https://picoctfsolutions.com/picoctf-2019-vault-door-4`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-vault-door-4

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
