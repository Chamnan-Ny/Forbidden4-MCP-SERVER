# Sleight of Hand

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B96862784E45113`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/re/sleight-of-hand/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/sleight-of-hand/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Yet another flag encryptor, but this time with an embedded magic trick :) Encrypted Flag: fde5f5e12640b9860f526a9601861e752e84d866825c415549f454fe8ba3 The password for the ZIP file is infected. While the binary will not harm your system, I suggest analyzing everything in a Virtual Machine with antiviruses switched off.

## Concept

Yet another flag encryptor, but this time with an embedded magic trick :) Encrypted Flag: fde5f5e12640b9860f526a9601861e752e84d866825c415549f454fe8ba3 The password for the ZIP file is infected. While the binary will not harm your system, I suggest analyzing everything in a Virtual Machine with antiviruses switched off.

## Objective

Reproduce the documented solution for Sleight of Hand and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, file

## Phases

### exploitation: Solution

Custom RC4 The final step of the custom RC4 uses the following implementation: To reverse this, we do the following: Anti-Decompilation The binary leverages on a technique known as Return Hijacking to hide code. Viewing sub_401490 in pseudocode view shows nothing since it's a void function. However, looking at the disassembly reveals that a function address was returned, essentially calling the function. TLDR, this function substitutes the magic constants that the custom rc4 uses at runtime befo

```python
ciphertext[n] = (plaintext[n] + magic[n] - keys[n]) % 256;
```

**Expected:** Return Hijacking to hide code.

### exploitation: Solution (command 2)

Custom RC4 The final step of the custom RC4 uses the following implementation: To reverse this, we do the following: Anti-Decompilation The binary leverages on a technique known as Return Hijacking to hide code. Viewing sub_401490 in pseudocode view shows nothing since it's a void function. However, looking at the disassembly reveals that a function address was returned, essentially calling the function. TLDR, this function substitutes the magic constants that the custom rc4 uses at runtime befo

```python
plaintext[n] = (ciphertext[n] - magic[n] + keys[n]) % 256;
```

**Expected:** Return Hijacking to hide code.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/re/sleight-of-hand/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/sleight-of-hand/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
