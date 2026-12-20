# droids1 picoCTF 2019 Solution - picoctf 2019 droids1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8316B2D9ACC7B6CC`
> Repository: url/picoctfsolutions-com-b913ebaa50
> Original path: https://picoctfsolutions.com/picoctf-2019-droids1
> Source: https://picoctfsolutions.com/picoctf-2019-droids1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Find the password in droids1.apk. The password check compares input against a string resource - decompile the APK with jadx to find the password, then enter it in the emulator to get the flag.

## Concept

Find the password in droids1.apk. The password check compares input against a string resource - decompile the APK with jadx to find the password, then enter it in the emulator to get the flag.

## Objective

Apply the documented picoctf 2019 droids1 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the password in droids1.apk. The password check compares input against a string resource - decompile the APK with jadx to find the password, then enter it in the emulator to g
- picoctf 2019 droids1

## Tools

wget, file, jadx

## Phases

### analysis: Recognize picoctf 2019 droids1

Find the password in droids1.apk. The password check compares input against a string resource - decompile the APK with jadx to find the password, then enter it in the emulator to get the flag.

### exploitation: picoctf 2019 droids1

Apply the documented picoctf 2019 droids1 technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/droids1.apk
```

## Source

- Repository: `url/picoctfsolutions-com-b913ebaa50`
- Path: `https://picoctfsolutions.com/picoctf-2019-droids1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-droids1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
