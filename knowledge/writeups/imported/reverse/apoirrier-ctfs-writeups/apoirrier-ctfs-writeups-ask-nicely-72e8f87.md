# Ask nicely

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2FC1269A4EFF23A3`
> Repository: apoirrier/CTFs-writeups
> Original path: Dawg2020/Reversing/ask_nicely.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/Dawg2020/Reversing/ask_nicely.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Dawg 2020
**Difficulty:** 

## Description

We decompile the file with Ghidra, and find the function flag: So I just extract all the hexadecimal characters and give it to https://www.asciitohex.com/. Flag:

## Concept

Reproduce the documented solution for Ask nicely and recover the flag.

## Objective

Reproduce the documented solution for Ask nicely and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution

## Tools

file, ghidra

## Phases

### exploitation: Solution

We decompile the file with Ghidra, and find the function flag: So I just extract all the hexadecimal characters and give it to https://www.asciitohex.com/. Flag:

```c
void flag(void)

{
  putchar(0x44);
  putchar(0x61);
  putchar(0x77);
  putchar(0x67);
  putchar(0x43);
  putchar(0x54);
  putchar(0x46);
  putchar(0x7b);
  putchar(0x2b);
  putchar(0x68);
  putchar(0x40);
  putchar(0x6e);
  putchar(0x4b);
  putchar(0x5f);
  putchar(0x59);
  putchar(0x30);
  putchar(0x55);
  putchar(0x7d);
  putchar(10);
  return;
}
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `Dawg2020/Reversing/ask_nicely.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/Dawg2020/Reversing/ask_nicely.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
