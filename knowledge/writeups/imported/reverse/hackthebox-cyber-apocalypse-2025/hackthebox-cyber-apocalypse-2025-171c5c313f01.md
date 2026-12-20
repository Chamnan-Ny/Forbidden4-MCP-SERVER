# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3F293E95BD4796C`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: reversing/[Very Easy] SealedRune/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Very%20Easy]%20SealedRune/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

SealedRune 6th 03 25 Prepared By: clubby789 Challenge Author: clubby789 Difficulty: Very Easy Classification: Official

## Concept

We'll open the binary in a decompiler. Our input is checked in this function: If we check base64_decode, we can see it's a basic base64 decoding implementation. reverse_str also simply reverses the bytes of a string in-place. We'll extract the secret by performing these operations in Python. This gives us the password VaelGnuffraz. If we run the binary and provide this input, we'll receive the flag.

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Use of a decompiler

## Tools

python

## Phases

### analysis: Analysis

We'll open the binary in a decompiler. Our input is checked in this function: If we check base64_decode, we can see it's a basic base64 decoding implementation. reverse_str also simply reverses the bytes of a string in-place. We'll extract the secret by performing these operations in Python. This gives us the password VaelGnuffraz. If we run the binary and provide this input, we'll receive the flag.

```c
int64_t check_input(char* flag)

  char* rax_1 = decode_secret()
  
  if (strcmp(flag, rax_1) != 0)
      puts(str: "\x1b[1;31mThe rune rejects your words... Try again.\x1b[0m")
   else {
      puts(str: "\x1b[1;32mThe rune glows with power... The path to The Drago…")
      printf(format: "\x1b[1;33m%s\x1b[0m\n", &decode_flag()[1])
  }
  
  return free(mem: rax_1)
```

**Expected:** gives us the password VaelGnuffraz.

### analysis: Analysis (command 2)

We'll open the binary in a decompiler. Our input is checked in this function: If we check base64_decode, we can see it's a basic base64 decoding implementation. reverse_str also simply reverses the bytes of a string in-place. We'll extract the secret by performing these operations in Python. This gives us the password VaelGnuffraz. If we run the binary and provide this input, we'll receive the flag.

```c
char* decode_secret()

  char* result = base64_decode("emFyZmZ1bkdsZWFW")
  reverse_str(result)
  return result
```

**Expected:** gives us the password VaelGnuffraz.

### analysis: Analysis (command 3)

We'll open the binary in a decompiler. Our input is checked in this function: If we check base64_decode, we can see it's a basic base64 decoding implementation. reverse_str also simply reverses the bytes of a string in-place. We'll extract the secret by performing these operations in Python. This gives us the password VaelGnuffraz. If we run the binary and provide this input, we'll receive the flag.

Documented artifact:
>>> base64.b64decode("emFyZmZ1bkdsZWFW")[::-1]

**Expected:** gives us the password VaelGnuffraz.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `reversing/[Very Easy] SealedRune/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Very%20Easy]%20SealedRune/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
