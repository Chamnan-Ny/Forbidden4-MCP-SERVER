# CTF Reverse - Platform & Framework-Specific Techniques - Android DEX Runtime Bytecode Patching via /proc/self/maps (Google CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8008A1EA2252F10A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-platforms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#android-dex-runtime-bytecode-patching-via-procselfmaps-google-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Native JNI library patches Dalvik bytecode in memory at runtime: reads /proc/self/maps to find loaded DEX, mprotects it writable, then XOR-patches specific bytecode offsets.

## Concept

Apply the documented Android DEX Runtime Bytecode Patching via /proc/self/maps (Google CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Android DEX Runtime Bytecode Patching via /proc/self/maps (Google CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Native JNI library patches Dalvik bytecode in memory at runtime: reads /proc/self/maps to find loaded DEX, mprotects it writable, then XOR-patches specific bytecode offsets.
- Android DEX Runtime Bytecode Patching via /proc/self/maps (Google CTF 2017)

## Tools

python, ghidra, jadx

## Phases

### analysis: Recognize Android DEX Runtime Bytecode Patching via /proc/self/maps (Google CTF 2017)

Native JNI library patches Dalvik bytecode in memory at runtime: reads /proc/self/maps to find loaded DEX, mprotects it writable, then XOR-patches specific bytecode offsets.

### exploitation: Android DEX Runtime Bytecode Patching via /proc/self/maps (Google CTF 2017)

Apply the documented android dex runtime bytecode patching via /proc/self/maps (google ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Reconstruct the patched DEX offline:
# 1. Extract the embedded DEX from the APK
# 2. Find the XOR key and patch offsets in the native .so (IDA/Ghidra)
# 3. Apply the same patches to the static DEX
import struct

with open('classes.dex', 'rb') as f:
    dex = bytearray(f.read())

# Patch 144 bytes starting at offset found in .so
xor_key = 0x5A
for i in range(patch_offset, patch_offset + 144):
    dex[i] ^= xor_key

# 4. Recompute DEX checksum and SHA-1 hash
# 5. Decompile with jadx or baksmali
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-platforms.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#android-dex-runtime-bytecode-patching-via-procselfmaps-google-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
