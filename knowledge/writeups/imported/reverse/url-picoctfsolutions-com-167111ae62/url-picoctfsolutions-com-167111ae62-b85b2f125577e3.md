# vault-door-5 picoCTF 2019 Solution - picoctf 2019 vault door 5

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68E6EC0892DCE174`
> Repository: url/picoctfsolutions-com-167111ae62
> Original path: https://picoctfsolutions.com/picoctf-2019-vault-door-5
> Source: https://picoctfsolutions.com/picoctf-2019-vault-door-5
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

This vault uses Base64 and URL encoding for the password. Decode the layers to find the flag.

## Concept

This vault uses Base64 and URL encoding for the password. Decode the layers to find the flag.

## Objective

Apply the documented picoctf 2019 vault door 5 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- This vault uses Base64 and URL encoding for the password. Decode the layers to find the flag.
- picoctf 2019 vault door 5
- This vault uses XOR with 0x55 to encode the password. Reverse it to find the flag.
- picoctf 2019 vault door 6

## Tools

wget, file

## Phases

### analysis: Recognize picoctf 2019 vault door 5

This vault uses Base64 and URL encoding for the password. Decode the layers to find the flag.

### exploitation: picoctf 2019 vault door 5

Apply the documented picoctf 2019 vault door 5 technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/VaultDoor5.java
```

### analysis: Recognize picoctf 2019 vault door 6

This vault uses XOR with 0x55 to encode the password. Reverse it to find the flag.

### exploitation: picoctf 2019 vault door 6

Apply the documented picoctf 2019 vault door 6 technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/VaultDoor6.java
```

## Source

- Repository: `url/picoctfsolutions-com-167111ae62`
- Path: `https://picoctfsolutions.com/picoctf-2019-vault-door-5`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-vault-door-5
- Source: https://picoctfsolutions.com/picoctf-2019-vault-door-6

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
