# CTF Reverse - Platform & Framework-Specific Techniques - Native JNI Key Extraction via Memory Dump and Smali Patching (HackIT 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7FFA9FF2D13C784B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-platforms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#native-jni-key-extraction-via-memory-dump-and-smali-patching-hackit-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A JNI native library handles request signing using an XOR-obfuscated key stored in the .data section. The key is deobfuscated at runtime just before use.

## Concept

Apply the documented Native JNI Key Extraction via Memory Dump and Smali Patching (HackIT 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Native JNI Key Extraction via Memory Dump and Smali Patching (HackIT 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A JNI native library handles request signing using an XOR-obfuscated key stored in the .data section. The key is deobfuscated at runtime just before use.
- Native JNI Key Extraction via Memory Dump and Smali Patching (HackIT 2017)

## Tools

gdb, file

## Phases

### analysis: Recognize Native JNI Key Extraction via Memory Dump and Smali Patching (HackIT 2017)

A JNI native library handles request signing using an XOR-obfuscated key stored in the .data section. The key is deobfuscated at runtime just before use.

### exploitation: Native JNI Key Extraction via Memory Dump and Smali Patching (HackIT 2017)

Apply the documented native jni key extraction via memory dump and smali patching (hackit 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Decompile APK
apktool d target.apk -o target_decompiled/
# Edit smali: change signed parameter from original to desired value
# Rebuild
apktool b target_decompiled/ -o target_patched.apk
# Sign and install
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-platforms.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#native-jni-key-extraction-via-memory-dump-and-smali-patching-hackit-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
