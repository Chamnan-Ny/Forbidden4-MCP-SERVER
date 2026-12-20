# CTF Reverse - Compiled Language Reversing (Go, Rust) - Swift Binary Reversing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9D55B77B13CD99FF`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-compiled.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-compiled.md#swift-binary-reversing
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

See platforms.md for full Swift reversing guide including demangling, runtime structures, and Ghidra integration. Key quick reference:

## Concept

Apply the documented Swift Binary Reversing technique when a challenge shows the same pattern.

## Objective

Apply the documented Swift Binary Reversing technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- See platforms.md for full Swift reversing guide including demangling, runtime structures, and Ghidra integration. Key quick reference:
- Swift Binary Reversing

## Tools

strings, ghidra

## Phases

### analysis: Recognize Swift Binary Reversing

See platforms.md for full Swift reversing guide including demangling, runtime structures, and Ghidra integration. Key quick reference:

### exploitation: Swift Binary Reversing

Apply the documented swift binary reversing technique with challenge-specific parameters and inspect the result.

```bash
# Detect Swift binary
strings binary | grep "swift"
otool -l binary | grep "swift"

# Demangle Swift symbols
swift demangle 's14MyApp0A8ClassC10checkInput6resultSbSS_tF'
# → MyApp.MyAppClass.checkInput(result: String) -> Bool

# Key runtime functions: swift_allocObject, swift_release, swift_once
# String: small (≤15 bytes inline) or large (heap pointer + length)
# Protocol witness tables = dynamic dispatch (like vtables)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-compiled.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-compiled.md#swift-binary-reversing

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
