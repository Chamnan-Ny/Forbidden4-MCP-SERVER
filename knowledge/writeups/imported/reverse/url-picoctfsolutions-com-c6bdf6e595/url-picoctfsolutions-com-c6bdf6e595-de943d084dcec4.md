# Binary Instrumentation 2 picoCTF 2025 Solution - picoctf 2025 binary instrumentation 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D1EEB0B557001B28`
> Repository: url/picoctfsolutions-com-c6bdf6e595
> Original path: https://picoctfsolutions.com/picoctf-2025-binary-instrumentation-2
> Source: https://picoctfsolutions.com/picoctf-2025-binary-instrumentation-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A Windows binary claims to write the flag to flag.txt, but the file path is wrong and WriteFile writes zero bytes because nNumberOfBytesToWrite is 0. Use Frida to hook CreateFile and WriteFile, fix the path, and intercept the flag data before it is written.

## Concept

A Windows binary claims to write the flag to flag.txt, but the file path is wrong and WriteFile writes zero bytes because nNumberOfBytesToWrite is 0. Use Frida to hook CreateFile and WriteFile, fix the path, and intercept the flag data before it is written.

## Objective

Apply the documented picoctf 2025 binary instrumentation 2 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A Windows binary claims to write the flag to flag.txt, but the file path is wrong and WriteFile writes zero bytes because nNumberOfBytesToWrite is 0. Use Frida to hook CreateFile a
- picoctf 2025 binary instrumentation 2

## Tools

file, frida

## Phases

### analysis: Recognize picoctf 2025 binary instrumentation 2

A Windows binary claims to write the flag to flag.txt, but the file path is wrong and WriteFile writes zero bytes because nNumberOfBytesToWrite is 0. Use Frida to hook CreateFile and WriteFile, fix the path, and intercept the flag data before it is written.

### exploitation: picoctf 2025 binary instrumentation 2

Apply the documented picoctf 2025 binary instrumentation 2 technique with challenge-specific parameters and inspect the result.

```bash
pip
 install
 frida-tools
```

### analysis: picoctf 2025 binary instrumentation 2 (implementation 2)

Apply the documented picoctf 2025 binary instrumentation 2 technique with challenge-specific parameters and inspect the result.

**Expected:** # Auto-generate handler stubs:

### analysis: picoctf 2025 binary instrumentation 2 (implementation 3)

Apply the documented picoctf 2025 binary instrumentation 2 technique with challenge-specific parameters and inspect the result.

**Expected:** frida-trace
 -i
 CreateFile
 -i
 WriteFile
 bininst2.exe

## Source

- Repository: `url/picoctfsolutions-com-c6bdf6e595`
- Path: `https://picoctfsolutions.com/picoctf-2025-binary-instrumentation-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-binary-instrumentation-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
