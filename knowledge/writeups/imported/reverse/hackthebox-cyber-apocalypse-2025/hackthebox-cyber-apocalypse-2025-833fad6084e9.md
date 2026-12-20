# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BFB29AA9DBD2BF0E`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: reversing/[Very Easy] EncryptedScroll/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Very%20Easy]%20EncryptedScroll/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

EncryptedScroll 6th 03 25 Prepared By: clubby789 Challenge Author: clubby789 Difficulty: Very Easy Classification: Official

## Concept

Our input is passed to a decrypt_message function. A constant string is initialized, then 1 is subtracted from each byte. After this, it's compared to our input.

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Familiarity with static and dynamic analysis tools
- Knowledge of simple obfuscation techniques
- Ability to bypass basic anti-debugging mechanisms

## Tools

python, ltrace

## Phases

### analysis: Analysis

Our input is passed to a decrypt_message function. A constant string is initialized, then 1 is subtracted from each byte. After this, it's compared to our input.

```c
int64_t decrypt_message(char* arg1)

  char buf[0x28]
  __builtin_strcpy(dest: &buf, src: "IUC|t2nqm4`gm5h`5s2uin4u2d~")
  int32_t i = 0
  
  while (buf[i] != 0) {
      buf[i] -= 1
      i += 1
  }
  
  
  if (strcmp(arg1, &buf) != 0)
      puts(str: "The scroll remains unreadable... Try again.")
   else
      puts(str: "The Dragon's Heart is hidden beneath the Eternal Flame in El…")
```

### analysis: Solving

One possible solution would be to patch out the anti_debug function, allowing us to use ltrace to see the arguments to strcmp. However, we can directly extract the compared string in Python. This will give us the flag.

Documented artifact:
string = b"IUC|t2nqm4`gm5h`5s2uin4u2d~"
print(''.join([chr(c - 1) for c in string]))

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `reversing/[Very Easy] EncryptedScroll/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Very%20Easy]%20EncryptedScroll/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
