# CTF Reverse - Competition-Specific Patterns (Part 3) - C++ Destructor-Hidden Validation (Defcamp 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-750CC295711D7018`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#c-destructor-hidden-validation-defcamp-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Validation logic may hide in C++ destructors that execute after main() returns. The cxa_atexit mechanism registers destructor callbacks:

## Concept

Apply the documented C++ Destructor-Hidden Validation (Defcamp 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented C++ Destructor-Hidden Validation (Defcamp 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Validation logic may hide in C++ destructors that execute after main() returns. The cxa_atexit mechanism registers destructor callbacks:
- C++ Destructor-Hidden Validation (Defcamp 2015)

## Tools

ghidra

## Phases

### analysis: Recognize C++ Destructor-Hidden Validation (Defcamp 2015)

Validation logic may hide in C++ destructors that execute after main() returns. The cxa_atexit mechanism registers destructor callbacks:

### exploitation: C++ Destructor-Hidden Validation (Defcamp 2015)

Apply the documented c++ destructor-hidden validation (defcamp 2015) technique with challenge-specific parameters and inspect the result.

```asm
# In IDA/Ghidra: look for atexit registrations
__cxa_atexit(destructor_func, object_ptr, dso_handle);

# Destructor contains actual validation:
# - Regex pattern matching on 4-byte blocks (8 sequential checks)
# - Arithmetic: v2 += -3 * s[i] + 36 + (s[i] ^ 0x2FCFBA)
# - Modular verification of accumulated sum
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#c-destructor-hidden-validation-defcamp-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
