# CTF Reverse - Compiled Language Reversing (Go, Rust) - D Language Binary Reversing (CSAW CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A6311CD9B21FFF45`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-compiled.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-compiled.md#d-language-binary-reversing-csaw-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

s like enc!("N") where N varies.

## Concept

Apply the documented D Language Binary Reversing (CSAW CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented D Language Binary Reversing (CSAW CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- s like enc!("N") where N varies.
- D Language Binary Reversing (CSAW CTF 2016)

## Tools

gdb, radare2

## Phases

### analysis: Recognize D Language Binary Reversing (CSAW CTF 2016)

s like enc!("N") where N varies.

### exploitation: D Language Binary Reversing (CSAW CTF 2016)

Apply the documented d language binary reversing (csaw ctf 2016) technique with challenge-specific parameters and inspect the result.

```bash
# Recognition: D binaries use different mangling than C++
# Symbols contain "_D" prefix and numeric length-prefixed names
# Example: _D4mainQaFNaNbNfZv

# Symbol demangling:
# GDB: set language d
# Radare2: export names show demangled D symbols
# Online: dlang.org/phobos/core_demangle.html

# Common D binary patterns:
# - Templates instantiated at compile-time: enc!("111"), enc!("222"), ...
# - Garbage collector references (GC.malloc, GC.free)
# - Phobos standard library functions (_D3std...)
# - String processing: std.string, std.conv.to

# Reversing a D cipher (XOR with cycling key):
def reverse_d_cipher(encrypted, num_functions=500):
    """D binaries may chain multiple transformation functions.
    Each function XORs with key character, then XORs with key length.
    Process in reverse order."""
    result = encrypted[:]
    for i in range(num_functions - 1, -1, -1):
        key = str(i) * 3  # e.g., "499499499" for function enc!("499")
        key_len = len(key)
        for j in range(len(result)):
            result[j] ^= key_len
            result[j] ^= ord(key[j % key_len])
    return bytes(result)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-compiled.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-compiled.md#d-language-binary-reversing-csaw-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
