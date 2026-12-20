# droids3 picoCTF 2019 Solution - picoctf 2019 droids3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCB9EB4798D28EBB`
> Repository: url/picoctfsolutions-com-c044072bcc
> Original path: https://picoctfsolutions.com/picoctf-2019-droids3
> Source: https://picoctfsolutions.com/picoctf-2019-droids3
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The app always returns 'don't wanna' no matter what you type. Fix that by editing the bytecode directly: decompile the APK with apktool, swap one method call in the smali, rebuild, sign, and install the patched APK.

## Concept

The app always returns 'don't wanna' no matter what you type. Fix that by editing the bytecode directly: decompile the APK with apktool, swap one method call in the smali, rebuild, sign, and install the patched APK.

## Objective

Apply the documented picoctf 2019 droids3 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The app always returns 'don't wanna' no matter what you type. Fix that by editing the bytecode directly: decompile the APK with apktool, swap one method call in the smali, rebuild,
- picoctf 2019 droids3

## Tools

wget, file

## Phases

### analysis: Recognize picoctf 2019 droids3

The app always returns 'don't wanna' no matter what you type. Fix that by editing the bytecode directly: decompile the APK with apktool, swap one method call in the smali, rebuild, sign, and install the patched APK.

### exploitation: picoctf 2019 droids3

Apply the documented picoctf 2019 droids3 technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/three.apk
```

## Source

- Repository: `url/picoctfsolutions-com-c044072bcc`
- Path: `https://picoctfsolutions.com/picoctf-2019-droids3`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-droids3

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
