# Night Batch — Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68B9E165A19C68AD`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Reverse Engineering/Night Batch/Night Batch.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Night%20Batch/Night%20Batch.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

Challenge Prompt: NIGHTBATCH acct-validation step. the load module is all we kept; the COPYLIB and source rode out with the frame. it still runs: ./night-batch . a good key clears the step. everything else bounces. the key was on a card by the console -- card's gone. recover it from the module. Artifact Hashes & Binary Properties: Running strings on night-batch reveals standard GnuCOBOL runtime diagnostics (libcob, PACKED-DECIMAL, COMP-3, COB_RUNTIME_CONFIG, cob_move_display_to_edited) along with an obfuscated string in .rodata at 0x44d0a0: XORing each byte of ;995/4.z(?0?9.?>P (17 bytes) with 0x5a yields "account rejected\n". Immediately following this string at 0x44d0c0 is a 42-byte (0x2a) encrypted payload, followed at 0x44d0f0 by the standard SHA-256 initial state words (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19).

## Concept

Challenge Prompt: NIGHTBATCH acct-validation step. the load module is all we kept; the COPYLIB and source rode out with the frame. it still runs: ./night-batch . a good key clears the step. everything else bounces. the key was on a card by the console -- card's gone. recover it from the module. Artifact Hashes & Binary Properties: Running strings on night-batch reveals standard GnuCOBOL runtime diagnostics (libcob, PACKED-DECIMAL, COMP-3, COB_RUNTIME_CONFIG, cob_move_display_to_edited) along with an obfuscated string in .rodata at 0x44d0a0: XORing each byte of ;995/4.z(?0?9.?>P (17 bytes) with 0x5a yields "account rejected\n". Immediately following this string at 0x44d0c0 is a 42-byte (0x2a) encrypted payload, followed at 0x44d0f0 by the standard SHA-256 initial state words (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19).

## Objective

Reproduce the documented solution for Night Batch — Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Challenge Overview & Triage
- 2. GnuCOBOL Runtime & Data Structures
- 2. GnuCOBOL Runtime & Data Structures (command 2)

## Tools

python, strings, file

## Phases

### analysis: 1. Challenge Overview & Triage

Challenge Prompt: NIGHTBATCH acct-validation step. the load module is all we kept; the COPYLIB and source rode out with the frame. it still runs: ./night-batch . a good key clears the step. everything else bounces. the key was on a card by the console -- card's gone. recover it from the module. Artifact Hashes & Binary Properties: Running strings on night-batch reveals standard GnuCOBOL runtime diagnostics (libcob, PACKED-DECIMAL, COMP-3, COB_RUNTIME_CONFIG, cob_move_display_to_edited) along wit

**Expected:** ;995/4.z(?0?9.?>P

### analysis: 2. GnuCOBOL Runtime & Data Structures

The C main entry point at 0x400940 initializes the GnuCOBOL runtime and invokes the compiled COBOL program entry point: GnuCOBOL represents every COBOL variable and literal via a 24-byte cob_field descriptor and a 16-byte cob_field_attr structure: Inspecting .rodata (0x44cd30–0x44cf90) and .data (0x45e2e0–0x45e390) reveals the program's Working-Storage fields and numeric literal descriptors:

```c
int main(int argc, char **argv) {
    cob_init(argc, argv);      // 0x40c270
    int ret = NIGHTBATCH(0);   // 0x400a70
    cob_stop_run(ret);         // 0x40c470
}
```

### analysis: 2. GnuCOBOL Runtime & Data Structures (command 2)

The C main entry point at 0x400940 initializes the GnuCOBOL runtime and invokes the compiled COBOL program entry point: GnuCOBOL represents every COBOL variable and literal via a 24-byte cob_field descriptor and a 16-byte cob_field_attr structure: Inspecting .rodata (0x44cd30–0x44cf90) and .data (0x45e2e0–0x45e390) reveals the program's Working-Storage fields and numeric literal descriptors:

```c
typedef struct {
    unsigned char type;    // 0x10 = NUMERIC_DISPLAY, 0x11 = BINARY, 0x12 = PACKED, 0x21 = ALPHANUMERIC
    unsigned char digits;  // Total decimal digits
    signed char   scale;   // Decimal scale
    unsigned char flags;   // Attribute flags (e.g. HAVE_SIGN, UNSIGNED)
    const char   *pic;     // Picture string pointer (or NULL)
} cob_field_attr;

typedef struct {
    size_t                size;  // Storage byte length
    unsigned char        *data;  // Pointer to working-storage or constant bytes
    const cob_field_attr *attr;  // Pointer to field attribute descriptor
} cob_field;
```

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Reverse Engineering/Night Batch/Night Batch.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Night%20Batch/Night%20Batch.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
