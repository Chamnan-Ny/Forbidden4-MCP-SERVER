# ReadMyCert picoCTF 2023 Solution - picoctf 2023 readmycert

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED88F74AE3512C6F`
> Repository: url/picoctfsolutions-com-7f89786fdb
> Original path: https://picoctfsolutions.com/picoctf-2023-readmycert
> Source: https://picoctfsolutions.com/picoctf-2023-readmycert
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A certificate signing request file hides the flag. Treat it as Base64 PEM data and decode the contents to recover the string.

## Concept

A certificate signing request file hides the flag. Treat it as Base64 PEM data and decode the contents to recover the string.

## Objective

Apply the documented picoctf 2023 readmycert technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A certificate signing request file hides the flag. Treat it as Base64 PEM data and decode the contents to recover the string.
- picoctf 2023 readmycert

## Tools

wget, strings, file, openssl

## Phases

### analysis: Recognize picoctf 2023 readmycert

A certificate signing request file hides the flag. Treat it as Base64 PEM data and decode the contents to recover the string.

### exploitation: picoctf 2023 readmycert

Apply the documented picoctf 2023 readmycert technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c/422/readmycert.csr
```

### analysis: picoctf 2023 readmycert (implementation 2)

Apply the documented picoctf 2023 readmycert technique with challenge-specific parameters and inspect the result.

```bash
sudo
 apt
 install
 -y
 binutils
```

### analysis: picoctf 2023 readmycert (implementation 3)

Apply the documented picoctf 2023 readmycert technique with challenge-specific parameters and inspect the result.

**Expected:** sed
 -n
 '/^-----/d;p'
 readmycert.csr
 |
 base64
 --decode
 |
 strings

## Source

- Repository: `url/picoctfsolutions-com-7f89786fdb`
- Path: `https://picoctfsolutions.com/picoctf-2023-readmycert`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-readmycert

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
