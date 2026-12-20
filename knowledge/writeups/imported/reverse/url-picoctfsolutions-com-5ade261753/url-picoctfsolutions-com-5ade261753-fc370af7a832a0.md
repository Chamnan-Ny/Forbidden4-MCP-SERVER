# B1g Mac picoCTF 2019 Solution - picoctf 2019 b1g mac

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCB97B8BFA188C01`
> Repository: url/picoctfsolutions-com-5ade261753
> Original path: https://picoctfsolutions.com/picoctf-2019-b1g-mac
> Source: https://picoctfsolutions.com/picoctf-2019-b1g-mac
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Download the ZIP archive and recover the hidden flag. The challenge name is a pun: MAC stands for Modification, Access, Creation - the three NTFS timestamp types. The flag is not inside any file's content; it is encoded in the file metadata.

## Concept

Download the ZIP archive and recover the hidden flag. The challenge name is a pun: MAC stands for Modification, Access, Creation - the three NTFS timestamp types. The flag is not inside any file's content; it is encoded in the file metadata.

## Objective

Apply the documented picoctf 2019 b1g mac technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Download the ZIP archive and recover the hidden flag. The challenge name is a pun: MAC stands for Modification, Access, Creation - the three NTFS timestamp types. The flag is not i
- picoctf 2019 b1g mac

## Tools

wget, file

## Phases

### analysis: Recognize picoctf 2019 b1g mac

Download the ZIP archive and recover the hidden flag. The challenge name is a pun: MAC stands for Modification, Access, Creation - the three NTFS timestamp types. The flag is not inside any file's content; it is encoded in the file metadata.

### exploitation: picoctf 2019 b1g mac

Apply the documented picoctf 2019 b1g mac technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/b1g_mac.zip
```

### analysis: picoctf 2019 b1g mac (implementation 2)

Apply the documented picoctf 2019 b1g mac technique with challenge-specific parameters and inspect the result.

**Expected:** unzip
 b1g_mac.zip

### analysis: picoctf 2019 b1g mac (implementation 3)

Apply the documented picoctf 2019 b1g mac technique with challenge-specific parameters and inspect the result.

```bash
ls
 -R
```

## Source

- Repository: `url/picoctfsolutions-com-5ade261753`
- Path: `https://picoctfsolutions.com/picoctf-2019-b1g-mac`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-b1g-mac

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
