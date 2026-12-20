# GDB baby step 1 picoGym Exclusive Solution - picogym exclusive gdb baby step 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F3AC1C0E41EF6F2`
> Repository: url/picoctfsolutions-com-edbcebc51a
> Original path: https://picoctfsolutions.com/picogym-exclusive-gdb-baby-step-1
> Source: https://picoctfsolutions.com/picogym-exclusive-gdb-baby-step-1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Continue practicing with debugger0_b by reporting the value in EAX right before main returns. Convert the result to decimal for the final flag.

## Concept

Continue practicing with debugger0_b by reporting the value in EAX right before main returns. Convert the result to decimal for the final flag.

## Objective

Apply the documented picogym exclusive gdb baby step 1 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Disassemble debugger0_a and report the final value placed into EAX before main returns. Format the answer as <REDACTED_FLAG>
- picogym exclusive gdb baby step 1
- Continue practicing with debugger0_b by reporting the value in EAX right before main returns. Convert the result to decimal for the final flag.
- picogym exclusive gdb baby step 2

## Tools

wget, gdb, objdump

## Phases

### analysis: Recognize picogym exclusive gdb baby step 1

Disassemble debugger0_a and report the final value placed into EAX before main returns. Format the answer as <REDACTED_FLAG>

### exploitation: picogym exclusive gdb baby step 1

Apply the documented picogym exclusive gdb baby step 1 technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c/512/debugger0_a
```

### analysis: picogym exclusive gdb baby step 1 (implementation 2)

Apply the documented picogym exclusive gdb baby step 1 technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 debugger0_a

### analysis: picogym exclusive gdb baby step 1 (implementation 3)

Apply the documented picogym exclusive gdb baby step 1 technique with challenge-specific parameters and inspect the result.

```bash
gdb
 --args
 ./debugger0_a
```

### analysis: Recognize picogym exclusive gdb baby step 2

Continue practicing with debugger0_b by reporting the value in EAX right before main returns. Convert the result to decimal for the final flag.

### exploitation: picogym exclusive gdb baby step 2

Apply the documented picogym exclusive gdb baby step 2 technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c/520/debugger0_b
```

### analysis: picogym exclusive gdb baby step 2 (implementation 2)

Apply the documented picogym exclusive gdb baby step 2 technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 debugger0_b

### analysis: picogym exclusive gdb baby step 2 (implementation 3)

Apply the documented picogym exclusive gdb baby step 2 technique with challenge-specific parameters and inspect the result.

```bash
gdb
 --args
 ./debugger0_b
```

## Source

- Repository: `url/picoctfsolutions-com-edbcebc51a`
- Path: `https://picoctfsolutions.com/picogym-exclusive-gdb-baby-step-1`
- Commit: ``
- URL: https://picoctfsolutions.com/picogym-exclusive-gdb-baby-step-1
- Source: https://picoctfsolutions.com/picogym-exclusive-gdb-baby-step-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
