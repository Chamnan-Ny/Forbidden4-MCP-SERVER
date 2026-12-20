# Rolling My Own picoCTF 2021 Solution - picoctf 2021 rolling my own

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-53A477ECDCD588EA`
> Repository: url/picoctfsolutions-com-8ad89e5ce8
> Original path: https://picoctfsolutions.com/picoctf-2021-rolling-my-own
> Source: https://picoctfsolutions.com/picoctf-2021-rolling-my-own
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The author does not trust password checkers that store the password, so they wrote one that does not store it at all. Instead the password is fed through MD5 and the hash output is executed as machine code. Only the correct password produces hashes whose bytes assemble into a working routine; everything else produces garbage that crashes.

## Concept

The author does not trust password checkers that store the password, so they wrote one that does not store it at all. Instead the password is fed through MD5 and the hash output is executed as machine code. Only the correct password produces hashes whose bytes assemble into a working routine; everything else produces garbage that crashes.

## Objective

Apply the documented picoctf 2021 rolling my own technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The author does not trust password checkers that store the password, so they wrote one that does not store it at all. Instead the password is fed through MD5 and the hash output is
- picoctf 2021 rolling my own

## Tools

wget, netcat, ghidra

## Phases

### analysis: Recognize picoctf 2021 rolling my own

The author does not trust password checkers that store the password, so they wrote one that does not store it at all. Instead the password is fed through MD5 and the hash output is executed as machine code. Only the correct password produces hashes whose bytes assemble into a working routine; everything else produces garbage that crashes.

### exploitation: picoctf 2021 rolling my own

Apply the documented picoctf 2021 rolling my own technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://mercury.picoctf.net/static/

/rolling_my_own
```

### analysis: picoctf 2021 rolling my own (implementation 2)

Apply the documented picoctf 2021 rolling my own technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 rolling_my_own

### analysis: picoctf 2021 rolling my own (implementation 3)

Apply the documented picoctf 2021 rolling my own technique with challenge-specific parameters and inspect the result.

```bash
nc
 mercury.picoctf.net
```

## Source

- Repository: `url/picoctfsolutions-com-8ad89e5ce8`
- Path: `https://picoctfsolutions.com/picoctf-2021-rolling-my-own`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-rolling-my-own

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
